# Joustava opiskeluryhmä

Business College Helsingin Joustavan opiskeluryhmän esittelysivu.

Sivu: https://mattiseise.github.io/joustava/

Sivulla on kaksi näkymää, joilla on omat linkkinsä:

- Opiskelijalle: https://mattiseise.github.io/joustava/#opiskelijalle
- Ryhmän esittely: https://mattiseise.github.io/joustava/#esittely

## Muokkaaminen

Koko sivu on tiedostossa `index.html`. Se on sivun ainoa lähde: tekstit, tyylit ja skriptit ovat samassa tiedostossa.

- Opiskelijalle-näkymä on elementissä `<article class="view" id="opiskelijalle">`.
- Ryhmän esittely -näkymä on elementissä `<article class="view" id="esittely">`.
- Yhteystiedot ja käytännön tiedot ovat kummankin näkymän lopussa (osiot `o-mukaan` ja `kaytanto`). Jos ne muuttuvat, muuta molemmat.

Kun muutos on `main`-haarassa, GitHub Pages päivittää sivun noin minuutissa.

## Muut tiedostot

- `logot/bc.svg` on Business Collegen logo.
- `artifaktiksi.py` tekee sivusta Claude-artifaktin lähteen: `python artifaktiksi.py index.html sivu.html`. Tiedostoa `sivu.html` ei versioida.

## Lähteet

Sisältö on koottu Joustavan esittelydioista (ryhmän esittely ja opiskelijalle suunnattu esitys) ja Business Collegen Joustava-sivusta: https://www.bc.fi/opiskelu/oppimisymparistot/joustava
