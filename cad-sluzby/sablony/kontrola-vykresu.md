# Kontrola výkresu před odesláním

Projdi před každým předáním. Zabere 10–15 minut na výkres a ušetří trapné opravy. Nejlíp to funguje, když výkres vytiskneš nebo otevřeš v PDF a díváš se na něj **očima dělníka u stroje**: dokážu podle toho díl vyrobit a zkontrolovat, aniž bych volal konstruktérovi?

> Normy jsou uvedené pro orientaci. Konkrétní požadavky (tolerance, značení) ber vždy z podkladů a zadání zákazníka; když chybí, zeptej se. Platné znění norem si ověř (ČSN online / knihovna), časem se mění.

## 1. Geometrie a kótování

- [ ] Díl je **plně okótovaný**: každý rozměr potřebný k výrobě je na výkrese, nic se nemusí odměřovat ani dopočítávat.
- [ ] **Žádné zdvojené kóty** (stejný rozměr dvakrát) a žádné uzavřené řetězce kót. Informativní rozměr je v závorce.
- [ ] Kóty jsou vztažené k **funkčním a výrobním základnám**, ne nahodile.
- [ ] Kóty jsou čitelné: nekříží se, nejsou přes čáry obrysu, text ve správném směru.
- [ ] Průměry Ø, poloměry R, závity (M10, M10×1, hloubka závitu a díry), sražení (např. 1×45°), zápichy, drážky pro pero, středicí důlky.
- [ ] Počet stejných prvků je uveden (např. 4× Ø9).
- [ ] Rozměry porovnané s podkladem / měřením: **projdi kótu po kótě** (odškrtávej na podkladu).
- [ ] Rozměry odměřené ze vzorku jsou označené k ověření (poznámka nebo seznam v protokolu).

## 2. Tolerance

- [ ] **Nepředepsané tolerance** jsou uvedené v popisovém poli nebo poznámce (např. ISO 2768-m, případně -mK, pokud se používají i geometrické), podle zadání zákazníka.
- [ ] Funkční rozměry mají **toleranci nebo lícování** (např. Ø20 H7, Ø20 g6, ložiska, uložení per). Lícování odpovídá protikusu.
- [ ] Tolerance nejsou zbytečně přísné (zdražují výrobu) ani chybějící tam, kde jsou potřeba.

## 3. Geometrické tolerance (GD&T, ČSN EN ISO 1101)

- [ ] Každá geometrická tolerance má **základnu** (A, B, C…), pokud ji typ tolerance vyžaduje (např. házení, souosost, kolmost, poloha).
- [ ] Základny jsou na výkrese označené a **odpovídají tomu, jak se díl upíná / měří**.
- [ ] Rámečky jsou správně vyplněné (symbol, hodnota, případně Ø, základny ve správném pořadí).
- [ ] Hodnoty jsou ve vztahu k rozměrovým tolerancím rozumné.

## 4. Jakost povrchu (drsnost)

- [ ] Je uvedena **všeobecná drsnost** (obvykle v pravém horním rohu nebo u popisového pole) a výjimky v závorce.
- [ ] Funkční plochy (dosedací, kluzné, pod ložisko, těsnicí) mají předepsanou drsnost (Ra / Rz).
- [ ] Značky jsou podle aktuální normy (ČSN EN ISO 21920-1, dříve ISO 1302); dodrž to, co používá zákazník.

## 5. Materiál, polotovar, úpravy

- [ ] **Materiál** je uveden úplně (např. označení podle EN, případně i ČSN, pokud ho zákazník používá).
- [ ] Polotovar (tyč, plech tl. …, výpalek), pokud je potřeba.
- [ ] Tepelné zpracování (např. kalit na … HRC), povrchová úprava (zinek, práškový lak, eloxování), hrany (např. srazit ostré hrany 0,5×45°).
- [ ] U plechu: tloušťka, směr ohybu, vnitřní poloměr ohybu, rozvin podle K-faktoru dílny (zeptej se, jaký používá).
- [ ] U svařence: značky svarů (ČSN EN ISO 2553), kusovník s pozicemi, rozměry po svaření vs. před svařením, obrobení po svaření.

## 6. Pohledy, promítání, měřítko

- [ ] **Promítání ISO E** (evropské, první úhel), symbol promítání v popisovém poli. Jinak jen pokud to zákazník chce.
- [ ] Počet pohledů je minimální, ale dostatečný. Řezy a detaily mají označení (A-A, detail B) a měřítko, pokud se liší.
- [ ] Šrafování řezů správně, osy a středové čáry u rotačních prvků a děr.
- [ ] **Měřítko** je normalizované (1:1, 1:2, 1:5, 2:1…) a odpovídá tomu v popisovém poli.
- [ ] Formát listu (A4/A3…) odpovídá velikosti a čitelnosti.
- [ ] Skryté hrany jen tam, kde pomáhají.

## 7. Popisové pole a revize

- [ ] Název dílu, **číslo výkresu**, materiál, hmotnost (pokud se uvádí), měřítko, formát, promítání, nepředepsané tolerance.
- [ ] Kreslil / kontroloval / datum. **Šablona zákazníka**, pokud ji dodal.
- [ ] **Revize**: písmeno/číslo v popisovém poli = v názvu souboru = v tabulce změn. Při změně popis, co se změnilo.
- [ ] Žádné zbytky z jiné zakázky (jméno jiného zákazníka, staré číslo výkresu, cizí logo).

## 8. Kontrola model ↔ výkres

- [ ] Výkres je vygenerovaný z **aktuální verze modelu** (žádné „zastaralé pohledy“).
- [ ] Ručně přepsané kóty nejsou (nebo jsou zdůvodněné). Kóty odpovídají modelu.
- [ ] Hmotnost / materiál v modelu sedí s výkresem.

## 9. Export

### STEP
- [ ] Formát **AP214** nebo **AP242** (podle toho, co zákazník chce), jednotky **mm**.
- [ ] Otevřený v jiném prohlížeči (např. bezplatný STEP viewer): geometrie celá, žádné chybějící plochy, správný počet těles.
- [ ] Sestava: struktura a názvy dílů dávají smysl, žádné pomocné / skryté díly navíc.
- [ ] Počátek a orientace rozumné (pokud na tom zákazníkovi záleží, třeba pro CNC).

### DXF (pro laser / plazmu / vodní paprsek)
- [ ] Verze, kterou dílna umí (často **R12 nebo 2000**; zeptej se).
- [ ] **Měřítko 1:1, jednotky mm.** Ověř jednu známou kótu měřením v prohlížeči.
- [ ] Jen řezné obrysy: **uzavřené konturové čáry**, žádné duplicitní ani překrývající se úsečky, žádné kóty, šrafy, rámeček ani text (pokud ho dílna nechce na gravírování).
- [ ] Kružnice a oblouky jako skutečné oblouky, ne rozsekané na úsečky (pokud to software umožňuje).
- [ ] Rozvin plechu s ohybovými čarami na zvláštní vrstvě (pokud je dílna chce).
- [ ] Jeden díl = jeden soubor, název obsahuje materiál a tloušťku (např. `U-drzak_S235_t3.dxf`).

### PDF
- [ ] **Vektorové** (ne obrázek), správný formát listu, tisk 1:1 sedí s měřítkem.
- [ ] Čitelné čáry a texty (zkus vytisknout na A4 nebo přiblížit).
- [ ] Všechny listy výkresu v jednom PDF, ve správném pořadí.

### DWG
- [ ] Verze, kterou zákazník otevře (zeptej se). Vrstvy a typy čar čitelné bez tvého CADu.

## 10. Na konec

- [ ] Soubory pojmenované podle konvence, revize souhlasí.
- [ ] Otevři **každý odesílaný soubor** ještě jednou z odesílací složky.
- [ ] Předávací protokol vyplněný ([`predavaci-protokol.md`](predavaci-protokol.md)).
- [ ] Do `evidence.xlsx` zapsaný skutečný čas na zakázce.
