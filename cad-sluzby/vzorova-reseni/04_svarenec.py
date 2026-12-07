# -*- coding: utf-8 -*-
"""Ukázka 4 – svařovaný podstavec 600 × 400 × 750 z jeklů + kusovník.

VZOROVÉ ŘEŠENÍ PRO KONTROLU – NEPOUŽÍVAT DO PORTFOLIA.

Zvolené předpoklady (zdůvodnění viz README):
  * Celková výška 750 = od podlahy (spodek patek) po horní plochu horního rámu.
  * Horní rám: 4 jekly 40×40×3 spojené POKOSEM 45° (čistý rovný horní povrch pro stroj,
    uzavřené konce profilů, rozměr přes rám přesně 600 × 400).
    Řezná délka pokosu = vnější (dlouhá) strana.
  * Nohy: rovný řez 90°, stojí na patce a nesou horní rám zespodu:
    délka nohy = 750 − 8 (patka) − 40 (horní rám) = 702.
  * Výztuhy 30×30×2,5: rovný řez 90° mezi nohy (tupě na boky nohou),
    osa výztuh 150 nad podlahou. Délka = světlost mezi nohami.
  * Díry Ø9 v horním rámu: v dlouhých jeklech, X = ±250 od středu, v ose jeklu.
  * Patky 60×60×8 s dírou Ø12 uprostřed. POZOR: díra leží uvnitř obrysu jeklu 40×40,
    po přivaření nohy na ni kotevní šroub nejde nasadit – viz poznámka v README.
  * Hmotnost profilů počítána z modelu s ostrými rohy (bez vnějších rádiusů dle EN 10219),
    proto vychází o ~5 % víc než tabulková.
"""
import csv
import cadquery as cq
from _spolecne import render, cesta, objem, HUSTOTA_OCEL

# ---- Rozměry (mm) ----
L, W, H = 600.0, 400.0, 750.0   # délka × šířka × výška
P, TP = 40.0, 3.0               # nohy a horní rám: jekl 40×40×3
V, TV = 30.0, 2.5               # výztuhy: jekl 30×30×2,5
H_VYZT = 150.0                  # osa výztuh nad podlahou
PATKA, T_PATKA, D_PATKA = 60.0, 8.0, 12.0
D_DIRA_RAM = 9.0
X_DIRA_RAM = 250.0              # díry v rámu X = ±250

L_NOHA = H - T_PATKA - P        # 702
VYZT_DLOUHA = L - 2 * P         # 520 (mezi nohami)
VYZT_KRATKA = W - 2 * P         # 320


def jekl_rovny(delka, a, t, osa):
    """Jekl a×a×t, délka podél osy 'X'/'Y'/'Z', střed v počátku."""
    rozm = {"X": (delka, a, a), "Y": (a, delka, a), "Z": (a, a, delka)}[osa]
    vnitr = {"X": (delka + 1, a - 2 * t, a - 2 * t), "Y": (a - 2 * t, delka + 1, a - 2 * t),
             "Z": (a - 2 * t, a - 2 * t, delka + 1)}[osa]
    return cq.Workplane("XY").box(*rozm).cut(cq.Workplane("XY").box(*vnitr))


def jekl_pokos(delka, a, t):
    """Jekl podél X s pokosy 45° na obou koncích; vnější hrana (y=0) má délku 'delka',
    vnitřní hrana (y=a) délku delka − 2a. Spodní plocha z=0."""
    def lich(y0, y1):
        return [(-(delka / 2 - y0), y0), (delka / 2 - y0, y0), (delka / 2 - y1, y1), (-(delka / 2 - y1), y1)]
    vnej = cq.Workplane("XY").polyline(lich(0, a)).close().extrude(a)
    vnit = (cq.Workplane("XY").workplane(offset=t).polyline(lich(t, a - t)).close()
            .extrude(a - 2 * t))
    return vnej.cut(vnit)


dily = []  # (název, tvar, barva)
z_ram = H - P
# horní rám (pokos): dlouhé jekly na y = ±W/2, krátké na x = ±L/2
for s in (-1, 1):
    j = jekl_pokos(L, P, TP)
    j = j.mirror("XZ") if s > 0 else j        # vnější hrana ven
    j = j.translate((0, s * W / 2, z_ram))
    j = j.cut(cq.Workplane("XY").pushPoints([(-X_DIRA_RAM, s * (W / 2 - P / 2)), (X_DIRA_RAM, s * (W / 2 - P / 2))])
              .circle(D_DIRA_RAM / 2).extrude(H + 10))
    dily.append(("ram_dlouhy", j, "#5b7fa6"))
    k = jekl_pokos(W, P, TP).rotate((0, 0, 0), (0, 0, 1), 90)  # podél Y, vnější hrana x=0
    k = (k.mirror("YZ") if s < 0 else k).translate((s * L / 2, 0, z_ram))  # po otočení je vnitřní hrana v −X
    dily.append(("ram_kratky", k, "#5b7fa6"))
# nohy, patky
for sx in (-1, 1):
    for sy in (-1, 1):
        xc, yc = sx * (L / 2 - P / 2), sy * (W / 2 - P / 2)
        n = jekl_rovny(L_NOHA, P, TP, "Z").translate((xc, yc, T_PATKA + L_NOHA / 2))
        dily.append(("noha", n, "#4a6b8a"))
        p = (cq.Workplane("XY").box(PATKA, PATKA, T_PATKA).faces(">Z").workplane().hole(D_PATKA)
             .translate((xc, yc, T_PATKA / 2)))
        dily.append(("patka", p, "#7a7a7a"))
# výztuhy (osa 150 nad podlahou), zarovnané s vnější rovinou nohou
for s in (-1, 1):
    v = jekl_rovny(VYZT_DLOUHA, V, TV, "X").translate((0, s * (W / 2 - V / 2), H_VYZT))
    dily.append(("vyztuha_dlouha", v, "#8aa9c8"))
    v = jekl_rovny(VYZT_KRATKA, V, TV, "Y").translate((s * (L / 2 - V / 2), 0, H_VYZT))
    dily.append(("vyztuha_kratka", v, "#8aa9c8"))

# ---- Kusovník ----
KUSOVNIK = [
    # poz, název, polotovar, materiál, ks, řezná délka, řez
    (1, "Horní rám – podélník", "jekl 40×40×3", "S235JRH", 2, L, "pokos 45°/45° (vnější délka)"),
    (2, "Horní rám – příčník", "jekl 40×40×3", "S235JRH", 2, W, "pokos 45°/45° (vnější délka)"),
    (3, "Noha", "jekl 40×40×3", "S235JRH", 4, L_NOHA, "90°/90°"),
    (4, "Výztuha podélná", "jekl 30×30×2,5", "S235JRH", 2, VYZT_DLOUHA, "90°/90°"),
    (5, "Výztuha příčná", "jekl 30×30×2,5", "S235JRH", 2, VYZT_KRATKA, "90°/90°"),
    (6, "Patka", "plech P8 60×60, díra Ø12", "S235JR", 4, None, "pálit/stříhat"),
]


def hm_metr(a, t):
    return (a * a - (a - 2 * t) ** 2) * 1000 * HUSTOTA_OCEL / 1000  # kg/m (ostré rohy)


if __name__ == "__main__":
    celkem = {}
    with open(cesta("04_kusovnik.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["# VZOROVE RESENI PRO KONTROLU - NEPOUZIVAT DO PORTFOLIA"])
        w.writerow(["poz", "nazev", "polotovar", "material", "ks", "rezna_delka_mm", "rez",
                    "delka_celkem_mm", "hmotnost_celkem_kg"])
        for poz, naz, pol, mat, ks, dl, rez in KUSOVNIK:
            if dl is None:
                m = (PATKA * PATKA - 3.14159 * D_PATKA ** 2 / 4) * T_PATKA * HUSTOTA_OCEL / 1000 * ks
                w.writerow([poz, naz, pol, mat, ks, "", rez, "", f"{m:.2f}"])
                print(f"{poz}  {naz:28s} {ks}×  {pol:24s} {m:6.2f} kg")
                continue
            a, t = (P, TP) if "40×40" in pol else (V, TV)
            # u pokosu je skutečné množství materiálu na kus = (L + (L − 2a)) / 2 = L − a
            m = hm_metr(a, t) * (dl - (a if "pokos" in rez else 0)) / 1000 * ks
            celkem[pol] = celkem.get(pol, 0) + dl * ks
            w.writerow([poz, naz, pol, mat, ks, f"{dl:.0f}", rez, f"{dl*ks:.0f}", f"{m:.2f}"])
            print(f"{poz}  {naz:28s} {ks}× {dl:6.0f} mm  {rez:30s} {m:6.2f} kg")
        for pol, s in celkem.items():
            w.writerow(["", f"SOUCET {pol}", "", "", "", "", "", f"{s:.0f}", ""])
            print(f"Součet řezných délek {pol}: {s:.0f} mm (+ prořez pily ~3 mm/řez)")
    V_celk = sum(objem(t) for _, t, _ in dily)
    print(f"Objem modelu: {V_celk/1000:.1f} cm³, hmotnost svařence (bez svarů): {V_celk*HUSTOTA_OCEL/1000:.2f} kg")
    sestava = cq.Assembly()
    for i, (naz, t, b) in enumerate(dily):
        sestava.add(t, name=f"{naz}_{i}", color=cq.Color(b))
    sestava.export(cesta("04_svarenec.step"))
    spoj = dily[0][1]
    for _, t, _ in dily[1:]:
        spoj = spoj.union(t)
    cq.exporters.export(spoj, cesta("04_svarenec.stl"), tolerance=0.2)
    render([(t, b) for _, t, b in dily], "04_svarenec.png", "Ukázka 4 – svařovaný podstavec 600×400×750",
           pohled=(22, -55))
    render([(t, b) for _, t, b in dily], "04_svarenec_shora.png", "Ukázka 4 – pohled shora (díry Ø9, pokosy)",
           pohled=(90, -90))
