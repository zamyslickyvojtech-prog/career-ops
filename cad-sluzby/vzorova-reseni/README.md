# Vzorová řešení pro kontrolu – NEPOUŽÍVAT DO PORTFOLIA


> **Pozor, změna zadání:** v původním zadání ukázky 4 byla díra Ø12 uprostřed patky 60×60, tedy schovaná uvnitř jeklu, takže by se nedal prostrčit kotevní šroub. Zadání je opravené na patku 120×120×8 se 2 dírami Ø12 úhlopříčně (±45 mm). Skript `04_svarenec.py` zatím počítá s původní patkou: uprav proměnné nahoře ve skriptu.

> **⚠ Upozornění:** Tyto soubory jsou *vzorová řešení pro kontrolu vlastní práce* k zadání
> [`../ZADANI-PORTFOLIO.md`](../ZADANI-PORTFOLIO.md). **Nesmí se dávat do portfolia, na web ani
> do nabídek a nesmí se vydávat za tvoji práci.** Portfolio musí obsahovat jen modely a výkresy,
> které vymodeluješ a nakreslíš sám ve Fusionu / FreeCADu. Všechny obrázky nesou štítek
> „Vzorové řešení – ne do portfolia“.

Postup: nejdřív díl udělej sám, **až potom** otevři tuhle složku a porovnej čísla níže
(objem, hmotnost, délku rozvinu, kusovník, polohy děr). Pokud se liší, hledej, kdo má chybu –
vzor může mít jiné (a stejně správné) předpoklady, ty jsou vždy napsané v hlavičce skriptu.

## Soubory

| Soubor | Co to je |
|---|---|
| `01_priruba.py` | parametrický model příruby (ukázka 1) |
| `03_plech_drzak.py` | U-držák z plechu + výpočet a export rozvinu (ukázka 3) |
| `04_svarenec.py` | svařovaný podstavec + kusovník s řeznými délkami (ukázka 4) |
| `05_sverak.py` | sestava svěráku, složený a rozložený stav (ukázka 5) |
| `_spolecne.py` | pomocné funkce (render PNG se štítkem, objem) |
| `vystupy/*.step` | 3D modely pro otevření ve Fusionu/FreeCADu (sestavy 4 a 5 jako STEP sestava) |
| `vystupy/*.stl` | sítě (jen pro náhled) |
| `vystupy/03_rozvin.dxf` | rozvin U-držáku pro laser (hladiny OBRYS / OHYB / POPIS) |
| `vystupy/04_kusovnik.csv` | kusovník svařence (oddělovač `;`, UTF-8) |
| `vystupy/*.png` | náhledy se štítkem „ne do portfolia“ |

Ukázka 2 (reverse engineering) nemá pevné rozměry, proto se nemodeluje – místo toho je níže
kontrolní seznam.

Spuštění skriptů (volitelné): `pip install cadquery ezdxf matplotlib`, pak
`python 01_priruba.py` atd. ve této složce. Všechny rozměry jsou pojmenované proměnné na začátku
každého skriptu.

## Jak kontrolovat

1. **Objem / hmotnost:** ve Fusionu *Inspect → Properties* (nebo FreeCAD *Part → Check geometry*),
   materiál ocel 7,85 g/cm³. Rozdíl do ~1 % je v pořádku (sražení, zaoblení, způsob modelování
   drážky). Větší rozdíl = chybí/přebývá prvek nebo je jinak rozměr.
2. **Polohy děr:** importuj STEP vzoru do své konstrukce, překryj se svým dílem a změř vzdálenosti
   středů, nebo porovnej s hodnotami níže.
3. **Rozvin:** porovnej celkovou délku rozvinu a polohy čar ohybu s DXF (otevři v LibreCAD / QCAD /
   Fusion). Hlídej, že máš v nastavení plechu K = 0,44 a R = 2.
4. **Kusovník:** porovnej řezné délky. Pokud jsi zvolil jiný styk (např. horní rám na tupo),
   délky budou jiné – přepočti podle vzorců níže.

## Klíčové hodnoty

### 1 – Příruba s nákružkem (C45)

- Osa dílu = Z, dosedací čelo v Z = 0, nákružek nahoru.
- Drážka pro pero 12 P9: kóta od protilehlé strany díry ke dnu drážky **d + t2 = 40 + 3,3 = 43,3**.
- Díry 4× Ø11 na Ø90, natočené 45° od drážky: středy (±31,82; ±31,82).
- **Objem 180,14 cm³ → hmotnost 1,414 kg** (se sražením 1×45° na Ø120 oboustranně, na čele
  Ø60 a na díře z obou stran).
- Rychlá ruční kontrola: příruba π/4·(120²−40²)·14 = 140,7 cm³ + nákružek π/4·(60²−40²)·30 = 47,1 cm³
  − díry 4·π/4·11²·14 = 5,3 cm³ − drážka ≈ 1,9 cm³ ≈ 180,6 cm³ (bez sražení).

### 3 – U-držák z plechu S235JR tl. 2

Předpoklady: 80 = vnější rozměr přes ramena, 50 = vnější výška ramen, díra Ø8,5 v 30 od spodní
(vnější) plochy základny, drážky 6,5×15 se středy X = ±20 a delší osou napříč (ve směru šířky 60).

Výpočet rozvinu (ohybový přídavek, BA = délka neutrální osy v ohybu):

```
BA = π/180 · úhel · (R + K·t) = π/180 · 90 · (2 + 0,44·2) = π/2 · 2,88 = 4,524 mm
rovná část základny  = 80 − 2·(R + t) = 80 − 8 = 72,00 mm
rovná část ramene    = 50 − (R + t)   = 50 − 4 = 46,00 mm
L = 72 + 2·46 + 2·4,524 = 173,05 mm

kontrola přes ohybový odečet: BD = 2·(R+t) − BA = 8 − 4,524 = 3,476
L = 80 + 50 + 50 − 2·3,476 = 173,05 mm
```

- **Rozvin 173,05 × 60 mm.**
- Ohybové zóny (od středu rozvinu): 36,00 … 40,52 mm na každou stranu, čára ohybu (osa zóny)
  **±38,26 mm**, tj. 48,26 mm od každého konce rozvinu.
- Díry Ø8,5 v rozvinu: **±66,52 mm** od středu (= 20,0 mm od konce rozvinu; 46 − 26).
- Odlehčení ohybu: obdélníkové zářezy 2 (= t) × 5,52 mm (ohybová zóna + 2× 0,5). U plného
  U-profilu (rameno široké jako základna) nejsou nutná, ale zadání je chce – ve výkresu je kótuj.
- **Objem 20,10 cm³ → hmotnost 158 g.**

### 4 – Svařovaný podstavec

Zvolené řešení a zdůvodnění:
- **Horní rám pokosem 45°**: rovná a uzavřená horní plocha pro stroj (bez otevřených konců jeklů,
  kam by zatékalo), přesný vnější rozměr 600 × 400. Nevýhoda: přesnější řezání a svařování.
  (Na tupo je jednodušší, ale konce je pak nutné zaslepit.)
- 750 = celková výška od podlahy (spodek patek) po horní plochu rámu.
- Nohy rovným řezem pod horním rámem: **702 = 750 − 8 − 40**.
- Výztuhy 30×30×2,5 mezi nohy na tupo, osa 150 nad podlahou, vnější plocha lícuje s nohami.
- Díry Ø9 v podélnících rámu X = ±250 od středu, v ose jeklu.

Kusovník (`vystupy/04_kusovnik.csv`):

| Poz | Název | Polotovar | ks | Řezná délka | Řez |
|---|---|---|---|---|---|
| 1 | Horní rám – podélník | jekl 40×40×3 | 2 | 600 | pokos 45°/45° (měřeno po vnější hraně) |
| 2 | Horní rám – příčník | jekl 40×40×3 | 2 | 400 | pokos 45°/45° |
| 3 | Noha | jekl 40×40×3 | 4 | 702 | 90° |
| 4 | Výztuha podélná | jekl 30×30×2,5 | 2 | 520 | 90° |
| 5 | Výztuha příčná | jekl 30×30×2,5 | 2 | 320 | 90° |
| 6 | Patka | P8 60×60, Ø12 | 4 | – | – |

- **Celkem jekl 40×40×3: 4 808 mm**, **jekl 30×30×2,5: 1 680 mm** (+ prořez pily ~3 mm na řez).
- **Hmotnost svařence ≈ 20,7 kg** (bez svarů; profily s ostrými rohy – tabulkově dle EN 10219
  vyjde asi o 5 % méně, cca 3,30 kg/m místo 3,49 kg/m u 40×40×3).
- **Konstrukční poznámka:** patka 60×60 s dírou Ø12 uprostřed – díra leží uvnitř obrysu jeklu
  40×40, takže po přivaření nohy nejde kotevní šroub nasadit. Ve výkresu to vyřeš (např. patka
  100×100 se 2–4 dírami mimo jekl, nebo patka 60×60 přesazená s dírou mimo profil) a napiš
  zdůvodnění – přesně tohle zákazníci oceňují. Patky také přečnívají obrys rámu o 10 mm.

### 5 – Svěrák (sestava)

Koncepce: pevná čelist vlevo (2× M6 zespodu + 2× kolík Ø6), pohyblivá čelist klouže po 2 tyčích
Ø10, blok matice Tr16×4 přišroubovaný vpravo, šroub s čepem Ø10 otočně v pohyblivé čelisti,
šestihran 17 na konci. Rozevření ve vzoru 30 mm. Závit zjednodušeně jako válec Ø16.

| Poz | Díl | Objem cm³ | Hmotnost g |
|---|---|---|---|
| 1 | Základová deska 160×80×15 (4× Ø9 na X ±45, Y ±33) | 185,28 | 1 455 |
| 2 | Pevná čelist 25×56×40 | 50,76 | 398 |
| 3 | Pohyblivá čelist 25×56×39 | 49,39 | 388 |
| 4 | Pohybový šroub Tr16×4 (L 150) | 28,69 | 225 |
| 5 | Blok matice 20×56×40 | 37,17 | 292 |
| 6 | Šestihran 17 | 3,00 | 24 |
| 7 | Vodicí tyč Ø10 × 160 (2×) | 12,57 / ks | 99 / ks |
| 8 | Čelisťová destička 5×56×20 (2×) | 5,48 / ks | 43 / ks |
| 9 | Normálie: 4× ISO 4762 M6×20, 2× ISO 8734 6×20, 2× ISO 10642 M5×12 | – | – |

- **Celkem bez normálií 390,4 cm³ ≈ 3,06 kg.** Kontrola kolizí ve skriptu: průniky dílů = 0.
- Tvoje řešení bude mít jiné rozměry čelistí – porovnávej hlavně logiku (co je pevné, co se
  pohybuje, čím je co vedeno a zajištěno) a úplnost kusovníku.

## Ukázka 2 – kontrolní seznam pro měření a zaokrouhlení

1. **Očisti díl** a změř ho při pokojové teplotě; plast nech ustálit, neměř hned po jízdě/slunci.
2. **Posuvka 0,05 / 0,02**, na díry a čepy ideálně mikrometr/dutinoměr. Každý důležitý rozměr
   **změř 3× na různých místech** (ovalita, kuželovitost) a zapiš min/max.
3. **Opotřebení:** na funkčních plochách (díra pro čep, dosedací plocha) měř i neopotřebené místo;
   opotřebený rozměr nepřebírej.
4. **Zaokrouhlení na jmenovitou hodnotu:**
   - délky obvykle na celé mm nebo 0,5 mm (24,93 → 25; 12,4 → 12,5),
   - díry pro šrouby na normalizované průchozí díry (M5 → 5,5; M6 → 6,6; M8 → 9; M10 → 11),
   - závity určí měrka stoupání / průměr (M6×1, M8×1,25 …), palcové závity ověř zvlášť,
   - úhly na 0,5° nebo typické hodnoty (30°, 45°, 60°, 90°),
   - tloušťky plechu na řadu 1 / 1,5 / 2 / 2,5 / 3 / 4 / 5 mm, rádiusy ohybu ≈ tloušťka.
5. **Funkční rozměry** (uložení čepu, ložiska, rozteč děr, dosedací plochy): urči uložení
   (např. Ø10 H7 pro čep, rozteč ±0,1) a zdůvodni. **Rozteč děr** měř přes vnější a vnitřní hrany
   děr a zprůměruj (rozteč = (vnější + vnitřní)/2).
6. **Ostatní rozměry** nech na ISO 2768-mK, netoleruj zbytečně.
7. **Rádiusy** měř šablonou rádiusů nebo z fotky s měřítkem; nevýznamné zaoblení můžeš sjednotit.
8. **Kontrola modelu:** vytiskni výkres 1:1 a polož díl na papír, nebo porovnej vážením
   (objem z CADu × hustota vs. skutečná hmotnost – ocel 7,85, hliník 2,7, POM 1,41 g/cm³).
   Rozdíl > 5 % = něco chybí.
9. **Materiál:** magnet (ocel × nerez/hliník), hmotnost, barva, jiskra, značení na dílu – zapiš
   odhad do popisového pole.
10. **Poznámka do výkresu:** „Rozměry odměřeny ze vzorku, funkční rozměry ověřit při montáži.“

---

**Ještě jednou: vzorová řešení pro kontrolu – nepoužívat do portfolia, nepublikovat,
nevydávat za vlastní práci.**
