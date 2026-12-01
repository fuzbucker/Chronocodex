#!/usr/bin/env python3
"""
ChronoCodex Historical Borders Fetcher & Normalizer.

Concurrently downloads historical world border GeoJSON snapshots from
aourednik/historical-basemaps, normalizes polygon properties per SCHEMA.md,
rounds coordinates to 3 decimal places, extracts deduplicated empire label
centroids (labels_<year>.geojson), and writes manifest.json.
"""

from __future__ import annotations

import concurrent.futures
import json
import math
import sys
import urllib.error
import urllib.request
import zlib
from pathlib import Path
from typing import Any

BASE_URL = (
    "https://raw.githubusercontent.com/aourednik/historical-basemaps/master/geojson"
)

OUTPUT_DIR = Path("/home/antigravity/chronocodex/public/data/borders")

# Mapping: (target_year, source_filename, era, label)
SNAPSHOT_SPECS: list[tuple[int, str, str, str]] = [
    (1, "world_bc1.geojson", "Classical Antiquity", "1 AD — Roman, Parthian & Han Era"),
    (100, "world_100.geojson", "Classical Antiquity", "100 AD — Pax Romana & Kushan Empire"),
    (200, "world_200.geojson", "Classical Antiquity", "200 AD — Severan Rome & Late Han"),
    (300, "world_300.geojson", "Late Antiquity", "300 AD — Tetrarchy & Sassanid Persia"),
    (400, "world_400.geojson", "Late Antiquity", "400 AD — Divided Rome & Gupta Golden Age"),
    (500, "world_500.geojson", "Early Middle Ages", "500 AD — Byzantine East & Post-Roman West"),
    (600, "world_600.geojson", "Early Middle Ages", "600 AD — Sui China & Sassanid Zenith"),
    (700, "world_700.geojson", "Early Middle Ages", "700 AD — Umayyad Caliphate & Tang Dynasty"),
    (800, "world_800.geojson", "Early Middle Ages", "800 AD — Carolingian & Abbasid Golden Age"),
    (900, "world_900.geojson", "Early Middle Ages", "900 AD — Tang Twilight & Viking Expansion"),
    (1000, "world_1000.geojson", "High Middle Ages", "1000 AD — Song Dynasty & Fatimid Caliphate"),
    (1100, "world_1100.geojson", "High Middle Ages", "1100 AD — Seljuk Turks & First Crusade"),
    (1200, "world_1200.geojson", "High Middle Ages", "1200 AD — Ayyubids, Jin & Rise of Mongols"),
    (1279, "world_1279.geojson", "Late Middle Ages", "1279 AD — Mongol Empire at Peak Extent"),
    (1300, "world_1300.geojson", "Late Middle Ages", "1300 AD — Yuan China, Ilkhanate & Mali"),
    (1400, "world_1400.geojson", "Late Middle Ages", "1400 AD — Ming Dynasty & Timurid Conquests"),
    (1492, "world_1492.geojson", "Age of Discovery", "1492 AD — Voyages of Columbus & Ming Zenith"),
    (1500, "world_1500.geojson", "Renaissance", "1500 AD — Ottoman, Inca & High Renaissance"),
    (1530, "world_1530.geojson", "Renaissance", "1530 AD — Habsburg Empire & Mughal Dawn"),
    (1600, "world_1600.geojson", "Early Modern", "1600 AD — Tokugawa Dawn & Maritime Empires"),
    (1650, "world_1650.geojson", "Early Modern", "1650 AD — Qing Conquest & Westphalian Europe"),
    (1700, "world_1700.geojson", "Age of Enlightenment", "1700 AD — Grand Siècle & Mughal Zenith"),
    (1715, "world_1715.geojson", "Age of Enlightenment", "1715 AD — Post-Utrecht Balance of Power"),
    (1783, "world_1783.geojson", "Age of Revolutions", "1783 AD — American Independence & Qing Peak"),
    (1800, "world_1800.geojson", "Age of Revolutions", "1800 AD — Napoleonic Rise & Industrial Dawn"),
    (1815, "world_1815.geojson", "Industrial Era", "1815 AD — Congress of Vienna & British Raj"),
    (1880, "world_1880.geojson", "Imperial Era", "1880 AD — Scramble for Africa & Meiji Japan"),
    (1900, "world_1900.geojson", "Imperial Era", "1900 AD — Turn of the Century Great Powers"),
    (1914, "world_1914.geojson", "World Wars", "1914 AD — Eve of the Great War"),
    (1920, "world_1920.geojson", "Interwar Era", "1920 AD — Post-Versailles & League of Nations"),
    (1938, "world_1938.geojson", "World Wars", "1938 AD — Eve of World War II"),
    (1945, "world_1945.geojson", "Cold War Dawn", "1945 AD — United Nations & Post-War Order"),
    (1960, "world_1960.geojson", "Cold War & Decolonization", "1960 AD — Year of Africa & Bipolar World"),
    (1994, "world_1994.geojson", "Post-Cold War", "1994 AD — Post-Soviet & Digital Dawn"),
    (2000, "world_2000.geojson", "Contemporary Era", "2000 AD — Dawn of the 21st Century"),
    (2010, "world_2010.geojson", "Contemporary Era", "2010 AD — Modern Multipolar World"),
]

INVALID_POLITY_NAMES = {"", "?", "unclaimed", "antarctica", "none", "null"}
INVALID_SUBJECTO_VALUES = {"", "?", "unclaimed", "none", "null"}


def get_prop_ci(props: dict[str, Any] | None, target_key: str) -> Any:
    """Case-insensitive lookup in a GeoJSON feature properties dictionary."""
    if not props:
        return None
    if target_key in props:
        return props[target_key]
    target_lower = target_key.lower()
    for k, v in props.items():
        if isinstance(k, str) and k.lower() == target_lower:
            return v
    return None


def compute_color_index(label: str) -> int:
    """Deterministic CRC32-based colorIndex in 0..7 matching SCHEMA.md."""
    return zlib.crc32(label.lower().encode("utf-8")) % 8


def round_coords(coords: Any, precision: int = 3) -> Any:
    """Recursively round GeoJSON coordinate arrays to `precision` decimal places."""
    if isinstance(coords, (int, float)):
        return round(float(coords), precision)
    if isinstance(coords, list):
        return [round_coords(item, precision) for item in coords]
    return coords


def normalize_geometry(geometry: dict[str, Any] | None) -> dict[str, Any] | None:
    """Return a clean geometry dict with coordinates rounded to 3 decimal places."""
    if not geometry or not isinstance(geometry, dict):
        return None
    gtype = geometry.get("type")
    if gtype == "GeometryCollection":
        geometries = geometry.get("geometries") or []
        cleaned = [g for g in (normalize_geometry(sub) for sub in geometries) if g is not None]
        if not cleaned:
            return None
        return {"type": "GeometryCollection", "geometries": cleaned}
    coords = geometry.get("coordinates")
    if not gtype or coords is None:
        return None
    return {"type": gtype, "coordinates": round_coords(coords, 3)}


def ring_area_and_centroid(ring: list[list[float]]) -> tuple[float, float, float]:
    """
    Compute shoelace area and centroid (cx, cy) of an exterior polygon ring.
    Falls back safely if the ring is degenerate or centroid lies outside ring.
    """
    if not ring or len(ring) < 3:
        return 0.0, 0.0, 0.0

    # Ensure closed ring iteration
    pts = ring if ring[0] == ring[-1] else ring + [ring[0]]

    double_area = 0.0
    cx_acc = 0.0
    cy_acc = 0.0
    xs: list[float] = []
    ys: list[float] = []

    for i in range(len(pts) - 1):
        x0, y0 = float(pts[i][0]), float(pts[i][1])
        x1, y1 = float(pts[i + 1][0]), float(pts[i + 1][1])
        xs.append(x0)
        ys.append(y0)
        cross = x0 * y1 - x1 * y0
        double_area += cross
        cx_acc += (x0 + x1) * cross
        cy_acc += (y0 + y1) * cross

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    bbox_cx = (min_x + max_x) * 0.5
    bbox_cy = (min_y + max_y) * 0.5
    area = abs(double_area) * 0.5

    if area < 1e-9 or math.isclose(double_area, 0.0):
        return area, bbox_cx, bbox_cy

    cx = cx_acc / (3.0 * double_area)
    cy = cy_acc / (3.0 * double_area)

    if not (min_x <= cx <= max_x and min_y <= cy <= max_y):
        return area, bbox_cx, bbox_cy

    if point_in_ring(cx, cy, pts):
        return area, cx, cy

    # Fallback: find midpoint of longest horizontal scanline segment at bbox_cy
    scan_x = scanline_midpoint_x(bbox_cy, pts)
    if scan_x is not None:
        return area, scan_x, bbox_cy

    return area, bbox_cx, bbox_cy


def point_in_ring(x: float, y: float, pts: list[list[float]]) -> bool:
    """Ray-casting point-in-polygon test."""
    inside = False
    for i in range(len(pts) - 1):
        x0, y0 = float(pts[i][0]), float(pts[i][1])
        x1, y1 = float(pts[i + 1][0]), float(pts[i + 1][1])
        if (y0 > y) != (y1 > y):
            x_intersect = (x1 - x0) * (y - y0) / (y1 - y0) + x0
            if x < x_intersect:
                inside = not inside
    return inside


def scanline_midpoint_x(y: float, pts: list[list[float]]) -> float | None:
    """Compute midpoint of the widest horizontal span inside `pts` at latitude `y`."""
    intersections: list[float] = []
    for i in range(len(pts) - 1):
        x0, y0 = float(pts[i][0]), float(pts[i][1])
        x1, y1 = float(pts[i + 1][0]), float(pts[i + 1][1])
        if (y0 <= y < y1) or (y1 <= y < y0):
            x_int = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
            intersections.append(x_int)
    if len(intersections) < 2:
        return None
    intersections.sort()
    best_width = -1.0
    best_mid = None
    for idx in range(0, len(intersections) - 1, 2):
        w = intersections[idx + 1] - intersections[idx]
        if w > best_width:
            best_width = w
            best_mid = 0.5 * (intersections[idx] + intersections[idx + 1])
    return best_mid


def extract_exterior_rings(geometry: dict[str, Any]) -> list[list[list[float]]]:
    """Return all exterior polygon rings from Polygon, MultiPolygon, or GeometryCollection."""
    gtype = geometry.get("type")
    coords = geometry.get("coordinates")
    rings: list[list[list[float]]] = []

    if gtype == "Polygon" and coords:
        rings.append(coords[0])
    elif gtype == "MultiPolygon" and coords:
        for poly in coords:
            if poly:
                rings.append(poly[0])
    elif gtype == "GeometryCollection":
        for sub in geometry.get("geometries") or []:
            rings.extend(extract_exterior_rings(sub))
    return rings


def normalize_properties(raw_props: dict[str, Any] | None) -> dict[str, Any]:
    """Normalize GeoJSON feature properties according to SCHEMA.md."""
    raw_name = get_prop_ci(raw_props, "NAME")
    name_str = str(raw_name).strip() if raw_name is not None else ""
    is_polity = name_str.lower() not in INVALID_POLITY_NAMES

    if is_polity:
        name = name_str
        raw_subjecto = get_prop_ci(raw_props, "SUBJECTO")
        subj_str = str(raw_subjecto).strip() if raw_subjecto is not None else ""
        subjecto = subj_str if subj_str.lower() not in INVALID_SUBJECTO_VALUES else name
    else:
        name = "Uncharted Territory"
        subjecto = name

    color_index = compute_color_index(subjecto or name)
    return {
        "name": name,
        "subjecto": subjecto,
        "isPolity": is_polity,
        "colorIndex": color_index,
    }


def process_snapshot(spec: tuple[int, str, str, str]) -> dict[str, Any] | None:
    """Download, normalize, and write world_<year>.geojson and labels_<year>.geojson."""
    year, source_filename, era, label = spec
    url = f"{BASE_URL}/{source_filename}"
    req = urllib.request.Request(url, headers={"User-Agent": "ChronoCodex/1.0"})

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw_bytes = resp.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            print(f"[SKIP 404] {year} ({source_filename}) not found at {url}", file=sys.stderr)
            return None
        print(f"[ERROR HTTP {exc.code}] {year} ({source_filename}): {exc}", file=sys.stderr)
        return None
    except Exception as exc:
        print(f"[ERROR] {year} ({source_filename}): {exc}", file=sys.stderr)
        return None

    try:
        raw_geo = json.loads(raw_bytes.decode("utf-8"))
    except Exception as exc:
        print(f"[ERROR JSON] {year} ({source_filename}): {exc}", file=sys.stderr)
        return None

    normalized_features: list[dict[str, Any]] = []
    # Map polity name -> (best_area, cx, cy, subjecto, colorIndex)
    best_labels: dict[str, tuple[float, float, float, str, int]] = {}

    for feat in raw_geo.get("features") or []:
        geom = normalize_geometry(feat.get("geometry"))
        if geom is None:
            continue

        props = normalize_properties(feat.get("properties"))
        normalized_features.append(
            {
                "type": "Feature",
                "properties": props,
                "geometry": geom,
            }
        )

        if props["isPolity"]:
            polity_name = props["name"]
            for ring in extract_exterior_rings(geom):
                area, cx, cy = ring_area_and_centroid(ring)
                prev = best_labels.get(polity_name)
                if prev is None or area > prev[0]:
                    best_labels[polity_name] = (
                        area,
                        cx,
                        cy,
                        props["subjecto"],
                        props["colorIndex"],
                    )

    world_fc = {
        "type": "FeatureCollection",
        "features": normalized_features,
    }

    label_features: list[dict[str, Any]] = []
    for polity_name in sorted(best_labels.keys()):
        area, cx, cy, subjecto, color_index = best_labels[polity_name]
        label_features.append(
            {
                "type": "Feature",
                "properties": {
                    "name": polity_name,
                    "subjecto": subjecto,
                    "colorIndex": color_index,
                    "areaProxy": round(area, 4),
                },
                "geometry": {
                    "type": "Point",
                    "coordinates": [round(cx, 3), round(cy, 3)],
                },
            }
        )

    labels_fc = {
        "type": "FeatureCollection",
        "features": label_features,
    }

    world_path = OUTPUT_DIR / f"world_{year}.geojson"
    labels_path = OUTPUT_DIR / f"labels_{year}.geojson"

    world_path.write_text(
        json.dumps(world_fc, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    labels_path.write_text(
        json.dumps(labels_fc, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    print(
        f"[OK] {year:>4} AD | features={len(normalized_features):>3} | "
        f"labels={len(label_features):>3} | world={world_path.stat().st_size // 1024:>4}KB"
    )

    return {
        "year": year,
        "file": f"/data/borders/world_{year}.geojson",
        "labelsFile": f"/data/borders/labels_{year}.geojson",
        "era": era,
        "label": label,
    }


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Fetching {len(SNAPSHOT_SPECS)} historical border snapshots into {OUTPUT_DIR}...")

    entries: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        futures = [executor.submit(process_snapshot, spec) for spec in SNAPSHOT_SPECS]
        for fut in concurrent.futures.as_completed(futures):
            res = fut.result()
            if res is not None:
                entries.append(res)

    entries.sort(key=lambda item: item["year"])

    manifest_path = OUTPUT_DIR / "manifest.json"
    manifest_data = {"snapshots": entries}
    manifest_path.write_text(
        json.dumps(manifest_data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"\nWrote {manifest_path} with {len(entries)} snapshots.")
    if not entries or entries[0]["year"] != 1:
        print("ERROR: Missing 1 AD baseline snapshot!", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
