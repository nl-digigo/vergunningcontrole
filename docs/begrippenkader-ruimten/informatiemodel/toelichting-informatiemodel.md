# Toelichting op het conceptueel informatiemodel Ruimten

Dit is een toelichting op een eerste fragment van een conceptueel informatiemodel voor ruimten bij vergunningcontrole. Het [begrippenkader ruimten](../v1/) (hoofdstukken 02 en 03) is leidend. Het model legt vast hoe de begrippen als informatie samenhangen en hoe ze aansluiten op NEN 2660, CityGML 3.0, IFC 4.3 en IMWO.

Status: concept, versie 0.4 (december 2026).

## Bestanden

[cim-ruimten.drawio](cim-ruimten.drawio) is te openen met draw.io (diagrams.net of de VS Code-extensie Draw.io Integration). Het heeft zeven tabbladen:

| Tabblad | Inhoud |
| --- | --- |
| CIM Ruimten | UML-klassediagram van het model (MIM niveau 2), met de afleidingsregels R1 tot en met R10 |
| NEN 2660 | De tussenlaag onder `nen2660:SpatialRegion` en de mapping van klassen en relaties |
| CityGML 3.0 | Mapping op logical, occupied en unoccupied space |
| IFC 4.3 | Mapping op IfcSpace, IfcZone, IfcRelSpaceBoundary, IfcOpeningElement en de hoeveelheden |
| IMWO 1.0 | Mapping op de objecttypen van het Informatiemodel Wonen |
| IMWO 1.0 – samen gebruiken | Eén klassediagram met de klassen van IMWO Bouwwerken en het begrippenkader samen, met de regels S1 tot en met S8 |
| Begrippen | Alle begrippen uit het begrippenkader, ingedeeld onder Ruimte (ingenomen en onbezette ruimte) en Gebied |

In de tabbladen zijn de objecttypen en begrippen aanklikbaar: ze openen het begrip in het begrippenkader.

Een klein IFC-voorbeeldmodel van een huis met al deze ruimten staat in [../voorbeeldmodel/](../voorbeeldmodel/toelichting-voorbeeldmodel.md).

## Uitgangspunten

**Modelniveau.** Geonovum onderscheidt vier niveaus: model van begrippen, conceptueel model, logisch model en uitwisselmodel ([bijsluiter informatiemodellering](https://www.geonovum.nl/uploads/documents/bijsluiter_informatiemodellering_Geonovum.pdf)). Dit model zit op het tweede niveau: het beschrijft structuur en betekenis, los van een registratie of een IFC-bestand.

**Metamodel.** Het model volgt het [Metamodel Informatiemodellering (MIM)](https://docs.geostandaarden.nl/mim/mim/), met de stereotypen «Objecttype», «Gegevensgroeptype», «Relatieklasse» en «Codelijst». Objecttypen in UpperCamelCase, attributen en relaties in lowerCamelCase.

**Begrippenkader leidend.** Elk objecttype verwijst naar een begrip. Waar het begrippenkader een begrip als specialisatie kent, is het in het model ook een specialisatie. Nieuwe begrippen die het model nodig heeft, staan met een rode stippelrand in het diagram.

**Ruimten, geen dingen.** Het begrippenkader beschrijft ruimten. Een uitwendige of inwendige scheidingsconstructie is een fysiek ding en geen objecttype van dit model. De ruimte die zo'n constructie inneemt wel: de constructieruimte. Die verwijst met *wordtIngenomenDoor* naar het ding, de BouwComponent uit IMWO (in het Bbl: het constructieonderdeel).

**Hergebruik.** Bouwwerk, Gebouw, Verdieping en BouwComponent komen uit [IMWO 1.0](https://nl-digigo.github.io/imwo/functional-doc-1-0/1.0/h/v1/imwo-rapport.html); Pand en Verblijfsobject uit IMBAG; Element uit IFC (`IfcBuildingElementPart` of `IfcMaterialLayer`). Geometrie volgt ISO 19107; Area en Volume volgen ISO 19103.

## De taxonomie: Ruimtelijk gebied, Ruimte en Gebied

Het topconcept is **[Ruimtelijk gebied](../v1/#ruimtelijk-gebied)**, gelijk aan `nen2660:SpatialRegion`. Daaronder staan twee abstracte begrippen, Ruimte en Gebied, en een ruimte is ingenomen of onbezet:

```
RuimtelijkGebied  (≡ nen2660:SpatialRegion)
├── Ruimte                  (abstract)
│   ├── IngenomenRuimte     (abstract)
│   │   └── Constructieruimte (abstract) ── Uitwendige- / InwendigeConstructieruimte
│   └── OnbezetteRuimte     (abstract) ── Verblijfsruimte, Functieruimte, Verkeersruimte, Buitenruimte, ...
└── Gebied                  (abstract) ── Gebruiksfunctie, Gebruiksgebied, Verblijfsgebied, Brandcompartiment, Gebouw, ...
```

| Objecttype | Betekenis | NEN 2660 | CityGML 3.0 |
| --- | --- | --- | --- |
| ***[Ruimte](../v1/#ruimte)*** | Ruimtelijk gebied in of aan een bouwwerk waarvan de grens wordt bepaald door fysieke objecten | SpatialRegion | AbstractPhysicalSpace |
| ***[IngenomenRuimte](../v1/#ingenomen-ruimte)*** | Ruimte die door een fysiek object wordt ingenomen, zoals de constructieruimte | SpatialRegion, *contains* een reëel object | AbstractOccupiedSpace |
| ***[OnbezetteRuimte](../v1/#onbezette-ruimte)*** | Ruimte die niet door fysieke objecten wordt ingenomen, hoofdzakelijk door constructies wordt begrensd en bedoeld is voor mensen of apparatuur | SpatialRegion, *isBoundBy* reële objecten | AbstractUnoccupiedSpace |
| ***[Gebied](../v1/#gebied)*** | Ruimtelijk gebied waarvan de grens volgt uit een regel, norm of afspraak, samengesteld uit ruimten en delen van ruimten | SpatialRegion, begrensd door andere ruimtelijke gebieden | AbstractLogicalSpace |

Ruimte, IngenomenRuimte, OnbezetteRuimte en Gebied zijn abstracte objecttypen: ze worden niet zelf geïnstantieerd. Een object is altijd een subtype, zoals een verblijfsruimte, een uitwendige constructieruimte of een gebruiksgebied. De abstracte typen leggen de gemeenschappelijke kenmerken en relaties één keer vast. Het begrip ruimte uit de *Analyse begrip ruimte* (v0.3) komt overeen met OnbezetteRuimte.

Omdat een constructieruimte ook een ruimte is, verwijst *bestaatUit* van Gebied naar Ruimte: een gebied bestaat uit onbezette ruimten en, waar nodig, constructieruimten. *omvatGeheel* (naar Constructieruimte) is daar een bijzonder geval van; *omvatDeel* (naar Constructieruimtedeel) is nodig voor een deel van een constructieruimte.

**Waarom een constructieruimte?** In NEN 2660 zijn SpatialRegion en RealObject disjunct. Een gebied kan dus geen deel van een muur bevatten: de muur is een DiscreteObject. Het kan wel een deel bevatten van de ruimte die de muur inneemt. Zo blijven alle ruimtelijke relaties binnen SpatialRegion, en zijn *omvatGeheel* en *omvatDeel* gewone deel-geheelrelaties (`nen2660:hasPart`). CityGML 3.0 doet hetzelfde met occupied space. Een verschil: in CityGML is het bouwdeel zelf de occupied space; in dit model wordt de constructieruimte ingenomen door het bouwdeel.

De term constructieruimte komt uit ISO 12006-2. De bepalingsmethode Constructie Inhoud meet de constructieruimte binnen de Bruto Inhoud van een ruimte: de Tarra Inhoud plus de incidentele constructieruimte binnen de Netto Inhoud, zoals een zwevend verlaagd plafond met ophanging.

## Constructieruimte in het model

| Objecttype | Betekenis |
| --- | --- |
| **Constructieruimte** (abstract) | Ingenomen ruimte die een constructieonderdeel inneemt. *wordtIngenomenDoor* één BouwComponent. |
| **UitwendigeConstructieruimte** | Ingenomen door een uitwendige scheidingsconstructie (Bbl). Grenst aan één ruimte en aan buitenlucht, grond of water. |
| **InwendigeConstructieruimte** | Ingenomen door een inwendige scheidingsconstructie (Bbl). Grenst aan twee ruimten. |
| **[Constructieruimtedeel](../v1/#constructieruimtedeel)** | Deel van een constructieruimte dat precies binnen de Bruto Inhoud van één onbezette ruimte valt (*hoortBij*). |
| **[Elementruimte](../v1/#elementruimte)** | Ingenomen ruimte die één element inneemt, zoals een binnenblad of kanaalplaat. Deel van een constructieruimte. |
| **[Elementruimtedeel](../v1/#elementruimtedeel)** | Deel van een elementruimte dat binnen één constructieruimtedeel valt, en dus bij één onbezette ruimte hoort. |

Elke constructieruimte is uitwendig of inwendig. Die indeling bepaalt hoe de constructieruimte over de ruimten wordt verdeeld (R5). Ze is ook nodig om de leefzone af te leiden (R8). In IFC volgt ze uit `IfcRelSpaceBoundary.InternalOrExternalBoundary`. Daarom is de enumeratie Toerekening uit versie 0.3 vervallen.

De relatieklasse **Ruimtebegrenzing** op *wordtBegrensdDoor* blijft bestaan als raakvlak tussen een ruimte en een constructieruimte (`nen2660:Interface`, het Raakvlak in IMWO, `IfcRelSpaceBoundary2ndLevel` in IFC). Een virtuele grens, zoals tussen woonkamer en open keuken, heeft geen constructieruimte en dus geen Ruimtebegrenzing. Daar vallen de grenzen van de Bruto en de Netto Inhoud samen.

## Afleidingsregels

De Netto en Bruto Inhoud zijn bepalingen (RuimtelijkeBepaling) van hetzelfde object. De regels leggen vast hoe ze samenhangen:

| Regel | Inhoud |
| --- | --- |
| **R1** | Netto Inhoud ruimte = de geometrie van de onbezette ruimte, tot de begrenzende constructieruimten. |
| **R2** | Bruto Inhoud ruimte = Netto Inhoud ruimte + Σ Bruto Inhoud constructieruimtedelen die bij die ruimte horen. |
| **R3** | Netto Inhoud constructieruimte = Bruto Inhoud constructieruimte − openingen (raam- en deuropening, sparing). Dit volgt IFC `NetVolume`. |
| **R4** | Σ Bruto Inhoud constructieruimtedelen = Bruto Inhoud constructieruimte. De delen overlappen niet. |
| **R5** | Een uitwendige constructieruimte hoort over de volle dikte bij één ruimte; een inwendige wordt bij het hart gesplitst. |
| **R6** | Σ Netto Inhoud elementruimten = Netto Inhoud constructieruimte − holten (spouw, kanalen). |
| **R7** | Een bouwwerk bestaat zonder overlap uit zijn ruimten en constructieruimten. Dus Σ Bruto Inhoud ruimten = Bruto Inhoud bouwwerk. |
| **R8** | Leefzone = Verblijfsgebied − strook van 1 m langs een uitwendige constructieruimte − strook van 0,2 m langs een inwendige constructieruimte − alles hoger dan 1,8 m boven de vloer. |
| **R9** | Een gebied omvat een constructieruimte als geheel (*omvatGeheel*) als die helemaal binnen het gebied ligt, en anders alleen de constructieruimtedelen die horen bij de ruimten van het gebied (*omvatDeel*). Nooit allebei voor dezelfde constructieruimte. |
| **R10** | Een elementruimte wordt op dezelfde grenzen gesplitst als de constructieruimte: Σ elementruimtedelen = de elementruimte, en elk elementruimtedeel ligt in één constructieruimtedeel. |

Een paar gevolgen:

- Een opening hoort bij de Bruto Inhoud van de constructieruimte (R3) en dus ook bij de Bruto Inhoud van de ruimte (R2).
- Een holte, zoals een spouw, hoort bij de Netto én de Bruto Inhoud van de constructieruimte, maar niet bij de netto elementruimten (R6).
- R7 klopt omdat R4 en R5 elke constructieruimte precies één keer verdelen: de twee helften van een tussenwand vormen samen de hele wand, en een aansluiting zoals een hoek tussen gevels wordt één keer toegewezen.

De figuren bij [Constructieruimte](../v1/#toelichting-constructieruimte) en [Leefzone](../v1/#toelichting-leefzone) in de toelichting van het begrippenkader laten deze regels zien.

## Samen gebruiken met IMWO 1.0

Het tabblad *IMWO 1.0 – samen gebruiken* laat zien hoe het begrippenkader en het submodel Bouwwerken van [IMWO 1.0](https://nl-digigo.github.io/imwo/functional-doc-1-0/1.0/h/v1/imwo-rapport.html#fig-bouwwerken) samen één model vormen. Het begrippenkader vervangt IMWO niet, maar breidt het uit.

IMWO deelt een BouwwerkComponent in twee soorten in: een ReeleBouwwerkComponent (een ding: BouwComponent, InstallatieComponent, InventarisComponent) en een RuimtelijkeBouwwerkComponent (een ruimte). Dat is hetzelfde onderscheid als tussen ding en ruimte in dit model. Het begrippenkader hangt daarom zijn tussenlaag onder de RuimtelijkeBouwwerkComponent:

| Regel | Inhoud |
| --- | --- |
| **S1** | OnbezetteRuimte, Constructieruimte en Gebied zijn RuimtelijkeBouwwerkComponenten. Wat IMWO daarvoor regelt (*isDeelVan* Bouwwerk, *heeft* GeometrischeRuimte, Raakvlak) geldt dus ook voor hen. |
| **S2** | WoonObjectRuimte en de Bbl-ruimten (VerblijfsRuimte, FunctieRuimte, VerkeersRuimte) zijn soorten OnbezetteRuimte. Verdieping en BrandCompartiment zijn soorten Gebied. |
| **S3** | Een Constructieruimte wordt ingenomen door één BouwComponent. Haar geometrie is de 3DRuimte van die BouwComponent. |
| **S4** | Een Ruimtebegrenzing is een Raakvlak van een onbezette ruimte met een BouwComponent. |
| **S5** | Een RuimtelijkeBepaling wordt in IMWO vastgelegd als GeometrischeRuimte (Bruto, Netto of Tarra, passend bij de BepalingsMethode) met de RuimteHoeveelheid die ervan is afgeleid. |
| **S6** | De TarraGeometrischeRuimte van een ruimte is de som van de constructieruimtedelen die bij die ruimte horen. Dus Bruto = Netto + Tarra (R2). |
| **S7** | Een InstallatieComponent of InventarisComponent, zoals een hanglamp, neemt ook ruimte in: een ingenomen ruimte, maar geen constructieruimte. Ze ligt in de Netto Inhoud en niet in de Vrije Inhoud. |
| **S8** | Het begrippenkader voegt toe wat IMWO niet heeft: Gebied als eigen soort, Constructieruimtedeel, uitwendige en inwendige constructieruimte, Elementruimte, Elementruimtedeel, Leefzone, Vrije Inhoud en niet vrije ruimte. |

Het grootste verschil zit in S3. In IMWO is de ruimte die een component inneemt een *geometrie* van dat component (een GeometrischeRuimte, een AbstracteRuimte). In dit model is het een zelfstandig ruimtelijk object, de constructieruimte, die door het component wordt ingenomen. Alleen zo kan een gebied een hele constructieruimte of een deel ervan omvatten (R9). De geometrie zelf blijft gelijk: het is dezelfde 3DRuimte.

IMWO legt nog geen kardinaliteiten vast en ook geen subtype- of gelijkheidsrelaties naar NEN 2660. De specialisaties en kardinaliteiten in dit tabblad zijn dus een voorstel, af te stemmen met de beheerders van IMWO.

## Overige modelkeuzes

1. **Eén ruimtelijk gebied, meerdere bepalingen.** De gegevensgroep RuimtelijkeBepaling legt per bepalingsmethode een geometrie en een oppervlakte of inhoud vast. De Bruto Inhoud van een woning is zo geen apart object, maar een andere bepaling van hetzelfde object. Dit sluit aan op de ILS voor ruimten in de Omgevingswet (2025) en op de GeometrischeRuimte in IMWO.
2. **Bouwwerk en Verdieping** krijgen dezelfde gegevensgroep, voor de Bruto Inhoud van een gebouw of een verdieping.
3. **Gebieden mogen overlappen en bouwlagen overschrijden.** Een gebied bestaat uit ruimten (*bestaatUit*), omvat constructieruimten of delen daarvan (*omvatGeheel*, *omvatDeel*) en kan in een ander gebied liggen (*ligtIn*).
4. **Een gebied omvat een hele constructieruimte of een deel ervan.** Een niet-dragende scheidingswand tussen twee ruimten is één constructieruimte met twee constructieruimtedelen, elk met *hoortBij* naar één ruimte. Ligt de wand helemaal binnen een gebruiksgebied, dan omvat het gebied de hele constructieruimte (*omvatGeheel*). Ligt de wand op de grens van het gebied, dan omvat het alleen het deel aan zijn eigen kant (*omvatDeel*). Met alleen een relatie naar de hele constructieruimte zou in dat geval niet vast liggen welk deel bedoeld is. Welke constructieruimte meetelt in de inhoud, bepaalt de bepalingsmethode: bij de Gebruiks Inhoud tellen niet-dragende wanden binnen het gebied mee, dragende niet.
5. **Leefzone** is een gebied dat deel is van een verblijfsgebied en daaruit wordt afgeleid (R8).
6. **Eigendoms- en gebruikseenheid** is, zoals in het begrippenkader, een soort gebied. Zij kan overeenkomen met een BAG-verblijfsobject.

## Catalogus

Basis-URI van de begrippen: `https://nl-digigo.github.io/vergunningcontrole/begrippenkader-ruimten/v1/`

### Objecttypen

| Objecttype | Abstract | Specialisatie van | Begrip |
| --- | --- | --- | --- |
| RuimtelijkGebied | ja | (`nen2660:SpatialRegion`) | [#ruimtelijk-gebied](../v1/#ruimtelijk-gebied) |
| Ruimte | ja | RuimtelijkGebied | [#ruimte](../v1/#ruimte) |
| IngenomenRuimte | ja | Ruimte | [#ingenomen-ruimte](../v1/#ingenomen-ruimte) |
| OnbezetteRuimte | ja | Ruimte | [#onbezette-ruimte](../v1/#onbezette-ruimte) |
| Constructieruimte | ja | IngenomenRuimte | [#constructieruimte](../v1/#constructieruimte) |
| UitwendigeConstructieruimte | nee | Constructieruimte | [#uitwendige-constructieruimte](../v1/#uitwendige-constructieruimte) |
| InwendigeConstructieruimte | nee | Constructieruimte | [#inwendige-constructieruimte](../v1/#inwendige-constructieruimte) |
| Constructieruimtedeel | nee | IngenomenRuimte | [#constructieruimtedeel](../v1/#constructieruimtedeel) |
| Elementruimte | nee | IngenomenRuimte | [#elementruimte](../v1/#elementruimte) |
| Elementruimtedeel | nee | IngenomenRuimte | [#elementruimtedeel](../v1/#elementruimtedeel) |
| Gebied | ja | RuimtelijkGebied | [#gebied](../v1/#gebied) |
| Leefzone | nee | Gebied | [#leefzone](../v1/#leefzone) |
| Verblijfsruimte, Functieruimte, Verkeersruimte, Buitenruimte | nee | OnbezetteRuimte | zie tab Begrippen |
| Gebruiksfunctie, Gebruiksgebied, Verblijfsgebied, Brandcompartiment, EigendomsEnGebruikseenheid | nee | Gebied | zie tab Begrippen |

Het diagram toont een selectie van de specialisaties. De volledige indeling staat in het tabblad Begrippen.

### Attributen

| Objecttype | Attribuut | Type | Kardinaliteit |
| --- | --- | --- | --- |
| RuimtelijkGebied | identificatie | CharacterString | 1 |
| RuimtelijkGebied | naam | CharacterString | 0..1 |
| RuimtelijkGebied | bepaling | RuimtelijkeBepaling | 0..* |
| OnbezetteRuimte | ruimtenummer | CharacterString | 0..1 |
| OnbezetteRuimte | ruimtesoort | Ruimtesoort | 0..1 |
| Gebied | gebiedsoort | Gebiedsoort | 0..1 |
| Gebruiksfunctie | gebruiksfunctiesoort | Gebruiksfunctiesoort | 1 |
| Bouwwerk, Verdieping (IMWO) | bepaling | RuimtelijkeBepaling | 0..* |

### Gegevensgroeptype RuimtelijkeBepaling

| Attribuut | Type | Kardinaliteit | Toelichting |
| --- | --- | --- | --- |
| bepalingsmethode | Bepalingsmethode | 1 | [#bepalingsmethode](../v1/#bepalingsmethode) |
| geometrie | GM_Object | 0..1 | GM_Surface bij een oppervlakte, GM_Solid bij een inhoud |
| oppervlakte | Area | 0..1 | Alleen bij een methode voor oppervlakte |
| inhoud | Volume | 0..1 | Alleen bij een methode voor inhoud |

### Relatiesoorten

| Bron | Relatie | Doel | Kardinaliteit | NEN 2660 |
| --- | --- | --- | --- | --- |
| OnbezetteRuimte | wordtBegrensdDoor (relatieklasse Ruimtebegrenzing) | Constructieruimte | 0..* | isBoundBy |
| OnbezetteRuimte | isDeelVan | OnbezetteRuimte | 0..1 | hasPart (invers) |
| OnbezetteRuimte | ligtOp | Verdieping (IMWO) | 1 | |
| Constructieruimte | wordtIngenomenDoor | BouwComponent (IMWO) | 1 | contains |
| Constructieruimtedeel | isDeelVan | Constructieruimte | 1 | hasPart (invers) |
| Constructieruimtedeel | hoortBij | OnbezetteRuimte | 1 | |
| Elementruimte | isDeelVan | Constructieruimte | 1 | hasPart (invers) |
| Elementruimte | wordtIngenomenDoor | Element (IFC) | 1 | contains |
| Elementruimtedeel | isDeelVan | Elementruimte | 1 | hasPart (invers) |
| Elementruimtedeel | isDeelVan | Constructieruimtedeel | 1 | hasPart (invers) |
| BouwComponent (IMWO) | bestaatUit | Element (IFC) | 0..* | hasPart |
| Gebied | bestaatUit | Ruimte | 0..* | hasPart |
| Gebied | omvatGeheel | Constructieruimte | 0..* | hasPart |
| Gebied | omvatDeel | Constructieruimtedeel | 0..* | hasPart |
| Gebied | ligtIn | Gebied | 0..* | hasPart (invers) |
| Leefzone | isDeelVan | Verblijfsgebied | 1 | hasPart (invers) |
| EigendomsEnGebruikseenheid | komtOvereenMet | Verblijfsobject (IMBAG) | 0..1 | |
| Verdieping (IMWO) | isDeelVan | Bouwwerk (IMWO) | 1 | hasPart (invers) |
| Gebouw (IMWO) | bevat | Pand (IMBAG) | 0..* | |

### Waardelijsten

| Waardelijst | Soort | Waarden | Bron |
| --- | --- | --- | --- |
| Bepalingsmethode | Codelijst | De veertien bepalingsmethoden, van Bruto Vloer Oppervlak tot Constructie Inhoud | [#bepalingsmethoden](../v1/#bepalingsmethoden), NEN 2580 |
| Gebruiksfunctiesoort | Codelijst | De twaalf gebruiksfuncties uit het Bbl | Bbl, bijlage I |
| Ruimtesoort | Codelijst | Woonobjectruimten (woonkamer, keuken, berging, ...) | IMWO 1.0; zie ook [OmniClass](https://www.csiresources.org/standards/omniclass) tabel 13 *Spaces by Function* en tabel 14 *Spaces by Form* |
| Gebiedsoort | Codelijst | De begrippen onder Gebied: gebruiksfunctie, gebruiksgebied, verblijfsgebied, leefzone, functiegebied, brandcompartiment, vluchtroute, wooneenheid, gebouw, perceel, parkeerterrein, ... | [#gebied](../v1/#gebied) en de begrippen eronder |

## Open punten

1. **Ingenomen ruimte buiten constructies.** Installaties en inventaris (zoals de hanglamp) nemen ook ruimte in. Daarvoor is nog geen subtype van IngenomenRuimte uitgewerkt; IMWO kent wel InstallatieComponent en InventarisComponent.
2. **Indeling toetsen.** Alle ruimtelijke begrippen zijn nu ingedeeld onder Ruimte of Gebied. Gebouw (met Woongebouw als subtype), Bouwwerkperceel en Kadastraal perceel zijn gebieden. Nog te bepalen: Vluchtroute, Extra beschermde vluchtroute en Verkeersroute (een gebied of een route?).
3. **Gemeenschappelijke en gezamenlijke ruimte** zijn als Gebied ingedeeld: de naam zegt "ruimte", maar de definitie spreekt van een gedeelte van een bouwwerk of gebruiksfunctie.
4. **Vloer boven grond of kruipruimte.** In de figuren is deze uitwendig. Dat volgt uit de Bbl-definitie (scheiding met de grond), maar bij een kruipruimte die als besloten ruimte geldt, is hij inwendig.
5. **Incidentele constructieruimte en niet vrije ruimte.** Een zwevend plafond met ophanging is constructieruimte binnen de Netto Inhoud; de ruimte tussen de Vrije Inhoud en het plafond die niet door een constructie of installatie wordt ingenomen, is niet vrije ruimte. Beide zijn nog geen objecttype in het model.
6. **Vaste webadressen.** Voor een vastgesteld model zijn persistente URI's nodig, bij voorkeur afgestemd met IMWO.
7. **Mapping toetsen.** De mappings op CityGML 3.0 en IFC 4.3 zijn een eerste opzet. Ze zijn deels ontleend aan de Analyse begrip ruimte v0.3 en moeten nog met de beheerders worden getoetst.
8. **Gebiedsoort naast subtypen.** Gebiedsoort en ruimtesoort leggen in een uitwisseling vast welk begrip een object is, ook als het subtype niet als eigen klasse wordt uitgewisseld (zoals bij IfcZone met ObjectType). Waar het subtype een eigen klasse is, moeten de gebiedsoort en het subtype overeenkomen.
