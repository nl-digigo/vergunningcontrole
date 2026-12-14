// ReSpec configuration Machine-readable rules Omgevingsvergunning (English, machine-translated)
var respecConfig = {
  //-- Versioning: this configuration belongs to version v1 (docs/regels-omgevingsvergunning/v1/en/).
  //-- A new version gets its own folder (v2/, v3/, ...); older versions are kept.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/regels-omgevingsvergunning-en",
  imprint: "digigo",
  subtitle: "SPARQL and SHACL for the automated check of an environmental permit application with a 3D information model (machine-translated; the Dutch version is authoritative)",
  publishDate: "2026-11-09",
  // version: 0.1.0 (draft) — translation of the Dutch 0.1.0
  authors: [
    { name: "Vereniging van Nederlandse Gemeenten", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Peter Bonsma", company: "RDF Ltd", note: "SPARQL and SHACL" },
    { name: "Siham El Yamani", company: "VNG", note: "rule interpretation and pseudocode" }
  ],
  otherLinks: [
    { key: "Version", data: [{ value: "v1 (this version)" }, { value: "All versions", href: "../../" }, { value: "All publications", href: "../../../" }] },
    { key: "Project management", data: [{ value: "Jeroen de Ruig" }] }
  ],
  latestVersion: null,
  github: null,
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2,
  localBiblio: {
    "SPARQL11": { title: "SPARQL 1.1 Query Language / Update", href: "https://www.w3.org/TR/sparql11-overview/", publisher: "W3C" },
    "SHACL": { title: "Shapes Constraint Language (SHACL)", href: "https://www.w3.org/TR/shacl/", publisher: "W3C" }
  }
};
