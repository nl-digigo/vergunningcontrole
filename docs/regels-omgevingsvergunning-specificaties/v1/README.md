# Machineleesbare regels Omgevingsvergunning – specificaties

Uitvoerbare regelcodering (laag 4) voor de BM13-checks, uitgedrukt als SPARQL 1.1 (afleiden) en SHACL (toetsen): een overzicht per check en per bestand, met de volledige inhoud van elk bestand.

Zelfstandig document binnen VNG Beleidsmaatregel 13, zodat het los kan worden vastgesteld en geversioneerd. Afkomstig uit bijlage E bij de Machineleesbare regels Omgevingsvergunning (laatst in `docs/regels-omgevingsvergunning/v1/hoofdstukken/bijlage-e-regels-omgevingsvergunning.md`).

## Lezen

- Webversie: `index.html` (ReSpec, GitHub Pages: <https://nl-digigo.github.io/vergunningcontrole/regels-omgevingsvergunning-specificaties/v1/>)
- Inhoud: [`hoofdstukken/01-specificaties.md`](hoofdstukken/01-specificaties.md)
- Engelse versie: nog niet beschikbaar (placeholder in [`en/`](en/README.md)).

## Structuur

```
docs/regels-omgevingsvergunning-specificaties/
├── index.html            stuurt door naar de nieuwste versie
└── v1/
    ├── index.html        ReSpec-pagina
    ├── config.js         ReSpec-configuratie
    ├── assets/           tabelstijl (kopie, zodat de versie op zichzelf staat)
    ├── hoofdstukken/     inhoud (Markdown)
    ├── en/               Engelse versie
    ├── CHANGELOG.md
    ├── CONTRIBUTING.md
    └── README.md
```

## Lokaal bekijken

ReSpec laadt de Markdown-bestanden via `fetch`. Start in `docs/` een lokale server, bijvoorbeeld `python -m http.server`, en open `http://localhost:8000/regels-omgevingsvergunning-specificaties/v1/`.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).
