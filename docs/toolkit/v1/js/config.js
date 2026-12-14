// ReSpec-configuratie — Toolkit Vergunningverlening met GeoBIM (Nederlands)
// digiGO-huisstijl (stichting-crow ReSpec), gelijk aan de andere publicaties onder docs/.
// De bronnenlijst staat in js/biblio.js (gedeeld met de Engelse versie) en wordt vóór dit bestand geladen.
var respecConfig = {
  //-- Versiebeheer: deze configuratie hoort bij versie v1 (docs/toolkit/v1/).
  //-- Een nieuwe versie krijgt een eigen map (v2/, v3/, ...); oudere versies blijven bewaard.
  //-- docs/toolkit/index.html stuurt door naar de nieuwste versie.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/toolkit",
  imprint: "digigo",
  subtitle: "Zeventien checks voor bouwaanvragen, van regeltekst tot machineleesbare regel",
  publishDate: "2026-09-25",
  // type: handreiking
  authors: [
    { name: "Projectteam Beleidsmaatregel 13", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Siham El Yamani", company: "VNG", companyURL: "https://vng.nl" }
  ],
  otherLinks: [
    { key: "Versie", data: [{ value: "v1 (deze versie)" }, { value: "Alle versies", href: "../" }, { value: "Alle publicaties", href: "../../" }] },
    { key: "Projectleiding", data: [{ value: "Jeroen de Ruig (VNG)" }] },
    { key: "Andere taal", data: [{ value: "English version", href: "en/" }] }
  ],
  latestVersion: "https://nl-digigo.github.io/vergunningcontrole/toolkit/",
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2,
  localBiblio: toolkitBiblio
};
