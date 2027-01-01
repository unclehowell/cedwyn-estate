# Agent operating SOP — cedwyn-estate

This file is the standing SOP for every agent working on this repository. It is rigid. Only an express instruction from the owner can bypass a step. Do not decide owner questions yourself.

## Release path

1. Work stays in a pull request. Update the pending PR. Never open a parallel PR for the same work.
2. Never redeploy a preview while a PR is pending. Generate one preview from the PR branch, after owner approval of the preview route (tracked in issue #12).
3. Keep `CHANGELOG.md`, `README.md` and `agent.md` in the same PR as the code change.
4. Show the Cloudflare preview to the owner before deploy. No preview URL is shared until it is live and checked on both the apex and the mirror.
5. Merge only after owner approval.
6. After merge, re-release with a +0.0.1 semantic version bump (0.1.0 -> 0.1.1). The version, tag and release notes follow the merge, not before it.
7. Auto-merge is allowed only after 4 hours with no activity on the PR. Any new commit, comment or review resets the 4-hour timer.
8. Verify the live result (apex https://bucklerfamily.estate/estate/ and mirror https://unclehowell.github.io/cedwyn-estate/) after release. Do not claim unverified behaviour.

## Rollback

Rollback goes through a pull request. Never force-push `main` and never hand-edit `slice.json`.

1. Open a rollback PR from a new branch (or from the pending PR branch if the PR is still open).
2. Revert the bad commit with `git revert <commit>` or restore the files from the last good release.
3. If `data/source.json` changed, restore it from the last good commit, then run `python3 build_slice.py` so `slice.json` matches. Never edit `slice.json` by hand.
4. Run `python3 build_slice.py --check`. It must pass.
5. Add a `CHANGELOG.md` note that says what was reverted and why.
6. Ask the owner for approval, merge, then re-release with a +0.0.1 version bump. Verify the rendered apex and mirror after release, and record the result in the canonical issue.

## Gates

- No merge, deploy, publish, tag, release, email or payment without owner approval.
- The preview route needs owner approval (issue #12). Apex is served by the `bfe-apex-router` Worker; the mirror is GitHub Pages from `main`.
- Previews must not be created or redeployed from this repo until the owner approves the route.

## Guardrails

- Suspected, not alleged. Keep happened, court-decided, suspected and unproved separate. No finding without primary evidence.
- Parcel A and Parcel B stay distinct. Never add Parcel B as Parcel A.
- Catalogue scope is Parcel A, Parcel B, Parcel A1 and Parcel C only. Other items, including Kissed Frogs, stay quarantined.
- Dual-database status stays explicit.
- Dashboard gauges and bars only; text lives in modals only.
- `data/source.json` is the single source. `slice.json` is generated. `build_slice.py --check` locks the gauge values and the bar widths in `index.html` to the slice values.
- WebMCP tools are injected by the apex router (`/_cedwyn/agent-tools.js`) only. This repository adds no agent tools or write paths.
- Never Proton. Never Tab. One approval bundle, never repeated prompts.
- Lodge actionable findings as canonical GitHub issues in `unclehowell/cedwyn-estate`. One canonical issue per workstream; no duplicates.
- Muse is a messenger. Relayed asks are reported, not decided.
- Muse Chats API is not published and has no URL. Adopt the API and WebMCP manifest once published.

## Open owner questions

- 59 or 71 rooms: the canonical source decides. Do not decide here.
- Preview route (issue #12): owner approval needed. Do not decide here.
- MU-636: keep one canonical issue (#8 or #9); consolidate the other. Do not create a third.
