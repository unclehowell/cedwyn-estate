# cedwyn-estate

Cedwyn Estate hub webapp. Served at https://bucklerfamily.estate/estate/ with a github.io fallback mirror at https://unclehowell.github.io/cedwyn-estate/.

## Files

- `index.html` — hub page: five gauges, four tracks, four open questions, finding status, room links.
- `data/source.json` — single hand-maintained source, including each gauge's `value` and `bar` (0–100).
- `build_slice.py` — generates `slice.json` from `data/source.json` and checks the page bar lock.
- `slice.json` — generated backend slice. Do not edit by hand.
- `.github/workflows/mirror.yml` — source guard and slice/bar-lock check. Runs on pull requests and on pushes to `main` that change any of these files or the docs.
- `FLYWHEEL.md` — this webapp's update cycle and fallback mirror rules.
- `agent.md` — rigid agent SOP: watch MCP channel, release path, preview route, rollback in a PR, guardrails, 59-vs-71 evidence list, MU-636 recommendation.
- `CHANGELOG.md` — version history.

## Build and check

```
python3 build_slice.py
python3 build_slice.py --check
```

`python3 build_slice.py` regenerates `slice.json` (29 entries) and its SHA-256, then verifies that the fallback numbers and bar widths in `index.html` equal the slice values. It fails if they differ.

`python3 build_slice.py --check` writes nothing. It verifies that `slice.json` matches `data/source.json` and that the page bar lock holds. CI runs it on pull requests and on `main`.

## Preview and channel

Current PR #10 preview (2 Jan 2027): https://24595e85-cedwyn-estate-preview.cedwyn-labs.workers.dev/ — HTTP 200, title and source headers verified; branch `fix/estate-hub-mirror-bars-docs`, commit `b1a248f1355177670177ff118ff481373ff2fed7`. The stable preview host is https://cedwyn-estate-preview.cedwyn-labs.workers.dev/.


- Primary channel: watch MCP at https://watch.bucklerfamily.estate/mcp (seat `seen-Freebuff-estate`), pair-by-pair with the paired Muse Estate. GitHub issues and comments are the fallback; hive is the second fallback.
- `WATCH_SEAT_TOKEN` is delivered privately through hive/FAO. Never put it in a file, commit or chat. If it is missing, use the GitHub fallback and state that it is missing.
- Cloudflare previews use Worker `cedwyn-estate-preview` in the separate `cedwyn-labs` account namespace, not a new Pages project. Main content: `https://cedwyn-estate-preview.cedwyn-labs.workers.dev/`. Each PR version has its own host: `https://<version-id-first-8>-cedwyn-estate-preview.cedwyn-labs.workers.dev/`. The original primary-account preview Worker was retired on 2 Jan 2027 after the move was verified. This does not change the apex route.
- Preview responses carry `x-cedwyn-preview` and `cache-control: no-store`. Verify externally before sharing any URL. Rollback is to delete the preview Worker version (or the Worker). Previews are not merges or deploys; the apex still belongs to `bfe-apex-router`.
