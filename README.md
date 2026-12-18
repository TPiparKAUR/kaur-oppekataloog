# KAURi õppekataloog

Tasuta ja vabalt kättesaadavate kursuste, videoseeriate ja õpiteede kataloog. Koostatud Keskkonnaagentuuri töötajatele, sobib ka teistele avaliku sektori asutustele.

**Veebileht:** https://tpiparkaur.github.io/kaur-oppekataloog/

- 66 kursust, neist 23 eesti keeles
- 10 teemat: tehisaru ja Copilot, Excel ja Office, Tableau, andmeanalüüs, andmehaldus ja andmekirjaoskus, küberturvalisus, digioskused, programmeerimine, automatiseerimine, pilvetehnoloogiad
- Sihtrühmad: tavakasutaja, edasijõudnu, andmeanalüütik, arendaja
- Top 10, rollipõhised soovitused ja õpitee algajast edasijõudnuni

Kõigi kursuste lingid ja tasuta staatus on kontrollitud 25.09.2026.

## Andmed

| Fail | Sisu |
|---|---|
| [`data/koolitused.csv`](data/koolitused.csv) | Kogu kataloog (UTF-8, avaneb Excelis) |
| [`data/koolitused.json`](data/koolitused.json) | Sama masinloetavana |
| [`data/KAUR_tasuta_koolituste_kataloog.xlsx`](data/KAUR_tasuta_koolituste_kataloog.xlsx) | Kataloog, Top 10, sihtrühmad, õpitee, märkused |

## Kataloogi uuendamine

1. Muuda kursusi failis `scripts/catalog.py` ja soovitusi failis `scripts/recs.py`. Viita kursustele ID järgi (nt `AI-01`).
2. Ehita leht ja andmefailid uuesti:

   ```bash
   uv run --with openpyxl python scripts/build.py
   # või: pip install openpyxl && python scripts/build.py
   ```

   Kontrollimise kuupäeva muutmiseks: `CHECKED_ON=2026-12-15 python scripts/build.py`.
3. Commit ja push. GitHub Pages avaldab muudatuse mõne minutiga.

`index.html` ja `data/` on genereeritud failid. Ära muuda neid käsitsi.

## Linkide kontroll

Töövoog `.github/workflows/link-check.yml` kontrollib iga kuu 1. kuupäeval kõiki linke ([lychee](https://github.com/lycheeverse/lychee)). Kui töövoog ebaõnnestub, saab repo omanik e-kirja. Paljud kursuste lehed blokeerivad roboteid, seega vastuseid 202, 403 ja 429 katkiseks ei loeta. Elements of AI (elementsofai.ee) ei luba GitHubi serveritel ühendust luua, seega on see kontrollist välja jäetud ja tuleb käsitsi üle vaadata. Kord kvartalis tasub lingid ka käsitsi üle vaadata: tasuta staatus ja pealkirjad muutuvad, eriti Microsofti lehtedel.

## Tehniline

- Staatiline leht ilma serveri ja küpsisteta. Välisressursse ei laadita ja fondid on repos (Public Sans, JetBrains Mono; SIL Open Font License, vt `assets/fonts/`).
- Filtrid ja vahelehed vajavad JavaScripti. Andmefailid on kättesaadavad ka ilma selleta.

## Litsents ja vastutus

Kursused kuuluvad nende korraldajatele. Kataloog viitab ainult avalikele lehtedele ja tasu- ning registreerimistingimused võivad muutuda.

Kataloogi sisu litsents: *täpsustamisel*.
