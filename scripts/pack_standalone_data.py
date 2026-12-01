#!/usr/bin/env python3
"""
Compiles all 36 historical world border snapshots (1 AD - Present) and all 1,087
narrated historical events into a compact, deduplicated inline JS bundle so
chronocodex.html runs 100% standalone inside the sandboxed Artifact Viewer
with zero localhost or external network dependencies.
"""

import hashlib
import json
import math
from pathlib import Path

DATA_DIR = Path("/home/antigravity/chronocodex/public/data")
BORDERS_DIR = DATA_DIR / "borders"
OUT_JS = Path("/home/antigravity/chronocodex/dist_standalone_data.js")


def rdp(points: list[list[float]], eps: float) -> list[list[float]]:
    """Iterative Ramer-Douglas-Peucker line simplification."""
    n = len(points)
    if n <= 4:
        return points
    keep = [False] * n
    keep[0] = True
    keep[n - 1] = True
    stack = [(0, n - 1)]
    eps_sq = eps * eps

    while stack:
        i, j = stack.pop()
        if j - i <= 1:
            continue
        x1, y1 = points[i]
        x2, y2 = points[j]
        dx = x2 - x1
        dy = y2 - y1
        denom = dx * dx + dy * dy
        max_d = -1.0
        idx = -1
        for k in range(i + 1, j):
            px, py = points[k]
            if denom == 0.0:
                d = (px - x1) ** 2 + (py - y1) ** 2
            else:
                t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / denom))
                proj_x = x1 + t * dx
                proj_y = y1 + t * dy
                d = (px - proj_x) ** 2 + (py - proj_y) ** 2
            if d > max_d:
                max_d = d
                idx = k
        if max_d > eps_sq and idx != -1:
            keep[idx] = True
            stack.append((i, idx))
            stack.append((idx, j))

    return [points[k] for k in range(n) if keep[k]]


def ring_bbox_area(ring: list[list[float]]) -> float:
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return (max(xs) - min(xs)) * (max(ys) - min(ys))


def encode_ring(ring: list[list[float]]) -> list[int] | None:
    """Delta-encode ring quantized to 0.05-degree precision."""
    simp = rdp(ring, 0.25)
    if len(simp) < 4:
        return None
    out = []
    px, py = 0, 0
    for lon, lat in simp:
        # Clamp extreme Antarctica latitudes
        lat_c = max(-84.0, min(84.0, lat))
        qx = int(round(lon * 20))
        qy = int(round(lat_c * 20))
        dx = qx - px
        dy = qy - py
        if out and dx == 0 and dy == 0:
            continue
        out.extend([dx, dy])
        px, py = qx, qy
    if len(out) < 6:
        return None
    return out


def main():
    manifest = json.loads((BORDERS_DIR / "manifest.json").read_text(encoding="utf-8"))
    events = json.loads((DATA_DIR / "events.json").read_text(encoding="utf-8"))

    ring_pool: list[list[int]] = []
    ring_index_by_hash: dict[str, int] = {}

    name_pool: list[str] = [""]
    name_index: dict[str, int] = {"": 0}

    def intern_name(s: str) -> int:
        if s not in name_index:
            name_index[s] = len(name_pool)
            name_pool.append(s)
        return name_index[s]

    def intern_ring(enc: list[int]) -> int:
        h = hashlib.blake2b(
            ",".join(map(str, enc)).encode("ascii"), digest_size=10
        ).hexdigest()
        if h not in ring_index_by_hash:
            ring_index_by_hash[h] = len(ring_pool)
            ring_pool.append(enc)
        return ring_index_by_hash[h]

    packed_snapshots = []

    for snap in manifest["snapshots"]:
        year = snap["year"]
        geo = json.loads((DATA_DIR.parent / snap["file"].lstrip("/")).read_text(encoding="utf-8"))
        lbl_geo = json.loads((DATA_DIR.parent / snap["labelsFile"].lstrip("/")).read_text(encoding="utf-8"))

        features_out = []
        for feat in geo["features"]:
            props = feat["properties"]
            is_polity = 1 if props.get("isPolity") else 0
            name = props.get("name") or ""
            subj = props.get("subjecto") or name
            cidx = int(props.get("colorIndex", 0))

            geom = feat["geometry"]
            if not geom:
                continue
            gtype = geom["type"]
            polys_raw = [geom["coordinates"]] if gtype == "Polygon" else geom["coordinates"] if gtype == "MultiPolygon" else []

            poly_ids = []
            for poly in polys_raw:
                if not poly:
                    continue
                outer = poly[0]
                area = ring_bbox_area(outer)
                # Filter microscopic specks (< 0.12 sq deg unless named city-state)
                if area < (0.06 if is_polity else 0.18):
                    continue
                enc_outer = encode_ring(outer)
                if not enc_outer:
                    continue
                rings_this_poly = [intern_ring(enc_outer)]
                # Keep major interior holes (e.g. Caspian Sea, Mediterranean holes)
                for hole in poly[1:]:
                    if ring_bbox_area(hole) >= 1.2:
                        enc_h = encode_ring(hole)
                        if enc_h:
                            rings_this_poly.append(intern_ring(enc_h))
                poly_ids.append(rings_this_poly)

            if poly_ids:
                features_out.append([
                    intern_name(name) if is_polity else 0,
                    intern_name(subj) if (is_polity and subj != name) else 0,
                    is_polity,
                    cidx,
                    poly_ids,
                ])

        labels_out = []
        for lfeat in lbl_geo["features"]:
            lp = lfeat["properties"]
            area_p = float(lp.get("areaProxy") or 0.0)
            if area_p < 1.5:
                continue
            lon, lat = lfeat["geometry"]["coordinates"]
            labels_out.append([
                intern_name(lp["name"]),
                round(lon, 2),
                round(lat, 2),
                round(math.sqrt(area_p), 2),
            ])

        packed_snapshots.append({
            "y": year,
            "era": snap["era"],
            "lbl": snap["label"],
            "f": features_out,
            "l": labels_out,
        })

    payload = {
        "names": name_pool,
        "rings": ring_pool,
        "snapshots": packed_snapshots,
        "events": events,
    }

    js_str = "window.__CHRONOCODEX_DATA__=" + json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + ";\n"
    OUT_JS.write_text(js_str, encoding="utf-8")
    print(f"Packed 36 snapshots ({len(ring_pool)} unique rings, {len(name_pool)} polity names) + {len(events)} events")
    print(f"Total bundle size: {OUT_JS.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
