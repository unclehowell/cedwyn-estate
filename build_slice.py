#!/usr/bin/env python3
"""Generate this webapp's backend slice (slice.json) from data/source.json.

Federated catalogue design (owner, 27 Dec 2026):
- Catalogue records are the central database. This webapp keeps only the
  slice that pertains to it: headline aggregates, the four tracks, the open
  questions and the room registry, each pointing back to the central
  catalogue / owning room. No catalogue record is copied here, so nothing
  is duplicated across repos (the symlink-type sync: one source, pointers
  everywhere else).
- Every slice entry carries id, title/label, status/value, owner room,
  source and as-of date, plus a content hash of the whole slice. The union
  of all webapps' slices therefore rebuilds the centre's index if the
  central catalogue is ever lost (semi-federated, RAID-like).
- Run by this webapp's flywheel whenever a headline number changes.

Bar lock: each gauge bar width is owned by data/source.json and written to
slice.json. The inline numbers and bar widths in index.html are the
last-resort fallback and must equal the slice values. This script checks
that lock; with --check it writes nothing and fails if slice.json or the
page has drifted from data/source.json.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "data" / "source.json"
SLICE = HERE / "slice.json"
PAGE = HERE / "index.html"


def build_slice(src):
    entries = []
    for g in src["gauges"]:
        entries.append({"kind": "gauge", **g})
    for t in src["tracks"]:
        entries.append({"kind": "track", **t})
    for q in src["open_questions"]:
        entries.append({"kind": "open_question", **q})
    for f in src.get("finding_status", []):
        entries.append({"kind": "finding_status", **f})
    for r in src["rooms"]:
        entries.append({"kind": "room", **r})

    slice_doc = {
        "webapp": src["webapp"],
        "title": src["title"],
        "as_of": src["as_of"],
        "central_catalogue": src["central_catalogue"],
        "generated_from": "data/source.json via build_slice.py — do not edit by hand",
        "entries": entries,
    }
    canonical = json.dumps(slice_doc, sort_keys=True, ensure_ascii=False)
    slice_doc["sha256"] = hashlib.sha256(canonical.encode()).hexdigest()
    return slice_doc


def validate_source(src):
    errors = []
    ids = []
    for g in src.get("gauges", []):
        gid = g.get("id", "?")
        ids.append(gid)
        value = g.get("value")
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            errors.append(f"gauge '{gid}': value must be a non-negative integer")
        bar = g.get("bar")
        if isinstance(bar, bool) or not isinstance(bar, int) or not 0 <= bar <= 100:
            errors.append(f"gauge '{gid}': bar must be an integer from 0 to 100")
    if len(ids) != len(set(ids)):
        errors.append("gauge ids are not unique")
    if not ids:
        errors.append("no gauges found in data/source.json")
    return errors


def check_page(doc, page_path=PAGE):
    errors = []
    html = page_path.read_text()
    chunks = html.split('<button class="gauge"')[1:]
    page = {}
    for chunk in chunks:
        chunk = chunk.split("</button>", 1)[0]
        m = re.search(r'data-k="([^"]+)"', chunk)
        shown = re.search(r'<span class="n">([^<]+)</span>', chunk)
        width = re.search(r'style="width:([0-9.]+)%"', chunk)
        if not (m and shown and width):
            errors.append("index.html: gauge button lacks data-k, .n or a bar width")
            continue
        page[m.group(1)] = (shown.group(1).strip(), float(width.group(1)))
    for g in (e for e in doc["entries"] if e["kind"] == "gauge"):
        if g["id"] not in page:
            errors.append(f"index.html: gauge '{g['id']}' is missing from the page")
            continue
        shown, width = page.pop(g["id"])
        want = format(g["value"], ",")
        if shown != want:
            errors.append(
                f"index.html: gauge '{g['id']}' shows {shown!r}; slice value is {g['value']} ({want!r})"
            )
        if width != g["bar"]:
            errors.append(
                f"index.html: gauge '{g['id']}' bar width is {width:g}%; slice bar is {g['bar']}%"
            )
    for gid in page:
        errors.append(f"index.html: gauge '{gid}' is on the page but not in the slice")
    return errors


def main():
    parser = argparse.ArgumentParser(description="Generate or verify slice.json and the page bar lock.")
    parser.add_argument("--check", action="store_true", help="verify only; write nothing and fail on drift")
    args = parser.parse_args()

    src = json.loads(SOURCE.read_text())
    errors = validate_source(src)
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1

    doc = build_slice(src)
    gauge_count = sum(1 for e in doc["entries"] if e["kind"] == "gauge")

    if args.check:
        if not SLICE.exists():
            errors.append("slice.json is missing; run python3 build_slice.py")
        else:
            stored = json.loads(SLICE.read_text())
            if stored.get("sha256") != doc["sha256"]:
                errors.append(
                    f"slice.json sha256 is {stored.get('sha256')}; data/source.json gives {doc['sha256']}"
                )
            if stored.get("entries") != doc["entries"]:
                errors.append("slice.json entries differ from data/source.json; run python3 build_slice.py")
        errors.extend(check_page(doc))
        if errors:
            for e in errors:
                print("ERROR:", e, file=sys.stderr)
            return 1
        print(
            f"slice check ok: {len(doc['entries'])} entries, {gauge_count} gauge bars locked to slice, "
            f"sha256 {doc['sha256'][:12]}…"
        )
        return 0

    SLICE.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    errors.extend(check_page(doc))
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1
    print(
        f"slice.json written: {len(doc['entries'])} entries, {gauge_count} gauge bars locked to slice, "
        f"as_of {src['as_of']}, sha256 {doc['sha256'][:12]}…"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
