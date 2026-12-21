# Laadpaal dashboard

Interactief dashboard voor laadsessies van een Powerdale Nexxtender-laadpaal, gegenereerd uit de ruwe CDR-export (hex-logs) van de Gaai-app.

## Bestanden
- `nexxtender-dashboard.html` — zelfstandig dashboard (openen in browser; Chart.js via CDN). Bevat de sessiedata ingebouwd.
- `sessions.json` — gedecodeerde laadsessies (start, stop, duur, Wh/kWh, stopreden).
- `decode_cdr.py` — script dat nieuwe CDR-exports decodeert naar `sessions.json`.

## Data
- 39 laadsessies (jul–dec, klok van de paal staat op 2026), totaal **797,024 kWh**.
- Meterstanden zijn in Wh; per sessie omgerekend naar kWh: (eindstand − beginstand) / 1000.
- 5 sessies hebben 0 kWh (afgebroken, stopreden 0x40) — bewaard in de data, standaard verborgen in het dashboard.
- Geen badge-/laadpas-ID's aanwezig in de export (autorisatieveld leeg).

## Nieuwe data verwerken
```bash
python3 decode_cdr.py 2145-00079-B1_CDR_<timestamp>.txt sessions.json
```
Plaats daarna de nieuwe `sessions.json` in `const SESSIONS = [...]` in het dashboard (of laad het bestand dynamisch).
