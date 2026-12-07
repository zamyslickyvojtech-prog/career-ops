OBRÁZKY PRO WEB
================

Sem patří obrázky ukázek. Pojmenování odpovídá ZADANI-PORTFOLIO.md
(NN = číslo ukázky: 01 až 05, případně 06):

  NN-pred.jpg     zadání: sken ruční skici, fotka dílu s posuvkou…
  NN-po.png       render 3D modelu, ideálně 1600 × 1000 px, světlé pozadí
  NN-vykres.png   náhled výkresu (PDF vyexportuj do PNG)

Ukázky na webu:
  01  Příruba s nákružkem        01-pred.jpg  01-po.png  01-vykres.png
  02  Náhradní díl podle vzoru   02-pred.jpg  02-po.png  02-vykres.png
  03  Ohýbaný U-držák (plech)    03-pred.jpg  03-po.png  03-vykres.png
  04  Podstavec pod stroj        04-pred.jpg  04-po.png  04-vykres.png
  05  Strojní svěrák (sestava)   05-pred.jpg  05-po.png  05-vykres.png

Pak v index.html v bloku CONFIG → UKAZKY doplň u dané ukázky cesty, např.:
  img: "img/01-po.png", vykres: "img/01-vykres.png", pred: "img/01-pred.jpg",

Když nějaký soubor chybí, nech jeho pole prázdné (""). Bez "img" se ukáže
kreslená ilustrace, bez "vykres" a "pred" se příslušná záložka v detailu nezobrazí.

Tipy:
- Názvy piš malými písmeny, bez mezer a diakritiky (na webovém serveru záleží
  na velikosti písmen: 01-PO.png není totéž co 01-po.png).
- Velikost jednoho obrázku ideálně do 300–500 kB (zmenši třeba na squoosh.app).
- Žádné soubory STEP/PDF sem nedávej, web je jen na ukázku.

Obrázek pro sdílení (Facebook, LinkedIn, WhatsApp):
  og.png          1200 × 630 px, třeba render příruby se jménem.
                  Adresa je v hlavičce index.html (og:image).
