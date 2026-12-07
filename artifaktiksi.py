"""Tekee julkisesta sivusta ja sen kieliversioista Claude-artifaktin tiedostot kansioon artifakti/.

index.html ja <kieli>/index.html (kielet.py rakentaa ne) ovat lähteet. Artifakti tarvitsee saman
sisällön ilman dokumentin runkoa, joten tämä skripti kuorii rungon pois. Kielivalikon linkit
osoitetaan suoraan tiedostoihin (en/index.html), koska artifakti ei ratkaise kansiolinkkejä.

Käyttö: python3 kielet.py rakenna && python3 artifaktiksi.py
Julkaise sitten kansion artifakti/ tiedostot artifaktiin samoilla poluilla.
"""
import os
import re
import shutil

from kielet import KIELET

JUURI = os.path.dirname(os.path.abspath(__file__))
ULOS = os.path.join(JUURI, 'artifakti')


def kuori(t):
    head = t[t.index('<title>'):t.index('</head>')]
    body = t[t.index('<body>\n') + len('<body>\n'):t.rindex('</body>')]
    return '<meta name="claude:viewport-fit-sides" content="cover">\n' + head + body


def linkit(t):
    # Kielivalikon href="./", "en/", "../", "../en/" -> tiedostopolku
    def korjaa(m):
        h = m.group(1)
        return 'href="%sindex.html"' % ('' if h == './' else h)
    return re.sub(r'href="(\./|(?:\.\./)?(?:[a-z]{2}/)?)"(?= hreflang)', korjaa, t)


if __name__ == '__main__':
    if os.path.isdir(ULOS):
        shutil.rmtree(ULOS)
    for koodi, _, _ in KIELET:
        polku = 'index.html' if koodi == 'fi' else os.path.join(koodi, 'index.html')
        kohde = os.path.join(ULOS, polku)
        os.makedirs(os.path.dirname(kohde), exist_ok=True)
        t = open(os.path.join(JUURI, polku), encoding='utf-8').read()
        out = linkit(kuori(t))
        open(kohde, 'w', encoding='utf-8', newline='').write(out)
        print('ok', koodi, len(out))
    for kansio in ('logot', 'assets'):
        shutil.copytree(os.path.join(JUURI, kansio), os.path.join(ULOS, kansio))
