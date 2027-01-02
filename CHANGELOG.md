# Changelog

## [Unreleased]

### Changed
- PR #10 preview moved to the separate `cedwyn-labs` Cloudflare account on 2 Jan 2027. The version-specific preview is `https://24595e85-cedwyn-estate-preview.cedwyn-labs.workers.dev/`; HTTP 200 and exact branch/commit headers were verified. The former primary-account preview Worker was removed after verification. No apex route, DNS or production Worker was changed.

## 0.1.0 — 2027-01-01 (draft, not yet released)

### Fixed
- github.io mirror: rooms without their own mirror now link to the apex; the homepage link points to the apex.
- Gauge bars now follow slice values instead of hard-coded widths.
- `.github/workflows/mirror.yml`: the push trigger on `main` now covers the page, slice, build, workflow and docs paths, so the slice lock runs on every relevant push.

### Changed
- FLYWHEEL.md: slice entry count corrected from 25 to 29.
- README.md: file list, build step, bar-lock check, trigger paths, preview route and watch channel added.
- Added agent.md: rigid release SOP, watch MCP channel, preview route and rollback, guardrails, 59-vs-71 room evidence list and MU-636 recommendation.
- Added CHANGELOG.md (0.1.0).

### Guardrails
- `build_slice.py` validates every gauge `bar` (integer 0–100) and fails when the fallback numbers or bar widths in `index.html` differ from `slice.json`.
- `build_slice.py --check` verifies the slice hash and the page bar lock without writing; `.github/workflows/mirror.yml` runs it on pull requests and on `main`.
- Previews use Worker `cedwyn-estate-preview` in the separate `cedwyn-labs` Cloudflare account because the primary account has reached its Pages project limit. The stable host is `https://cedwyn-estate-preview.cedwyn-labs.workers.dev/`; each PR version has its own `cedwyn-labs.workers.dev` hostname. The primary-account preview Worker was removed after the secondary endpoint was verified on 2 Jan 2027. A preview is a Worker version of the PR branch; rollback deletes that version (or the Worker). Verify externally before sharing a URL. Previews are not merges or deploys.
- Trailing newlines added to edited files.

### Notes
- Apex slice wayback wrapping is left unchanged; the apex router rewrites `central_catalogue` and two room mirror URLs on the way out. Recorded here for tracking only.
- WebMCP tools are injected by the apex router (`/_cedwyn/agent-tools.js`) and are not changed here. The slice is read-only and keeps Parcel A and Parcel B distinct.
- 59 vs 71 rooms stays an open owner question. The room-by-room evidence list is in `agent.md`; this change does not choose a canonical count. Evidence: `/webapps/index.json` v3.0.0 lists 71 rooms; `data/site-areas.json` has `parcel_total` 59, `area_count` 41 and `source_theme_count` 46.
- MU-636: recommendation is #8 as canonical and #9 to close against it after owner approval. Neither issue is closed here.
- Watch MCP is the primary channel. The watch seat token has not arrived; GitHub fallback is in use and the token is stated as missing.
