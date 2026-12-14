# Softwarelijst BIM-viewers

Overzicht van veelgebruikte BIM-viewers waarmee gemeenten een IFC-bestand kunnen openen en verkennen, met licentievorm en korte toelichting.

Zelfstandig document binnen VNG Beleidsmaatregel 13, zodat het los kan worden vastgesteld en geversioneerd. Afkomstig uit bijlage B van de Toolkit GeoBIM (laatst in `docs/ils-omgevingsvergunning/v1/hoofdstukken/bijlage-b-bim-viewers.md`).

## Lezen

- Webversie: `index.html` (ReSpec, GitHub Pages: <https://nl-digigo.github.io/vergunningcontrole/bim-viewers/v1/>)
- Inhoud: [`hoofdstukken/01-bim-viewers.md`](hoofdstukken/01-bim-viewers.md)
- Engelse versie (automatisch vertaald, NL is leidend): [`en/`](en/README.md)

## Structuur

```
docs/bim-viewers/
├── index.html            stuurt door naar de nieuwste versie
└── v1/
    ├── index.html        ReSpec-pagina
    ├── config.js         ReSpec-configuratie
    ├── hoofdstukken/     inhoud (Markdown)
    ├── en/               Engelse versie
    ├── CHANGELOG.md
    ├── CONTRIBUTING.md
    └── README.md
```

## Lokaal bekijken

ReSpec laadt de Markdown-bestanden via `fetch`. Start in `docs/` een lokale server, bijvoorbeeld `python -m http.server`, en open `http://localhost:8000/bim-viewers/v1/`.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).
