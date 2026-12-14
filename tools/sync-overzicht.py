#!/usr/bin/env python3
"""Werkt docs/publicaties.json bij vanuit de index.html-bestanden van de publicaties.

docs/publicaties.json is de bron van het overzicht in docs/index.html: per publicatie
en per hoofdstuk de status en de beheerder. Dit script:

- voegt nieuwe publicaties (docs/<publicatie>/vN/) en nieuwe versies toe;
- leest de hoofdstukken van de nieuwste versie uit index.html (NL) en en/index.html (EN);
- voegt nieuwe hoofdstukken toe en werkt titels en bestandsnamen bij;
- markeert hoofdstukken die niet meer in de index staan met "verwijderd": true;
- laat ingevulde statussen, beheerders en opmerkingen ALTIJD ongemoeid.

Gebruik (vanuit de root van de repository):  python tools/sync-overzicht.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
JSON = os.path.join(DOCS, 'publicaties.json')
LEEG = 300  # bytes: kleiner = hoofdstuk is nog niet geschreven


def includes(index):
    """[(anker, bestand, titel, grootte)] in documentvolgorde."""
    if not os.path.exists(index):
        return []
    d = os.path.dirname(index)
    out = []
    for m in re.finditer(r'<section([^>]*)>', open(index, encoding='utf-8').read()):
        attrs = m.group(1)
        inc = re.search(r'data-include="([^"]+)"', attrs)
        sid = re.search(r'\bid="([^"]+)"', attrs)
        if not inc:
            continue
        path = os.path.join(d, inc.group(1))
        anker, titel, size = (sid.group(1) if sid else None), None, 0
        if os.path.exists(path):
            size = os.path.getsize(path)
            for line in open(path, encoding='utf-8'):
                if line.startswith('# '):
                    h = line[2:].strip()
                    am = re.search(r'\{#([^}]+)\}\s*$', h)
                    if am:
                        anker = anker or am.group(1)
                        h = h[:am.start()].strip()
                    titel = h.replace('*', '')
                    break
        if anker == 'abstract' and not titel:
            titel = 'Samenvatting' if '/en/' not in index.replace('\\', '/') else 'Summary'
        if anker and titel:
            out.append((anker, inc.group(1), titel, size))
    return out


def main():
    data = json.load(open(JSON, encoding='utf-8')) if os.path.exists(JSON) else {'publicaties': []}
    pubs = {p['slug']: p for p in data['publicaties']}
    for slug in sorted(os.listdir(DOCS)):
        pdir = os.path.join(DOCS, slug)
        if not os.path.isdir(pdir):
            continue
        versies = sorted((v for v in os.listdir(pdir) if re.fullmatch(r'v\d+', v)), key=lambda v: int(v[1:]))
        if not versies:
            continue
        if slug not in pubs:
            pubs[slug] = {'slug': slug, 'titel': slug, 'status': 'concept', 'beheerder': '', 'opmerking': '', 'hoofdstukken': []}
            data['publicaties'].append(pubs[slug])
            print('nieuwe publicatie:', slug)
        p = pubs[slug]
        p['versies'] = versies
        p['nieuwste'] = versies[-1]
        nl = includes(os.path.join(pdir, p['nieuwste'], 'index.html'))
        en = {a: t for a, f, t, s in includes(os.path.join(pdir, p['nieuwste'], 'en', 'index.html'))}
        oud = {h['anker']: h for h in p.get('hoofdstukken', [])}
        nieuw = []
        for anker, bestand, titel, size in nl:
            h = oud.pop(anker, None)
            if h is None:
                h = {'anker': anker, 'status': 'nog te schrijven' if size < LEEG else 'concept', 'beheerder': '', 'opmerking': ''}
                print(f'  nieuw hoofdstuk in {slug}: {titel}')
            h.pop('verwijderd', None)
            h.update({'bestand': bestand, 'titel': titel, 'titel_en': en.get(anker, '')})
            nieuw.append(h)
        for h in oud.values():  # niet meer in de index: bewaren, maar markeren
            if not h.get('verwijderd'):
                print(f'  niet meer in de index van {slug}: {h.get("titel")}')
            h['verwijderd'] = True
            nieuw.append(h)
        p['hoofdstukken'] = nieuw
    with open(JSON, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('bijgewerkt:', os.path.relpath(JSON, ROOT))


if __name__ == '__main__':
    sys.exit(main())
