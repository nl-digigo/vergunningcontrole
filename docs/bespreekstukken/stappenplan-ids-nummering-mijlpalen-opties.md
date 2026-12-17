# Stappenplan: IDS-nummering, mijlpaalsets en keuzeopties per check

*Bespreekstuk voor Peter, Sihma en Gerlof. Versie 17 december 2026. Status: concept, nog niets doorgevoerd.*

## Waarom dit stuk

Drie wensen raken dezelfde bestanden. Daarom willen we ze in één keer goed opzetten:

1. **Nieuwe IDS-nummering.** De nummers 9.00–9.18 worden vervangen door een themaletter plus volgnummer: A Administratief, L Locatie, G Gebouw en bouwlaag, F Gebruik, R Ruimten, Z Gebieden, B Brandveiligheid, E Fysieke elementen. De volledige omzetting staat in [code/ids/nummering.csv](../../code/ids/nummering.csv).
2. **Een set IDS-bestanden per mijlpaal** (M1 Vooroverleg, M2 Aanvraag OPA, M3 Aanvraag TBA). Op de website moet duidelijk zijn:
   - wat je in welke fase levert;
   - dat wat eerder verplicht was later verplicht blijft;
   - wanneer iets van optioneel naar verplicht gaat.
3. **Keuzeopties voor de uitgewerkte checks.** De IDS staat vaak meerdere oplossingen toe, bijvoorbeeld een gebruiksfunctie als IfcZone, IfcSpatialZone of IfcSpace. De regelinterpretatie (Layer 2 in de Rule Specification Guide) kiest nu stilzwijgend één optie. Gerlof moet per check kunnen vastleggen welke optie(s) de check gebruikt.

## Huidige situatie

- **Verplicht en optioneel per check** staat in de minimum requirement sets (MR-sets) in [Annex A.5 van de Rule Specification Guide](../toolkit/v1/hoofdstukken/BM13-Rule-Specification-Guide.md#a5-standard-minimum-requirement-sets):
  - MR-BASE (elke regel, met georeferentie);
  - MR-CORE (checks binnen het gebouw);
  - MR-R01 … MR-R17, met per eis MUST, SHOULD of MAY.

  De pseudocode gebruikt ze via F00 `CHECK_MINIMUM_REQUIREMENTS(model, "MR-Rnn")`. In `code/` komen ze nog niet voor.
- **De mijlpalenmatrix** in de ILS ([05-tabel-met-vereisten](../ils-omgevingsvergunning/v1/hoofdstukken/05-tabel-met-vereisten.md#mijlpalenmatrix), [specificaties_checks.csv](../ils-omgevingsvergunning/v1/data/specificaties_checks.csv)) is afgeleid uit "gekoppeld aan een check", niet uit MUST/SHOULD. Voorbeeld: 9.12a is "verplicht" bij M2, maar voor check #1 alleen SHOULD.
- **Twee verschillende M1-lijsten:**

  | Bron | M1-lijst |
  |---|---|
  | ILS hoofdstuk 4/5 | 9, 9.01a, 9.01b, 9.02, 9.03a, 9.03b, 9.04, 9.05a, 9.05b, 9.06a, 9.06b, 9.08 |
  | Guide §1.4 | 9.01a–e, 9.02, 9.03, 9.04, 9.05a, 9.06a, 9.08 |

- **Geen mijlpaalverschillen per eigenschap.** De IDS-bestanden kennen geen verschillen per mijlpaal op facetniveau. S12/S13 (ThermalTransmittance, FireRating verplicht bij M3) zijn alleen voorstellen. `bm13-supplement.ids` wordt in de Guide beschreven, maar staat niet in de repository.
- **Keuzes die de IDS nu biedt:**

  | Soort | Waar (oud nr) | Opties |
  |---|---|---|
  | Entiteit | 9.03b, 9.04, 9.05b, 9.06b, 9.07–9.09, 9.10a–f, 9.11 | IfcZone / IfcSpatialZone / IfcSpace |
  | Entiteit | 9.12a–d (ruimten) | IfcSpace / IfcZone |
  | Entiteit | 9.13 Buitenruimte | IfcExternalSpatialElement / IfcZone / IfcSpace |
  | Entiteit | 9.16a–d, 9.17 | IfcZone / IfcSpatialZone |
  | Entiteit | 9.01a Georeferentie | IfcMapConversion / IfcMapConversionScaled |
  | Entiteit | 9.01c Projectadres | IfcSite / IfcBuilding |
  | Propertyset | 9.11, 9.13 (IsExternal, PubliclyAccessible, HandicapAccessible) | Pset_SpaceCommon / Pset_ZoneCommon |
  | Waarde | 9.01b Coördinatenstelsel | EPSG:7415 / EPSG:28992 |
  | Waarde | 9.02 ProjectType | 5 waarden |
  | Waarde | Description van inhouden | bepalingsmethoden (bijv. "Bruto Inhoud") |

## Uitgangspunt

**Eén bron, de rest wordt gegenereerd.** Verplicht/optioneel, mijlpalen en gekozen opties worden op één plek met de hand bijgehouden. Een script maakt daar de IDS-sets, de tabellen in de documentatie, de parameters van de regels en de websitepagina van. Zo kunnen ILS, Guide, pseudocode en code niet meer uit elkaar lopen.

## Stap 0: besluiten (bespreken)

| # | Vraag | Voorstel | Besluit |
|---|---|---|---|
| 0.1 | Wat is leidend voor verplicht/optioneel? | De MR-sets uit Annex A.5 van de Guide | |
| 0.2 | Welke M1-lijst? | De ILS-lijst, met adressen (9.01c–e) als optioneel | |
| 0.3 | S12/S13 opnemen als eis op eigenschapsniveau bij M3? | Ja | |
| 0.4 | Brandveiligheid (B) onder Gebieden (Z) brengen? | Nee, B apart houden | |
| 0.5 | Volgorde | Eerst hernummeren, dan mijlpalen en opties | |
| 0.6 | Waar legt Gerlof zijn keuze per check vast? | In het bronbestand `eisen.csv` (stap 1); het script zet dit door naar `4a-parameters.ttl` | |
| 0.7 | Standaard bij geen keuze | `alle`: de check accepteert elk alternatief dat de IDS toestaat | |

## Stap 1: bronbestanden (handwerk, de enige plek)

| Bestand | Status | Inhoud |
|---|---|---|
| [code/ids/nummering.csv](../../code/ids/nummering.csv) | bestaat | Oud ↔ nieuw nummer en bestandsnaam |
| `code/ids/eisen.csv` | nieuw | Per regel: check (#1–#17), MR-set, eis-ID (M01…), IDS-nummer, facet, niveau (MUST/SHOULD/MAY), bron, `gekozen_optie`, `toelichting_keuze` |
| `code/ids/mijlpalen.csv` | nieuw | Per check de mijlpalen, en per mijlpaal indicatief of formeel |

`eisen.csv` wordt eenmalig gevuld vanuit Annex A.5. Daarna is het andersom: Annex A.5 wordt uit `eisen.csv` gegenereerd.

**Zo wordt de status per mijlpaal afgeleid:** een eigenschap is verplicht bij Mn als minstens één check die bij Mn draait haar als MUST heeft. Omdat checks blijven draaien in latere mijlpalen, is dit cumulatief: wat bij M1 verplicht is, blijft verplicht bij M2 en M3. Het script controleert dit ook.

## Stap 2: hernummeren (aparte branch, één commit)

| Wat | Bestanden |
|---|---|
| IDS hernoemen (`git mv`), plus `name`/`title` met "(voorheen 9.xx)" | 47 bestanden in [code/ids/](../../code/ids/) en [gereserveerd/](../ils-omgevingsvergunning/v1/gereserveerd/) |
| Gecombineerde IDS | [mapping-rir/BM13_ILS_RIR_gecombineerd.ids](../ils-omgevingsvergunning/v1/mapping-rir/BM13_ILS_RIR_gecombineerd.ids) |
| ILS-hoofdstukken (NL en EN) | 00, 04, 05, 06, 07, 08, 08a, 09, 10, 12, 13, 14, 16, plus README en CHANGELOG in [docs/ils-omgevingsvergunning/v1/](../ils-omgevingsvergunning/v1/) |
| ILS-data | [data/specificaties_checks.csv](../ils-omgevingsvergunning/v1/data/specificaties_checks.csv) |
| ILS-specificaties | [01-specificaties.md](../ils-omgevingsvergunning-specificaties/v1/hoofdstukken/01-specificaties.md), plus de EN-versie |
| Toolkit | [BM13-Rule-Specification-Guide.md](../toolkit/v1/hoofdstukken/BM13-Rule-Specification-Guide.md) (± 214 verwijzingen), [ch08-pseudocode-en-functies.md](../toolkit/v1/hoofdstukken/ch08-pseudocode-en-functies.md), bijlage A (NL en EN), CHANGELOG |
| Workflow | 18 bestanden [code/workflow/vng_workflow_embedded-*.ttl](../../code/workflow/); `wf:idsFile` gaat naar de nieuwe namen, en 3 dode verwijzingen worden gerepareerd |
| bSDD | Nieuwe versie `omgevingswet-ruimten-0.5.0.json` met nieuwe ReferenceCodes (oude code in de definitie). 0.3.0 (gepubliceerd) en 0.4.0 blijven ongewijzigd |
| Afstemming ruimten | Hoofdstukken 01, 03, 05, 06 en de kennisgraaf in [docs/afstemming-ruimten/v1/](../afstemming-ruimten/v1/) |
| **Niet aanpassen** | `_archive/`, bSDD 0.3.0/0.4.0, het voorbeeldmodel (volgt bij de volgende export), testdata in GenerateTestData |

Na afloop zoekt een script naar oude nummers (`9.xx`, `ILS-9`). Alleen "voorheen"-vermeldingen mogen overblijven.

## Stap 3: generator `code/tools/ids_build.py`

Het script leest de IDS-bestanden en de drie CSV's, en maakt:

| Uitvoer | Doel |
|---|---|
| `code/ids/M1/`, `M2/`, `M3/` | IDS-set per mijlpaal; facetten `required` of `optional` volgens `eisen.csv` |
| `A.03-Aanwezigheid-M1/M2/M3.ids` | Controle dat de basisobjecten aanwezig zijn, per mijlpaal |
| `code/ids/opties.csv` | Per IDS en facet de toegestane alternatieven, automatisch uit de IDS gehaald |
| `docs/ils-omgevingsvergunning/v1/data/mijlpalen.json` | Gegevens voor de websitepagina |
| MR-tabellen in Annex A.5 en Layer 2 | Ingevoegd tussen markeringen `<!-- gen:start … -->` / `<!-- gen:end -->`; de handtekst eromheen blijft staan |
| `code/regels/BM13-Rnn/4a-parameters.ttl` | Een gegenereerd blok met `bm13:minimumRequirementSet` en per eis `bm13:allowedEntity` / `bm13:allowedPset` |

Het script controleert:
- **Cumulatief:** verplicht bij Mn betekent verplicht bij Mn+1.
- **Geldige keuze:** `gekozen_optie` staat in `opties.csv`, dus de IDS staat haar toe.
- **Bestaande verwijzingen:** elk IDS-nummer in `eisen.csv` bestaat.
- **XSD:** alle IDS-bestanden valideren tegen het IDS 1.0-schema.

## Stap 4: regelinterpretatie en pseudocode (toolkit)

| Bestand | Wijziging |
|---|---|
| [BM13-Rule-Specification-Guide.md](../toolkit/v1/hoofdstukken/BM13-Rule-Specification-Guide.md) | Layer 2 van elke check krijgt de kolommen **"IDS staat toe"** en **"Gekozen"**. Annex A.5 wordt gegenereerd. De M1-lijst in §1.4 wordt gelijkgetrokken met besluit 0.2. Na besluit 0.3 worden S12/S13 echte eisen |
| [ch08-pseudocode-en-functies.md](../toolkit/v1/hoofdstukken/ch08-pseudocode-en-functies.md) | F00 krijgt de mijlpaal als argument: `CHECK_MINIMUM_REQUIREMENTS(model, "MR-R01", milestone)`. Zoekfuncties gebruiken de gekozen opties in plaats van vaste klassen, bijv. `FIND_ZONES(model, "Gebruiksfunctie", allowed = PARAM.M04.entities)` |
| `bm13-supplement.ids` | Aanmaken (S01–S15); wordt nu wel beschreven maar ontbreekt |
| [regels-omgevingsvergunning 06-regels / 07-workflowkoppeling](../regels-omgevingsvergunning/v1/hoofdstukken/06-regels.md) | Verwijzen naar de parameters en de mijlpaalsets |

**Voorbeeld voor Gerlof** (check #1, eis M04 Gebruiksfunctie):

| Eis | IDS | IDS staat toe | Gekozen | Toelichting |
|---|---|---|---|---|
| M04 | F.02 Gebruiksfunctie | IfcZone / IfcSpatialZone / IfcSpace, ObjectType = Gebruiksfunctie | `alle` | Check zoekt in alle drie |
| M03 | L.01 Georeferentie | IfcMapConversion / IfcMapConversionScaled | `alle` | Scale wordt meegenomen als aanwezig |

## Stap 5: code/regels

- **BM13-R01 en R02:** het gegenereerde blok toevoegen aan `4a-parameters.ttl`.
- **BM13-R03 t/m R17:** een `4a-parameters.ttl` met alleen het gegenereerde blok. 4b–4d volgen als die checks verder worden uitgewerkt.
- **[code/regels/README.md](../../code/regels/README.md):** uitleggen welke delen gegenereerd zijn en welke handwerk.

## Stap 6: website

| Onderdeel | Wijziging |
|---|---|
| ILS 04-mijlpalen en 05-tabel-met-vereisten (NL en EN) | De mijlpalenmatrix wordt gegenereerd, met badges *verplicht*, *nieuw verplicht*, *blijft verplicht*, *optioneel → verplicht*, plus downloadlinks per mijlpaalset |
| Nieuwe pagina "Wat lever ik wanneer?" | Keuze M1/M2/M3; filter per check; per eis de opties met de gekozen optie gemarkeerd; links naar IDS, pseudocode en "Toon IDS-XML" |
| [docs/huisstijl/tabellen.js](../huisstijl/tabellen.js) | Badges voor de nieuwe statussen en opties |
| [docs/publicaties.json](../publicaties.json) | De nieuwe pagina opnemen |

## Stap 7: valideren en opleveren

1. Het script draaien; alle controles moeten slagen.
2. De sets testen tegen het voorbeeldmodel BM13. Bekende afwijkingen: de typfout "Kadestraal Preceel" en bouwlaaginhoud zonder ObjectType.
3. De websites controleren op dode links.
4. Per stap een commit op een aparte branch, en een pull request naar `development`.

## Later aanvullen: wie doet wat

| Je wilt… | Dan pas je aan… | Het script doet de rest |
|---|---|---|
| een nieuwe IDS toevoegen | Het `.ids`-bestand (`<thema>.<nr>-<Code>.ids`) en een regel in `nummering.csv` | Opnemen in opties, aanwezigheids-IDS en website |
| een eis toevoegen aan een check | Een regel in `eisen.csv` | MR-tabel, mijlpaalsets en 4a bijwerken |
| SHOULD → MUST | Het niveau in `eisen.csv` | Website toont "optioneel → verplicht" vanaf de eerste mijlpaal waarin die check draait |
| een optie kiezen | `gekozen_optie` in `eisen.csv` | Controleren tegen de IDS en `bm13:allowedEntity` in 4a zetten |
| een nieuwe check toevoegen (#18) | `mijlpalen.csv`, `eisen.csv` en een map `code/regels/BM13-R18/` | MR-blok, parameters en websiteregels |
| een optie uit de IDS schrappen | Het `.ids`-bestand | Foutmelding als een check die optie nog gebruikt |

## Te bespreken

1. Besluiten 0.1 t/m 0.7.
2. Wie beheert `eisen.csv`? Voorstel: Gerlof voor niveau en gekozen optie, de ILS-beheerder voor de IDS-bestanden.
3. Wanneer gaat de nieuwe nummering in, en hoe communiceren we die naar softwareleveranciers? Denk aan de bSDD 0.5.0-publicatie en de "voorheen"-vermelding.
