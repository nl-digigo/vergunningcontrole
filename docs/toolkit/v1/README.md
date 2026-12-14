# Toolkit Vergunningverlening met GeoBIM

ReSpec-publicatie in de **digiGO-huisstijl**, uitgegeven door VNG, met een Nederlandse en Engelse index.

| | |
|---|---|
| **Status** | Werkversie (`specStatus: "DRAFT"`) |
| **Type** | Handreiking |
| **Tabelopmaak** | Gedeelde huisstijl uit `docs/huisstijl/` |
| **Huisstijl** | digiGO (`imprint: "digigo"`) |
| **Licentie** | CC BY 4.0 voor de tekst |
| **Redactie** | Siham El Yamani (VNG) |

## Mapstructuur

```
docs/
├── index.html                  ← publicatie-overzicht
├── media/                      ← afbeeldingen gedeeld tussen publicaties, versies en talen
└── toolkit/
    ├── index.html              ← stuurt door naar de nieuwste versie
    └── v1/                     ← versie 1 (latere versies: v2/, v3/, …)
        ├── index.html          ← Nederlandse versie
        ├── js/
        │   ├── config.js       ← Nederlandse ReSpec-configuratie
        │   └── biblio.js       ← gedeelde bronnenlijst
        ├── css/toolkit-geobim.css
        ├── hoofdstukken/       ← Nederlandse hoofdstukken en bijlagen (abstract.md, ch*.md)
        └── en/
            ├── index.html      ← Engelse versie
            ├── js/config.js    ← Engelse ReSpec-configuratie
            └── abstract.md, ch*.md, annex-*.md
```

Werkdocumenten staan niet in de publicatiemap. Alles onder `docs/` wordt online gepubliceerd; `_archive/` in de repository-root is daarvan uitgesloten.

## Afspraken over bestandsnamen

1. **Hoofdstukken**: `chNN-onderwerp.md` — twee cijfers, kleine letters, koppeltekens, geen spaties, geen accenten.
2. **Bijlagen**: `bijlage-x-onderwerp.md` (NL) en `annex-x-subject.md` (EN).
3. **Afbeeldingen**: in de gedeelde map `docs/media/`, kleine letters, koppeltekens (`loopafstand.png`). Verwijs relatief vanaf de publicatiepagina (`v1/index.html`), ook vanuit `hoofdstukken/`: `../../media/naam.png` (NL) en `../../../media/naam.png` (EN).
4. **Eén `#`-kop per bestand.** Die wordt de hoofdstuktitel. Geef hem een vast anker: `# Titel {#vast-anker}`.
5. **Ankers zijn in beide talen gelijk.** `#motivatielaag` bestaat in de NL- én de EN-versie, zodat verwijzingen `[[[#motivatielaag]]]` in beide werken.
6. **Geen handmatige inhoudsopgave** in een hoofdstuk. ReSpec maakt die zelf.
7. **Bronnen** voeg je één keer toe in `js/biblio.js` en noem je in de tekst als `[[SLEUTEL]]`.

## Een hoofdstuk toevoegen

1. Maak `chNN-onderwerp.md` met één `#`-kop en een anker.
2. Zet in `index.html` op de juiste plek:
   `<section data-include-format="markdown" data-include="chNN-onderwerp.md"></section>`
3. Voeg de vertaling toe aan `en/` en neem die op in `en/index.html`.
4. Bekijk het resultaat lokaal (VS Code → *Go Live*) **voordat** je commit.

Een hoofdstuk dat nog niet af is, laat je uit `index.html`. Het bestand mag gewoon in de map blijven staan.

## Status wijzigen

In `js/config.js` (en `en/js/config.js`):

| Onze status | `specStatus` |
|---|---|
| Werk in uitvoering | `DRAFT` |
| Gedeeld (ter review) | `IR` of `PR` |
| Definitief | `DEF` |

Bij een formele versie ook `publishDate` bijwerken en, zodra er een eerdere versie is, `previousPublishDate` en `previousMaturity` invullen. Zet bij elke release een **tag** in GitHub.

## Vertaalstatus Engelse versie

Na de herindeling moet de redactie de Engelse index en hoofdstukken opnieuw naast de Nederlandse leggen. Controleer vóór publicatie dat ieder opgenomen hoofdstuk in beide talen aanwezig is en inhoudelijk overeenkomt. Bij verschil is de Nederlandse versie leidend.

## English

The English edition has its own index and localized ReSpec configuration. The bibliography and media are shared. Translation alignment with the reorganized Dutch edition still needs editorial review; do not assume the two indexes contain matching material.

## Samenwerkingsafspraken

1. Werk lokaal (GitHub Desktop + VS Code), niet in de webinterface.
2. Pull voordat je begint.
3. Commit per afgeronde paragraaf, met een bericht dat zegt wát je bijwerkte.
4. Commit nooit zonder lokaal gerenderd te hebben.
5. Structuurwijzigingen (hernummeren, hoofdstukken verplaatsen) via de redactie.
6. Vragen en fouten worden een issue, geen mail.
