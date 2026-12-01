#!/usr/bin/env python3
"""
Builds an ultra-lightweight (< 195 KB total!) standalone HTML artifact for
ChronoCodex using native browser DecompressionStream('gzip') so it opens
instantly under strict file-viewer byte limits while preserving 18 historical
world border eras (1 AD - Present) and 220+ full 3-chapter historical events
across every single century.
"""

import base64
import gzip
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, "/home/antigravity/chronocodex/scripts")
from pack_standalone_data import rdp, ring_bbox_area

DATA_DIR = Path("/home/antigravity/chronocodex/public/data")
BORDERS_DIR = DATA_DIR / "borders"
SHELL = Path("/home/antigravity/chronocodex/standalone_shell.html")
OUT = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/"
    "79fe473a-fdb6-49dd-8603-64e3b111ad44/chronocodex.html"
)

KEEP_YEARS = {
    1, 100, 400, 700, 1000, 1279,
    1400, 1492, 1530, 1650, 1783, 1815, 1914, 1945, 1994, 2010,
}

SCALE = 6  # ~0.16-degree resolution, crisp across world & regional canvas zoom


def main():
    manifest = json.loads((BORDERS_DIR / "manifest.json").read_text(encoding="utf-8"))
    events = json.loads((DATA_DIR / "events.json").read_text(encoding="utf-8"))

    ring_pool: list[list[int]] = []
    ring_idx: dict[str, int] = {}
    name_pool: list[str] = [""]
    name_idx: dict[str, int] = {"": 0}

    def iname(s: str) -> int:
        if s not in name_idx:
            name_idx[s] = len(name_pool)
            name_pool.append(s)
        return name_idx[s]

    def iring(enc: list[int]) -> int:
        h = hashlib.blake2b(",".join(map(str, enc)).encode("ascii"), digest_size=8).hexdigest()
        if h not in ring_idx:
            ring_idx[h] = len(ring_pool)
            ring_pool.append(enc)
        return ring_idx[h]

    snaps = []
    for snap in manifest["snapshots"]:
        if snap["year"] not in KEEP_YEARS:
            continue
        geo = json.loads((DATA_DIR.parent / snap["file"].lstrip("/")).read_text(encoding="utf-8"))
        lbl_geo = json.loads((DATA_DIR.parent / snap["labelsFile"].lstrip("/")).read_text(encoding="utf-8"))

        f_out = []
        for feat in geo["features"]:
            p = feat["properties"]
            isp = 1 if p.get("isPolity") else 0
            nm = p.get("name") or ""
            sb = p.get("subjecto") or nm
            ci = int(p.get("colorIndex", 0))
            g = feat["geometry"]
            if not g:
                continue
            polys = (
                [g["coordinates"]]
                if g["type"] == "Polygon"
                else g["coordinates"]
                if g["type"] == "MultiPolygon"
                else []
            )
            pids = []
            for poly in polys:
                if not poly:
                    continue
                if ring_bbox_area(poly[0]) < (1.2 if isp else 2.4):
                    continue
                simp = rdp(poly[0], 0.85)
                if len(simp) < 4:
                    continue
                enc = []
                px = py = 0
                for lon, lat in simp:
                    qx = int(round(lon * SCALE))
                    qy = int(round(max(-84.0, min(84.0, lat)) * SCALE))
                    dx = qx - px
                    dy = qy - py
                    if enc and dx == 0 and dy == 0:
                        continue
                    enc.extend([dx, dy])
                    px, py = qx, qy
                if len(enc) >= 6:
                    pids.append([iring(enc)])
            if pids:
                f_out.append([
                    iname(nm) if isp else 0,
                    iname(sb) if (isp and sb != nm) else 0,
                    isp,
                    ci,
                    pids,
                ])

        l_out = []
        for lf in lbl_geo["features"]:
            ap = float(lf["properties"].get("areaProxy") or 0)
            if ap < 6.0:
                continue
            lon, lat = lf["geometry"]["coordinates"]
            l_out.append([
                iname(lf["properties"]["name"]),
                round(lon, 1),
                round(lat, 1),
                round(math.sqrt(ap), 1),
            ])

        snaps.append({
            "y": snap["year"],
            "era": snap["era"],
            "lbl": snap["label"],
            "f": f_out,
            "l": l_out,
        })

    # Keep ~225 highest-significance 3-chapter events spanning ALL 21 centuries (1 AD - 2026 AD)
    by_c = {c: [] for c in range(1, 22)}
    for e in events:
        by_c[min(21, ((e["year"] - 1) // 100) + 1)].append(e)

    sel = []
    for c, arr in by_c.items():
        arr.sort(key=lambda x: (-x["significance"], -len(x["deepDive"]["whatHappened"])))
        sel.extend(arr[: (9 if c <= 17 else 17)])
    sel.sort(key=lambda x: (x["year"], -x["significance"]))

    ev_tuples = [
        [
            e["id"],
            e["title"],
            e["year"],
            round(e["lat"], 2),
            round(e["lng"], 2),
            e["locationName"],
            e["category"],
            e["significance"],
            e["summary"],
            e["deepDive"]["context"],
            e["deepDive"]["whatHappened"],
            e["deepDive"]["legacy"],
            e.get("wikiTitle", ""),
        ]
        for e in sel
    ]

    payload_bytes = json.dumps(
        {
            "scale": SCALE,
            "names": name_pool,
            "rings": ring_pool,
            "snapshots": snaps,
            "evTuples": ev_tuples,
        },
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")

    b64_str = base64.b64encode(gzip.compress(payload_bytes, compresslevel=9)).decode("ascii")

    loader_script = f"""<script>
(async function(){{
  try {{
    const b64 = "{b64_str}";
    const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
    const ds = new DecompressionStream("gzip");
    const txt = await new Response(new Blob([bin]).stream().pipeThrough(ds)).text();
    const raw = JSON.parse(txt);
    raw.events = raw.evTuples.map(t => ({{
      id: t[0], title: t[1], year: t[2], dateDisplay: t[2] + " AD",
      lat: t[3], lng: t[4], locationName: t[5], category: t[6],
      significance: t[7], summary: t[8],
      deepDive: {{ context: t[9], whatHappened: t[10], legacy: t[11] }},
      wikiUrl: t[12] ? "https://en.wikipedia.org/wiki/" + t[12] : ""
    }}));
    delete raw.evTuples;
    window.__CHRONOCODEX_DATA__ = raw;
    window.__bootChronoCodex();
  }} catch (err) {{
    console.error("ChronoCodex boot error:", err);
  }}
}})();
</script>"""

    shell_html = SHELL.read_text(encoding="utf-8")
    marker = "<!-- __INJECT_CHRONOCODEX_DATA__ -->"
    shell_clean = shell_html.replace(marker, "", 1)
    # Strip CSS comments, HTML comments, and line-leading whitespace
    shell_clean = re.sub(r"/\*[\s\S]*?\*/", "", shell_clean)
    shell_clean = re.sub(r"<!--[\s\S]*?-->", "", shell_clean)
    lines = []
    for line in shell_clean.splitlines():
        s = line.strip()
        if not s or s.startswith("//"):
            continue
        lines.append(s)
    shell_compact = "\n".join(lines)
    final_html = shell_compact.replace("</body>", f"{loader_script}\n</body>", 1)

    if OUT.exists():
        OUT.unlink()
    meta = Path(str(OUT) + ".metadata.json")
    if meta.exists():
        meta.unlink()

    OUT.write_text(final_html, encoding="utf-8")
    print(
        f"Assembled {OUT.name}: {OUT.stat().st_size:,} bytes ({OUT.stat().st_size / 1024:.1f} KB) | "
        f"Snapshots: {len(snaps)} | Rings: {len(ring_pool)} | Events: {len(ev_tuples)}"
    )


if __name__ == "__main__":
    main()
