# -*- coding: utf-8 -*-
"""Ukázka 3 – ohýbaný U-držák z plechu S235JR tl. 2 mm + rozvin do DXF.

VZOROVÉ ŘEŠENÍ PRO KONTROLU – NEPOUŽÍVAT DO PORTFOLIA.

Předpoklady (zadání je v těchto bodech volné, rozhodnuto takto):
  * 80 = VNĚJŠÍ rozměr přes ramena (osa X), 60 = šířka plechu (osa Y).
  * 50 = vnější výška ramen od spodní plochy základny (osa Z), ramena ohnuta NAHORU.
  * Díra Ø8,5 v rameni: střed 30 od spodní (vnější) plochy základny, uprostřed šířky.
  * Drážky 6,5 × 15 v základně: 2×, středy X = ±20, Y = 0, delší rozměr ve směru Y
    (posuv držáku napříč) – ověř si svou volbu, zadání směr neurčuje.
  * Odlehčení ohybu: obdélníkové zářezy šířky t = 2 mm na obou koncích každého ohybu,
    délka = délka ohybové zóny + 2 × 0,5 mm. (U plného U-profilu, kde rameno má stejnou
    šířku jako základna, nejsou odlehčení nutná; jsou tu, protože je zadání požaduje.)
"""
import math
import cadquery as cq
import ezdxf
from _spolecne import render, cesta, objem, HUSTOTA_OCEL

# ---- Rozměry (mm) ----
T = 2.0              # tloušťka plechu
R = 2.0              # vnitřní poloměr ohybu
K = 0.44             # K-faktor
UHEL = 90.0          # úhel ohybu (°)
A_VNEJ = 80.0        # vnější rozměr základny přes ramena
B = 60.0             # šířka plechu
H_VNEJ = 50.0        # vnější výška ramen
DRAZKA_S, DRAZKA_L = 6.5, 15.0
DRAZKA_X = 20.0      # středy drážek X = ±20
D_DIRA = 8.5
H_DIRA = 30.0        # střed díry od spodní plochy základny
R_ROH = 5.0          # zaoblení rohů ramen
ODL_S = T            # šířka odlehčení (ve směru Y)
ODL_PRESAH = 0.5     # přesah odlehčení za ohybovou zónu

# ---- Výpočet rozvinu ----
# Ohybový přídavek (délka neutrální osy v ohybu):
#   BA = π/180 · úhel · (R + K·t)
BA = math.pi / 180 * UHEL * (R + K * T)
RO = R + T                       # vnější poloměr
ROVNA_ZAKL = A_VNEJ - 2 * RO     # rovná část základny = 80 − 2·4 = 72
ROVNA_RAM = H_VNEJ - RO          # rovná část ramene  = 50 − 4  = 46
L_ROZVIN = ROVNA_ZAKL + 2 * ROVNA_RAM + 2 * BA
# kontrola přes ohybový odečet (vnější setback OSSB = R + t pro 90°):
BD = 2 * RO - BA
L_KONTROLA = A_VNEJ + 2 * H_VNEJ - 2 * BD

# ---- 3D model: profil U v rovině XZ, vytaženo v Y ----
x1 = ROVNA_ZAKL / 2   # 36 = začátek ohybu
c = math.cos(math.radians(45))
prof = (cq.Workplane("XZ")
        .moveTo(-x1, 0).lineTo(x1, 0)
        .threePointArc((x1 + RO * c, RO - RO * c), (x1 + RO, RO))
        .lineTo(x1 + RO, H_VNEJ).lineTo(x1 + R, H_VNEJ).lineTo(x1 + R, RO)
        .threePointArc((x1 + R * c, RO - R * c), (x1, T))
        .lineTo(-x1, T)
        .threePointArc((-x1 - R * c, RO - R * c), (-x1 - R, RO))
        .lineTo(-x1 - R, H_VNEJ).lineTo(-x1 - RO, H_VNEJ).lineTo(-x1 - RO, RO)
        .threePointArc((-x1 - RO * c, RO - RO * c), (-x1, 0))
        .close())
drzak = prof.extrude(B / 2, both=True)
# zaoblení rohů ramen R5 (hrany rovnoběžné s X v nejvyšší Z)
drzak = drzak.edges("|X").edges(">Z").fillet(R_ROH)
# díry v ramenech
drzak = drzak.cut(cq.Workplane("YZ").center(0, H_DIRA).circle(D_DIRA / 2)
                  .extrude(A_VNEJ, both=True))
# drážky v základně
for sx in (-DRAZKA_X, DRAZKA_X):
    drzak = drzak.cut(cq.Workplane("XY").center(sx, 0).slot2D(DRAZKA_L, DRAZKA_S, angle=90)
                      .extrude(10, both=True))
# odlehčení ohybu
for sx in (-1, 1):
    for sy in (-1, 1):
        xc = sx * (x1 - ODL_PRESAH + (RO + ODL_PRESAH + 0.1) / 2)
        zc = (RO + ODL_PRESAH - 0.1) / 2
        drzak = drzak.cut(cq.Workplane("XY").box(RO + ODL_PRESAH + 0.1, ODL_S, RO + ODL_PRESAH + 0.1)
                          .translate((xc, sy * (B / 2 - ODL_S / 2), zc)))

# ---- Rozvin (DXF) – osa X = směr rozvinu, střed rozvinu v 0 ----
def rozvin_dxf(soubor):
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.MM
    doc.layers.add("OBRYS", color=7)
    doc.layers.add("OHYB", color=1, linetype="DASHED")
    doc.layers.add("POPIS", color=3)
    msp = doc.modelspace()
    xb = ROVNA_ZAKL / 2              # konec základny = začátek ohybu
    xf = xb + BA                     # konec ohybu = začátek ramene
    xe = L_ROZVIN / 2                # konec ramene
    y = B / 2
    oy = y - ODL_S                   # vnitřní hrana odlehčení
    o0, o1 = xb - ODL_PRESAH, xf + ODL_PRESAH
    rr = R_ROH
    # vnější obrys – jedna uzavřená LWPOLYLINE (bulge pro oblouky R5 v rozích ramen)
    bul = math.tan(math.radians(90) / 4)  # bulge pro 90° oblouk
    body = [
        (-o0, -y), (o0, -y), (o0, -oy), (o1, -oy), (o1, -y),
        (xe - rr, -y, bul), (xe, -y + rr), (xe, y - rr, bul), (xe - rr, y),
        (o1, y), (o1, oy), (o0, oy), (o0, y),
        (-o0, y), (-o0, oy), (-o1, oy), (-o1, y),
        (-xe + rr, y, bul), (-xe, y - rr), (-xe, -y + rr, bul), (-xe + rr, -y),
        (-o1, -y), (-o1, -oy), (-o0, -oy),
    ]
    pts = [(p[0], p[1], 0, 0, p[2] if len(p) == 3 else 0) for p in body]
    msp.add_lwpolyline(pts, format="xyseb", close=True, dxfattribs={"layer": "OBRYS"})
    # drážky
    for sx in (-DRAZKA_X, DRAZKA_X):
        r = DRAZKA_S / 2; h = DRAZKA_L / 2 - r
        # drážka s delší osou v Y: rovné boky x = sx ± r, půlkruhy nahoře a dole (bulge = 1)
        msp.add_lwpolyline([(sx - r, h, 0, 0, 0), (sx - r, -h, 0, 0, 1), (sx + r, -h, 0, 0, 0),
                            (sx + r, h, 0, 0, 1)], format="xyseb", close=True,
                           dxfattribs={"layer": "OBRYS"})
    # díry v ramenech: střed ve vzdálenosti (H_DIRA − RO) od konce ohybové zóny
    xd = xf + (H_DIRA - RO)
    for sx in (-1, 1):
        msp.add_circle((sx * xd, 0), D_DIRA / 2, dxfattribs={"layer": "OBRYS"})
    # čáry ohybu (osa ohybové zóny) + hranice zóny
    for sx in (-1, 1):
        xm = sx * (xb + BA / 2)
        msp.add_line((xm, -y), (xm, y), dxfattribs={"layer": "OHYB"})
        msp.add_text("OHYB NAHORU 90° R2", height=2.5,
                     dxfattribs={"layer": "POPIS", "rotation": 90}).set_placement((xm - 1.5, -20))
    msp.add_text(f"ROZVIN L={L_ROZVIN:.2f}  K={K}  t={T}  S235JR", height=3,
                 dxfattribs={"layer": "POPIS"}).set_placement((-xe, -y - 8))
    msp.add_text("VZOROVE RESENI - NE DO PORTFOLIA", height=3,
                 dxfattribs={"layer": "POPIS"}).set_placement((-xe, -y - 14))
    doc.saveas(soubor)
    return xd


def rozvin_cq():
    """Rozvin jako těleso (pro PNG a kontrolu plochy)."""
    xb = ROVNA_ZAKL / 2; xf = xb + BA; xe = L_ROZVIN / 2
    p = cq.Workplane("XY").rect(L_ROZVIN, B).extrude(T)
    p = p.edges("|Z").fillet(R_ROH)
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = p.cut(cq.Workplane("XY").box(BA + 2 * ODL_PRESAH, ODL_S, 10)
                      .translate((sx * (xb + BA / 2), sy * (B / 2 - ODL_S / 2), 0)))
    for sx in (-DRAZKA_X, DRAZKA_X):
        p = p.cut(cq.Workplane("XY").center(sx, 0).slot2D(DRAZKA_L, DRAZKA_S, angle=90).extrude(10, both=True))
    xd = xf + (H_DIRA - RO)
    p = p.cut(cq.Workplane("XY").pushPoints([(-xd, 0), (xd, 0)]).circle(D_DIRA / 2).extrude(10, both=True))
    return p


if __name__ == "__main__":
    print("=== Výpočet rozvinu ===")
    print(f"BA = π/180 · {UHEL:.0f} · ({R} + {K}·{T}) = {BA:.3f} mm")
    print(f"rovná část základny = {A_VNEJ} − 2·({R}+{T}) = {ROVNA_ZAKL:.2f} mm")
    print(f"rovná část ramene   = {H_VNEJ} − ({R}+{T}) = {ROVNA_RAM:.2f} mm")
    print(f"L = {ROVNA_ZAKL:.2f} + 2·{ROVNA_RAM:.2f} + 2·{BA:.3f} = {L_ROZVIN:.3f} mm")
    print(f"kontrola: BD = 2·{RO} − BA = {BD:.3f}; L = 80 + 2·50 − 2·BD = {L_KONTROLA:.3f} mm")
    xd = rozvin_dxf(cesta("03_rozvin.dxf"))
    print(f"Rozvin {L_ROZVIN:.2f} × {B:.0f} mm; čáry ohybu X = ±{ROVNA_ZAKL/2 + BA/2:.3f} "
          f"(ohyb. zóna {ROVNA_ZAKL/2:.2f} … {ROVNA_ZAKL/2+BA:.3f}); díry X = ±{xd:.3f}")
    V = objem(drzak)
    rv = rozvin_cq()
    print(f"Objem 3D: {V/1000:.3f} cm³, hmotnost {V*HUSTOTA_OCEL:.1f} g")
    print(f"Objem rozvinu: {objem(rv)/1000:.3f} cm³ (liší se o vliv K≠0,5 a odlehčení)")
    cq.exporters.export(drzak, cesta("03_plech_drzak.step"))
    cq.exporters.export(drzak, cesta("03_plech_drzak.stl"), tolerance=0.05)
    render([(drzak, "#b0b8c0")], "03_plech_drzak.png", "Ukázka 3 – U-držák, ramena ohnutá nahoru",
           pohled=(25, -60))
    render([(rv.translate((0, 0, 0)), "#c8b08a")], "03_rozvin.png",
           f"Ukázka 3 – rozvin {L_ROZVIN:.2f} × {B:.0f} mm (pohled shora)", pohled=(90, -90))
