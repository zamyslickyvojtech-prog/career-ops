# Jak web zveřejnit: krok za krokem

Celý web je složka `web/`. Nepotřebuje databázi ani programování, stačí ji nahrát na hosting. Počítej zhruba se dvěma večery. Postup, ceny a názvy tlačítek u služeb se mění, takže když něco nesedí přesně, hledej podobně pojmenovanou volbu.

**Důležité:** web zveřejni a začni ho šířit až po kroku 0. Do té doby ho klidně nahraj a testuj, protože vyhledávače ho díky řádku `noindex` nebudou indexovat.

## 0. Než začneš (jinak web nezveřejňuj)

- **Písemný souhlas zaměstnavatele** s vedlejší činností (viz `../SOUHLAS-ZAMESTNAVATELE.md`).
- **Živnost** ohlášená jako vedlejší činnost, máš IČO.
- **Vlastní obrázky** aspoň u ukázek 1 a 3 (viz `img/README.txt`).

## 1. Úpravy v `index.html` (blok `CONFIG`)

Otevři `index.html` v obyčejném textovém editoru (Poznámkový blok, nebo líp zdarma VS Code) a najdi `const CONFIG`. Přepisuj jen text v uvozovkách.

| Pole | Co tam dát |
|---|---|
| `jmeno`, `email`, `telefon`, `oblast` | tvoje údaje (telefon může být `""`, pak se nezobrazí) |
| `ico`, `sidlo` | po založení živnosti (viz níže) |
| `domena` | adresa webu, např. `https://www.jannovak.cz` |
| `formspreeId` | krok 5 |
| `odezva`, `odezvaKratce`, `termin`, `upravy` | sliby zákazníkům. Nech jen to, co zvládneš i vedle zaměstnání. Prázdné `""` větu skryje |
| `oMne` | 2–4 pravdivé věty o sobě |
| `UKAZKY` | cesty k obrázkům (`img: "img/01-po.png"` atd.) |

**IČO a sídlo na webu.** Podnikatel má na webu uvádět jméno, IČO, sídlo a údaj o zápisu (u živnosti „zapsán v živnostenském rejstříku“). Proto je v `CONFIG` pole `sidlo`. Sídlo je adresa, kterou máš v živnostenském rejstříku; když nechceš ukazovat adresu domova, dá se pořídit virtuální sídlo. Ověř si to při zakládání živnosti na úřadě.

Po uložení otevři `index.html` dvojklikem v prohlížeči a zkontroluj, že se změny projevily. Žlutá lišta nahoře zmizí, jakmile vyplníš jméno a e-mail.

## 2. Doména `.cz`

1. U českého registrátora (Wedos, Forpsi, Active24, Websupport a podobně) ověř, že je adresa volná, např. `jannovak.cz`.
2. Kup jen **doménu**, hosting nepotřebuješ. Stojí pár stovek Kč ročně. Pozor na akční cenu na první rok, podívej se i na cenu prodloužení.
3. Zapni automatické prodlužování, ať o doménu nepřijdeš.
4. Případné nabídky „webhosting“, „e-mail“, „SSL certifikát“ odmítni. HTTPS zajistí hosting zdarma.

## 3. Nahrání webu: Netlify (nejjednodušší)

1. Založ si účet na [netlify.com](https://www.netlify.com) (stačí e-mail, zdarma).
2. Otevři [app.netlify.com/drop](https://app.netlify.com/drop).
3. Přetáhni myší **celou složku `web`** do okna prohlížeče.
4. Za pár vteřin dostaneš adresu typu `nahodne-jmeno.netlify.app`. Web už běží, vyzkoušej ho i na mobilu.
5. V nastavení webu (**Site configuration → Change site name**) si můžeš dočasnou adresu přejmenovat.

**Aktualizace:** v Netlify otevři svůj web → **Deploys** → přetáhni upravenou složku `web` znovu do pole pro nahrání.

### Alternativa: Cloudflare Pages

1. Založ si účet na [cloudflare.com](https://www.cloudflare.com) (zdarma).
2. V menu najdi **Workers & Pages → Create → Pages → Upload assets** (přímé nahrání).
3. Zadej název projektu a nahraj složku `web`.
4. Dostaneš adresu `nazev.pages.dev`.

Obě služby čtou soubor `_headers` ze složky (bezpečnostní hlavičky a ukládání do mezipaměti). Nemusíš s ním nic dělat.

## 4. Připojení domény (DNS)

DNS je „telefonní seznam“ internetu: říká, že `jannovak.cz` má hledat tvůj web na Netlify. Záznamy nastavuješ v administraci u registrátora (obvykle **Správa DNS** / **DNS záznamy**).

**Netlify:**
1. V Netlify: **Domain management → Add a domain** → napiš `jannovak.cz`.
2. Netlify ti ukáže, jaké záznamy máš u registrátora vytvořit. Typicky:
   - záznam **A** pro samotnou doménu (`jannovak.cz`, v tabulce často jako `@` nebo prázdné jméno) s IP adresou, kterou ti Netlify ukáže,
   - záznam **CNAME** pro `www` s hodnotou tvé adresy `…netlify.app`.
3. Pokud u domény už nějaký A nebo CNAME záznam pro `@` nebo `www` je (parkovací stránka registrátora), smaž ho nebo přepiš. **Záznamy MX** (e-mail) nemaž.
4. Počkej. Změna se projeví za pár minut až 24 hodin.
5. Netlify pak samo zařídí HTTPS (zámek v prohlížeči). V **Domain management → HTTPS** zkontroluj, že je certifikát aktivní.

**Cloudflare Pages:** v projektu **Custom domains → Set up a custom domain**, zadej doménu a postupuj podle pokynů. Cloudflare buď chce převést správu DNS k sobě (změníš u registrátora „DNS servery“ na ty od Cloudflare), nebo ti ukáže CNAME záznam, který vytvoříš u registrátora.

Až doména funguje, oprav v `CONFIG` pole `domena` a nahraj web znovu.

## 5. Formulář přes Formspree

Bez Formspree formulář jen otevře zákazníkovi e-mail s připraveným textem. S Formspree přijde poptávka rovnou do tvé schránky, i když zákazník nemá nastavený e-mailový program.

1. Založ si účet na [formspree.io](https://formspree.io). Bezplatný tarif má omezený počet odeslání za měsíc, aktuální limit najdeš u nich v ceníku. Na začátek stačí.
2. Potvrď svůj e-mail (přijde ti odkaz).
3. **New Form** → pojmenuj ho třeba „Poptávky web“ → jako cílový e-mail dej svůj pracovní.
4. Formspree ti ukáže adresu typu `https://formspree.io/f/xyzabcde`. **Form ID** je ta část za `/f/`, tady `xyzabcde`.
5. V `index.html` vyplň: `formspreeId: "xyzabcde",` a web nahraj znovu.
6. Doporučeno: v nastavení formuláře ve Formspree (Settings) omez odesílání jen na svou doménu, pokud to tvůj tarif nabízí.

Přílohy (výkresy) přes bezplatný formulář poslat nejdou. Proto má formulář pole „Odkaz na soubory“ (WeTransfer, Úschovna) a zákazník je může poslat i v odpovědi na tvůj e-mail.

## 6. Otestuj formulář

1. Otevři web na **skutečné doméně** (ne z disku) a projdi poptávku až do konce s vlastním soukromým e-mailem.
2. První odeslání může Formspree podržet, dokud ho nepotvrdíš v e-mailu od nich. Potvrď ho.
3. Zkontroluj, že poptávka dorazila (i do složky **Spam**). Odpověz na ni, ať vidíš, že odpověď jde zákazníkovi.
4. Vyzkoušej to i z mobilu.

## 7. Údaje pro Google a sdílení (hlavička `index.html`)

Úplně nahoře v `index.html` (mezi `<head>` a `</head>`) jsou údaje, které čte Google a Facebook/LinkedIn při sdílení odkazu. Ty se z `CONFIG` nedoplní, přepiš je ručně (Najít a nahradit v editoru):

- `Jméno Příjmení` → tvoje jméno (v `<title>`, `og:site_name` a v JSON-LD `name`),
- `https://www.vase-domena.cz` → tvoje doména (`canonical`, `og:url`, `og:image`, JSON-LD `url` a `image`),
- `vas@email.cz` a `+420000000000` → v bloku `application/ld+json` (telefon bez mezer; když ho nechceš uvádět, smaž celý řádek `"telephone"`),
- `areaServed` (kraje) uprav, pokud budeš působit jinde.

To samé (jméno) oprav i v `obchodni-podminky.html`.

**Obrázek pro sdílení:** ulož `img/og.png` (1200 × 630 px). Výsledek otestuješ, když odkaz pošleš sám sobě třeba přes Messenger nebo vložíš do nového příspěvku na LinkedIn (nemusíš ho odeslat).

**Kontrola:** JSON-LD ověříš na [validator.schema.org](https://validator.schema.org) (vlož adresu webu). Varování o chybějící adrese je v pořádku, adresu záměrně neuvádíme.

## 8. Kontrola před spuštěním

- [ ] Mám písemný souhlas zaměstnavatele.
- [ ] Mám založenou živnost; v `CONFIG` je vyplněné `ico` a `sidlo`.
- [ ] Jméno, e-mail a telefon v `CONFIG` jsou správně, žlutá lišta „Náhled“ zmizela.
- [ ] V `UKAZKY` jsou vlastní obrázky, žádný obrázek nechybí (detail ukázky ukazuje render, ne kreslenou ilustraci). Věta „Náhledy jsou zatím ilustrační“ zmizela sama.
- [ ] Sliby (`odezva`, `termin`, `upravy`) zvládnu dodržet i při plném úvazku.
- [ ] Text „Kdo to dělá“ je pravdivý.
- [ ] Obchodní podmínky obsahují finální text ze `sablony/obchodni-podminky.md` a čárkovaný rámeček „Text podmínek se připravuje“ je smazaný.
- [ ] Hlavička (title, og:, JSON-LD) má moje jméno a doménu (krok 7), `img/og.png` existuje.
- [ ] Formulář jsem otestoval a poptávka dorazila (krok 6).
- [ ] Web jde na `https://` se zámkem, s `www` i bez.
- [ ] Web jsem prošel na mobilu, světlý i tmavý režim (tlačítko s měsícem).
- [ ] **Nakonec:** v `index.html` i `obchodni-podminky.html` smaž řádek `<meta name="robots" content="noindex, nofollow">` a web nahraj znovu. Teprve teď ho najde Google.

## 9. Po spuštění

- Přidej web do [Google Search Console](https://search.google.com/search-console) (ověření přes DNS záznam u registrátora) a nech Google stránku zaindexovat.
- Zápis na Firmy.cz a Firemní profil Google (jako firma s oblastí působení, bez adresy), viz `../PLAN.md`, fáze 4.

## Poznámky k soukromí

- Web nepoužívá cookies ani měřicí kódy, proto nepotřebuje cookie lištu. Do prohlížeče si ukládá jen volbu světlého/tmavého režimu.
- Písma a knihovna pro 3D model jsou uložené přímo ve složce webu, nic se nenačítá z Googlu ani z cizích serverů.
- Když zapneš Formspree, údaje z formuláře zpracovává tahle služba. Formulář to návštěvníkovi oznamuje.
- Když jednou přidáš měření návštěvnosti (Google Analytics apod.), budeš potřebovat souhlas návštěvníků. Jednodušší je to nedělat a sledovat jen Search Console.
