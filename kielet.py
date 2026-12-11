"""Joustava-sivun kieliversiot.

index.html (suomi) on sivun ainoa lähde. Muut kielet rakennetaan siitä käännöstiedostojen
avulla, joten rakenne, tyylit ja skriptit pysyvät kaikissa kielissä samoina.

  python3 kielet.py poimi     Päivittää käännöstiedostot kaannokset/<kieli>.json: uudet tai muuttuneet
                              suomenkieliset tekstit lisätään tyhjinä, poistuneet tekstit poistetaan.
  python3 kielet.py rakenna   Kirjoittaa kielivalikon index.html:ään ja rakentaa sivut <kieli>/index.html.
                              Kääntämättömät tekstit jäävät suomeksi, ja skripti luettelee ne.

Käännettävä yksikkö on tekstilohkon (title, p, h1-h3, li, summary, button, div.fact ja irralliset linkit) koko
sisältö HTML-merkintöineen, sekä alt-, aria-label- ja title-määritteet ja kuvausmetat. Avaimena on suomenkielinen
teksti, jossa välilyönnit on tiivistetty. Kun suomenkielistä tekstiä muutetaan, sen käännös
pitää tehdä uudelleen: aja poimi, käännä tyhjät kohdat ja aja rakenna.
"""
import json
import os
import re
import sys

KIELET = [
    # koodi, nimi omalla kielellään, kirjoitussuunta
    ('fi', 'Suomi', 'ltr'),
    ('en', 'English', 'ltr'),
    ('sv', 'Svenska', 'ltr'),
    ('es', 'Español', 'ltr'),
    ('et', 'Eesti', 'ltr'),
    ('ar', 'العربية', 'rtl'),
    ('uk', 'Українська', 'ltr'),
    ('ru', 'Русский', 'ltr'),
]
HUOMAUTUS = '__huomautus__'  # vain käännetyille sivuille tuleva alatunnisteen huomautus
NIMI = '__nimi__'  # vain käännetyille sivuille: kansiin lyhyt selitys nimestä Joustava (= joustava, flexible)
ERIKOISAVAIMET = (HUOMAUTUS, NIMI)

# Valikon tunnukset: lippu, mutta arabialle kielen kirjain, koska sitä puhutaan monessa maassa (Matin päätökset
# 7.12.2026: arabialle ei maan lippua, venäjälle Venäjän lippu).
_LIPPU = '<svg class="flag" viewBox="%s" width="%s" height="%s" aria-hidden="true" focusable="false">%s</svg>'
TUNNUS = {
    'fi': _LIPPU % ('0 0 18 11', 26, 16, '<rect width="18" height="11" fill="#fff"/><rect x="5" width="3" height="11" fill="#002F6C"/><rect y="4" width="18" height="3" fill="#002F6C"/>'),
    # Iso-Britannia 3:2 (pieninä lippuina tavallinen; virallinen 2:1 näyttää valikossa litistetyltä).
    # Punaiset vinoraidat ovat porrastetut kuten oikeassa lipussa (leikkauspolku jl-t).
    'en': '<svg class="flag" viewBox="0 0 60 30" width="24" height="16" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
          '<clipPath id="jl-t"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath>'
          '<rect width="60" height="30" fill="#012169"/><path d="M0 0l60 30M60 0L0 30" stroke="#fff" stroke-width="6"/>'
          '<path d="M0 0l60 30M60 0L0 30" clip-path="url(#jl-t)" stroke="#C8102E" stroke-width="4"/>'
          '<path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#C8102E" stroke-width="6"/></svg>',
    'sv': _LIPPU % ('0 0 16 10', 26, 16, '<rect width="16" height="10" fill="#006AA7"/><rect x="5" width="2" height="10" fill="#FECC02"/><rect y="4" width="16" height="2" fill="#FECC02"/>'),
    'es': _LIPPU % ('0 0 3 2', 24, 16, '<rect width="3" height="2" fill="#AA151B"/><rect y=".5" width="3" height="1" fill="#F1BF00"/>'),
    'et': _LIPPU % ('0 0 33 21', 25, 16, '<rect width="33" height="21" fill="#fff"/><rect width="33" height="7" fill="#0072CE"/><rect y="7" width="33" height="7" fill="#000"/>'),
    'ar': '<span class="flag flag--txt" aria-hidden="true">ع</span>',
    'uk': _LIPPU % ('0 0 3 2', 24, 16, '<rect width="3" height="2" fill="#FFD700"/><rect width="3" height="1" fill="#0057B7"/>'),
    'ru': _LIPPU % ('0 0 3 2', 24, 16, '<rect width="3" height="2" fill="#D52B1E"/><rect width="3" height="1.333" fill="#0039A6"/><rect width="3" height=".667" fill="#fff"/>'),
}
LISAPAA = {
    # Arabialle oma fontti ja väljempi riviväli, koska brändifonteissa ei ole arabian merkkejä.
    'ar': '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400..800&display=swap">\n'
          '<style>:root { --display: "Noto Sans Arabic", "Bricolage Grotesque", system-ui, sans-serif; '
          '--sans: "Noto Sans Arabic", Montserrat, Arial, sans-serif; --display-lh: 1.35; }</style>\n',
}

JUURI = os.path.dirname(os.path.abspath(__file__))
LAHDE = os.path.join(JUURI, 'index.html')
KANSIO = os.path.join(JUURI, 'kaannokset')

LOHKO = re.compile(r'<(title|p|h1|h2|h3|li|summary|button|a)\b([^>]*)>|<div class="fact">')
LAPSILOHKO = re.compile(r'<(p|h[1-6]|div|ul|ol|li|section|nav|summary)\b')
MAARITE = re.compile(r'\b(alt|aria-label|title)="([^"]*)"')
META = re.compile(r'(<meta (?:name="description"|property="og:title"|property="og:description") content=")([^"]*)(")')
KIRJAIN = re.compile(r'[^\W\d_]')


def avain(s):
    return re.sub(r'\s+', ' ', s).strip()


def kohdat(t):
    """Palauttaa käännettävät kohdat: (alku, loppu, teksti) tekstin sisäosille ja määritteille."""
    out = []
    for m in LOHKO.finditer(t):
        tag = m.group(1) or 'div'
        loppu = t.index('</%s>' % tag, m.end())
        sisalto = t[m.end():loppu]
        if LAPSILOHKO.search(sisalto) or not KIRJAIN.search(re.sub(r'<[^>]+>', '', sisalto)):
            continue
        out.append((m.end(), loppu, sisalto))
    for m in MAARITE.finditer(t):
        if KIRJAIN.search(m.group(2)):
            out.append((m.start(2), m.end(2), m.group(2)))
    for m in META.finditer(t):
        out.append((m.start(2), m.end(2), m.group(2)))
    # Kielivalikko rakennetaan erikseen, joten sen tekstejä ei käännetä.
    m = re.search(r'<!--kielet-->.*?<!--/kielet-->', t, re.S)
    if m:
        out = [k for k in out if not (m.start() <= k[0] < m.end())]
    out.sort()
    # Kohdat eivät saa mennä päällekkäin (määrite ei voi olla tekstisisällön sisällä ja päinvastoin).
    for a, b in zip(out, out[1:]):
        if a[1] > b[0] and not (a[0] <= b[0] and b[1] <= a[1]):
            raise SystemExit('päällekkäiset kohdat: %r / %r' % (a[2][:40], b[2][:40]))
    # Toisen kohdan sisällä oleva kohta (esim. linkki kappaleessa) käännetään osana ulompaa kohtaa.
    tulos = []
    for k in out:
        if any(j is not k and j[0] <= k[0] and k[1] <= j[1] for j in out):
            continue
        tulos.append(k)
    return tulos


def lue_lahde():
    return open(LAHDE, encoding='utf-8').read()


def valikko(kieli, etuliite):
    rivit = ['      <!--kielet-->',
             '      <details class="lang">',
             '        <summary aria-label="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>%s<span>%s</span></summary>'
             % ('Kieli / Language: ' + dict((k, n) for k, n, _ in KIELET)[kieli], TUNNUS[kieli], dict((k, n) for k, n, _ in KIELET)[kieli]),
             '        <ul>']
    for koodi, nimi, suunta in KIELET:
        href = etuliite + ('' if koodi == 'fi' else koodi + '/')
        href = href or './'
        nyt = ' aria-current="page"' if koodi == kieli else ''
        rivit.append('          <li><a href="%s" hreflang="%s" lang="%s"%s>%s<span dir="%s">%s</span></a></li>'
                     % (href, koodi, koodi, nyt, TUNNUS[koodi], suunta, nimi))
    rivit += ['        </ul>', '      </details>', '      <!--/kielet-->']
    return '\n'.join(rivit)


def aseta_valikko(t, kieli, etuliite):
    return re.sub(r'      <!--kielet-->.*?<!--/kielet-->', lambda m: valikko(kieli, etuliite), t, count=1, flags=re.S)


def poimi():
    t = lue_lahde()
    avaimet = []
    for _, _, s in kohdat(t):
        k = avain(s)
        if k not in avaimet:
            avaimet.append(k)
    os.makedirs(KANSIO, exist_ok=True)
    for koodi, _, _ in KIELET[1:]:
        p = os.path.join(KANSIO, koodi + '.json')
        vanha = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        uusi = {k: vanha.get(k, '') for k in ERIKOISAVAIMET}
        for k in avaimet:
            uusi[k] = vanha.get(k, '')
        poistuneet = [k for k in vanha if k not in uusi]
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(uusi, f, ensure_ascii=False, indent=1)
            f.write('\n')
        tyhjat = sum(1 for v in uusi.values() if not v)
        print('%s: %d kohtaa, kääntämättä %d, poistettu %d' % (koodi, len(uusi), tyhjat, len(poistuneet)))


def rakenna():
    t = lue_lahde()
    # Suomenkielinen sivu saa vain kielivalikon.
    fi = aseta_valikko(t, 'fi', '')
    if fi != t:
        open(LAHDE, 'w', encoding='utf-8', newline='').write(fi)
        t = fi
    kk = kohdat(t)
    for koodi, _, suunta in KIELET[1:]:
        p = os.path.join(KANSIO, koodi + '.json')
        if not os.path.exists(p):
            print('%s: ei käännöstiedostoa, ohitetaan' % koodi)
            continue
        sanasto = json.load(open(p, encoding='utf-8'))
        puuttuu = []
        osat, kohta = [], 0
        for alku, loppu, s in kk:
            kaannos = sanasto.get(avain(s))
            if not kaannos:
                puuttuu.append(avain(s))
                kaannos = s
            osat += [t[kohta:alku], kaannos]
            kohta = loppu
        sivu = ''.join(osat) + t[kohta:]
        sivu = sivu.replace('<html lang="fi">', '<html lang="%s" dir="%s">' % (koodi, suunta), 1)
        sivu = re.sub(r'(src|href)="(logot|assets)/', r'\1="../\2/', sivu)
        sivu = aseta_valikko(sivu, koodi, '../')
        sivu = sivu.replace('</head>', LISAPAA.get(koodi, '') + '</head>', 1)
        if sanasto.get(HUOMAUTUS):
            sivu = sivu.replace('    <img class="ai-modified-badge"',
                                '    <p class="note">%s</p>\n    <img class="ai-modified-badge"' % sanasto[HUOMAUTUS], 1)
        if sanasto.get(NIMI):
            # Kummankin näkymän kanteen, johdannon perään
            sivu = sivu.replace('      </div>\n      <svg class="cover-star"',
                                '      <p class="name-note">%s</p>\n      </div>\n      <svg class="cover-star"' % sanasto[NIMI])
        os.makedirs(os.path.join(JUURI, koodi), exist_ok=True)
        open(os.path.join(JUURI, koodi, 'index.html'), 'w', encoding='utf-8', newline='').write(sivu)
        print('%s: rakennettu, kääntämättä %d' % (koodi, len(puuttuu)))
        for k in puuttuu[:10]:
            print('   - ' + k[:90])


if __name__ == '__main__':
    {'poimi': poimi, 'rakenna': rakenna}[sys.argv[1] if len(sys.argv) > 1 else '']()
