# -*- coding: utf-8 -*-
"""Ukázka 1 – příruba s nákružkem (C45).

VZOROVÉ ŘEŠENÍ PRO KONTROLU – NEPOUŽÍVAT DO PORTFOLIA.

Osa dílu = osa Z. Dosedací čelo příruby leží v rovině Z = 0,
nákružek (náboj) směřuje do +Z.
"""
import math
import cadquery as cq
from _spolecne import render, cesta, objem, HUSTOTA_OCEL

# ---- Rozměry (mm) ----
D_PRIRUBA = 120.0      # vnější průměr příruby
T_PRIRUBA = 14.0       # tloušťka příruby
D_NABOJ = 60.0         # průměr nákružku
L_CELK = 44.0          # celková délka dílu
D_DIRA = 40.0          # díra Ø40 H7 (modelováno jmenovitě)
B_PERO = 12.0          # šířka drážky 12 P9
T2 = 3.3               # hloubka drážky v náboji (od povrchu díry)
N_DER = 4              # počet děr pro šrouby
D_SROUB = 11.0         # průměr děr pro šrouby
D_ROZTEC = 90.0        # roztečná kružnice
SRAZENI = 1.0          # sražení 1×45° (vnější hrany i díra)

# ---- Model ----
dil = (cq.Workplane("XY").circle(D_PRIRUBA / 2).extrude(T_PRIRUBA)
       .faces(">Z").workplane().circle(D_NABOJ / 2).extrude(L_CELK - T_PRIRUBA))
# díra
dil = dil.faces(">Z").workplane().hole(D_DIRA)
# sražení: vnější hrany příruby (Ø120 na obou čelech), čelo nákružku Ø60, díra na obou koncích
dil = dil.edges(cq.selectors.RadiusNthSelector(0, directionMax=True)).chamfer(SRAZENI)  # Ø120
dil = (dil.edges(cq.selectors.BoxSelector((-31, -31, L_CELK - 0.1), (31, 31, L_CELK + 0.1)))
       .edges(cq.selectors.RadiusNthSelector(0, directionMax=True)).chamfer(SRAZENI))   # Ø60 čelo
dil = dil.edges(cq.selectors.BoxSelector((-21, -21, -0.1), (21, 21, 0.1))).chamfer(SRAZENI)
dil = dil.edges(cq.selectors.BoxSelector((-21, -21, L_CELK - 0.1), (21, 21, L_CELK + 0.1))).chamfer(SRAZENI)
# drážka pro pero: dno drážky ve vzdálenosti D/2 + t2 od osy (kóta 43,3 = d + t2)
r_dno = D_DIRA / 2 + T2
hloubka_od_osy = r_dno
draz = (cq.Workplane("XY").center(hloubka_od_osy / 2, 0)
        .rect(hloubka_od_osy, B_PERO).extrude(L_CELK))
dil = dil.cut(draz)
# díry pro šrouby na roztečné kružnici (natočeno 45° od drážky)
body = [(D_ROZTEC / 2 * math.cos(math.radians(45 + i * 360 / N_DER)),
         D_ROZTEC / 2 * math.sin(math.radians(45 + i * 360 / N_DER))) for i in range(N_DER)]
dil = dil.cut(cq.Workplane("XY").pushPoints(body).circle(D_SROUB / 2).extrude(T_PRIRUBA))

if __name__ == "__main__":
    V = objem(dil)
    print(f"Kóta dna drážky od protilehlé strany díry: d + t2 = {D_DIRA + T2:.1f} mm")
    print(f"Objem: {V/1000:.2f} cm³, hmotnost (7,85 g/cm³): {V*HUSTOTA_OCEL/1000:.3f} kg")
    print("Středy děr pro šrouby:", [(round(x, 2), round(y, 2)) for x, y in body])
    cq.exporters.export(dil, cesta("01_priruba.step"))
    cq.exporters.export(dil, cesta("01_priruba.stl"), tolerance=0.05)
    render([(dil, "#8fa3b8")], "01_priruba.png", "Ukázka 1 – příruba s nákružkem (izometrie)",
           pohled=(30, -50))
    render([(dil, "#8fa3b8")], "01_priruba_horni.png", "Ukázka 1 – pohled shora (drážka, díry)",
           pohled=(90, -90))
