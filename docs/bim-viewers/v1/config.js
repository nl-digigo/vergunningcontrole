// ReSpec-configuratie Softwarelijst BIM-viewers
var respecConfig = {
  //-- Versiebeheer: deze configuratie hoort bij versie v1 (docs/bim-viewers/v1/).
  //-- Een nieuwe versie krijgt een eigen map (v2/, v3/, ...); oudere versies blijven bewaard.
  //-- docs/bim-viewers/index.html stuurt door naar de nieuwste versie.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/bim-viewers",
  imprint: "digigo",
  subtitle: "overzicht van BIM-viewers waarmee gemeenten een IFC-bestand kunnen openen en verkennen",
  publishDate: "2026-12-14",
  // versie: 0.1.0 (concept)
  authors: [
    { name: "Vereniging van Nederlandse Gemeenten", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Projectteam Beleidsmaatregel 13", company: "VNG", companyURL: "https://vng.nl" }
  ],
  otherLinks: [
    { key: "Versie", data: [{ value: "v1 (deze versie)" }, { value: "Alle versies", href: "../" }, { value: "Alle publicaties", href: "../../" }] },
    { key: "Projectleiding", data: [{ value: "Jeroen de Ruig" }] },
    { key: "Andere taal", data: [{ value: "English", href: "en/" }] }
  ],
  latestVersion: "https://nl-digigo.github.io/vergunningcontrole/bim-viewers/",
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2
};
