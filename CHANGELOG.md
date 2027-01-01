# Changelog

## 0.1.0 — 2027-01-01 (draft, not yet released)

### Fixed
- github.io mirror: rooms without their own mirror now link to the apex; the homepage link points to the apex.
- Gauge bars now follow slice values instead of hard-coded widths.
- `.github/workflows/mirror.yml`: the push trigger on `main` now covers the page, slice, build, workflow and docs paths, so the slice lock runs on every relevant push.

### Changed
- FLYWHEEL.md: slice entry count corrected from 25 to 29.
- README.md: file list, build step, bar-lock check and trigger paths added.
- Added agent.md: rigid release SOP, preview gate, rollback in a PR and guardrails.
- Added CHANGELOG.md (0.1.0).

### Guardrails
- `build_slice.py` validates every gauge `bar` (integer 0–100) and fails when the fallback numbers or bar widths in `index.html` differ from `slice.json`.
- `build_slice.py --check` verifies the slice hash and the page bar lock without writing; `.github/workflows/mirror.yml` runs it on pull requests and on `main`.
- Previews are not created or redeployed while a PR is pending. The preview route needs owner approval (issue #12).
- Trailing newlines added to edited files.

### Notes
- Apex slice wayback wrapping is left unchanged; the apex router rewrites `central_catalogue` and two room mirror URLs on the way out. Recorded here for tracking only.
- WebMCP tools are injected by the apex router (`/_cedwyn/agent-tools.js`) and are not changed here. The slice is read-only and keeps Parcel A and Parcel B distinct.
- 59 vs 71 rooms stays an open question until the canonical source decides. MU-636 keeps one canonical issue (#8 or #9).
