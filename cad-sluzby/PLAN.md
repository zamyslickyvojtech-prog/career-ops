# Plán: od nuly k prvním zakázkám

Počítá se zhruba **5 hodin týdně** (2–3 večery po práci, víkendy volné). Když budeš mít víc času, jednotlivé fáze se zkrátí.

**Kdo co dělá:**
- **Ty:** modelování, rozhodnutí, úřady, komunikace se zákazníky.
- **Já:** web, texty, e-maily, kalkulačka cen, šablony (nabídka, NDA, podmínky), rešerše firem, kontrola výkresů.

## Přehled

| Fáze | Kdy | Cíl | Na konci máš |
|---|---|---|---|
| 0. Příprava | týden 1 | vybavení a rozhodnutí | Fusion, posuvku, vybraný design webu |
| 1. Portfolio | týdny 2–7 | 5 ukázek | rendery a výkresy ve složce `img/` |
| 2. Web | týdny 6–8 | hotový web, zatím neveřejný | web s tvými ukázkami, doména |
| 3. Úřady | týden 8–9 | legální start | souhlas zaměstnavatele, živnost, účet, fakturace, licence |
| 4. Spuštění | týden 9–12 | první poptávky | zveřejněný web, prvních 40–50 oslovených firem |
| 5. Růst | měsíc 4–12 | pravidelné zakázky | čísla, podle kterých se rozhodneš, jak dál |

## Fáze 0: Příprava (týden 1, asi 3 hodiny)

- [ ] **Souhlas zaměstnavatele.** Když budeš pracovat jako konstruktér, potřebuješ jeho předchozí písemný souhlas (§ 304 zákoníku práce). Nejlíp si o něj řekni při podpisu smlouvy, nejpozději před první placenou zakázkou. Postup a vzor žádosti jsou v [`SOUHLAS-ZAMESTNAVATELE.md`](SOUHLAS-ZAMESTNAVATELE.md). Portfolio můžeš dělat i bez souhlasu, učení není výdělečná činnost.
- [ ] **Nainstaluj Autodesk Fusion** (bezplatná verze Starter / pro osobní použití). Na portfolio stačí. Před instalací si přečti aktuální podmínky licence.
- [ ] **Pořiď si digitální posuvné měřítko**, pokud žádné nemáš (pár stovek Kč). Budeš ho potřebovat na ukázku č. 2 i na zakázky „díl podle vzoru“.
- [ ] **Vyber design webu: A, B, C, nebo kombinaci.** Napiš mi.
- [ ] **Založ si pracovní e-mail**, oddělený od osobního. Později ho můžeš nahradit adresou na vlastní doméně.
- [ ] **Vymysli název.** Nejjednodušší je jméno a příjmení (důvěryhodné a dobře se hledá). Případně krátký název, který řekne, co děláš.
- [ ] **Připrav si složky** (třeba na Google Drive, kvůli záloze): `portfolio/01-priruba`, `02-dil-podle-vzoru`, `03-plech`, `04-svarenec`, `05-sestava`.

## Fáze 1: Portfolio (týdny 2–7, asi 5 h týdně)

Zadání s rozměry je v [`ZADANI-PORTFOLIO.md`](ZADANI-PORTFOLIO.md). Zhruba jedna ukázka týdně, v tomhle pořadí:

| Týden | Ukázka | Proč v tomhle pořadí |
|---|---|---|
| 2 | 1. Příruba (ruční výkres → 3D → nový výkres) | hlavní služba, zároveň si zvykneš na Fusion |
| 3 | 3. Plechový U-držák s DXF | rychlá, naučí tě modul pro plechové díly |
| 4 | 2. Díl podle vzoru s posuvkou | potřebuješ najít vhodný díl, takže máš čas ho sehnat |
| 5–6 | 4. Svařenec (podstavec) | kusovník a svary zaberou víc času |
| 6–7 | 5. Sestava (svěrák) | největší, dělej ji, až budeš ve Fusionu jistý |

**U každé ukázky:**
- [ ] Vyfoť nebo naskenuj zadání: skicu, díl s posuvkou.
- [ ] Vymodeluj díl a nakresli výkres podle norem.
- [ ] Udělej render. Pro všechny stejné pozadí a úhel kamery, ať portfolio působí jednotně.
- [ ] Exportuj PNG renderu a PNG náhled výkresu do složky ukázky.
- [ ] **Pošli mi obrázky.** Zkontroluju výkres (kóty, tolerance, popisové pole) a vložím ho do webu.

**Tip:** po ukázce 1 a 3 už máš dost na spuštění. Zbytek klidně doděláš, až web poběží.

## Fáze 2: Web (týdny 6–8, většinu udělám já)

- [ ] Já: dotáhnu vybraný design s tvými ukázkami, jménem a kontakty.
- [ ] Ty: napiš mi 3–4 věty o sobě (praxe, co tě baví). Text „Proč se mnou“ musí být pravdivý.
- [ ] Ty: projdi sliby na webu: nabídka do 24 h, drobné úpravy v ceně, termíny. Nech jen ty, které zvládneš i při práci na plný úvazek.
- [ ] **Doména.** Ověř, že je volná (třeba `jmenoprijmeni.cz`), a kup ji u českého registrátora (Wedos, Forpsi, Active24 a podobně). Stojí pár stovek Kč ročně.
- [ ] **Hosting zdarma:** Netlify nebo Cloudflare Pages. Provedu tě nastavením krok za krokem.
- [ ] **Formulář:** napojím ho na Formspree (zdarma pro malý provoz), aby poptávky chodily rovnou do e-mailu.
- [ ] Web zatím **nezveřejňuj a nikde neodkazuj**, dokud nemáš živnost (fáze 3).

## Fáze 3: Úřady a administrativa (týden 8–9, asi 2–3 hodiny)

Udělej to až těsně před spuštěním a **až budeš mít písemný souhlas zaměstnavatele**. Zpětně živnost založit nejde.

- [ ] **Ohlas živnost** online nebo na živnostenském úřadě přes Jednotný registrační formulář (JRF), jako **vedlejší činnost**. Obor si potvrď na úřadě (volná živnost, technické služby). Poplatek je zhruba 800 Kč online, 1 000 Kč na úřadě.
- [ ] **Oznámení ČSSZ, zdravotní pojišťovně a finančnímu úřadu.** Přes JRF to často vyřídíš najednou. Na úřadě se zeptej, co ještě musíš udělat sám a do kdy.
- [ ] **Bankovní účet jen na podnikání.** Bezplatný stačí a bude ti to šetřit práci s daněmi.
- [ ] **Fakturace:** Fakturoid nebo iDoklad (mají bezplatné verze). Nebudeš plátce DPH, takže faktury jsou jednoduché.
- [ ] Já: připravím **šablonu nabídky, NDA a krátké obchodní podmínky**: kolik kol úprav, kdy se platí, autorská práva k souborům.
- [ ] **Licence Fusionu:** placenou kup, **než odevzdáš první placenou zakázku**. Bezplatná verze komerční použití nepovoluje.
- [ ] Doplň IČO do webu (pole `ico` v CONFIGu).
- [ ] **Daně:** jednou ročně podáš daňové přiznání, mzdu i živnost dohromady. U volné živnosti se obvykle uplatňují paušální výdaje 60 %. Ověř si to u účetní. První rok stojí za to jednou se s účetní poradit.

## Fáze 4: Spuštění a první zakázky (týden 9–12)

**Jednorázově na začátku:**
- [ ] Zveřejni web na doméně.
- [ ] Zápis zdarma na **Firmy.cz** (Seznam), aby tě našli lidé, kteří hledají třeba „3D model z výkresu Plzeň“.
- [ ] **Firemní profil Google** jako firma s oblastí působení, bez adresy domova.
- [ ] Profily na **Freelancer.cz, CADCrowd, Upwork, případně Fiverr** se stejnými ukázkami.
- [ ] Aktualizuj LinkedIn (zmínka o službách, odkaz na web).
- [ ] Já: kalkulačka cen. Odhad hodin × tvoje hodinová sazba plus rezerva. Sazbu nastavíme spolu podle toho, co zjistíš na trhu.

**Každý týden (asi 3–5 hodin):**
- [ ] Pošli 10–15 e-mailů firmám ze seznamu [`FIRMY.md`](FIRMY.md). Začni konstrukčními kancelářemi (skupina A).
- [ ] Firmám, které neodpověděly do týdne, krátce zavolej.
- [ ] 1–2 nabídky na zakázky z platforem.
- [ ] Zapiš si všechno do tabulky: firma, datum, odpověď, další krok. Tabulku ti připravím.
- [ ] Na poptávky odpovídej do 24 hodin, i kdyby jen „podívám se a do zítřka pošlu cenu“.

**První 3 zakázky:**
- [ ] Klidně se slevou výměnou za **referenci** (souhlas zmínit firmu na webu a krátké pravdivé hodnocení).
- [ ] U každé zakázky **zapisuj skutečný čas**. Podle toho upravíme ceny.
- [ ] Po odevzdání se zeptej: „Máte ještě další výkresy, které by se hodilo převést?“

## Fáze 5: Růst a rozhodnutí (měsíc 4–12)

**Co sleduj každý měsíc:**

| Ukazatel | Proč |
|---|---|
| počet oslovených firem a odpovědí | jestli fungují e-maily |
| počet zakázek a tržby | jestli to vydělává |
| hodiny strávené prací | skutečná hodinová mzda = tržby / hodiny |
| od koho zakázky přišly | na co se zaměřit (kancelář, dílna, platforma) |

**Co dělat průběžně:**
- Přidávej do portfolia nové ukázky z reálných zakázek, jen pokud ti to zákazník dovolí.
- Zjisti, co se prodává nejlíp, a zaměř na to web i oslovování. Třeba „digitalizace výkresů pro strojírny v Plzeňském kraji“.
- Stálým zákazníkům nabídni balíček (třeba „10 výkresů měsíčně za pevnou cenu“), aby byl příjem pravidelný.

**Kdy přemýšlet o změně práce:**
- Když tržby **3 měsíce po sobě** pokryjí aspoň polovinu tvé čisté mzdy a zakázky chodí samy, ne jen ze slev:
  1. nejdřív zkus zkrácený úvazek (třeba 4 dny),
  2. před úplným odchodem si nastřádej rezervu na 3–6 měsíců výdajů,
  3. s účetní spočítej, co obnáší hlavní činnost (vyšší zálohy na pojištění).
- Když to po 6 měsících pravidelného oslovování nevychází, zhodnoť to se mnou. Možná je potřeba jiný segment, jiné ceny nebo jiná služba.

## Týdenní rozvrh (příklad)

| Den | Čas | Co |
|---|---|---|
| úterý večer | 2 h | modelování / zakázka |
| čtvrtek večer | 2 h | modelování / zakázka |
| neděle nebo kdykoli | 1 h | e-maily firmám, administrativa, odpovědi |

## Co teď hned (tento týden)

1. Až budeš podepisovat smlouvu jako konstruktér, požádej o souhlas s vedlejší činností (vzor v `SOUHLAS-ZAMESTNAVATELE.md`).
2. Nainstaluj Fusion a pořiď posuvku.
3. Napiš mi, který design webu chceš (A, B, C nebo kombinaci).
4. Začni ukázkou 1: nakresli rukou přírubu na papír.
