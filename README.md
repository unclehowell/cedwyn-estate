# cedwyn-estate

Cedwyn Estate hub webapp. Served at https://bucklerfamily.estate/estate/ with a github.io fallback mirror at https://unclehowell.github.io/cedwyn-estate/.

## Files

- `index.html` — hub page: five gauges, four tracks, four open questions, finding status, room links.
- `data/source.json` — single hand-maintained source.
- `build_slice.py` — generates `slice.json` from `data/source.json`.
- `slice.json` — generated backend slice. Do not edit by hand.
- `.github/workflows/mirror.yml` — source guard.

## Build

```
python3 build_slice.py
```

This regenerates `slice.json` (29 entries) and its SHA-256.