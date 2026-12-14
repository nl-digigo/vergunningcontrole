# Changelog

Dit project volgt [semantische versies](https://semver.org/lang/nl/). `0.x` = concept, `1.0.0` = vastgesteld.

## [Niet uitgebracht]

### Huisstijl (2026-12-14)
- Tabelopmaak verplaatst naar de gedeelde huisstijl `docs/huisstijl/tabellen.css` en `tabellen.js`; de eigen map `assets/` (regels-tables.*) is vervallen. Klassen en attributen hebben nu het voorvoegsel `hs-`.

### Herindeling (2026-12-14)
- Versiemap `v1/`; SPARQL, SHACL, regels en workflows verplaatst naar `code/` in de root van de repository. De vaste URI voor het VNG Portaal is nu `https://raw.githubusercontent.com/nl-digigo/vergunningcontrole/main/code/{map}/{bestand}.ttl`.
- `tools/controleer-syntax.py` controleert nu de bestanden in `code/`.
- Bijlage E (specificaties) is de eigen publicatie `docs/regels-omgevingsvergunning-specificaties/` geworden.

## [0.1.0] – 2026-11-09

### Toegevoegd
- Mapstructuur met ReSpec, hoofdstukken, data en tools.
- `sparql/`: 7 SPARQL-bestanden uit het VNG Portaal (`SeedData/SPARQL`), zelfde bestandsnamen. `retrieve-building-elements.ttl` en `insert-topological-relations-ifcwall-ifcroof.ttl` stonden alleen in XML en zijn eruit gehaald.
- `sparql/weergave/`: 3 queries voor de 3D-weergave, uit de XML van de SHACL-shapes gehaald.
- `shacl/`: 5 SHACL-shapes uit het VNG Portaal (`SeedData/SHACL`).
- Beschrijvingen per bestand (hoofdstuk 03–05), vertaald uit de XML-uitleg van het portaal.
- `regels/BM13-R01` en `BM13-R02`: concepten 4a–4d uit de tracker (tabblad Layer 4); mappen R03–R17 klaar om te vullen.
- `data/catalogus.csv` (portaal-id → URI) en `data/regels-workflows.csv` (regel → workflow, SPARQL, SHACL).
- `tools/controleer-syntax.py`: syntaxcontrole van alle `.ttl`-bestanden.
- URI-afspraak voor de workflows (hoofdstuk 07).
- `assets/` met tabelstijl, `.nojekyll`, hoofdstuk 09 *Begrippen*, colofon.
- Engelse vertaling in `en/` (NL is leidend).
