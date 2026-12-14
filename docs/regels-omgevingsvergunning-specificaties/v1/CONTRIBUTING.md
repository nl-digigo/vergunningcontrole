# Bijdragen aan Machineleesbare regels Omgevingsvergunning – specificaties

1. **Issue eerst.** Beschrijf de gewenste wijziging in een issue van deze repository.
2. **Wijzig in de juiste versie.** Werk in `docs/regels-omgevingsvergunning-specificaties/v1/` zolang v1 de werkversie is. Een vastgestelde versie wordt niet meer gewijzigd: maak dan een nieuwe map `v2/` (kopie van `v1/`) en pas `docs/regels-omgevingsvergunning-specificaties/index.html` en `docs/index.html` aan.
3. **NL is leidend.** Werk eerst de Nederlandse tekst bij en daarna de Engelse versie in `en/`.
4. **Changelog.** Noteer elke inhoudelijke wijziging in [CHANGELOG.md](CHANGELOG.md).

## Specifiek voor dit document

- **Bron:** de SPARQL- en SHACL-bestanden staan in [`code/sparql/`](../../../code/sparql/) en [`code/shacl/`](../../../code/shacl/). Pas bij een wijziging eerst het bestand aan en daarna de beschrijving hier.
- **Bestandsnaam = sleutel.** De workflows van het VNG Portaal verwijzen naar de bestandsnamen; wijzig een bestandsnaam niet.
- Controleer de syntaxis met `python ../../regels-omgevingsvergunning/v1/tools/controleer-syntax.py` (vanuit deze map).
