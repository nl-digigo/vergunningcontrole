// ReSpec configuration — GeoBIM Permitting Toolkit (English)
// digiGO house style (stichting-crow ReSpec), like the other publications under docs/.
// The Dutch version (../js/config.js) is the leading version; keep both in step.
// The bibliography is in ../js/biblio.js (shared with the Dutch version) and is loaded before this file.
var respecConfig = {
  //-- Versioning: this configuration belongs to version v1 (docs/toolkit/v1/en/).
  //-- A new version gets its own folder (v2/, v3/, ...); older versions are kept.
  specStatus: "DRAFT",
  license: "cc-by",
  shortName: "vergunningscontrole/toolkit-en",
  imprint: "digigo",
  subtitle: "Seventeen checks for building applications, from rule text to machine-readable rule",
  publishDate: "2026-09-25",
  authors: [
    { name: "Policy Measure 13 project team", company: "VNG", companyURL: "https://vng.nl" }
  ],
  editors: [
    { name: "Siham El Yamani", company: "VNG", companyURL: "https://vng.nl" }
  ],
  otherLinks: [
    { key: "Version", data: [{ value: "v1 (this version)" }, { value: "All versions", href: "../../" }, { value: "All publications", href: "../../../" }] },
    { key: "Project lead", data: [{ value: "Jeroen de Ruig (VNG)" }] },
    { key: "Other language", data: [{ value: "Nederlandse versie", href: "../" }] }
  ],
  latestVersion: null,
  github: "https://github.com/nl-digigo/vergunningcontrole",
  lint: { "no-unused-dfns": false },
  noRecTrack: true,
  logos: [],
  maxTocLevel: 2,
  localBiblio: toolkitBiblio
};
