# Agent operating SOP — cedwyn-estate

This file is the standing SOP for every agent working on this repository. It is rigid. Only an express instruction from the owner can bypass a step. Do not decide owner questions yourself.

## Channel

- The watch MCP is the primary channel for Estate: `https://watch.bucklerfamily.estate/mcp`. Work is pair-by-pair with the paired Muse Estate counterpart.
- GitHub issues and comments are the fallback channel. Hive is the second fallback.
- Clock in to the watch seat as `seen-Freebuff-estate`, then `accept` or `incapable`. Never Tab.
- Questions, decisions, progress and preview links go on the watch MCP. The Muse counterpart replies there.
- The watch seat token is delivered privately through hive/FAO as `WATCH_SEAT_TOKEN`. Never put it in a file, a command, a commit or chat.
- If `WATCH_SEAT_TOKEN` is missing, use the GitHub fallback (comment on PR #10 or issue #12) and state that the token is missing. Do not invent a token or a watch post.

## Release path

1. Work stays in a pull request. Update the pending PR. Never open a parallel PR for the same work.
2. Never redeploy a preview while a PR is pending. Use one preview per PR head from the PR branch. The preview route is a reversible Cloudflare preview; it is not a merge or a deploy to the apex.
3. Keep `CHANGELOG.md`, `README.md` and `agent.md` in the same PR as the code change.
4. Verify the preview externally before sharing any URL. Show the Cloudflare preview to the owner before deploy. No preview URL is shared until it is live and checked. No VM link or private link; no merge or deploy.
5. Merge only after owner approval.
6. After merge, re-release with a +0.0.1 semantic version bump (0.1.0 -> 0.1.1). The version, tag and release notes follow the merge, not before it.
7. Auto-merge is allowed only after 4 hours with no activity on the PR. Any new commit, comment or review resets the 4-hour timer.
8. Verify the live result (apex https://bucklerfamily.estate/estate/ and mirror https://unclehowell.github.io/cedwyn-estate/) after release. Do not claim unverified behaviour.

## Preview route (issue #12)

The primary account is at its Cloudflare Pages project limit. Previews use Worker **`cedwyn-estate-preview`** in the separate `cedwyn-labs` Cloudflare account (moved 2 Jan 2027 after the initial primary-account preview was verified).

- Main content: `https://cedwyn-estate-preview.cedwyn-labs.workers.dev/`
- PR #10 current version: `https://24595e85-cedwyn-estate-preview.cedwyn-labs.workers.dev/` (branch `fix/estate-hub-mirror-bars-docs`, commit `b1a248f1355177670177ff118ff481373ff2fed7`).
- Per-PR preview: a Worker version of the same script. Each version gets its own hostname: `https://<version-id-first-8>-cedwyn-estate-preview.cedwyn-labs.workers.dev/`
- Original primary-account preview Worker was removed after the new URL returned HTTP 200 and its headers/data slice were checked. The new Worker has no data bindings; it only serves read-only static files.
- The preview serves the PR branch files, not the apex route. It proves the files render, not that the apex wiring is right.
- Preview responses carry `x-cedwyn-preview` and `cache-control: no-store` so they are never mistaken for the live hub.
- Verify externally before relaying a URL: HTTP 200, preview headers, expected title, slice values and (where possible) rendered page.
- Rollback: delete the preview Worker version. If the whole preview Worker must go, delete the Worker `cedwyn-estate-preview`. Never touch the apex Worker `bfe-apex-router` or the live Pages project `cedwyn`.
- Previews are not merged and not deployed to the apex. Merge and deploy still need owner approval.

## Rollback

Rollback goes through a pull request. Never force-push `main` and never hand-edit `slice.json`.

1. Open a rollback PR from a new branch (or from the pending PR branch if the PR is still open).
2. Revert the bad commit with `git revert <commit>` or restore the files from the last good release.
3. If `data/source.json` changed, restore it from the last good commit, then run `python3 build_slice.py` so `slice.json` matches. Never edit `slice.json` by hand.
4. Run `python3 build_slice.py --check`. It must pass.
5. Add a `CHANGELOG.md` note that says what was reverted and why.
6. Ask the owner for approval, merge, then re-release with a +0.0.1 version bump. Verify the rendered apex and mirror after release, and record the result in the canonical issue.

For a preview-only rollback, delete the preview Worker version (or the preview Worker `cedwyn-estate-preview`). This does not change the live hub.

## Gates

- No merge, deploy, publish, tag, release, email or payment without owner approval.
- Previews are allowed on the reversible preview Worker route above. The preview must be verified externally before any URL is shared, and must not be described as a merge or deploy.
- Apex is served by the `bfe-apex-router` Worker; the mirror is GitHub Pages from `main`.
- Trailing newlines on edited files.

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

## Room count: 59 vs 71 — owner decision pending

This is evidence only. This file does not choose 59 or 71. The owner decides the canonical count.

### Source A: 71 rooms

- URL: `https://bucklerfamily.estate/webapps/index.json`
- Schema: `bucklerfamily.webapps/v1`, version `3.0.0`
- `count`: 71. The list has 71 unique paths and 71 unique ids.
- `source`: generated from the 71-webapp carousel list (cw-slotnav) by the estate router, 30 Dec 2026; `/wiki/` retired (301 to `/catalogue/`).
- All 71 entries have `built: true`. Two entries have `worker: true` (slot 55 preservation, slot 57 piano-hero).

### Source B: 59

- URL: `https://raw.githubusercontent.com/unclehowell/bucklerfamily-estate/main/data/site-areas.json`
- Schema: `cedwyn_page_areas/v1`; `area_count`: 41; `source_theme_count`: 46; `parcel_total`: 59.
- `parcel_label_rule`: "Every webapp shows 'NN of 59' in its header (NN = serendipity_slot, 59 = parcel_total)... The canonical list of the estate's 59 parcels is still to be fixed; until then NN is an editorial index, not a plot number."
- The file has 41 area entries: 40 are also in the 71 list; 1 is `wiki` (`/wiki/`), which the 71 registry marks retired. 31 entries in the 71 list are not in the 41-area list. The file has no 59-room list.
- The 41-area list is: wiki, docs, wayback, maps, infographic, ebooks, story, thousand-cuts, fb, arcade, chess, csscpsg, courtdrills, fcg, oldbill, accounts, authorities, wdtk, review, research, qa, projects, app, chat, watchtower, email, dartboard, estate, directory, patagonia, wales, shop, familytree, kissed-frogs, whattheydontsay, blog, hubspot, that-old-chestnut, forensic, garden, releases.

### Source C: split-repo manifest cross-check

- URL: `https://raw.githubusercontent.com/unclehowell/bucklerfamily-estate/main/split-repos.json`
- 76 entries; 74 unique repos. Duplicate repos: `unclehowell/cedwyn-argentina-3d` and `unclehowell/cedwyn-meeting` (two entries each).
- Manifest pages not in the 71 registry paths: `/wales/`, `/argentina/`, `/research/`, `/wiki/`, `/revival-ar/`, `/storytime/`, `/gallery/`, `/internetarchive/`, `/terrain/`, `/2026-10-22/`, `/argentina-3d/`, `/estate-office/`.
- 71 registry slots without an exact manifest page match: 7 thousand-cuts, 19 research, 30 wales, 50 fb2, 54 emails, 59 ico, 71 preservation-reply.

### Room-by-room list (71 registry entries)

One line per registry entry: slot, id, title, path, whether it is in the old 41-area list, and the split-repo manifest match by exact page (`no exact page match` where none).

1. `docs` — Docs · Evidence Catalogue — `/docs/` — old-area list: yes — manifest: cedwyn-docs
2. `wayback` — Wayback Vault — `/wayback/` — old-area list: yes — manifest: cedwyn-wayback
3. `maps` — Map Room — `/maps/` — old-area list: yes — manifest: cedwyn-maps
4. `infographic` — The Land Changing Hands — `/infographic/` — old-area list: yes — manifest: cedwyn-infographic
5. `ebooks` — E-book Shelf — `/ebooks/` — old-area list: yes — manifest: cedwyn-ebooks
6. `story` — The Story & Documentary — `/story/` — old-area list: yes — manifest: cedwyn-story
7. `thousand-cuts` — 1000 Cuts — `/thousand-cuts/` — old-area list: yes — manifest: no exact page match
8. `fb` — Farm Album — `/fb/` — old-area list: yes — manifest: cedwyn-fb
9. `arcade` — Arcade — `/arcade/` — old-area list: yes — manifest: cedwyn-arcade
10. `chess` — Chessboard — `/chess/` — old-area list: yes — manifest: cedwyn-chess
11. `csscpsg` — Grammar House — `/csscpsg/` — old-area list: yes — manifest: cedwyn-csscpsg
12. `courtdrills` — Court Drills — `/courtdrills/` — old-area list: yes — manifest: cedwyn-courtdrills
13. `fcg` — FCG · Fraud, Concealment and Government involvement — `/fcg/` — old-area list: yes — manifest: cedwyn-fcg
14. `oldbill` — Old Bill · Who Gained, Who Lost — `/oldbill/` — old-area list: yes — manifest: cedwyn-oldbill
15. `accounts` — Counting House — `/accounts/` — old-area list: yes — manifest: cedwyn-accounts
16. `authorities` — Public Authorities & Council Chamber — `/authorities/` — old-area list: yes — manifest: cedwyn-authorities
17. `wdtk` — FOI Requests — `/wdtk/` — old-area list: yes — manifest: cedwyn-wdtk
18. `review` — Independent Review — `/review/` — old-area list: yes — manifest: cedwyn-review
19. `research` — Research Library — `/research/parcel-chain/` — old-area list: yes — manifest: no exact page match
20. `qa` — Q&A Hall — `/qa/` — old-area list: yes — manifest: cedwyn-qa
21. `projects` — Project Office — `/projects/` — old-area list: yes — manifest: cedwyn-projects
22. `app` — Case Office — `/app/` — old-area list: yes — manifest: cedwyn-app
23. `chat` — Ask the Archive — `/chat/` — old-area list: yes — manifest: cedwyn-chat
24. `watchtower` — Watchtower — `/watchtower/` — old-area list: yes — manifest: cedwyn-watchtower
25. `email` — Post Office & Calendar — `/email/` — old-area list: yes — manifest: cedwyn-emails
26. `dartboard` — Disclosure Dartboard — `/dartboard/` — old-area list: yes — manifest: cedwyn-dartboard
27. `estate` — Cedwyn Estate — `/estate/` — old-area list: yes — manifest: cedwyn-estate
28. `directory` — Cedwyn Directory — `/directory/` — old-area list: yes — manifest: cedwyn-directory
29. `patagonia` — Great House Farm II · Patagonia — `/patagonia/` — old-area list: yes — manifest: cedwyn-patagonia
30. `wales` — Virtual Tour · Wales — `/wales-3d/` — old-area list: yes — manifest: no exact page match
31. `shop` — Gift Shop & Marketplace — `/shop/` — old-area list: yes — manifest: cedwyn-shop
32. `familytree` — Family Tree — `/familytree/` — old-area list: yes — manifest: cedwyn-familytree
33. `kissed-frogs` — Kissed Frogs — `/kissed-frogs/` — old-area list: yes — manifest: cedwyn-kissed-frogs
34. `whattheydontsay` — What They Don't Say — `/whattheydontsay/` — old-area list: yes — manifest: cedwyn-whattheydontsay
35. `blog` — Blog — `/blog/` — old-area list: yes — manifest: cedwyn-blog
36. `hubspot` — HubSpot · Task Control — `/hubspot/` — old-area list: yes — manifest: cedwyn-hubspot
37. `that-old-chestnut` — That Old Chestnut — `/that-old-chestnut/` — old-area list: yes — manifest: cedwyn-that-old-chestnut
38. `forensic` — Forensic Assessments — `/forensic/` — old-area list: yes — manifest: cedwyn-forensic
39. `mr-wolf` — Mr Wolf — `/mr-wolf/` — old-area list: no — manifest: cedwyn-mr-wolf
40. `releases` — The Release Machine — `/releases/` — old-area list: yes — manifest: cedwyn-releases
41. `tithe-h3` — Tithe H3 — `/tithe-h3/` — old-area list: no — manifest: cedwyn-tithe-h3
42. `cloudflare` — Cloudflare — `/cloudflare/` — old-area list: no — manifest: cedwyn-cloudflare
43. `spill` — Spill — `/spill/` — old-area list: no — manifest: cedwyn-spill
44. `analytics` — Analytics — `/analytics/` — old-area list: no — manifest: cedwyn-analytics
45. `chubut-h3` — Chubut H3 — `/chubut-h3/` — old-area list: no — manifest: cedwyn-chubut-h3
46. `garden` — Flower Garden — `/garden/` — old-area list: yes — manifest: cedwyn-garden
47. `documentary` — Cedwyn · documentary — `/documentary/` — old-area list: no — manifest: cedwyn-documentary
48. `nomenclature` — Nomenclature — `/nomenclature/` — old-area list: no — manifest: cedwyn-nomenclature
49. `records` — Primary Records — `/records/` — old-area list: no — manifest: cedwyn-records
50. `fb2` — farmbook 2 · Today — `/fb2/` — old-area list: no — manifest: no exact page match
51. `nft-art` — The Garden Gallery — `/nft-art/` — old-area list: no — manifest: cedwyn-nft-art
52. `cyberspace` — The Digital Estate — `/cyberspace/` — old-area list: no — manifest: cedwyn-cyberspace
53. `meeting` — The Council Chamber — `/meeting/` — old-area list: no — manifest: cedwyn-meeting
54. `emails` — The Post Office · Calendar — `/emails/` — old-area list: no — manifest: no exact page match
55. `preservation` — Preservation Register — `/preservation/` — old-area list: no — manifest: cedwyn-preservation
56. `language-forensics` — Language Forensics — `/language-forensics/` — old-area list: no — manifest: coming-soon-57
57. `piano-hero` — Piano Hero — `/piano-hero/` — old-area list: no — manifest: cedwyn-piano-hero
58. `uptime` — Uptime — `/uptime/` — old-area list: no — manifest: cedwyn-uptime
59. `ico` — ICO complaints — `/ico/` — old-area list: no — manifest: no exact page match
60. `hive` — Hive — `/hive/` — old-area list: no — manifest: cedwyn-hive
61. `theories` — Theories — `/theories/` — old-area list: no — manifest: cedwyn-theories
62. `peekaboo` — Peekaboo — `/peekaboo/` — old-area list: no — manifest: cedwyn-peekaboo
63. `bloculous` — Bloculous — `/bloculous/` — old-area list: no — manifest: cedwyn-bloculous
64. `garden-store` — Garden Store — `/garden-store/` — old-area list: no — manifest: cedwyn-garden-store
65. `molt` — Molt — `/molt/` — old-area list: no — manifest: cedwyn-molt
66. `gifts` — Gifts — `/gifts/` — old-area list: no — manifest: cedwyn-gifts
67. `erp` — ERP — `/erp/` — old-area list: no — manifest: cedwyn-erp
68. `military` — Military Involvement — `/military/` — old-area list: no — manifest: cedwyn-military
69. `settings` — Display settings — `/settings/` — old-area list: no — manifest: cedwyn-settings
70. `tweak` — Tweak — `/tweak/` — old-area list: no — manifest: cedwyn-tweak
71. `preservation-reply` — Record Preservation Reply — `/preservation-reply/` — old-area list: no — manifest: no exact page match

## MU-636: one canonical issue — owner decision pending

Both issues are open and neither is closed here.

- Recommendation: **#8 is the canonical issue**; #9 is the duplicate to close against #8, only after owner approval.
- Evidence: #8 was created first (2026-12-31 02:25:46Z; #9 at 02:26:01Z). #8 has the fuller integration contract: stable central claim/EV IDs with source URL, EV ID, page/folio/line, source-family and limitations; distinct record types; supporting and contrary evidence; human/AI comparison on the same scope; no double counting; the separate 1974 action; automated checks. The candle ruling on #8 (2027-01-01 03:03:42Z) has the fuller remedy and came after the #9 ruling (02:03:57Z). Pally's bid on both issues says one adapter PR should satisfy both and the duplicate should be closed against it.
- Action: keep one adapter PR and one canonical issue. Do not create a third MU-636 issue. Do not close #8 or #9 without owner approval.

## Open owner questions

- 59 or 71 rooms: the canonical source decides. Do not decide here.
- Preview route (issue #12): the preview Worker `cedwyn-estate-preview` exists; per-PR automation still needs an owner-side Cloudflare token and a write path for a workflow. Do not reopen the destination question.
- MU-636: keep one canonical issue (#8 or #9); recommendation above. Do not create a third.
- Watch seat token: `WATCH_SEAT_TOKEN` has not arrived. Use the GitHub fallback and state the token is missing until it arrives.
