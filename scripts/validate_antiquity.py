import json

path = "/home/antigravity/chronocodex/public/data/enriched_antiquity.json"
with open(path, "r", encoding="utf-8") as f:
    events = json.load(f)

print(f"Total events: {len(events)}")
assert len(events) >= 55, f"Expected at least 55 events, got {len(events)}"

allowed_categories = {"conflict", "politics", "science", "culture", "exploration", "disaster"}
centuries = {
    "1-100": 0,
    "101-200": 0,
    "201-300": 0,
    "301-400": 0,
    "401-500": 0,
    "501-600": 0,
    "601-700": 0,
    "701-800": 0
}
categories_count = {c: 0 for c in allowed_categories}

for e in events:
    # 1. Year in 1..800
    y = e["year"]
    assert 1 <= y <= 800, f"Year {y} out of range (1..800)"
    
    # Century bucket
    c_idx = (y - 1) // 100
    c_keys = list(centuries.keys())
    centuries[c_keys[c_idx]] += 1
    
    # 2. Lat/Lng
    lat = e["lat"]
    lng = e["lng"]
    assert -85 <= lat <= 85, f"Lat {lat} out of range"
    assert -180 <= lng <= 180, f"Lng {lng} out of range"
    
    # 3. Category
    cat = e["category"]
    assert cat in allowed_categories, f"Invalid category {cat}"
    categories_count[cat] += 1
    
    # 4. DeepDive
    dd = e["deepDive"]
    assert dd["context"] and len(dd["context"].strip()) > 0
    assert dd["whatHappened"] and len(dd["whatHappened"].strip()) > 0
    assert dd["legacy"] and len(dd["legacy"].strip()) > 0

print("Century counts:", centuries)
print("Category counts:", categories_count)

for k, v in centuries.items():
    assert v >= 6, f"Century {k} has only {v} events (minimum 6 required)"

print("ALL VALIDATION CHECKS PASSED SUCCESSFULLY!")
