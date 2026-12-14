# ILS Omgevingsvergunning – specificaties

Machineleesbare indieningsvereisten voor ruimtemodellering bij een omgevingsvergunningaanvraag, uitgedrukt als buildingSMART IDS 1.0: een overzicht per check en per specificatie, met de volledige inhoud van elke IDS-deelspecificatie.

Zelfstandig document binnen VNG Beleidsmaatregel 13, zodat het los kan worden vastgesteld en geversioneerd. Afkomstig uit bijlage C bij de ILS Omgevingsvergunning (laatst in `docs/ils-omgevingsvergunning/v1/hoofdstukken/bijlage-c-ils-omgevingsvergunning.md`).

## Lezen

- Webversie: `index.html` (ReSpec, GitHub Pages: <https://nl-digigo.github.io/vergunningcontrole/ils-omgevingsvergunning-specificaties/v1/>)
- Inhoud: [`hoofdstukken/01-specificaties.md`](hoofdstukken/01-specificaties.md)
- Engelse versie (automatisch vertaald, NL is leidend): [`en/`](en/README.md)

## Structuur

```
docs/ils-omgevingsvergunning-specificaties/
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

ReSpec laadt de Markdown-bestanden via `fetch`. Start in `docs/` een lokale server, bijvoorbeeld `python -m http.server`, en open `http://localhost:8000/ils-omgevingsvergunning-specificaties/v1/`.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).
