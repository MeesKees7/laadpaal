# Laadpaal dashboard

Interactief dashboard voor laadsessies van een Powerdale Nexxtender-laadpaal, gegenereerd uit de ruwe CDR-export (hex-logs) van de Gaai-app.

## Bestanden
- `nexxtender-dashboard.html` — zelfstandig dashboard (openen in browser; Chart.js via CDN). Bevat de sessiedata ingebouwd.
- `sessions.json` — gedecodeerde laadsessies (start, stop, duur, Wh/kWh, stopreden).
- `decode_cdr.py` — script dat nieuwe CDR-exports decodeert naar `sessions.json`.

## Data
- Kosten per sessie = kWh × tarief (standaard € 0,32/kWh, aanpasbaar in het filter en lokaal bewaard in de browser).
- 39 laadsessies (jul–dec, klok van de paal staat op 2026), totaal **797,024 kWh**.
- Meterstanden zijn in Wh; per sessie omgerekend naar kWh: (eindstand − beginstand) / 1000.
- 5 sessies hebben 0 kWh (afgebroken, stopreden 0x40) — bewaard in de data, standaard verborgen in het dashboard.
- Geen badge-/laadpas-ID's aanwezig in de export (autorisatieveld leeg).

## Nieuwe data toevoegen
**In het dashboard zelf (aanbevolen):** ga naar het panel "Nieuwe data toevoegen" en sleep daar een nieuwe CDR-export (.txt) of `sessions.json` naartoe. De site decodeert het bestand in je browser, voegt nieuwe sessies toe (zonder duplicaten) en bewaart alles in localStorage. Met "Herstel oorspronkelijke data" zet je alles terug. De data verlaat je browser niet.

**Via de command line:** `python3 decode_cdr.py <CDR-bestand> sessions.json` — handig als je de ingebouwde data in het bestand zelf wilt vervangen (`const BASE_SESSIONS` in het dashboard).
