// ReSpec-configuratie ILS Omgevingsvergunning – specificaties
var respecConfig = {
  //-- Versiebeheer: deze configuratie hoort bij versie v1 (docs/ils-omgevingsvergunning-specificaties/v1/).
  //-- Een nieuwe versie krijgt een eigen map (v2/, v3/, ...); oudere versies blijven bewaard.
  //-- docs/ils-omgevingsvergunning-specificaties/index.html stuurt door naar de nieuwste versie.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/ils-omgevingsvergunning-specificaties",
  imprint: "digigo",
  subtitle: "de IDS-deelspecificaties van de ILS Omgevingsvergunning, per check en per specificatie",
  publishDate: "2026-12-14",
  // versie: 0.1.0 (concept)
  authors: [
    { name: "Vereniging van Nederlandse Gemeenten", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Lex Ransijn", company: "VDCbase", companyURL: "https://vdcbase.com" }
  ],
  otherLinks: [
    { key: "Versie", data: [{ value: "v1 (deze versie)" }, { value: "Alle versies", href: "../" }, { value: "Alle publicaties", href: "../../" }] },
    { key: "Projectleiding", data: [{ value: "Jeroen de Ruig" }] },
    { key: "Andere taal", data: [{ value: "English", href: "en/" }] }
  ],
  latestVersion: "https://nl-digigo.github.io/vergunningcontrole/ils-omgevingsvergunning-specificaties/",
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2,
  localBiblio: {
    "IDS": { title: "Information Delivery Specification 1.0", href: "https://github.com/buildingSMART/IDS", publisher: "buildingSMART International" },
    "IFC43": { title: "ISO 16739-1:2024 Industry Foundation Classes (IFC 4.3)", href: "https://ifc43-docs.standards.buildingsmart.org/", publisher: "buildingSMART International" }
  }
};
