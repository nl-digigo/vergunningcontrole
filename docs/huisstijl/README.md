# Huisstijl tabellen

Gedeelde tabelopmaak voor alle ReSpec-publicaties onder `docs/`. Elke `index.html` (NL en EN) laadt:

```html
<!-- Huisstijl tabellen (gedeeld door alle publicaties): docs/huisstijl/ -->
<link rel="stylesheet" href="../../huisstijl/tabellen.css">      <!-- EN: ../../../huisstijl/ -->
<script src="../../huisstijl/tabellen.js" defer></script>
```

| Bestand | Inhoud |
|---|---|
| `tabellen.css` | Opmaak van alle tabellen: kopregel, randen, rijen, code en labels in cellen, IDS-blokken, en `td.afbeelding` voor cellen met een afbeelding. |
| `tabellen.js` | Geeft tabellen een scroll-omhulsel, herkent kolomtypen (links, vinkjes, ja/nee, kardinaliteit) en zet die om in labels; geeft IDS-blokken een knop om de XML te tonen en te kopiëren. Klassen en variabelen gebruiken het voorvoegsel `hs-`. |

## Afspraken

- Schrijf tabellen in markdown of als gewone `<table>`; geef ze **geen** inline `style`-attributen of eigen tabelklassen.
- Een cel met een afbeelding krijgt `class="afbeelding"`.
- Wijzigingen in de huisstijl gelden voor alle publicaties tegelijk: bekijk na een wijziging minstens de ILS Omgevingsvergunning, de Toolkit en het Begrippenkader lokaal.
- Publicatie-eigen opmaak die geen tabel is (bijv. `css/toolkit-geobim.css`) blijft bij de publicatie zelf.
