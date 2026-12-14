# Bijdragen aan het Begrippenkader ruimten

Werkafspraken voor het toevoegen en wijzigen van begrippen. De begrippen staan in [`hoofdstukken/02-begrippen.md`](hoofdstukken/02-begrippen.md), de toelichting in [`hoofdstukken/03-toelichting.md`](hoofdstukken/03-toelichting.md). Afbeeldingen staan in de gedeelde map [`docs/media/`](../../media/); verwijs ernaar met `../../media/<bestand>.png`.

## Bijdragen

Nieuwe begrippen en wijzigingen worden bij voorkeur via een pull request toegevoegd.

Een pull request bevat minimaal:

* de voorgestelde wijziging;
* de reden voor de wijziging;
* de definitie;
* de bron;
* de relevante relaties met andere begrippen;
* eventuele gevolgen voor bestaande begrippen of controles.

## Bestand voor een begrip

Ieder begrip wordt volgens een vast sjabloon beschreven.

Bijvoorbeeld:

```markdown
# <Voorkeursterm>

## Identificatie

- **ID:** `<unieke identifier>`
- **Voorkeursterm:** `<term>`
- **Taal:** nl
- **Status:** concept

## Definitie

<Definitie van het begrip.>

## Toelichting

<Nadere toelichting op de betekenis en het gebruik van het begrip.>

## Alternatieve termen

- <alternatieve term>
- <alternatieve term>

## Bovenliggend begrip

- <bovenliggend begrip>

## Gerelateerde begrippen

- <gerelateerd begrip>
- <gerelateerd begrip>

## Bron

- <bron>
- <URL naar bron indien beschikbaar>

## Voorbeeld

<Voorbeeld van een toepassing van het begrip in een gebouwmodel of vergunningcontrole.>

## Opmerking

<Eventuele aanvullende informatie.>
```

## Versiebeheer

Wijzigingen in begrippen worden via Git beheerd.

Een wijziging kan bijvoorbeeld betrekking hebben op:

* toevoeging van een nieuw begrip;
* wijziging van een definitie;
* toevoeging of wijziging van een bron;
* toevoeging van een alternatieve term;
* wijziging van een relatie tussen begrippen;
* vervallen van een begrip.

Bij inhoudelijke wijzigingen wordt in de commit of pull request beschreven:

1. wat er is gewijzigd;
2. waarom de wijziging nodig is;
3. welke bron de wijziging ondersteunt;
4. welke andere begrippen mogelijk door de wijziging worden geraakt.
