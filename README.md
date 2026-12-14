# Specificatie

Dit is de GitHub-repository voor de vergunningscontroleservice

Zie voor de use case: https://nl-digigo.github.io/vergunningcontrole/ils-omgevingsvergunning/ (stuurt door naar de nieuwste versie)

## Mapstructuur en versiebeheer

```
docs/                         gepubliceerd via GitHub Pages
├── index.html                overzicht van alle publicaties, versies, status en beheer
├── publicaties.json          status en beheerder per publicatie en hoofdstuk
├── media/                    alle afbeeldingen, gedeeld door publicaties, versies en talen
└── <publicatie>/             toolkit, ils-omgevingsvergunning, regels-omgevingsvergunning, ...
    ├── index.html            stuurt door naar de nieuwste versie
    ├── v1/                   versie 1: index.html, config, hoofdstukken/, en/
    └── v2/ ...               volgende versies; oudere versies blijven altijd bewaard
code/                         machineleesbare bestanden (niet via GitHub Pages)
├── ids/                      IDS-bestanden
├── sparql/, shacl/           SPARQL-queries en SHACL-shapes
├── regels/                   BM13-R01 … R17
├── workflow/                 workflows van het VNG Portaal
└── voorbeeldmodellen/        IFC-voorbeeldmodellen
```

**Nieuwe versie van een publicatie**

1. Kopieer `docs/<publicatie>/vN/` naar `docs/<publicatie>/vN+1/` en werk alleen in de nieuwe map verder.
2. Pas in de config van de nieuwe versie (NL en EN) de regel `Versie` / `Version` aan.
3. Zet in `docs/<publicatie>/index.html` de doorverwijzing (`NIEUWSTE` en de `meta refresh`) op de nieuwe map en voeg de versie toe aan de lijst.
4. Voer `python tools/sync-overzicht.py` uit. Dat zet de nieuwe versie en eventuele nieuwe hoofdstukken in `docs/publicaties.json`.

**Status en beheer**

Het overzicht `docs/index.html` toont per publicatie en per hoofdstuk de status en de beheerder. Die gegevens staan in [`docs/publicaties.json`](docs/publicaties.json):

- `status`: `nog te schrijven`, `concept`, `ter review`, `vastgesteld` of `vervallen`;
- `beheerder`: naam of namen (komma-gescheiden). Leeg bij een hoofdstuk = de beheerder van de publicatie;
- `opmerking`: vrije tekst.

Pas die velden rechtstreeks aan, ook via GitHub. `tools/sync-overzicht.py` vult alleen titels, bestanden en nieuwe hoofdstukken aan en laat ingevulde statussen en beheerders staan.

**Verwijzen naar bestanden**

- Afbeeldingen: relatief naar `docs/media/`, vanaf de map van de `index.html` van de versie (ook vanuit `hoofdstukken/`): `../../media/naam.png` (NL) of `../../../media/naam.png` (EN).
- Bestanden in `code/`: GitHub Pages publiceert alleen `docs/`. Verwijs daarom met een absolute URL, bijvoorbeeld `https://raw.githubusercontent.com/nl-digigo/vergunningcontrole/main/code/ids/<bestand>.ids` (bestand) of `https://github.com/nl-digigo/vergunningcontrole/tree/main/code/ids/` (map).

## Instructies voor redacteurs

### Werkversies

Werkversies worden continu gepubliceerd op `https://docs.crow.nl/{{repository-korte-naam}}/{{document-korte-naam}} (logboek op auto-publish).

### Referentieversies

Bijvoorbeeld voor een review of consultatie; klik op Publiceer een bepaalde versie en vervolgens Run workflow.

### Een nieuw document toevoegen

Bijvoorbeeld voor een conceptueel model, API-beschrijving of uitwisselingsformaat; klik op Voeg een nieuw document toe en kies Run workflow.



### Werken met ReSpec

ReSpec biedt structuur en presentatiemogelijkheden voor technische specificaties. Zoals informatiemodellen, uitwisselingsstandaarden en API-documentatie.

ReSpec gebruikt GfM als Markdown-specificatie. Lees ter referentie de algemene [ReSpec-handleiding](https://respec.org/docs/).

### Werken met Git en GitHub

Er zijn talloze handleidingen voor Git en GitHub.

De webinterface van VS Code (druk op GitHub.com op .) of Visual Studio Code geïnstalleerd op je computer. Voor VS Code worden er ook aanbevolen extensies meegegeven in deze repository.

### Bijlagen, zoals afbeeldingen

Gebruik SVG-bestanden, bijvoorbeeld bewerkt met draw.io.


