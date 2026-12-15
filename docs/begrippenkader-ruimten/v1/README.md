# Begrippenkader ruimten voor vergunningcontrole


https://nl-digigo.github.io/vergunningcontrole/begrippenkader-ruimten/v1/ <mark> Hier moet je nog wat mee </mark>


Begrippenkader voor **ruimten die worden gebruikt bij de controle van gebouwmodellen in het kader van vergunningverlening**, beschreven volgens de [NL-SBB – Standaard voor het beschrijven van begrippen](https://docs.geostandaarden.nl/nl-sbb/nl-sbb/) van Geonovum.

Opgesteld door Rolf Jonker als input voor VNG Beleidsmaatregel 13 (vergunningcontrole met BIM). Het begrippenkader is een zelfstandig document, zodat het los van de ILS Omgevingsvergunning kan worden vastgesteld.

## Lezen

- Webversie: `index.html` (ReSpec, GitHub Pages: <https://nl-digigo.github.io/vergunningcontrole/begrippenkader-ruimten/v1/>)
- Losse hoofdstukken: map [`hoofdstukken/`](hoofdstukken/)

| Nr | Hoofdstuk |
|---|---|
| 01 | [Inleiding](hoofdstukken/01-inleiding.md) – doel, toepassingsgebied, NL-SBB, eisen aan definities, relaties |
| 02 | [Ruimtelijke begrippen](hoofdstukken/02-begrippen.md) – het begrippenkader |
| 03 | [Toelichting op de ruimtelijke begrippen](hoofdstukken/03-toelichting.md) |

## Structuur

```
docs/begrippenkader-ruimten/
├── index.html            stuurt door naar de nieuwste versie
└── v1/
    ├── index.html        ReSpec-pagina (voegt de hoofdstukken samen)
    ├── config.js         ReSpec-configuratie
    ├── hoofdstukken/     één Markdown-bestand per hoofdstuk
    ├── en/               Engelse versie (vertaling volgt)
    ├── CHANGELOG.md
    ├── CONTRIBUTING.md   werkafspraken, sjabloon voor een begrip, versiebeheer
    └── README.md
```

Afbeeldingen staan in de gedeelde map [`docs/media/`](../../media/). Verwijzingen tussen begrippen en toelichting zijn ankers binnen de ReSpec-pagina (bijv. `#bruto-vloer-oppervlak` en `#toelichting-bruto-vloer-oppervlak`). Daarom hebben de kopjes een vast anker (`{#...}`).

## Lokaal bekijken

ReSpec laadt de Markdown-bestanden via `fetch`. Start in `docs/` een lokale server, bijvoorbeeld `python -m http.server`, en open `http://localhost:8000/begrippenkader-ruimten/v1/`.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).

## Openstaande werkzaamheden

* [ ] Vaststellen van de scope van het begrippenkader
* [ ] Inventariseren van bestaande ruimtebegrippen
* [ ] Vaststellen van voorkeurstermen
* [ ] Vaststellen van definities
* [ ] Vastleggen van juridische en normatieve bronnen
* [ ] Vastleggen van alternatieve termen
* [ ] Vastleggen van hiërarchische relaties
* [ ] Vastleggen van gerelateerde begrippen
* [ ] Vaststellen van unieke identifiers
* [ ] Afstemmen van begrippen met bestaande begrippenkaders
* [ ] Uitwerken van de relatie met het gebouw-/BIM-model
* [ ] Uitwerken van de relatie met vergunningcontroles
* [ ] Publiceren van het begrippenkader als machineleesbare gegevens, bijvoorbeeld SKOS

## Licentie

De licentie van dit begrippenkader wordt hier vastgelegd.
