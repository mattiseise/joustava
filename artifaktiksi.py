"""Tekee julkisesta sivusta (index.html) Claude-artifaktin lähteen (sivu.html).

index.html on sivun ainoa lähde. Artifakti tarvitsee saman sisällön ilman
dokumentin runkoa, joten tämä skripti kuorii rungon pois.

Käyttö: python artifaktiksi.py index.html sivu.html
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
head = t[t.index('<title>'):t.index('</head>')]
body = t[t.index('<body>\n') + len('<body>\n'):t.rindex('</body>')]
out = '<meta name="claude:viewport-fit-sides" content="cover">\n' + head + body
open(dst, 'w', encoding='utf-8', newline='').write(out)
print('ok', len(out))
