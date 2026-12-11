# Joustava opiskeluryhmä

Business College Helsingin Joustavan opiskeluryhmän esittelysivu.

Sivu: https://mattiseise.github.io/joustava/

Sivulla on kaksi näkymää, joilla on omat linkkinsä:

- Opiskelijalle: https://mattiseise.github.io/joustava/#opiskelijalle
- Ryhmän esittely: https://mattiseise.github.io/joustava/#esittely

## Diaesitys

Logokaistan Diaesitys-painike näyttää avoimen näkymän dioina. Kansi, jokainen osio ja jokainen väliotsikkokaista ovat omia diojaan. Kaista ja sitä seuraava otsikoton osio ovat samalla dialla. Diat tehdään sivun omista osioista, joten erillistä diasisältöä ei ylläpidetä. Sisältö skaalautuu ruutuun: isolla näytöllä se suurenee hieman, ja pitkä dia pienenee. Jos dia ei silti mahdu (lähinnä puhelimessa), se vierii.

Ohjaus: nuolinäppäimet, PageUp/PageDown, välilyönti, Home/End, F (koko näyttö) ja Esc (lopetus). Kosketusnäytöllä diaa vaihdetaan pyyhkäisemällä. Kun esitys lopetetaan, sivu jää viimeksi näytetyn dian kohdalle.

## Muokkaaminen

Koko sivu on tiedostossa `index.html`. Se on sivun ainoa lähde: tekstit, tyylit ja skriptit ovat samassa tiedostossa.

- Opiskelijalle-näkymä on elementissä `<article class="view" id="opiskelijalle">`.
- Ryhmän esittely -näkymä on elementissä `<article class="view" id="esittely">`.
- Yhteystiedot ja käytännön tiedot ovat kummankin näkymän lopussa (osiot `o-mukaan` ja `kaytanto`). Jos ne muuttuvat, muuta molemmat.

Kun muutos on `main`-haarassa, GitHub Pages päivittää sivun noin minuutissa.

## Kieliversiot

Sivu on suomen lisäksi englanniksi (`en/`), ruotsiksi (`sv/`), espanjaksi (`es/`), viroksi (`et/`), arabiaksi (`ar/`), ukrainaksi (`uk/`) ja venäjäksi (`ru/`). Kieli valitaan logokaistan kielivalikosta, ja valinta säilyttää avoimen näkymän.

Käännetyt sivut rakennetaan `index.html`:stä, joten niitä ei muokata käsin. Käännökset ovat tiedostoissa `kaannokset/<kieli>.json`: avain on suomenkielinen teksti ja arvo sen käännös.

Kun muutat suomenkielistä tekstiä:

1. `python3 kielet.py poimi` lisää muuttuneet tekstit käännöstiedostoihin tyhjinä ja poistaa vanhat.
2. Käännä tyhjät kohdat (HTML-merkinnät säilytetään sellaisinaan).
3. `python3 kielet.py rakenna` rakentaa kieliversiot ja kertoo, mitkä tekstit ovat vielä kääntämättä. Kääntämätön teksti näkyy kieliversiossa suomeksi.

Kielivalikossa on lippu, paitsi arabialla kielen kirjain (ع), koska arabiaa puhutaan monessa maassa. Käännetyn sivun kannessa kerrotaan, että joustava tarkoittaa suomeksi "flexible" (käännöstiedostojen avain `__nimi__`).

Jos muutat vain rakennetta, tyylejä tai skriptejä, riittää `python3 kielet.py rakenna`. Käännökset on tehty tekoälyllä, ja käännetyn sivun alatunniste kertoo, että suomenkielinen sivu on ratkaiseva.

## Muut tiedostot

- `logot/bc-vaaka-luumu.svg` on Business Collegen logo brand bookista (versio 2.1). `logot/bc.svg` on vanha, bc.fi-sivuston logo.
- Ilme noudattaa Business Collegen brand bookia 2.1: värit, fontit (Bricolage Grotesque ja Gotham, verkossa Montserrat) ja tähtielementti tulevat BC Design Systemistä.
- `assets/ai-modified-badge.svg` on EU:n tekoälymerkintä (AI modified) alatunnisteessa.
- `artifaktiksi.py` tekee sivusta ja sen kieliversioista Claude-artifaktin tiedostot kansioon `artifakti/`: `python3 kielet.py rakenna && python3 artifaktiksi.py`. Kansiota ei versioida.

## Lähteet

Sisältö on koottu Joustavan esittelydioista (ryhmän esittely ja opiskelijalle suunnattu esitys) ja Business Collegen Joustava-sivusta: https://www.bc.fi/opiskelu/oppimisymparistot/joustava
