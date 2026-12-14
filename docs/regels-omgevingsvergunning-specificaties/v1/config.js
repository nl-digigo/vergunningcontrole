// ReSpec-configuratie Machineleesbare regels Omgevingsvergunning – specificaties
var respecConfig = {
  //-- Versiebeheer: deze configuratie hoort bij versie v1 (docs/regels-omgevingsvergunning-specificaties/v1/).
  //-- Een nieuwe versie krijgt een eigen map (v2/, v3/, ...); oudere versies blijven bewaard.
  //-- docs/regels-omgevingsvergunning-specificaties/index.html stuurt door naar de nieuwste versie.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/regels-omgevingsvergunning-specificaties",
  imprint: "digigo",
  subtitle: "de SPARQL- en SHACL-bestanden van de BM13-regelcodering (laag 4), per check en per bestand",
  publishDate: "2026-12-14",
  // versie: 0.1.0 (concept)
  authors: [
    { name: "Vereniging van Nederlandse Gemeenten", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Peter Bonsma", company: "RDF Ltd", note: "SPARQL en SHACL" },
    { name: "Siham El Yamani", company: "VNG", note: "regelinterpretatie en pseudocode" }
  ],
  otherLinks: [
    { key: "Versie", data: [{ value: "v1 (deze versie)" }, { value: "Alle versies", href: "../" }, { value: "Alle publicaties", href: "../../" }] },
    { key: "Projectleiding", data: [{ value: "Jeroen de Ruig" }] },
    { key: "Andere taal", data: [{ value: "English", href: "en/" }] }
  ],
  latestVersion: "https://nl-digigo.github.io/vergunningcontrole/regels-omgevingsvergunning-specificaties/",
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2,
  localBiblio: {
    "SPARQL11": { title: "SPARQL 1.1 Query Language / Update", href: "https://www.w3.org/TR/sparql11-overview/", publisher: "W3C" },
    "SHACL": { title: "Shapes Constraint Language (SHACL)", href: "https://www.w3.org/TR/shacl/", publisher: "W3C" }
  }
};
