// ReSpec-configuratie Begrippenkader ruimten voor vergunningcontrole
var respecConfig = {
  //-- Versiebeheer: deze configuratie hoort bij versie v1 (docs/begrippenkader-ruimten/v1/).
  //-- Een nieuwe versie krijgt een eigen map (v2/, v3/, ...); oudere versies blijven bewaard.
  //-- docs/begrippenkader-ruimten/index.html stuurt door naar de nieuwste versie.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/begrippenkader-ruimten",
  imprint: "digigo",
  subtitle: "ruimtelijke begrippen voor de controle van gebouwmodellen bij vergunningverlening, volgens NL-SBB",
  publishDate: "2026-12-14",
  // versie: 0.1.0 (concept)
  editors: [
    { name: "Rolf Jonker" }
  ],
  otherLinks: [
    { key: "Versie", data: [{ value: "v1 (deze versie)" }, { value: "Alle versies", href: "../" }, { value: "Alle publicaties", href: "../../" }] },
    { key: "Opgesteld als input voor", data: [{ value: "VNG Beleidsmaatregel 13 – vergunningcontrole met BIM" }] },
    { key: "Andere taal", data: [{ value: "English", href: "en/" }] }
  ],
  latestVersion: "https://nl-digigo.github.io/vergunningcontrole/begrippenkader-ruimten/",
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 3,
  localBiblio: {
    "NL-SBB": { title: "NL-SBB – Standaard voor het beschrijven van begrippen", href: "https://docs.geostandaarden.nl/nl-sbb/nl-sbb/", publisher: "Geonovum", date: "2024-10-10" },
    "NEN2580": { title: "NEN 2580 Oppervlakten en inhouden van gebouwen – Termen, definities en bepalingsmethoden", publisher: "NEN" }
  }
};
