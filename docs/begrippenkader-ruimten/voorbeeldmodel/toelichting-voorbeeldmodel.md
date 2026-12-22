# Voorbeeldmodel: een huis met alle ruimten uit het begrippenkader

Dit is een klein IFC-model van een bungalow met een zadeldak. Het laat zien hoe de begrippen uit het [begrippenkader ruimten](../v1/) en het [conceptueel informatiemodel](../informatiemodel/toelichting-informatiemodel.md) in IFC kunnen worden vastgelegd, met de Netto, Bruto en Tarra Inhoud als geometrie. Het is een voorbeeld en een voorstel, geen vastgestelde afspraak.

Status: concept, december 2026.

## Bestanden

| Bestand | Inhoud |
| --- | --- |
| [voorbeeldhuis.ifc](voorbeeldhuis.ifc) | Het model, IFC 4.3 (`IFC4X3_ADD2`) |
| [voorbeeldhuis_ifc4.ifc](voorbeeldhuis_ifc4.ifc) | Hetzelfde model in IFC4, voor tools die IFC 4.3 nog niet lezen (bijvoorbeeld BlenderBIM in Blender 3.4). Eén verschil: een constructieruimtedeel of elementruimtedeel is hier met `IfcRelNests` deel van zijn constructieruimte of elementruimte, in plaats van met `IfcRelAggregates`, omdat BlenderBIM 3.4 geen aggregatie tussen zones aankan |
| [maak_voorbeeldhuis.py](maak_voorbeeldhuis.py) | Script dat het model, de tekening en de inhoudentabel maakt (IfcOpenShell 0.7) |
| [inhouden.md](inhouden.md) | De berekende inhouden per ruimte, voor het gebouw en per constructieruimte |
| [voorbeeldhuis_plattegrond.svg](voorbeeldhuis_plattegrond.svg) en `.png` | Twee plattegronden en een doorsnede |

Het model is te openen in elke IFC-viewer, zoals Bonsai (Blender), BIMvision, Solibri of de IfcOpenShell-viewer. In de meeste viewers zijn ruimten (IfcSpace) en zones (IfcSpatialZone) standaard verborgen; zet die aan om ze te zien. Opnieuw maken: `python maak_voorbeeldhuis.py`.

## Het huis

Een bungalow van 8 × 6 m buitenwerks:

- een **zadeldak** van 30° met de nok in de lengterichting, twee dakvlakken van 25 cm dik; de goot ligt op 2,60 m en de buitenkant van de nok op 5,20 m;
- geen zolder: de ruimten lopen door tot de onderkant van het dak;
- vier ruimten: woonkamer, slaapkamer, hal en berging, en een terras;
- spouwmuren van 34 cm: buitenblad 10 cm, spouw 4 cm, isolatie 10 cm, binnenblad 10 cm; de kopgevels lopen door tot onder het dak;
- drie niet-dragende binnenwanden van 10 cm (A, B en C);
- een begane-grondvloer van 20 cm boven een kruipruimte;
- zeven openingen: een voordeur, drie ramen en drie binnendeuren.

<figure id="fig-voorbeeldhuis">
  <img src="voorbeeldhuis_plattegrond.png" alt="Plattegronden en doorsnede van het voorbeeldhuis met Netto, Tarra en Bruto Inhoud" width="900">
  <figcaption>Boven: de ruimten met hun constructieruimtedelen, en de elementruimtedelen met de leefzone. Onder: doorsnede A-A met de Netto Inhoud, de Tarra Inhoud (gearceerd) en de Bruto Inhoud van de woonkamer en de slaapkamer, en de Bruto Inhoud van het gebouw tot de buitenkant van het dak</figcaption>
</figure>

## Bepalingen als geometrie

Volgens het informatiemodel heeft één ruimtelijk gebied per bepalingsmethode een eigen geometrie (RuimtelijkeBepaling). In IFC is dat een eigen `IfcShapeRepresentation` per bepalingsmethode, in een eigen subcontext: `ContextIdentifier` = Body, `TargetView` = USERDEFINED en `UserDefinedTargetView` = de bepalingsmethode (*Netto Inhoud*, *Bruto Inhoud* of *Tarra Inhoud*). De bouwelementen zelf hebben een gewone Body-representatie (MODEL_VIEW). Elke `IfcSpace` heeft die ook, als eerste representatie: de Netto Inhoud, of de Bruto Inhoud als de ruimte alleen bruto is vastgelegd (berging). Zo tonen gewone viewers de ruimten.

Niet elk object heeft elke bepaling als geometrie. De inhouden staan wel altijd in de hoeveelheden.

| Object | Netto Inhoud | Bruto Inhoud | Tarra Inhoud |
| --- | :---: | :---: | :---: |
| Woonkamer | ✓ | ✓ | ✓ |
| Slaapkamer | ✓ | ✓ | |
| Hal | ✓ | | |
| Berging | | ✓ | |
| Terras | ✓ | | |
| Verblijfsgebied (woonkamer en slaapkamer) | ✓ | ✓ | |
| Gebruiksfunctie (woonfunctie) | | ✓ | |
| Gebouw | | ✓ | ✓ |
| Leefzone | ✓ | | |
| Constructieruimten, -delen, elementruimten en -delen | | ✓ | |

- **Netto Inhoud ruimte**: tussen de begrenzende constructies, van de vloer tot de onderkant van het dak.
- **Bruto Inhoud ruimte**: de netto inhoud plus de constructieruimtedelen die bij de ruimte horen, van de onderkant van de vloer tot de buitenkant van het dak.
- **Tarra Inhoud ruimte**: de constructieruimtedelen die bij de ruimte horen, dus Bruto min Netto. Bij de woonkamer horen ook het stuk dak voorbij de nok en de helft van tussenwand A.
- **Bruto Inhoud gebouw**: van de onderkant van de vloer tot de **buitenkant van het dak**, en loopt dus mee met de dakhelling. **Tarra Inhoud gebouw**: alle constructieruimten samen.
- **Netto Inhoud constructieruimte**: zonder openingen. **Bruto Inhoud**: met openingen; dat is de geometrie van de constructieruimte.

## Van begrip naar IFC

Elk object verwijst met een `IfcClassificationReference` naar zijn begrip in het begrippenkader (classificatie *Begrippenkader ruimten*, met de URI van het begrip als `Location`).

| Begrip | In het model | IFC |
| --- | --- | --- |
| Ruimtelijk gebied, Ruimte, Ingenomen ruimte, Onbezette ruimte, Gebied | Abstract: komen niet zelf voor | – |
| Verblijfsruimte | Woonkamer, Slaapkamer | `IfcSpace`, `PredefinedType` INTERNAL, `ObjectType` = Bbl-rol, `LongName` = ruimtesoort |
| Verkeersruimte | Hal | idem |
| Functieruimte | Berging | idem |
| Buitenruimte | Terras | `IfcSpace`, `PredefinedType` EXTERNAL |
| Uitwendige constructieruimte | 4 gevels, vloer, 2 dakvlakken | `IfcSpatialZone`, `PredefinedType` USERDEFINED, `ObjectType` = begrip |
| Inwendige constructieruimte | Tussenwand A, B, C | idem |
| Constructieruimtedeel | Per constructieruimte één deel per ruimte | idem |
| Elementruimte | Buitenblad, isolatie en binnenblad van de 4 gevels | idem |
| Elementruimtedeel | Per elementruimte één deel per ruimte | idem |
| Leefzone | In woonkamer en slaapkamer | `IfcSpatialZone` met twee volumes |
| Verblijfsgebied | Woonkamer en slaapkamer met de leefzone en de delen van tussenwand A | `IfcZone` (wat erbij hoort) en `IfcSpatialZone` (de vorm) |
| Gebruiksfunctie | Woonfunctie | `IfcZone` (wat erbij hoort) en `IfcSpatialZone` (de vorm); gebruiksfunctiesoort in `Pset_Begrippenkader` |
| Gebruiksgebied, Functiegebied | | `IfcZone` |
| Brandcompartiment | Het hele huis | `IfcZone` |
| Eigendoms- & gebruikseenheid | Woning, met het terras | `IfcZone` |
| Gebouw | Voorbeeldhuis | `IfcBuilding`, met Bruto en Tarra Inhoud als geometrie |
| Bouwwerkperceel, Kadastraal perceel | Perceel | `IfcSite` met `Pset_LandRegistration` |

De constructieonderdelen zelf zijn gewone bouwelementen: `IfcWall` (SOLIDWALL of PARTITIONING) en `IfcSlab` (FLOOR of ROOF), met de lagen van de spouwmuur als `IfcBuildingElementPart` en de openingen als `IfcOpeningElement`. Deze dingen zijn geen begrip in het begrippenkader; de ruimte die ze innemen wel.

**Verblijfsgebied en gebruiksfunctie.** Een gebied heeft twee kanten: wat erbij hoort (*bestaatUit*, *omvatDeel*) en welke vorm het heeft. Een `IfcZone` kan ruimten en zones groeperen, maar heeft geen vorm. Een `IfcSpatialZone` heeft wel een vorm, maar kan geen ruimten bevatten. Daarom zijn het verblijfsgebied en de woonfunctie hier allebei: een `IfcZone` die de onderdelen groepeert, met daarin een `IfcSpatialZone` met dezelfde naam die de vorm per bepalingsmethode draagt.

## Relaties

| Relatie (informatiemodel) | IFC |
| --- | --- |
| Constructieruimte *wordtIngenomenDoor* constructieonderdeel | `IfcRelAssignsToProduct`: de constructieruimte is toegewezen aan de wand, vloer of het dakvlak |
| Elementruimte *wordtIngenomenDoor* element | `IfcRelAssignsToProduct` naar het `IfcBuildingElementPart` |
| Constructieruimtedeel en Elementruimte *isDeelVan* Constructieruimte | `IfcRelAggregates` |
| Elementruimtedeel *isDeelVan* Elementruimte | `IfcRelAggregates` |
| Elementruimtedeel *isDeelVan* Constructieruimtedeel | `IfcRelReferencedInSpatialStructure` |
| Constructieruimtedeel en Elementruimtedeel *hoortBij* onbezette ruimte | `IfcRelReferencedInSpatialStructure` met de `IfcSpace` als structuur |
| Onbezette ruimte *wordtBegrensdDoor* (Ruimtebegrenzing) | `IfcRelSpaceBoundary`, PHYSICAL, met INTERNAL of EXTERNAL voor inwendig of uitwendig |
| Gebied *bestaatUit*, *omvatDeel*, *ligtIn* | `IfcRelAssignsToGroup`: de zone groepeert ruimten, constructieruimte(del)en, de vorm van het gebied of andere zones |

Twee voorbeelden van gebieden met constructieruimte:

- Het **verblijfsgebied** bestaat uit de woonkamer, de slaapkamer en de leefzone, en omvat de twee constructieruimtedelen van tussenwand A die bij de woonkamer en de slaapkamer horen (*omvatDeel*).
- Het **brandcompartiment** omvat alle ruimten en alle constructieruimten als geheel (*omvatGeheel*).

De zones zijn genest: het verblijfsgebied en het functiegebied liggen in het gebruiksgebied, dat met de hal in de woonfunctie ligt. De woning (eigendoms- & gebruikseenheid) bestaat uit de woonfunctie en het terras.

## Inhouden en controle

De inhouden staan als hoeveelheden bij de objecten: `Qto_SpaceBaseQuantities` en `Qto_BuildingBaseQuantities` waar IFC die kent, en `Qto_Begrippenkader` (NetVolume, GrossVolume, TarraVolume) voor de rest.

| Ruimte | Bbl-rol | Netto Inhoud (m³) | Tarra Inhoud (m³) | Bruto Inhoud (m³) |
| --- | --- | ---: | ---: | ---: |
| Woonkamer | Verblijfsruimte | 87,695 | 31,436 | 119,131 |
| Slaapkamer | Verblijfsruimte | 28,825 | 12,746 | 41,571 |
| Hal | Verkeersruimte | 15,488 | 5,775 | 21,262 |
| Berging | Functieruimte | 13,472 | 8,246 | 21,718 |
| **Gebouw** | | 145,479 | 58,203 | **203,682** |

De inhouden per constructieruimte staan in [inhouden.md](inhouden.md). Het script rekent de inhouden exact uit en controleert de afleidingsregels uit het informatiemodel:

| Regel | Controle |
| --- | --- |
| R2 | Bruto Inhoud ruimte = Netto Inhoud ruimte + Σ Bruto Inhoud constructieruimtedelen van die ruimte |
| R3 | Netto Inhoud constructieruimte = Bruto Inhoud − openingen |
| R4 | Σ Bruto Inhoud constructieruimtedelen = Bruto Inhoud constructieruimte |
| R6 | Σ Netto Inhoud elementruimten = Netto Inhoud constructieruimte − holten (de spouw) |
| R7 | Σ Bruto Inhoud ruimten = Bruto Inhoud gebouw, tot de buitenkant van het dak |
| R10 | Σ elementruimtedelen = de elementruimte |
| Tarra | Tarra Inhoud gebouw = Bruto Inhoud gebouw − Σ Netto Inhoud ruimten |

Alle regels kloppen. Het bestand is gevalideerd tegen het schema IFC4X3_ADD2, en de IFC4-variant tegen IFC4, met IfcOpenShell (geen meldingen; de EXPRESS-regels zijn niet gecontroleerd). Van alle representaties per bepalingsmethode is de inhoud ook met de geometrie-engine van IfcOpenShell bepaald. Die is gelijk aan de berekende hoeveelheid, en voor de bouwelementen (met de openingen eruit) gelijk aan de Netto Inhoud van hun constructieruimte.

## Keuzes en beperkingen

- **Ingenomen ruimte als IfcSpatialZone.** IFC kent geen klasse voor de ruimte die een bouwdeel inneemt; daar is de geometrie van het element zelf de *occupied space*. Om constructieruimten, delen en elementruimten als eigen object te laten zien, zijn ze hier vastgelegd als `IfcSpatialZone` met `ObjectType` gelijk aan het begrip. Dat is een voorstel. In een gewone ILS-uitwisseling kunnen ze ook worden afgeleid uit de body-geometrie van de elementen en `IfcRelSpaceBoundary` (2nd level).
- **Een representatie per bepalingsmethode.** IFC heeft geen vaste plek voor de bepalingsmethode van een geometrie. Hier is dat de `UserDefinedTargetView` van de subcontext. Een viewer die alleen naar *Body* kijkt, toont alle bepalingen over elkaar heen.
- **Hoeveelheden.** De standaard-hoeveelhedensets kennen geen Tarra Inhoud, en die van `IfcSpatialZone` geen inhoud. Daarom staan die in de eigen set `Qto_Begrippenkader`.
- **B-rep.** Door het schuine dak zijn alle volumes exacte veelvlakken (`IfcFacetedBrep`) in plaats van extrusies. De muren lopen door tot de onderkant van het dak; de kopgevels hebben een punt.
- **Bbl-rol en ruimtesoort.** De Bbl-rol staat in `ObjectType`, de ruimtesoort in `LongName`, zoals in de RBS en de ILS ruimten. De gebiedsoort staat in `ObjectType` van de `IfcZone`.
- **Verstekte gevels.** De gevels en hun lagen lopen in de hoeken in verstek door. Zo valt elk deel van een hoek in één ruimte en telt niets dubbel.
- **Niet gemodelleerd:**
  - een zolder of vliering;
  - een dakoverstek;
  - de kanalen van een kanaalplaatvloer (de vloer is één plaat);
  - de vulling van de openingen (deuren en ramen als `IfcDoor` en `IfcWindow`);
  - de geometrie van de ruimtebegrenzingen;
  - incidentele constructieruimte (zoals een zwevend plafond), niet vrije ruimte en installaties.
- **Perceel.** Het kadastrale perceel is een fictieve aanduiding (`VOORBEELD-A-1234`).
