# Zadání ukázek do portfolia

Pět ukázek, každá předvádí jednu službu, kterou budeš prodávat. Dělej je postupně v pořadí 1 → 5. Ukázka 1 je nejdůležitější.

**Odhad času:** 2–6 hodin na ukázku, celkem zhruba 5–6 týdnů při 5 hodinách týdně.

## Pravidla pro všechny ukázky

- **Software:** Fusion (Starter) nebo FreeCAD. Portfolio není komerční použití, takže Starter stačí.
- **Vlastní rámeček a popisové pole** se svým jménem. Ne šablonu školy ani firmy.
- **Normy:** zobrazování podle ČSN EN ISO 128, kótování podle ČSN EN ISO 129-1, geometrické tolerance podle ČSN EN ISO 1101 a nepředepsané tolerance podle ISO 2768-mK.
- **Co z každé ukázky uložit** (do složky `cad-sluzby/img/`):
  - `NN-pred.jpg`: zadání (sken skici, fotka dílu…),
  - `NN-po.png`: render 3D modelu, ideálně 1600×1000 px, bílé nebo světlé pozadí,
  - `NN-vykres.png`: náhled výkresu (export PDF a pak PNG),
  - plné soubory STEP a PDF si nech u sebe. Na web je nedávej, ať je nikdo nestahuje a nevydává za své.
- **Žádné cizí výkresy** ze školy, práce ani z GrabCADu.

## 1. Starý papírový výkres → 3D model → nový výrobní výkres

*Ukazuje službu „digitalizace výkresů“. Tohle firmy s archivem chtějí nejvíc.*

**Krok A, „starý výkres“:** na papír A4 rukou (tužkou, klidně trochu neuměle) nakresli přírubu s nákružkem v nárysu s řezem a v bokorysu. Naskenuj nebo vyfoť mobilem. To je tvoje „zadání od zákazníka“.

**Díl: příruba s nákružkem**

| Prvek | Hodnota |
|---|---|
| Vnější průměr příruby | Ø120 |
| Tloušťka příruby | 14 |
| Nákružek (náboj) | Ø60, celková délka dílu 44 |
| Díra | Ø40 H7, Ra 1,6 |
| Drážka pro pero | šířka 12 P9, hloubka v náboji t2 = 3,3 (pro hřídel Ø40) |
| Díry pro šrouby | 4× Ø11 na roztečné kružnici Ø90 |
| Sražení | vnější hrany 1×45°, díra 1×45° |
| Dosedací čelo | Ra 3,2, rovinnost 0,05 |
| Kolmost | dosedacího čela k ose díry 0,03 (základna A = osa díry) |
| Ostatní plochy | Ra 6,3 |
| Materiál | C45 (12 050) |
| Nepředepsané tolerance | ISO 2768-mK |

**Výstup:** výkres A4 s řezem A-A, kótami, tolerancemi, drsnostmi a vyplněným popisovým polem, k tomu render. Na webu bude postup: sken skici, pak 3D render, pak nový výkres.

## 2. Díl podle vzoru (reverse engineering)

*Ukazuje službu „náhradní díl, ke kterému nikdo nemá výkres“.*

Najdi doma, v garáži nebo na kole reálný kovový nebo plastový díl střední složitosti: držák, páčku, kryt, úchyt, kladku. Žádné logo a nic triviálního jako obyčejná podložka.

**Postup:**
1. Vyfoť díl samotný a pak při měření, s posuvkou nasazenou na důležitém rozměru. Tahle fotka je pro web nejcennější.
2. Změř všechny rozměry na 0,1 mm. Zaokrouhli je na rozumné jmenovité hodnoty, protože 24,93 bude ve skutečnosti 25.
3. Rozhodni, které rozměry jsou **funkční** (díry pro čep, uložení, dosedací plochy). Jen u nich dej tolerance, zbytek podle ISO 2768.
4. Do výkresu napiš poznámku „Rozměry odměřeny ze vzorku, funkční rozměry ověřit při montáži.“ Profesionálové to tak dělají a ukazuje to, že víš, co děláš.
5. Odhadni materiál (ocel, hliník, POM…) a napiš ho do popisového pole.

**Výstup:** fotka s posuvkou, render a výkres.

## 3. Plechový díl s rozvinem pro laser

*Ukazuje službu pro kovovýroby a laserová centra.*

**Díl: ohýbaný U-držák** (použij modul pro plechové díly / Sheet Metal)

| Prvek | Hodnota |
|---|---|
| Materiál | plech S235JR tl. 2 mm |
| Základna | 80 × 60 |
| Dvě boční ramena | výška 50 (vnější rozměr), ohyb 90° |
| Vnitřní poloměr ohybu | R2 |
| K-faktor | 0,44 (uveď ho ve výkresu) |
| V základně | 2× drážka 6,5 × 15 pro šroub M6 (posuvné uchycení) |
| V každém rameni | 1× díra Ø8,5, střed 30 od základny |
| Rohy ramen | zaoblení R5 |
| Odlehčení ohybu | ano, aby se plech v rohu netrhal |

**Výstup:**
- výkres s pohledy a rozvinem (rozvinutý tvar s čarami ohybu a směrem ohybu nahoru/dolů),
- export rozvinu do **DXF**, přesně to, co chce laserové centrum,
- render.

## 4. Svařenec: podstavec pod stroj

*Ukazuje službu pro zámečnictví a kovovýroby.*

| Prvek | Hodnota |
|---|---|
| Rozměr | 600 × 400 × 750 (d × š × v) |
| Nohy a horní rám | jekl 40×40×3 (S235JRH) |
| Výztuhy | jekl 30×30×2,5, 150 mm nad zemí, dokola |
| Patky | 4× plech 120×120×8, každá se 2 dírami Ø12 pro kotvení, úhlopříčně v roztečích ±45 mm od středu (mimo jekl, aby šel šroub prostrčit) |
| Horní rám | 4× díra Ø9 pro přišroubování stroje |
| Svary | koutové a3 dokola, horní rám na tupo nebo pokosem 45°, rozhodni a zdůvodni |

**Výstup:**
- výkres svařence se **značkami svarů**,
- **kusovník** s řeznými délkami profilů (přesně podle něj pak zámečník řeže),
- render.

## 5. Sestava: malý strojní svěrák nebo upínka

*Ukazuje, že zvládneš větší zakázku s více díly.*

**Díly (8–10 pozic):**
1. základová deska 160 × 80 × 15, 4× díra pro upnutí na stůl,
2. pevná čelist (přišroubovaná 2× ISO 4762 M6 a zakolíkovaná 2× ISO 8734 Ø6),
3. pohyblivá čelist s vedením na desce,
4. pohybový šroub s lichoběžníkovým závitem Tr16×4,
5. matice šroubu (pevná v desce),
6. klika nebo šestihran na konci šroubu,
7. 2× vodicí tyč Ø10,
8. čelisťové destičky (vyměnitelné), přišroubované M5,
9. normalizované šrouby a kolíky (z knihovny, ne modelovat).

**Výstup:**
- sestavný výkres s **pozicemi a kusovníkem**,
- **rozložený (explodovaný) pohled**,
- 1–2 výrobní výkresy vybraných dílů (třeba pohyblivá čelist a šroub),
- 2 rendery: složený stav a rozložený stav.

## Volitelně 6. Převod STL → STEP

Stáhni z Printables nebo Thingiverse jednoduchý technický model (držák, adaptér) **s licencí CC0** (nebo CC BY a autora uveď). Převeď ho na čistý parametrický STEP: nepřeváděj síť automaticky, ale přemodeluj ho. Na webu ukaž obrázek zubaté sítě STL vedle čistého modelu.

## Kontrola před zveřejněním

- [ ] Každý výkres má rámeček, popisové pole se tvým jménem, měřítko, materiál a promítání.
- [ ] Žádné chybějící ani zdvojené kóty (ať by se podle toho dalo vyrobit).
- [ ] Rendery mají stejné pozadí a styl. Portfolio pak působí profesionálně.
- [ ] Obrázky jsou ve složce `cad-sluzby/img/` a pojmenované podle pravidel výše.
