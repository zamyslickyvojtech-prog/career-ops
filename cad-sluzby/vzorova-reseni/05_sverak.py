# -*- coding: utf-8 -*-
"""Ukázka 5 – malý strojní svěrák (sestava), složený a rozložený stav.

VZOROVÉ ŘEŠENÍ PRO KONTROLU – NEPOUŽÍVAT DO PORTFOLIA.

Zvolená koncepce (zadání ji nechává volnou – tvoje řešení může být jiné a správné):
  * Základová deska leží v Z = 0…15, X = −80…80, Y = −40…40.
  * Pevná čelist na levém konci (X = −80…−55), přišroubovaná zespodu 2× M6 a zakolíkovaná 2× Ø6.
  * Matice šroubu = blok pevně přišroubovaný na pravém konci desky (X = 60…80) s Tr16×4.
  * Vodicí tyče Ø10 vedou od pevné čelisti k bloku matice; pohyblivá čelist po nich klouže.
  * Šroub Tr16×4 prochází maticí, čepem Ø10 je otočně uložen v pohyblivé čelisti a tlačí ji
    k pevné čelisti; na pravém konci je šestihran 17 (klika nahrazena šestihranem).
  * Závit je modelován zjednodušeně jako válec Ø16 (na výkrese se kreslí zjednodušeně).
  * Normalizované šrouby a kolíky (poz. 9) se NEmodelují – jsou jen v kusovníku a díry pro ně.
"""
import cadquery as cq
from _spolecne import render, cesta, objem, HUSTOTA_OCEL

# ---- Rozměry (mm) ----
DESKA = (160.0, 80.0, 15.0)
D_UPINACI = 9.0; UPINACI = [(-45, -33), (-45, 33), (45, -33), (45, 33)]  # 4× díra pro upnutí
SIRKA_CEL = 56.0          # šířka čelistí a bloku matice (Y)
VYSKA_CEL = 40.0          # výška čelistí nad deskou
TL_PEVNA = 25.0           # tloušťka pevné čelisti (X)
TL_POHYB = 25.0           # tloušťka pohyblivé čelisti
TL_MATICE = 20.0          # tloušťka bloku matice
OTEVRENI = 30.0           # aktuální rozevření čelistí (mezi destičkami)
D_TYC, Y_TYC, Z_TYC = 10.0, 18.0, 42.0       # vodicí tyče Ø10
D_SROUB, P_SROUB, Z_SROUB = 16.0, 4.0, 32.0   # Tr16×4
D_CEP, L_CEP = 10.0, 12.0                     # čep šroubu v pohyblivé čelisti
L_SROUB = 150.0
SESTIHRAN_S, SESTIHRAN_L = 17.0, 12.0
DESTICKA = (5.0, SIRKA_CEL, 20.0)             # čelisťová destička (tl. × šířka × výška)

z0 = DESKA[2]
x_pevna = -DESKA[0] / 2                       # −80
x_pevna_cel = x_pevna + TL_PEVNA              # −55 (líc pevné čelisti)
x_dest1 = x_pevna_cel + DESTICKA[0]           # −50 (líc destičky pevné)
x_dest2 = x_dest1 + OTEVRENI                  # líc destičky pohyblivé
x_pohyb = x_dest2 + DESTICKA[0]               # začátek pohyblivé čelisti
x_matice = DESKA[0] / 2 - TL_MATICE           # 60


def kvadr(x0, x1, y0, y1, z0_, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0_).translate(((x0 + x1) / 2, (y0 + y1) / 2, (z0_ + z1) / 2))


def dira_x(d, y, z, x0=-200, delka=400):
    return cq.Workplane("YZ").workplane(offset=x0).center(y, z).circle(d / 2).extrude(delka)


# 1 – základová deska
deska = kvadr(-80, 80, -40, 40, 0, z0)
deska = deska.cut(cq.Workplane("XY").pushPoints(UPINACI).circle(D_UPINACI / 2).extrude(z0))
# průchozí díry Ø6,6 pro M6 zespodu (pevná čelist X = −72, blok matice X = 70);
# zahloubení pro hlavu ISO 4762 (Ø11 × 6,5) doplň na výkrese
deska = deska.cut(cq.Workplane("XY").pushPoints([(-72, -20), (-72, 20), (70, -20), (70, 20)])
                  .circle(3.3).extrude(z0))
deska = deska.cut(cq.Workplane("XY").pushPoints([(-62, -10), (-62, 10)]).circle(3.0).extrude(z0))  # kolíky Ø6

# 2 – pevná čelist
pevna = kvadr(x_pevna, x_pevna_cel, -SIRKA_CEL / 2, SIRKA_CEL / 2, z0, z0 + VYSKA_CEL)
for y in (-Y_TYC, Y_TYC):
    pevna = pevna.cut(dira_x(D_TYC, y, Z_TYC))
pevna = pevna.cut(cq.Workplane("XY").pushPoints([(-72, -20), (-72, 20)]).circle(2.5).extrude(z0 + 12))  # M6 pod závit
pevna = pevna.cut(cq.Workplane("XY").pushPoints([(-62, -10), (-62, 10)]).circle(3.0).extrude(z0 + 12))
pevna = pevna.cut(dira_x(4.2, 0, z0 + VYSKA_CEL - 10, x_pevna_cel - 12, 12))           # M5 pro destičku

# 3 – pohyblivá čelist (klouže po tyčích, mezera 1 mm nad deskou)
pohyb = kvadr(x_pohyb, x_pohyb + TL_POHYB, -SIRKA_CEL / 2, SIRKA_CEL / 2, z0 + 1, z0 + VYSKA_CEL)
for y in (-Y_TYC, Y_TYC):
    pohyb = pohyb.cut(dira_x(D_TYC + 0.2, y, Z_TYC))
pohyb = pohyb.cut(dira_x(D_CEP + 0.1, 0, Z_SROUB, x_pohyb + TL_POHYB - L_CEP, L_CEP + 1))
pohyb = pohyb.cut(dira_x(4.2, 0, z0 + VYSKA_CEL - 10, x_pohyb, 12))

# 5 – blok matice s Tr16×4 (díra modelována jako Ø16)
matice = kvadr(x_matice, 80, -SIRKA_CEL / 2, SIRKA_CEL / 2, z0, z0 + VYSKA_CEL)
for y in (-Y_TYC, Y_TYC):
    matice = matice.cut(dira_x(D_TYC, y, Z_TYC))
matice = matice.cut(dira_x(D_SROUB, 0, Z_SROUB))
matice = matice.cut(cq.Workplane("XY").pushPoints([(70, -20), (70, 20)]).circle(2.5).extrude(z0 + 12))

# 4 – šroub Tr16×4 s čepem Ø10; 6 – šestihran (součást šroubu, samostatná pozice pro kusovník)
x_cep = x_pohyb + TL_POHYB - L_CEP
sroub = (cq.Workplane("YZ").workplane(offset=x_cep).center(0, Z_SROUB).circle(D_CEP / 2).extrude(L_CEP)
         .faces(">X").workplane().circle(D_SROUB / 2).extrude(L_SROUB - L_CEP))
x_konec = x_cep + L_SROUB
sestihran = (cq.Workplane("YZ").workplane(offset=x_konec).center(0, Z_SROUB)
             .polygon(6, SESTIHRAN_S / 0.866025).extrude(SESTIHRAN_L))

# 7 – vodicí tyče
tyce = [cq.Workplane("YZ").workplane(offset=x_pevna).center(y, Z_TYC).circle(D_TYC / 2).extrude(DESKA[0])
        for y in (-Y_TYC, Y_TYC)]

# 8 – čelisťové destičky
def desticka(x0):
    d = kvadr(x0, x0 + DESTICKA[0], -SIRKA_CEL / 2, SIRKA_CEL / 2, z0 + VYSKA_CEL - DESTICKA[2], z0 + VYSKA_CEL)
    return d.cut(dira_x(5.5, 0, z0 + VYSKA_CEL - 10, x0 - 1, DESTICKA[0] + 2))
dest1 = desticka(x_pevna_cel)
dest2 = desticka(x_dest2)

# (poz, název, tvar, barva, posun pro rozložený stav)
DILY = [
    (1, "Základová deska", deska, "#7d8a96", (0, 0, -60)),
    (2, "Pevná čelist", pevna, "#4f7cac", (-60, 0, 0)),
    (3, "Pohyblivá čelist", pohyb, "#4f7cac", (0, 0, 70)),
    (4, "Pohybový šroub Tr16×4", sroub, "#c9a227", (110, 0, 0)),
    (5, "Blok matice Tr16×4", matice, "#8b5a2b", (40, 0, 30)),
    (6, "Šestihran (konec šroubu)", sestihran, "#c9a227", (150, 0, 0)),
    (7, "Vodicí tyč Ø10", tyce[0], "#b0b0b0", (0, -60, 40)),
    (7, "Vodicí tyč Ø10", tyce[1], "#b0b0b0", (0, 60, 40)),
    (8, "Čelisťová destička", dest1, "#2e2e2e", (-25, 0, 50)),
    (8, "Čelisťová destička", dest2, "#2e2e2e", (0, 0, 120)),
]
NORMALIE = [
    (9, "Šroub ISO 4762 M6×20 (pevná čelist + blok matice)", 4),
    (9, "Kolík ISO 8734 6×20 (pevná čelist)", 2),
    (9, "Šroub ISO 10642 M5×12 (destičky)", 2),
]

if __name__ == "__main__":
    print("poz  název                         objem cm³   hmotnost g")
    sestava = cq.Assembly(name="sverak")
    celk = 0
    for i, (poz, naz, t, b, _) in enumerate(DILY):
        V = objem(t); celk += V
        print(f"{poz:3d}  {naz:28s} {V/1000:9.2f}  {V*HUSTOTA_OCEL:9.1f}")
        sestava.add(t, name=f"poz{poz}_{i}", color=cq.Color(b))
    for poz, naz, ks in NORMALIE:
        print(f"{poz:3d}  {naz} – {ks} ks (z knihovny, nemodelováno)")
    print(f"Celkem (bez normálií): {celk/1000:.1f} cm³, {celk*HUSTOTA_OCEL/1000:.3f} kg")
    # kontroly kolizí: objem průniků sousedních dílů musí být ~0
    kontrola = [(pevna, dest1), (pohyb, dest2), (pohyb, tyce[0]), (matice, sroub), (pohyb, sroub), (deska, pohyb)]
    print("Průniky (mají být 0):", [round(objem(a.intersect(b)), 2) for a, b in kontrola])
    sestava.export(cesta("05_sverak_sestava.step"))
    spoj = DILY[0][2]
    for d in DILY[1:]:
        spoj = spoj.union(d[2])
    cq.exporters.export(spoj, cesta("05_sverak_sestava.stl"), tolerance=0.05)
    render([(t, b) for _, _, t, b, _ in DILY], "05_sverak_slozeny.png",
           "Ukázka 5 – svěrák, složený stav", pohled=(28, -50))
    render([(t.translate(o), b) for _, _, t, b, o in DILY], "05_sverak_rozlozeny.png",
           "Ukázka 5 – svěrák, rozložený (explodovaný) stav", pohled=(28, -50))
