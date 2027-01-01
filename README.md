# cedwyn-estate

Cedwyn Estate hub webapp. Served at https://bucklerfamily.estate/estate/ with a github.io fallback mirror at https://unclehowell.github.io/cedwyn-estate/.

## Files

- `index.html` — hub page: five gauges, four tracks, four open questions, finding status, room links.
- `data/source.json` — single hand-maintained source, including each gauge's `value` and `bar` (0–100).
- `build_slice.py` — generates `slice.json` from `data/source.json` and checks the page bar lock.
- `slice.json` — generated backend slice. Do not edit by hand.
- `.github/workflows/mirror.yml` — source guard and slice/bar-lock check. Runs on pull requests and on pushes to `main` that change any of these files or the docs.
- `FLYWHEEL.md` — this webapp's update cycle and fallback mirror rules.
- `agent.md` — rigid agent SOP: release path, preview gate, rollback in a PR, guardrails.
- `CHANGELOG.md` — version history.

## Build and check

```
python3 build_slice.py
python3 build_slice.py --check
```

`python3 build_slice.py` regenerates `slice.json` (29 entries) and its SHA-256, then verifies that the fallback numbers and bar widths in `index.html` equal the slice values. It fails if they differ.

`python3 build_slice.py --check` writes nothing. It verifies that `slice.json` matches `data/source.json` and that the page bar lock holds. CI runs it on pull requests and on `main`.
