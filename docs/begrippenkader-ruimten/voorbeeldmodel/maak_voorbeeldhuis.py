"""Maakt voorbeeldhuis.ifc: een klein huis met alle ruimten uit het begrippenkader ruimten.

Gebruik:  python maak_voorbeeldhuis.py [uitvoermap]
Vereist:  ifcopenshell (getest met 0.7), schema IFC4X3_ADD2.

Het huis is een bungalow van 8 x 6 m met een zadeldak van 30 graden (nok in de lengterichting), een woonkamer,
slaapkamer, hal en berging, een terras, spouwmuren (buitenblad, spouw, isolatie, binnenblad), drie niet-dragende
binnenwanden, een vloer en twee dakvlakken. Alle maten in meter. Alle geometrie is een exacte B-rep
(IfcFacetedBrep). Het script rekent de inhouden analytisch uit en controleert de afleidingsregels uit het
informatiemodel (R2, R4, R6, R7 en R10).

Uitvoer: voorbeeldhuis.ifc (IFC 4.3), voorbeeldhuis_ifc4.ifc (IFC4, voor oudere tools), inhouden.md en voorbeeldhuis_plattegrond.svg (plattegrond en doorsnede).
"""
import math
import os
import sys

import ifcopenshell
import ifcopenshell.guid

BASE = "https://nl-digigo.github.io/vergunningcontrole/begrippenkader-ruimten/v1/"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------------------------------------
# Maten
# ------------------------------------------------------------------------------------------------
W, H = 8.0, 6.0                        # buitenmaat; de nok ligt op x = W/2 en loopt in de y-richting
NOK = W / 2
Z_VLOER, Z_0, Z_GOOT = -0.20, 0.0, 2.60  # onderkant vloer, vloerpeil, onderkant dak aan de buitengevel
HELLING = math.tan(math.radians(30))
DAK_DIKTE = 0.25 / math.cos(math.radians(30))  # 25 cm loodrecht op het dakvlak, verticaal gemeten
LAGEN = [("Buitenblad", 0.00, 0.10, "baksteen"), ("Spouw", 0.10, 0.14, None),
         ("Isolatie", 0.14, 0.24, "minerale wol"), ("Binnenblad", 0.24, 0.34, "kalkzandsteen")]
D = 0.34                               # dikte spouwmuur

# Hoogtefuncties: ("c", z) is een vaste hoogte, "u" de onderkant en "o" de buitenkant (bovenkant) van het dak.
U, O = ("u",), ("o",)


def c(z):
    return ("c", z)


def lin(h, west):
    """Coëfficiënten (a, b) van z = a + b*x voor hoogtefunctie h aan de west- of oostkant van de nok."""
    if h[0] == "c":
        return h[1], 0.0
    extra = DAK_DIKTE if h[0] == "o" else 0.0
    return (Z_GOOT + extra, HELLING) if west else (Z_GOOT + extra + HELLING * W, -HELLING)


def z_at(h, x):
    a, b = lin(h, x <= NOK)
    return a + b * x


# ------------------------------------------------------------------------------------------------
# Veelhoeken in de plattegrond
# ------------------------------------------------------------------------------------------------
def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def band(zijde, d1, d2):
    """Verstekte strook van de gevel tussen d1 en d2 vanaf de buitenkant."""
    if zijde == "zuid":
        return [(d1, d1), (W - d1, d1), (W - d2, d2), (d2, d2)]
    if zijde == "noord":
        return [(d1, H - d1), (d2, H - d2), (W - d2, H - d2), (W - d1, H - d1)]
    if zijde == "west":
        return [(d1, d1), (d2, d2), (d2, H - d2), (d1, H - d1)]
    return [(W - d1, d1), (W - d1, H - d1), (W - d2, H - d2), (W - d2, d2)]  # oost


def signed_area(poly):
    return sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly))) / 2


def area(poly):
    return abs(signed_area(poly))


def centroid_x(poly):
    a = signed_area(poly)
    if abs(a) < 1e-12:
        return 0.0
    s = sum((poly[i - 1][0] + poly[i][0]) * (poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1])
            for i in range(len(poly)))
    return s / (6 * a)


def ccw(poly):
    return poly if signed_area(poly) > 0 else poly[::-1]


def clip(poly, r):
    """Sutherland-Hodgman: snijd een veelhoek af met een rechthoek r = (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = r
    for inside, cut in (
        (lambda p: p[0] >= x0 - 1e-12, lambda p, q: (x0, p[1] + (q[1] - p[1]) * (x0 - p[0]) / (q[0] - p[0]))),
        (lambda p: p[0] <= x1 + 1e-12, lambda p, q: (x1, p[1] + (q[1] - p[1]) * (x1 - p[0]) / (q[0] - p[0]))),
        (lambda p: p[1] >= y0 - 1e-12, lambda p, q: (p[0] + (q[0] - p[0]) * (y0 - p[1]) / (q[1] - p[1]), y0)),
        (lambda p: p[1] <= y1 + 1e-12, lambda p, q: (p[0] + (q[0] - p[0]) * (y1 - p[1]) / (q[1] - p[1]), y1)),
    ):
        out = []
        for i in range(len(poly)):
            p, q = poly[i - 1], poly[i]
            if inside(q):
                if not inside(p):
                    out.append(cut(p, q))
                out.append(q)
            elif inside(p):
                out.append(cut(p, q))
        poly = out
        if not poly:
            return []
    res = []
    for x, y in poly:
        pt = (round(x, 6), round(y, 6))
        if not res or res[-1] != pt:
            res.append(pt)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res if len(res) >= 3 and area(res) > 1e-9 else []


BIG = 1e3


def halves(poly):
    """Splits een veelhoek bij de nok in een westelijk en een oostelijk deel."""
    return [(p, True) for p in [clip(poly, (-BIG, -BIG, NOK, BIG))] if p] + \
           [(p, False) for p in [clip(poly, (NOK, -BIG, BIG, BIG))] if p]


def volume(poly, lo, hi):
    """Inhoud van het lichaam boven veelhoek poly, tussen de hoogtefuncties lo en hi."""
    v = 0.0
    for part, west in halves(poly):
        a1, b1 = lin(hi, west)
        a0, b0 = lin(lo, west)
        A = area(part)
        v += A * ((a1 - a0) + (b1 - b0) * centroid_x(part))
    return v


# ------------------------------------------------------------------------------------------------
# Indeling
# ------------------------------------------------------------------------------------------------
RUIMTEN = {
    # naam: (Bbl-rol / begrip, ruimtesoort, netto rechthoek, bruto rechthoek)
    "Woonkamer": ("Verblijfsruimte", "woonkamer", (0.34, 0.34, 4.50, 5.66), (0.00, 0.00, 4.55, 6.00)),
    "Slaapkamer": ("Verblijfsruimte", "slaapkamer", (4.60, 3.10, 7.66, 5.66), (4.55, 3.05, 8.00, 6.00)),
    "Hal": ("Verkeersruimte", "hal", (4.60, 0.34, 6.00, 3.00), (4.55, 0.00, 6.05, 3.05)),
    "Berging": ("Functieruimte", "berging", (6.10, 0.34, 7.66, 3.00), (6.05, 0.00, 8.00, 3.05)),
}
# Welke bepalingen als geometrie worden meegegeven (de inhouden staan altijd in de hoeveelheden)
BEPALINGEN = {
    "Woonkamer": ("Netto Inhoud", "Bruto Inhoud", "Tarra Inhoud"),
    "Slaapkamer": ("Netto Inhoud", "Bruto Inhoud"),
    "Hal": ("Netto Inhoud",),
    "Berging": ("Bruto Inhoud",),
}

# Constructieonderdelen: naam -> (IFC-klasse, predefined type, uitwendig?, plattegrond, onder, boven, lagen)
CONSTRUCTIES = {
    "Gevel zuid": ("IfcWall", "SOLIDWALL", True, band("zuid", 0, D), c(Z_0), U, "zuid"),
    "Gevel noord": ("IfcWall", "SOLIDWALL", True, band("noord", 0, D), c(Z_0), U, "noord"),
    "Gevel west": ("IfcWall", "SOLIDWALL", True, band("west", 0, D), c(Z_0), U, "west"),
    "Gevel oost": ("IfcWall", "SOLIDWALL", True, band("oost", 0, D), c(Z_0), U, "oost"),
    "Tussenwand A": ("IfcWall", "PARTITIONING", False, rect(4.50, 0.34, 4.60, 5.66), c(Z_0), U, None),
    "Tussenwand B": ("IfcWall", "PARTITIONING", False, rect(4.60, 3.00, 7.66, 3.10), c(Z_0), U, None),
    "Tussenwand C": ("IfcWall", "PARTITIONING", False, rect(6.00, 0.34, 6.10, 3.00), c(Z_0), U, None),
    "Begane-grondvloer": ("IfcSlab", "FLOOR", True, rect(0, 0, W, H), c(Z_VLOER), c(Z_0), None),
    "Dakvlak west": ("IfcSlab", "ROOF", True, rect(0, 0, NOK, H), U, O, None),
    "Dakvlak oost": ("IfcSlab", "ROOF", True, rect(NOK, 0, W, H), U, O, None),
}

# Openingen: naam -> (constructie, plattegrond rechthoek, z0, z1); alle onder de goot
OPENINGEN = {
    "Voordeur": ("Gevel zuid", (5.00, 0.00, 5.90, 0.34), 0.0, 2.3),
    "Raam woonkamer zuid": ("Gevel zuid", (1.50, 0.00, 3.50, 0.34), 0.8, 2.2),
    "Raam woonkamer west": ("Gevel west", (0.00, 2.00, 0.34, 4.00), 0.8, 2.2),
    "Raam slaapkamer": ("Gevel noord", (5.50, 5.66, 7.00, 6.00), 0.8, 2.2),
    "Deur woonkamer": ("Tussenwand A", (4.50, 1.50, 4.60, 2.40), 0.0, 2.3),
    "Deur slaapkamer": ("Tussenwand B", (5.00, 3.00, 5.80, 3.10), 0.0, 2.3),
    "Deur berging": ("Tussenwand C", (6.00, 1.00, 6.10, 1.90), 0.0, 2.3),
}
assert all(z1 < Z_GOOT for _, _, _, z1 in OPENINGEN.values())

LEEFZONE = {  # 1 m uit uitwendige, 0,2 m uit inwendige scheidingsconstructies, tot 1,8 m hoog
    "Woonkamer": (1.34, 1.34, 4.30, 4.66),
    "Slaapkamer": (4.80, 3.30, 6.66, 4.66),
}
TERRAS = (0.50, -3.00, 4.00, 0.00)


def opening_volume(poly, constructie):
    v = 0.0
    for cn, r, oz0, oz1 in OPENINGEN.values():
        if cn == constructie:
            pc = clip(poly, r)
            if pc:
                v += area(pc) * (oz1 - oz0)
    return v


# ------------------------------------------------------------------------------------------------
# IFC: basis
# ------------------------------------------------------------------------------------------------
f = ifcopenshell.file(schema="IFC4X3_ADD2")
gid = ifcopenshell.guid.new


def ent(cls, **kw):
    return f.create_entity(cls, **kw)


units = ent("IfcUnitAssignment", Units=[
    ent("IfcSIUnit", UnitType="LENGTHUNIT", Name="METRE"),
    ent("IfcSIUnit", UnitType="AREAUNIT", Name="SQUARE_METRE"),
    ent("IfcSIUnit", UnitType="VOLUMEUNIT", Name="CUBIC_METRE"),
    ent("IfcSIUnit", UnitType="PLANEANGLEUNIT", Name="RADIAN"),
])
origin = ent("IfcAxis2Placement3D", Location=ent("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0)))
ctx = ent("IfcGeometricRepresentationContext", ContextType="Model", CoordinateSpaceDimension=3, Precision=1e-5,
          WorldCoordinateSystem=origin)
# Body voor de bouwelementen; per bepalingsmethode een eigen subcontext voor de ruimtelijke objecten
CTX = {"Body": ent("IfcGeometricRepresentationSubContext", ContextIdentifier="Body", ContextType="Model",
                   ParentContext=ctx, TargetView="MODEL_VIEW")}
for methode in ("Netto Inhoud", "Bruto Inhoud", "Tarra Inhoud"):
    CTX[methode] = ent("IfcGeometricRepresentationSubContext", ContextIdentifier="Body", ContextType="Model",
                       ParentContext=ctx, TargetView="USERDEFINED", UserDefinedTargetView=methode)
project = ent("IfcProject", GlobalId=gid(), Name="Voorbeeldhuis begrippenkader ruimten",
              Description="Klein voorbeeldmodel met alle ruimten uit het begrippenkader ruimten (concept)",
              RepresentationContexts=[ctx], UnitsInContext=units)
placement = ent("IfcLocalPlacement", RelativePlacement=origin)


def brep(poly, lo, hi):
    """Gesloten veelvlak boven veelhoek poly, van hoogtefunctie lo tot hi, met een knik bij de nok."""
    poly = ccw(poly)
    rand = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        rand.append(p)
        if (p[0] - NOK) * (q[0] - NOK) < 0:
            t = (NOK - p[0]) / (q[0] - p[0])
            rand.append((NOK, round(p[1] + t * (q[1] - p[1]), 6)))

    def pt(x, y, h):
        return ent("IfcCartesianPoint", Coordinates=(float(x), float(y), float(round(z_at(h, x), 6))))

    def face(points):
        return ent("IfcFace", Bounds=[ent("IfcFaceOuterBound", Bound=ent("IfcPolyLoop", Polygon=points),
                                          Orientation=True)])

    faces = []
    for part, _ in halves(poly):
        part = ccw(part)
        faces.append(face([pt(x, y, hi) for x, y in part]))
        faces.append(face([pt(x, y, lo) for x, y in part[::-1]]))
    for i in range(len(rand)):
        (px, py), (qx, qy) = rand[i], rand[(i + 1) % len(rand)]
        faces.append(face([pt(px, py, lo), pt(qx, qy, lo), pt(qx, qy, hi), pt(px, py, hi)]))
    return ent("IfcFacetedBrep", Outer=ent("IfcClosedShell", CfsFaces=faces))


GEOM = {}  # object -> {context: [(poly, lo, hi), ...]} voor de tekening


def product(cls, name, geoms=None, **kw):
    """geoms: {contextnaam: [(poly, lo, hi), ...]}; de eerste context is de hoofdgeometrie."""
    shape = None
    if geoms and cls == "IfcSpace" and "Body" not in geoms:
        # standaard Body-representatie (Model / MODEL_VIEW) zodat gewone viewers de ruimte tonen;
        # de representaties per bepalingsmethode blijven daarnaast bestaan
        geoms = {"Body": next(iter(geoms.values())), **geoms}
    if geoms:
        reps = [ent("IfcShapeRepresentation", ContextOfItems=CTX[k], RepresentationIdentifier="Body",
                    RepresentationType="Brep", Items=[brep(*g) for g in v]) for k, v in geoms.items()]
        shape = ent("IfcProductDefinitionShape", Representations=reps)
    obj = ent(cls, GlobalId=gid(), Name=name, ObjectPlacement=placement, Representation=shape, **kw)
    if geoms:
        GEOM[obj.id()] = geoms
    return obj


def aggregate(whole, parts):
    if parts:
        ent("IfcRelAggregates", GlobalId=gid(), RelatingObject=whole, RelatedObjects=list(parts))


def reference(structure, elements, name):
    if elements:
        ent("IfcRelReferencedInSpatialStructure", GlobalId=gid(), Name=name, RelatingStructure=structure,
            RelatedElements=list(elements))


def group(zone, members, name="bestaatUit"):
    ent("IfcRelAssignsToGroup", GlobalId=gid(), Name=name, RelatingGroup=zone, RelatedObjects=list(members))


def occupied_by(thing, zones):
    ent("IfcRelAssignsToProduct", GlobalId=gid(), Name="wordtIngenomenDoor", RelatingProduct=thing,
        RelatedObjects=list(zones))


def quantities(obj, name, **vals):
    qs = []
    for k, v in vals.items():
        if k.endswith("Area"):
            qs.append(ent("IfcQuantityArea", Name=k, AreaValue=round(v, 4)))
        else:
            qs.append(ent("IfcQuantityVolume", Name=k, VolumeValue=round(v, 4)))
    q = ent("IfcElementQuantity", GlobalId=gid(), Name=name, Quantities=qs)
    ent("IfcRelDefinesByProperties", GlobalId=gid(), RelatedObjects=[obj], RelatingPropertyDefinition=q)


def props(obj, name, **values):
    ps = [ent("IfcPropertySingleValue", Name=k, NominalValue=f.create_entity(t, v)) for k, (t, v) in values.items()]
    p = ent("IfcPropertySet", GlobalId=gid(), Name=name, HasProperties=ps)
    ent("IfcRelDefinesByProperties", GlobalId=gid(), RelatedObjects=[obj], RelatingPropertyDefinition=p)


# Classificatie: elk object verwijst naar zijn begrip in het begrippenkader
classification = ent("IfcClassification", Source="DigiGO", Edition="v1 (concept)",
                     Name="Begrippenkader ruimten", Specification=BASE)
BEGRIP = {}


def begrip(obj, term, anchor):
    if anchor not in BEGRIP:
        BEGRIP[anchor] = (ent("IfcClassificationReference", Location=BASE + "#" + anchor, Identification=anchor,
                              Name=term, ReferencedSource=classification), [])
    BEGRIP[anchor][1].append(obj)


# ------------------------------------------------------------------------------------------------
# Inhouden vooraf
# ------------------------------------------------------------------------------------------------
NETTO = {n: (rect(*v[2]), c(Z_0), U) for n, v in RUIMTEN.items()}
BRUTO = {n: (rect(*v[3]), c(Z_VLOER), O) for n, v in RUIMTEN.items()}
GEBOUW_BRUTO = (rect(0, 0, W, H), c(Z_VLOER), O)

# delen per ruimte: (constructie, deel-geometrie)
DELEN = {n: [] for n in RUIMTEN}
for cnaam, (_, _, _, poly, lo, hi, _) in CONSTRUCTIES.items():
    for rnaam, v in RUIMTEN.items():
        pd = clip(poly, v[3])
        if pd:
            DELEN[rnaam].append((cnaam, (pd, lo, hi)))

# ------------------------------------------------------------------------------------------------
# Ruimtelijke structuur: perceel, gebouw, bouwlaag
# ------------------------------------------------------------------------------------------------
site = product("IfcSite", "Bouwwerkperceel", ObjectType="Bouwwerkperceel", CompositionType="ELEMENT",
               LongName="Bouwwerkperceel voorbeeldhuis")
begrip(site, "Bouwwerkperceel", "bouwwerkperceel")
begrip(site, "Kadastraal perceel", "kadastraal-perceel")
props(site, "Pset_LandRegistration", LandID=("IfcIdentifier", "VOORBEELD-A-1234"),
      IsPermanentID=("IfcBoolean", False))
alle_delen = [g for lijst in DELEN.values() for _, g in lijst]
building = product("IfcBuilding", "Gebouw",
                   {"Bruto Inhoud": [GEBOUW_BRUTO],
                    "Tarra Inhoud": [(p, lo, hi) for _, _, _, p, lo, hi, _ in CONSTRUCTIES.values()]},
                   ObjectType="Gebouw", CompositionType="ELEMENT", LongName="Voorbeeldhuis (bungalow met zadeldak)")
begrip(building, "Gebouw", "gebouw")
storey = product("IfcBuildingStorey", "Begane grond", CompositionType="ELEMENT", Elevation=0.0)
aggregate(project, [site])
aggregate(site, [building])
aggregate(building, [storey])

rapport = {"ruimten": {}, "constructies": {}, "delen": [], "elementen": [], "elementdelen": []}
v_gebouw_bruto = volume(*GEBOUW_BRUTO)
v_gebouw_tarra = sum(volume(p, lo, hi) for _, _, _, p, lo, hi, _ in CONSTRUCTIES.values())
quantities(building, "Qto_BuildingBaseQuantities", GrossVolume=v_gebouw_bruto,
           GrossFloorArea=W * H)
quantities(building, "Qto_Begrippenkader", GrossVolume=v_gebouw_bruto, TarraVolume=v_gebouw_tarra)

# --- Onbezette ruimten (IfcSpace) ------------------------------------------------------------------
spaces = {}
for naam, (rol, soort, netto, bruto) in RUIMTEN.items():
    geo = {"Netto Inhoud": [NETTO[naam]], "Bruto Inhoud": [BRUTO[naam]],
           "Tarra Inhoud": [g for _, g in DELEN[naam]]}
    sp = product("IfcSpace", naam, {k: geo[k] for k in BEPALINGEN[naam]}, ObjectType=rol, LongName=soort,
                 CompositionType="ELEMENT", PredefinedType="INTERNAL")
    spaces[naam] = sp
    begrip(sp, rol, rol.lower())
    v_n, v_b = volume(*NETTO[naam]), volume(*BRUTO[naam])
    v_t = sum(volume(*g) for _, g in DELEN[naam])
    quantities(sp, "Qto_SpaceBaseQuantities", NetFloorArea=area(rect(*netto)), GrossFloorArea=area(rect(*bruto)),
               NetVolume=v_n, GrossVolume=v_b)
    quantities(sp, "Qto_Begrippenkader", TarraVolume=v_t)
    props(sp, "Pset_SpaceCommon", Reference=("IfcIdentifier", naam[:2].upper()), IsExternal=("IfcBoolean", False))
    props(sp, "Pset_Begrippenkader", Ruimtesoort=("IfcLabel", soort),
          BepalingenAlsGeometrie=("IfcText", ", ".join(BEPALINGEN[naam])))
    rapport["ruimten"][naam] = {"rol": rol, "netto": v_n, "bruto": v_b, "tarra": v_t,
                                "geometrie": BEPALINGEN[naam]}
terras = product("IfcSpace", "Terras", {"Netto Inhoud": [(rect(*TERRAS), c(Z_0), c(Z_GOOT))]},
                 ObjectType="Buitenruimte", LongName="terras", CompositionType="ELEMENT", PredefinedType="EXTERNAL")
begrip(terras, "Buitenruimte", "buitenruimte")
props(terras, "Pset_SpaceCommon", IsExternal=("IfcBoolean", True))
quantities(terras, "Qto_SpaceBaseQuantities", NetFloorArea=area(rect(*TERRAS)),
           NetVolume=area(rect(*TERRAS)) * Z_GOOT)
aggregate(storey, list(spaces.values()) + [terras])

# --- Constructieonderdelen, openingen, constructieruimten en elementen -------------------------------
elements, constructieruimten, delen_per_ruimte = {}, [], {n: [] for n in RUIMTEN}
for naam, (cls, ptype, uitwendig, poly, lo, hi, zijde) in CONSTRUCTIES.items():
    el = product(cls, naam, {"Body": [(poly, lo, hi)]}, PredefinedType=ptype)
    elements[naam] = el
    props(el, "Pset_WallCommon" if cls == "IfcWall" else "Pset_SlabCommon",
          IsExternal=("IfcBoolean", uitwendig), LoadBearing=("IfcBoolean", cls == "IfcSlab"))
    for onaam, (cn, r, oz0, oz1) in OPENINGEN.items():
        if cn == naam:
            op = product("IfcOpeningElement", onaam, {"Body": [(rect(*r), c(oz0), c(oz1))]}, PredefinedType="OPENING")
            ent("IfcRelVoidsElement", GlobalId=gid(), RelatingBuildingElement=el, RelatedOpeningElement=op)

    soort = "Uitwendige constructieruimte" if uitwendig else "Inwendige constructieruimte"
    cr = product("IfcSpatialZone", "Constructieruimte " + naam, {"Bruto Inhoud": [(poly, lo, hi)]},
                 ObjectType=soort, PredefinedType="USERDEFINED", LongName=soort)
    begrip(cr, soort, "uitwendige-constructieruimte" if uitwendig else "inwendige-constructieruimte")
    occupied_by(el, [cr])
    constructieruimten.append(cr)
    g = volume(poly, lo, hi)
    n = g - opening_volume(poly, naam)
    quantities(cr, "Qto_Begrippenkader", GrossVolume=g, NetVolume=n)
    rapport["constructies"][naam] = {"soort": soort, "bruto": g, "netto": n, "delen": 0.0, "holten": 0.0,
                                     "holten_netto": 0.0, "elementen_netto": None}

    deel_zones = {}
    for rnaam, v in RUIMTEN.items():
        pd = clip(poly, v[3])
        if not pd:
            continue
        dz = product("IfcSpatialZone", f"Constructieruimtedeel {naam} – {rnaam}", {"Bruto Inhoud": [(pd, lo, hi)]},
                     ObjectType="Constructieruimtedeel", PredefinedType="USERDEFINED")
        begrip(dz, "Constructieruimtedeel", "constructieruimtedeel")
        dg = volume(pd, lo, hi)
        quantities(dz, "Qto_Begrippenkader", GrossVolume=dg, NetVolume=dg - opening_volume(pd, naam))
        deel_zones[rnaam] = dz
        delen_per_ruimte[rnaam].append(dz)
        rapport["delen"].append((naam, rnaam, dg))
        rapport["constructies"][naam]["delen"] += dg

    sub = []
    if zijde:
        parts, en_sum = [], 0.0
        for lnaam, d1, d2, materiaal in LAGEN:
            lp = band(zijde, d1, d2)
            if materiaal is None:  # holte: geen element, geen elementruimte
                rapport["constructies"][naam]["holten"] += volume(lp, lo, hi)
                rapport["constructies"][naam]["holten_netto"] += volume(lp, lo, hi) - opening_volume(lp, naam)
                continue
            part = product("IfcBuildingElementPart", f"{lnaam} {naam}", {"Body": [(lp, lo, hi)]},
                           PredefinedType="USERDEFINED", ObjectType=lnaam)
            props(part, "Pset_Begrippenkader", Materiaal=("IfcLabel", materiaal))
            parts.append(part)
            er = product("IfcSpatialZone", f"Elementruimte {lnaam} {naam}", {"Bruto Inhoud": [(lp, lo, hi)]},
                         ObjectType="Elementruimte", PredefinedType="USERDEFINED")
            begrip(er, "Elementruimte", "elementruimte")
            occupied_by(part, [er])
            eg = volume(lp, lo, hi)
            en = eg - opening_volume(lp, naam)
            en_sum += en
            quantities(er, "Qto_Begrippenkader", GrossVolume=eg, NetVolume=en)
            rapport["elementen"].append((naam, lnaam, eg, en))
            sub.append(er)
            ed_list = []
            for rnaam, dz in deel_zones.items():
                pe = clip(lp, RUIMTEN[rnaam][3])
                if not pe:
                    continue
                ed = product("IfcSpatialZone", f"Elementruimtedeel {lnaam} {naam} – {rnaam}",
                             {"Bruto Inhoud": [(pe, lo, hi)]}, ObjectType="Elementruimtedeel",
                             PredefinedType="USERDEFINED")
                begrip(ed, "Elementruimtedeel", "elementruimtedeel")
                edg = volume(pe, lo, hi)
                quantities(ed, "Qto_Begrippenkader", GrossVolume=edg, NetVolume=edg - opening_volume(pe, naam))
                reference(dz, [ed], "isDeelVan (elementruimtedeel in constructieruimtedeel)")
                reference(spaces[rnaam], [ed], "hoortBij")
                ed_list.append(ed)
                rapport["elementdelen"].append((naam, lnaam, rnaam, edg))
            aggregate(er, ed_list)
        aggregate(el, parts)
        rapport["constructies"][naam]["elementen_netto"] = en_sum
    aggregate(cr, list(deel_zones.values()) + sub)
    for rnaam, dz in deel_zones.items():
        reference(spaces[rnaam], [dz], "hoortBij")

ent("IfcRelContainedInSpatialStructure", GlobalId=gid(), RelatingStructure=storey,
    RelatedElements=list(elements.values()))
reference(storey, constructieruimten, "ingenomen ruimten op de bouwlaag")

# Ruimtebegrenzingen (raakvlak onbezette ruimte - constructieonderdeel), uitwendig of inwendig
DAK = ["Dakvlak west", "Dakvlak oost"]
GRENZEN = {
    "Woonkamer": ["Gevel zuid", "Gevel noord", "Gevel west", "Tussenwand A", "Begane-grondvloer"] + DAK,
    "Slaapkamer": ["Gevel noord", "Gevel oost", "Tussenwand A", "Tussenwand B", "Begane-grondvloer", "Dakvlak oost"],
    "Hal": ["Gevel zuid", "Tussenwand A", "Tussenwand B", "Tussenwand C", "Begane-grondvloer", "Dakvlak oost"],
    "Berging": ["Gevel zuid", "Gevel oost", "Tussenwand B", "Tussenwand C", "Begane-grondvloer", "Dakvlak oost"],
}
for rnaam, lijst in GRENZEN.items():
    for cn in lijst:
        ent("IfcRelSpaceBoundary", GlobalId=gid(), Name="Ruimtebegrenzing", RelatingSpace=spaces[rnaam],
            RelatedBuildingElement=elements[cn], PhysicalOrVirtualBoundary="PHYSICAL",
            InternalOrExternalBoundary="EXTERNAL" if CONSTRUCTIES[cn][2] else "INTERNAL")

# --- Gebieden ---------------------------------------------------------------------------------------
lz = product("IfcSpatialZone", "Leefzone", {"Netto Inhoud": [(rect(*r), c(Z_0), c(1.8)) for r in LEEFZONE.values()]},
             ObjectType="Leefzone", PredefinedType="USERDEFINED")
begrip(lz, "Leefzone", "leefzone")
quantities(lz, "Qto_Begrippenkader", NetVolume=sum(area(rect(*r)) * 1.8 for r in LEEFZONE.values()))

# De vorm van het verblijfsgebied en de gebruiksfunctie (IfcSpatialZone); het lidmaatschap staat in de IfcZone.
vg_netto = [NETTO["Woonkamer"], NETTO["Slaapkamer"]]
vg_bruto = [BRUTO["Woonkamer"], BRUTO["Slaapkamer"]]
vg_vorm = product("IfcSpatialZone", "Verblijfsgebied", {"Netto Inhoud": vg_netto, "Bruto Inhoud": vg_bruto},
                  ObjectType="Verblijfsgebied", PredefinedType="USERDEFINED")
begrip(vg_vorm, "Verblijfsgebied", "verblijfsgebied")
quantities(vg_vorm, "Qto_Begrippenkader", NetVolume=sum(volume(*g) for g in vg_netto),
           GrossVolume=sum(volume(*g) for g in vg_bruto))
gf_vorm = product("IfcSpatialZone", "Woonfunctie", {"Bruto Inhoud": [GEBOUW_BRUTO]},
                  ObjectType="Gebruiksfunctie", PredefinedType="USERDEFINED", LongName="woonfunctie")
begrip(gf_vorm, "Gebruiksfunctie", "gebruiksfunctie")
quantities(gf_vorm, "Qto_Begrippenkader", GrossVolume=v_gebouw_bruto)
reference(storey, [lz, vg_vorm, gf_vorm], "gebieden met een eigen vorm op de bouwlaag")


def zone(naam, gebiedsoort, anchor, leden, longname=None):
    z = ent("IfcZone", GlobalId=gid(), Name=naam, ObjectType=gebiedsoort, LongName=longname)
    begrip(z, gebiedsoort, anchor)
    group(z, leden)
    return z


wand_a_delen = [d for d in delen_per_ruimte["Woonkamer"] + delen_per_ruimte["Slaapkamer"] if "Tussenwand A" in d.Name]
verblijfsgebied = zone("Verblijfsgebied", "Verblijfsgebied", "verblijfsgebied",
                       [vg_vorm, spaces["Woonkamer"], spaces["Slaapkamer"], lz] + wand_a_delen)
functiegebied = zone("Functiegebied", "Functiegebied", "functiegebied", [spaces["Berging"]])
gebruiksgebied = zone("Gebruiksgebied", "Gebruiksgebied", "gebruiksgebied", [verblijfsgebied, functiegebied])
woonfunctie = zone("Woonfunctie", "Gebruiksfunctie", "gebruiksfunctie", [gf_vorm, gebruiksgebied, spaces["Hal"]],
                   longname="woonfunctie")
props(woonfunctie, "Pset_Begrippenkader", Gebruiksfunctiesoort=("IfcLabel", "woonfunctie"))
brandcompartiment = zone("Brandcompartiment", "Brandcompartiment", "brandcompartiment",
                         list(spaces.values()) + constructieruimten)
eenheid = zone("Woning", "Eigendoms- & gebruikseenheid", "eigendoms---gebruikseenheid", [woonfunctie, terras])

for anchor, (ref, objs) in BEGRIP.items():
    ent("IfcRelAssociatesClassification", GlobalId=gid(), RelatingClassification=ref, RelatedObjects=objs)

pad = os.path.join(OUT, "voorbeeldhuis.ifc")
f.write(pad)
# Dezelfde inhoud in IFC4 (ADD2 TC1) voor tools die IFC 4.3 nog niet lezen (bijv. BlenderBIM in Blender 3.4).
# Alle gebruikte entiteiten hebben in IFC4 dezelfde attributen; alleen de schemanaam verschilt.
# (IfcClassification.Specification heet in IFC4 Location, op dezelfde plaats.)
# Eén aanpassing: BlenderBIM 3.4 kan geen IfcSpatialZone aan die met IfcRelAggregates uit andere zones bestaat
# (constructieruimte -> constructieruimtedelen, elementruimte -> elementruimtedelen). In de IFC4-variant is die
# deel-relatie daarom een IfcRelNests. Het IFC 4.3-bestand houdt de aggregatie.
pad4 = os.path.join(OUT, "voorbeeldhuis_ifc4.ifc")
tekst = open(pad, encoding="utf-8").read().replace("FILE_SCHEMA(('IFC4X3_ADD2'))", "FILE_SCHEMA(('IFC4'))", 1)
open(pad4, "w", encoding="utf-8").write(tekst)
f4 = ifcopenshell.open(pad4)
for rel in list(f4.by_type("IfcRelAggregates")):
    if rel.RelatingObject.is_a("IfcSpatialZone"):
        f4.create_entity("IfcRelNests", GlobalId=rel.GlobalId, Name=rel.Name or "isDeelVan",
                         RelatingObject=rel.RelatingObject, RelatedObjects=rel.RelatedObjects)
        f4.remove(rel)
f4.write(pad4)

# ------------------------------------------------------------------------------------------------
# Controle van de afleidingsregels en een overzicht in markdown
# ------------------------------------------------------------------------------------------------
fout = []
r = rapport
for rnaam, v in r["ruimten"].items():
    som = sum(dg for cn, rn, dg in r["delen"] if rn == rnaam)
    if abs(v["netto"] + som - v["bruto"]) > 1e-6:
        fout.append(f"R2 {rnaam}: {v['netto']:.3f} + {som:.3f} != {v['bruto']:.3f}")
for cn, v in r["constructies"].items():
    if abs(v["delen"] - v["bruto"]) > 1e-6:
        fout.append(f"R4 {cn}: {v['delen']:.3f} != {v['bruto']:.3f}")
    if v["elementen_netto"] is not None and abs(v["elementen_netto"] - (v["netto"] - v["holten_netto"])) > 1e-6:
        fout.append(f"R6 {cn}")
for cn, ln, eg, en in r["elementen"]:
    s = sum(edg for c2, l2, rn, edg in r["elementdelen"] if c2 == cn and l2 == ln)
    if abs(s - eg) > 1e-6:
        fout.append(f"R10 {cn} {ln}: {s:.3f} != {eg:.3f}")
if abs(sum(v["bruto"] for v in r["ruimten"].values()) - v_gebouw_bruto) > 1e-6:
    fout.append("R7 Σ Bruto Inhoud ruimten != Bruto Inhoud gebouw")
if abs(v_gebouw_bruto - sum(v["netto"] for v in r["ruimten"].values()) - v_gebouw_tarra) > 1e-6:
    fout.append("Tarra gebouw != Bruto - Σ Netto")


def nl(x):
    return f"{x:.3f}".replace(".", ",")


lines = ["| Ruimte | Bbl-rol | Netto Inhoud (m³) | Tarra Inhoud = Σ constructieruimtedelen (m³) | Bruto Inhoud (m³) "
         "| Als geometrie |",
         "| --- | --- | ---: | ---: | ---: | --- |"]
for rnaam, v in r["ruimten"].items():
    lines.append(f"| {rnaam} | {v['rol']} | {nl(v['netto'])} | {nl(v['tarra'])} | {nl(v['bruto'])} | "
                 f"{', '.join(v['geometrie'])} |")
lines.append(f"| **Gebouw** | | {nl(sum(v['netto'] for v in r['ruimten'].values()))} | {nl(v_gebouw_tarra)} | "
             f"**{nl(v_gebouw_bruto)}** | Bruto Inhoud, Tarra Inhoud |")
lines += ["", "| Constructieruimte | Soort | Bruto Inhoud (m³) | Netto Inhoud (m³) | Holten (m³) |",
          "| --- | --- | ---: | ---: | ---: |"]
for cn, v in r["constructies"].items():
    lines.append(f"| {cn} | {v['soort']} | {nl(v['bruto'])} | {nl(v['netto'])} | {nl(v['holten'])} |")
open(os.path.join(OUT, "inhouden.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

print("geschreven:", pad)
print("objecten:", len(f.by_type("IfcSpace")), "IfcSpace,", len(f.by_type("IfcSpatialZone")), "IfcSpatialZone,",
      len(f.by_type("IfcZone")), "IfcZone,", len(f.by_type("IfcBuiltElement")), "bouwelementen")
print("controle afleidingsregels:", "OK" if not fout else fout)


# ------------------------------------------------------------------------------------------------
# Tekening (SVG): twee plattegronden en een doorsnede
# ------------------------------------------------------------------------------------------------
def tekening(pad):
    S = 60
    PW = 8.8 * S
    kleur = {"Woonkamer": "#f4b183", "Slaapkamer": "#a9d18e", "Hal": "#9dc3e6", "Berging": "#ffd966",
             "Terras": "#e2f0d9"}

    def attrs(st):
        return " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in st.items())

    def polygon(pts, **st):
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {attrs(st)}/>'

    def text(x, y, s, size=11, anchor="middle", **st):
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-family="sans-serif" '
                f'{attrs(st)}>{s}</text>')

    def plan(pts, ox, oy):
        return [(ox + (x + 0.4) * S, oy + (6.4 - y) * S) for x, y in pts]

    def first(obj, ctxnaam=None):
        geo = GEOM[obj.id()]
        return geo[ctxnaam] if ctxnaam else next(iter(geo.values()))

    def snede(poly, lo, hi, yc):
        """Doorsnede van een lichaam bij y = yc als veelhoek in (x, z)."""
        xs = []
        for i in range(len(poly)):
            (px, py), (qx, qy) = poly[i - 1], poly[i]
            if (py - yc) * (qy - yc) <= 0 and py != qy:
                xs.append(px + (yc - py) / (qy - py) * (qx - px))
            elif py == qy == yc:
                xs += [px, qx]
        if len(xs) < 2 or max(xs) - min(xs) < 1e-9:
            return []
        xa, xb = min(xs), max(xs)
        xr = [xa] + ([NOK] if xa < NOK < xb else []) + [xb]
        return [(x, z_at(lo, x)) for x in xr] + [(x, z_at(hi, x)) for x in xr[::-1]]

    out = ['<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           '<line x1="0" y1="0" x2="0" y2="6" stroke="#333" stroke-width="1"/></pattern></defs>']
    breedte = 2 * PW + 40
    # --- plattegronden
    for k, ox in enumerate((0, PW + 40)):
        oy = 10
        titel = ["Ruimten (netto) en constructieruimtedelen",
                 "Elementruimtedelen, inwendige constructieruimte, leefzone"][k]
        out.append(text(ox + PW / 2, 16, titel, 13, font_weight="bold"))
        for sp in f.by_type("IfcSpace"):
            pts = rect(*RUIMTEN[sp.Name][2]) if sp.Name in RUIMTEN else rect(*TERRAS)
            out.append(polygon(plan(pts, ox, oy), fill=kleur[sp.Name], stroke="#555", stroke_width=0.8))
            if k == 0:
                cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
                (tx, ty), = plan([(cx, cy)], ox, oy)
                out.append(text(tx, ty - 4, sp.Name, 12, font_weight="bold"))
                out.append(text(tx, ty + 12, sp.ObjectType, 10))
        for z in f.by_type("IfcSpatialZone"):
            rn = z.Name.split("– ")[-1]
            if k == 0 and z.ObjectType == "Constructieruimtedeel" and rn in kleur and "Dak" not in z.Name \
                    and "vloer" not in z.Name:
                for poly, _, _ in first(z):
                    out.append(polygon(plan(poly, ox, oy), fill=kleur[rn], stroke="#333", stroke_width=0.6))
                    out.append(polygon(plan(poly, ox, oy), fill="url(#h)", fill_opacity=0.35, stroke="none"))
            if k == 1 and z.ObjectType == "Elementruimtedeel":
                for poly, _, _ in first(z):
                    out.append(polygon(plan(poly, ox, oy), fill=kleur[rn], stroke="#333", stroke_width=0.5))
            if k == 1 and z.ObjectType == "Inwendige constructieruimte":
                for poly, _, _ in first(z):
                    out.append(polygon(plan(poly, ox, oy), fill="#bbbbbb", stroke="#333", stroke_width=0.5))
            if k == 1 and z.ObjectType == "Leefzone":
                for poly, _, _ in first(z):
                    out.append(polygon(plan(poly, ox, oy), fill="none", stroke="#c00000", stroke_width=2,
                                       stroke_dasharray="6 4"))
                    (tx, ty), = plan([(sum(p[0] for p in poly) / 4, sum(p[1] for p in poly) / 4)], ox, oy)
                    out.append(text(tx, ty, "leefzone", 11, fill="#c00000"))
        for o in f.by_type("IfcOpeningElement"):
            for poly, _, _ in first(o):
                out.append(polygon(plan(poly, ox, oy), fill="white", stroke="#333", stroke_width=0.8))
        if k == 0:  # snijlijn
            (ax, ay), (bx, by) = plan([(-0.3, 5.0), (8.3, 5.0)], ox, oy)
            out.append(f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#000" stroke-width="1.2" '
                       f'stroke-dasharray="10 4 2 4"/>')
            out.append(text(ax + 6, ay - 5, "A", 12, font_weight="bold"))
            out.append(text(bx - 6, by - 5, "A", 12, font_weight="bold"))
    # --- doorsnede A-A bij y = 4,5 (woonkamer en slaapkamer)
    yc, SX, oy0 = 5.0, 1.6 * S, 10 * S + 40
    zmax = Z_GOOT + DAK_DIKTE + HELLING * NOK

    def sec(pts):
        return [(40 + (x + 0.3) * SX, oy0 + (zmax + 0.4 - z) * SX) for x, z in pts]

    out.append(text(breedte / 2, oy0 - 8, "Doorsnede A-A: Netto, Tarra en Bruto Inhoud van woonkamer en slaapkamer, en Bruto Inhoud gebouw", 13, font_weight="bold"))
    for rn in ("Woonkamer", "Slaapkamer"):
        for cn, g in DELEN[rn]:
            pts = snede(*g, yc)
            if pts:
                out.append(polygon(sec(pts), fill=kleur[rn], stroke="#333", stroke_width=0.6))
                out.append(polygon(sec(pts), fill="url(#h)", fill_opacity=0.35, stroke="none"))
        out.append(polygon(sec(snede(*NETTO[rn], yc)), fill=kleur[rn], stroke="#555", stroke_width=1))
        pts = snede(*NETTO[rn], yc)
        cx = sum(p[0] for p in pts) / len(pts)
        (tx, ty), = sec([(cx, 1.3)])
        out.append(text(tx, ty, f"{rn}: Netto Inhoud", 12, font_weight="bold"))
    for rn, dash in (("Woonkamer", "8 4"), ("Slaapkamer", "8 4")):
        out.append(polygon(sec(snede(*BRUTO[rn], yc)), fill="none", stroke="#1f4e79", stroke_width=2.2,
                           stroke_dasharray=dash))
    out.append(polygon(sec(snede(*GEBOUW_BRUTO, yc)), fill="none", stroke="#000", stroke_width=1.2))
    (lx, ly), = sec([(-0.25, Z_VLOER - 0.25)])
    out.append(text(lx, ly + 10, "Gearceerd: Tarra Inhoud (constructieruimtedelen van de ruimte). Blauw gestippeld: "
                                 "Bruto Inhoud van de ruimte. Zwart: Bruto Inhoud gebouw, tot de buitenkant van het dak.",
                    11, "start"))
    for i, regel in enumerate([
            "Plattegrond links: gearceerd = constructieruimtedeel in de kleur van de ruimte waar het bij hoort "
            "(gevel over de volle dikte, tussenwand tot het hart). Wit: opening.",
            "Plattegrond rechts: elementruimtedelen (buitenblad, isolatie, binnenblad) per ruimte; de spouw is een "
            "holte zonder elementruimte. Rood gestippeld: leefzone."]):
        out.append(text(10, 10 * S + 2 + i * 15, regel, 11, "start"))
    hoogte = oy0 + (zmax + 0.4 - Z_VLOER + 0.6) * SX + 20
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{breedte:.0f}" height="{hoogte:.0f}" '
           f'viewBox="0 0 {breedte:.0f} {hoogte:.0f}"><rect width="100%" height="100%" fill="white"/>'
           + "".join(out) + "</svg>")
    open(pad, "w", encoding="utf-8").write(svg)


tekening(os.path.join(OUT, "voorbeeldhuis_plattegrond.svg"))
print("tekening:", os.path.join(OUT, "voorbeeldhuis_plattegrond.svg"))
