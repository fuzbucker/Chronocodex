#!/usr/bin/env python3
"""
Architect Dataset Merger for ChronoCodex.
Combines Wikidata SPARQL harvest (events_base.json) with the 3 flash_lite
Chronicler narrative catalogs (enriched_antiquity.json, enriched_medieval.json,
enriched_modern.json), deduplicating cleanly while preserving the richest
deepDive narratives and guaranteeing 100% SCHEMA.md compliance.
"""

import json
import math
import re
from pathlib import Path

DATA_DIR = Path("/home/antigravity/chronocodex/public/data")
ALLOWED_CATEGORIES = {
    "conflict",
    "politics",
    "science",
    "culture",
    "exploration",
    "disaster",
}


def norm_slug(val: str) -> str:
    if not val:
        return ""
    s = val.strip()
    s = re.sub(r"^https?://[a-z]+\.wikipedia\.org/wiki/", "", s, flags=re.I)
    return s.strip().lower().replace(" ", "_")


def norm_title(val: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (val or "").lower())


def deep_dive_score(dd: dict) -> int:
    if not isinstance(dd, dict):
        return 0
    return (
        len(str(dd.get("context", "")))
        + len(str(dd.get("whatHappened", "")))
        + len(str(dd.get("legacy", "")))
    )


def haversine_deg(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    return math.hypot(lat1 - lat2, lng1 - lng2)


def sanitize_event(raw: dict, idx: int) -> dict | None:
    if not isinstance(raw, dict):
        return None
    try:
        year = int(round(float(raw.get("year"))))
        lat = float(raw.get("lat"))
        lng = float(raw.get("lng"))
    except (TypeError, ValueError):
        return None

    if not (1 <= year <= 2026):
        return None
    if not (-85.0 <= lat <= 85.0 and -180.0 <= lng <= 180.0):
        return None

    title = str(raw.get("title") or "").strip()
    if not title or re.match(r"^Q\d+$", title):
        return None

    cat = str(raw.get("category") or "politics").strip().lower()
    if cat not in ALLOWED_CATEGORIES:
        cat = "politics"

    sig = raw.get("significance", 6)
    try:
        sig = max(1, min(10, int(round(float(sig)))))
    except (TypeError, ValueError):
        sig = 6

    loc = str(raw.get("locationName") or "Historical Site").strip()
    summary = str(raw.get("summary") or "").strip()
    if not summary:
        summary = f"{title} took place in {year} AD at {loc}."

    dd = raw.get("deepDive") if isinstance(raw.get("deepDive"), dict) else {}
    context = str(dd.get("context") or "").strip()
    what_happened = str(dd.get("whatHappened") or "").strip()
    legacy = str(dd.get("legacy") or "").strip()

    if not context:
        context = f"Leading up to {year} AD, shifting regional dynamics around {loc} set the stage for {title}."
    if not what_happened:
        what_happened = summary
    if not legacy:
        legacy = f"Recorded in world annals at {loc}, {title} left an enduring mark on the {cat} history of its era."

    wiki_title = str(raw.get("wikiTitle") or "").strip()
    wiki_url = str(raw.get("wikiUrl") or "").strip()
    if wiki_url and not wiki_title:
        wiki_title = re.sub(r"^https?://[a-z]+\.wikipedia\.org/wiki/", "", wiki_url)
    if wiki_title and not wiki_url:
        wiki_url = f"https://en.wikipedia.org/wiki/{wiki_title.replace(' ', '_')}"

    slug_base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:42] or f"item-{idx}"
    evt_id = str(raw.get("id") or f"evt-{year:04d}-{slug_base}").strip()

    return {
        "id": evt_id,
        "title": title,
        "year": year,
        "dateDisplay": str(raw.get("dateDisplay") or f"{year} AD").strip(),
        "lat": round(lat, 4),
        "lng": round(lng, 4),
        "locationName": loc,
        "category": cat,
        "significance": sig,
        "summary": summary,
        "deepDive": {
            "context": context,
            "whatHappened": what_happened,
            "legacy": legacy,
        },
        "wikiTitle": wiki_title,
        "wikiUrl": wiki_url,
    }


def main():
    enriched_files = [
        DATA_DIR / "enriched_antiquity.json",
        DATA_DIR / "enriched_medieval.json",
        DATA_DIR / "enriched_modern.json",
    ]
    base_file = DATA_DIR / "events_base.json"

    merged: list[dict] = []
    seen_slugs: dict[str, int] = {}
    seen_ids: set[str] = set()

    # Load high-priority flash_lite enriched events first, then Wikidata base events
    sources = []
    for ef in enriched_files:
        if ef.exists():
            data = json.loads(ef.read_text(encoding="utf-8"))
            print(f"Loaded {len(data)} enriched events from {ef.name}")
            sources.extend((item, True) for item in data)

    if base_file.exists():
        data = json.loads(base_file.read_text(encoding="utf-8"))
        print(f"Loaded {len(data)} harvested events from {base_file.name}")
        sources.extend((item, False) for item in data)

    for idx, (raw, is_enriched) in enumerate(sources):
        clean = sanitize_event(raw, idx)
        if not clean:
            continue

        if is_enriched and clean["significance"] < 8:
            clean["significance"] = 8

        wslug = norm_slug(clean["wikiTitle"])
        tkey = norm_title(clean["title"])

        # Check duplicate by wiki slug
        dup_idx = None
        if wslug and wslug in seen_slugs:
            dup_idx = seen_slugs[wslug]
        else:
            # Check fuzzy duplicate (same title within 3 years or nearly identical coords+year+prefix)
            for existing_i, ex in enumerate(merged):
                if abs(ex["year"] - clean["year"]) <= 3:
                    ex_t = norm_title(ex["title"])
                    if ex_t == tkey or (len(tkey) > 10 and (tkey in ex_t or ex_t in tkey)):
                        dup_idx = existing_i
                        break
                    if (
                        ex["year"] == clean["year"]
                        and ex["category"] == clean["category"]
                        and haversine_deg(ex["lat"], ex["lng"], clean["lat"], clean["lng"]) < 0.15
                        and ex_t[:8] == tkey[:8]
                    ):
                        dup_idx = existing_i
                        break

        if dup_idx is not None:
            existing = merged[dup_idx]
            # Upgrade deepDive if new entry has richer prose
            if deep_dive_score(clean["deepDive"]) > deep_dive_score(existing["deepDive"]):
                existing["deepDive"] = clean["deepDive"]
                existing["summary"] = clean["summary"]
            existing["significance"] = max(existing["significance"], clean["significance"])
            if not existing["wikiTitle"] and clean["wikiTitle"]:
                existing["wikiTitle"] = clean["wikiTitle"]
                existing["wikiUrl"] = clean["wikiUrl"]
            continue

        # Ensure globally unique ID
        base_id = clean["id"]
        suffix = 2
        while clean["id"] in seen_ids:
            clean["id"] = f"{base_id}-{suffix}"
            suffix += 1
        seen_ids.add(clean["id"])

        pos = len(merged)
        merged.append(clean)
        if wslug:
            seen_slugs[wslug] = pos

    merged.sort(key=lambda e: (e["year"], -e["significance"], e["title"]))

    out_path = DATA_DIR / "events.json"
    out_path.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")

    # Report century & category breakdown
    by_cat = {}
    by_century = {c: 0 for c in range(1, 22)}
    for e in merged:
        by_cat[e["category"]] = by_cat.get(e["category"], 0) + 1
        c = min(21, ((e["year"] - 1) // 100) + 1)
        by_century[c] += 1

    print(f"SUCCESS: Wrote {len(merged)} deduplicated events to {out_path}")
    print("By category:", by_cat)
    print("Min century count:", min(by_century.values()), "| Century map:", by_century)


if __name__ == "__main__":
    main()
