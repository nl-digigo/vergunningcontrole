// ReSpec configuration ILS for the environmental permit – specifications (English)
var respecConfig = {
  //-- Versioning: this configuration belongs to version v1 (docs/ils-omgevingsvergunning-specificaties/v1/en/).
  //-- A new version gets its own folder (v2/, v3/, ...); older versions are kept.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/ils-omgevingsvergunning-specificaties-en",
  imprint: "digigo",
  subtitle: "the IDS sub-specifications of the ILS Omgevingsvergunning, per check and per specification (machine-translated; the Dutch version is authoritative)",
  publishDate: "2026-12-14",
  authors: [
    { name: "Vereniging van Nederlandse Gemeenten", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Lex Ransijn", company: "VDCbase", companyURL: "https://vdcbase.com" }
  ],
  otherLinks: [
    { key: "Version", data: [{ value: "v1 (this version)" }, { value: "All versions", href: "../../" }, { value: "All publications", href: "../../../" }] },
    { key: "Dutch version", data: [{ value: "Nederlandse versie", href: "../" }] }
  ],
  latestVersion: null,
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
