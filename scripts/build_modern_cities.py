#!/usr/bin/env python3
"""Build public/data/modern_cities.geojson for ChronoCodex.

Fetches Natural Earth 50m populated places from GitHub raw and builds a curated,
globally balanced GeoJSON FeatureCollection of ~230 major modern world cities,
national capitals, and historic-modern geographic anchors across all continents.
"""

from __future__ import annotations

import json
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

NE_50M_URL = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "master/geojson/ne_50m_populated_places_simple.geojson"
)

OUTPUT_PATH = Path(__file__).resolve().parent.parent / "public" / "data" / "modern_cities.geojson"

# Each entry: (display_name, country, is_capital, tier, continent, ne_lookup_aliases, fallback_lng_lat)
# fallback_lng_lat is used only if an entry is not present in Natural Earth 50m.
CURATED_CITIES: list[tuple[str, str, bool, int, str, tuple[str, ...], tuple[float, float] | None]] = [
    # ==================== EUROPE (47 cities: T1=9, T2=19, T3=19) ====================
    # Tier 1
    ("London", "United Kingdom", True, 1, "Europe", ("London",), None),
    ("Paris", "France", True, 1, "Europe", ("Paris",), None),
    ("Berlin", "Germany", True, 1, "Europe", ("Berlin",), None),
    ("Madrid", "Spain", True, 1, "Europe", ("Madrid",), None),
    ("Rome", "Italy", True, 1, "Europe", ("Rome",), None),
    ("Moscow", "Russia", True, 1, "Europe", ("Moscow",), None),
    ("Istanbul", "Turkey", False, 1, "Europe", ("Istanbul",), None),
    ("Kyiv", "Ukraine", True, 1, "Europe", ("Kyiv",), None),
    ("Athens", "Greece", True, 1, "Europe", ("Athens",), None),
    # Tier 2
    ("Warsaw", "Poland", True, 2, "Europe", ("Warsaw",), None),
    ("Vienna", "Austria", True, 2, "Europe", ("Vienna",), None),
    ("Lisbon", "Portugal", True, 2, "Europe", ("Lisbon",), None),
    ("Amsterdam", "Netherlands", True, 2, "Europe", ("Amsterdam",), None),
    ("Brussels", "Belgium", True, 2, "Europe", ("Brussels",), None),
    ("Bern", "Switzerland", True, 2, "Europe", ("Bern",), None),
    ("Stockholm", "Sweden", True, 2, "Europe", ("Stockholm",), None),
    ("Oslo", "Norway", True, 2, "Europe", ("Oslo",), None),
    ("Copenhagen", "Denmark", True, 2, "Europe", ("København", "Kobenhavn"), None),
    ("Helsinki", "Finland", True, 2, "Europe", ("Helsinki",), None),
    ("Dublin", "Ireland", True, 2, "Europe", ("Dublin",), None),
    ("Prague", "Czechia", True, 2, "Europe", ("Prague",), None),
    ("Budapest", "Hungary", True, 2, "Europe", ("Budapest",), None),
    ("Bucharest", "Romania", True, 2, "Europe", ("Bucharest",), None),
    ("Belgrade", "Serbia", True, 2, "Europe", ("Belgrade",), None),
    ("Sofia", "Bulgaria", True, 2, "Europe", ("Sofia",), None),
    ("Saint Petersburg", "Russia", False, 2, "Europe", ("St.  Petersburg", "St. Petersburg"), None),
    ("Milan", "Italy", False, 2, "Europe", ("Milan",), None),
    ("Barcelona", "Spain", False, 2, "Europe", ("Barcelona",), None),
    # Tier 3
    ("Munich", "Germany", False, 3, "Europe", ("Munich",), None),
    ("Frankfurt", "Germany", False, 3, "Europe", ("Frankfurt",), None),
    ("Reykjavik", "Iceland", True, 3, "Europe", ("Reykjavik",), None),
    ("Edinburgh", "United Kingdom", False, 3, "Europe", ("Edinburgh",), None),
    ("Marseille", "France", False, 3, "Europe", ("Marseille",), None),
    ("Lyon", "France", False, 3, "Europe", ("Lyon",), None),
    ("Venice", "Italy", False, 3, "Europe", ("Venice",), None),
    ("Florence", "Italy", False, 3, "Europe", ("Florence",), None),
    ("Naples", "Italy", False, 3, "Europe", ("Naples",), None),
    ("Seville", "Spain", False, 3, "Europe", ("Seville",), None),
    ("Granada", "Spain", False, 3, "Europe", ("Granada",), (-3.599, 37.177)),
    ("Kraków", "Poland", False, 3, "Europe", ("Kraków", "Krakow"), None),
    ("Vilnius", "Lithuania", True, 3, "Europe", ("Vilnius",), None),
    ("Riga", "Latvia", True, 3, "Europe", ("Riga",), None),
    ("Tallinn", "Estonia", True, 3, "Europe", ("Tallinn",), None),
    ("Minsk", "Belarus", True, 3, "Europe", ("Minsk",), None),
    ("Zagreb", "Croatia", True, 3, "Europe", ("Zagreb",), None),
    ("Sarajevo", "Bosnia and Herzegovina", True, 3, "Europe", ("Sarajevo",), None),
    ("Thessaloniki", "Greece", False, 3, "Europe", ("Thessaloniki",), None),

    # ==================== ASIA & MIDDLE EAST (75 cities: T1=19, T2=25, T3=31) ====================
    # Tier 1
    ("Tokyo", "Japan", True, 1, "Asia", ("Tokyo",), None),
    ("Beijing", "China", True, 1, "Asia", ("Beijing",), None),
    ("Shanghai", "China", False, 1, "Asia", ("Shanghai",), None),
    ("Hong Kong", "China", False, 1, "Asia", ("Hong Kong",), None),
    ("Seoul", "South Korea", True, 1, "Asia", ("Seoul",), None),
    ("Delhi", "India", True, 1, "Asia", ("Delhi",), None),
    ("Mumbai", "India", False, 1, "Asia", ("Mumbai",), None),
    ("Kolkata", "India", False, 1, "Asia", ("Kolkata",), None),
    ("Dhaka", "Bangladesh", True, 1, "Asia", ("Dhaka",), None),
    ("Karachi", "Pakistan", False, 1, "Asia", ("Karachi",), None),
    ("Jakarta", "Indonesia", True, 1, "Asia", ("Jakarta",), None),
    ("Manila", "Philippines", True, 1, "Asia", ("Manila",), None),
    ("Bangkok", "Thailand", True, 1, "Asia", ("Bangkok",), None),
    ("Singapore", "Singapore", True, 1, "Asia", ("Singapore",), None),
    ("Ho Chi Minh City", "Vietnam", False, 1, "Asia", ("Ho Chi Minh City",), None),
    ("Tehran", "Iran", True, 1, "Asia", ("Tehran",), None),
    ("Baghdad", "Iraq", True, 1, "Asia", ("Baghdad",), None),
    ("Riyadh", "Saudi Arabia", True, 1, "Asia", ("Riyadh",), None),
    ("Jerusalem", "Israel", True, 1, "Asia", ("Jerusalem",), None),
    # Tier 2
    ("Osaka", "Japan", False, 2, "Asia", ("Osaka",), None),
    ("Guangzhou", "China", False, 2, "Asia", ("Guangzhou",), None),
    ("Chongqing", "China", False, 2, "Asia", ("Chongqing",), None),
    ("Chengdu", "China", False, 2, "Asia", ("Chengdu",), None),
    ("Taipei", "Taiwan", True, 2, "Asia", ("Taipei",), None),
    ("Pyongyang", "North Korea", True, 2, "Asia", ("Pyongyang",), None),
    ("Ulaanbaatar", "Mongolia", True, 2, "Asia", ("Ulaanbaatar",), None),
    ("Bengaluru", "India", False, 2, "Asia", ("Bengaluru", "Bangalore"), None),
    ("Chennai", "India", False, 2, "Asia", ("Chennai",), None),
    ("Islamabad", "Pakistan", True, 2, "Asia", ("Islamabad",), None),
    ("Lahore", "Pakistan", False, 2, "Asia", ("Lahore",), None),
    ("Kabul", "Afghanistan", True, 2, "Asia", ("Kabul",), None),
    ("Kathmandu", "Nepal", True, 2, "Asia", ("Kathmandu",), None),
    ("Colombo", "Sri Lanka", True, 2, "Asia", ("Colombo",), None),
    ("Hanoi", "Vietnam", True, 2, "Asia", ("Hanoi",), None),
    ("Kuala Lumpur", "Malaysia", True, 2, "Asia", ("Kuala Lumpur",), None),
    ("Yangon", "Myanmar", False, 2, "Asia", ("Yangon",), None),
    ("Phnom Penh", "Cambodia", True, 2, "Asia", ("Phnom Penh",), None),
    ("Tashkent", "Uzbekistan", True, 2, "Asia", ("Tashkent",), None),
    ("Almaty", "Kazakhstan", False, 2, "Asia", ("Almaty",), None),
    ("Astana", "Kazakhstan", True, 2, "Asia", ("Astana",), None),
    ("Ankara", "Turkey", True, 2, "Asia", ("Ankara",), None),
    ("Damascus", "Syria", True, 2, "Asia", ("Damascus",), None),
    ("Amman", "Jordan", True, 2, "Asia", ("Amman",), None),
    ("Dubai", "United Arab Emirates", False, 2, "Asia", ("Dubai",), None),
    # Tier 3
    ("Kyoto", "Japan", False, 3, "Asia", ("Kyoto",), None),
    ("Hiroshima", "Japan", False, 3, "Asia", ("Hiroshima",), None),
    ("Xi'an", "China", False, 3, "Asia", ("Xian",), None),
    ("Nanjing", "China", False, 3, "Asia", ("Nanjing",), None),
    ("Hangzhou", "China", False, 3, "Asia", ("Hangzhou",), None),
    ("Kashgar", "China", False, 3, "Asia", ("Kashgar",), None),
    ("Lhasa", "China", False, 3, "Asia", ("Lhasa",), None),
    ("Varanasi", "India", False, 3, "Asia", ("Varanasi",), None),
    ("Agra", "India", False, 3, "Asia", ("Agra",), None),
    ("Hyderabad", "India", False, 3, "Asia", ("Hyderabad",), None),
    ("Samarkand", "Uzbekistan", False, 3, "Asia", ("Samarkand",), None),
    ("Bukhara", "Uzbekistan", False, 3, "Asia", ("Bukhara",), None),
    ("Bishkek", "Kyrgyzstan", True, 3, "Asia", ("Bishkek",), None),
    ("Dushanbe", "Tajikistan", True, 3, "Asia", ("Dushanbe",), None),
    ("Ashgabat", "Turkmenistan", True, 3, "Asia", ("Ashgabat",), None),
    ("Baku", "Azerbaijan", True, 3, "Asia", ("Baku",), None),
    ("Tbilisi", "Georgia", True, 3, "Asia", ("Tbilisi",), None),
    ("Yerevan", "Armenia", True, 3, "Asia", ("Yerevan",), None),
    ("Siem Reap", "Cambodia", False, 3, "Asia", ("Siem Reap",), None),
    ("Vientiane", "Laos", True, 3, "Asia", ("Vientiane",), None),
    ("Surabaya", "Indonesia", False, 3, "Asia", ("Surabaya",), None),
    ("Malacca", "Malaysia", False, 3, "Asia", ("Malacca", "Melaka"), (102.250, 2.189)),
    ("Beirut", "Lebanon", True, 3, "Asia", ("Beirut",), None),
    ("Mecca", "Saudi Arabia", False, 3, "Asia", ("Makkah",), None),
    ("Muscat", "Oman", True, 3, "Asia", ("Muscat",), None),
    ("Doha", "Qatar", True, 3, "Asia", ("Doha",), None),
    ("Sana'a", "Yemen", True, 3, "Asia", ("Sanaa", "Sana'a"), None),
    ("Isfahan", "Iran", False, 3, "Asia", ("Isfahan",), None),
    ("Aleppo", "Syria", False, 3, "Asia", ("Aleppo",), None),
    ("Novosibirsk", "Russia", False, 3, "Asia", ("Novosibirsk",), None),
    ("Vladivostok", "Russia", False, 3, "Asia", ("Vladivostok",), None),

    # ==================== AFRICA (45 cities: T1=10, T2=16, T3=19) ====================
    # Tier 1
    ("Cairo", "Egypt", True, 1, "Africa", ("Cairo",), None),
    ("Lagos", "Nigeria", False, 1, "Africa", ("Lagos",), None),
    ("Kinshasa", "Democratic Republic of the Congo", True, 1, "Africa", ("Kinshasa",), None),
    ("Nairobi", "Kenya", True, 1, "Africa", ("Nairobi",), None),
    ("Addis Ababa", "Ethiopia", True, 1, "Africa", ("Addis Ababa",), None),
    ("Johannesburg", "South Africa", False, 1, "Africa", ("Johannesburg",), None),
    ("Casablanca", "Morocco", False, 1, "Africa", ("Casablanca",), None),
    ("Algiers", "Algeria", True, 1, "Africa", ("Algiers",), None),
    ("Khartoum", "Sudan", True, 1, "Africa", ("Khartoum",), None),
    ("Dar es Salaam", "Tanzania", False, 1, "Africa", ("Dar es Salaam",), None),
    # Tier 2
    ("Cape Town", "South Africa", True, 2, "Africa", ("Cape Town",), None),
    ("Pretoria", "South Africa", True, 2, "Africa", ("Pretoria",), None),
    ("Accra", "Ghana", True, 2, "Africa", ("Accra",), None),
    ("Dakar", "Senegal", True, 2, "Africa", ("Dakar",), None),
    ("Tunis", "Tunisia", True, 2, "Africa", ("Tunis",), None),
    ("Tripoli", "Libya", True, 2, "Africa", ("Tripoli",), None),
    ("Rabat", "Morocco", True, 2, "Africa", ("Rabat",), None),
    ("Abidjan", "Ivory Coast", False, 2, "Africa", ("Abidjan",), None),
    ("Abuja", "Nigeria", True, 2, "Africa", ("Abuja",), None),
    ("Luanda", "Angola", True, 2, "Africa", ("Luanda",), None),
    ("Kampala", "Uganda", True, 2, "Africa", ("Kampala",), None),
    ("Maputo", "Mozambique", True, 2, "Africa", ("Maputo",), None),
    ("Lusaka", "Zambia", True, 2, "Africa", ("Lusaka",), None),
    ("Harare", "Zimbabwe", True, 2, "Africa", ("Harare",), None),
    ("Antananarivo", "Madagascar", True, 2, "Africa", ("Antananarivo",), None),
    ("Yaoundé", "Cameroon", True, 2, "Africa", ("Yaounde", "Yaoundé"), None),
    # Tier 3
    ("Alexandria", "Egypt", False, 3, "Africa", ("Alexandria",), None),
    ("Luxor", "Egypt", False, 3, "Africa", ("Luxor",), None),
    ("Marrakech", "Morocco", False, 3, "Africa", ("Marrakesh", "Marrakech"), None),
    ("Fez", "Morocco", False, 3, "Africa", ("Fez",), None),
    ("Timbuktu", "Mali", False, 3, "Africa", ("Timbuktu",), None),
    ("Bamako", "Mali", True, 3, "Africa", ("Bamako",), None),
    ("Kano", "Nigeria", False, 3, "Africa", ("Kano",), None),
    ("Kumasi", "Ghana", False, 3, "Africa", ("Kumasi",), (-1.624, 6.688)),
    ("Mombasa", "Kenya", False, 3, "Africa", ("Mombasa",), None),
    ("Zanzibar", "Tanzania", False, 3, "Africa", ("Zanzibar",), None),
    ("Mogadishu", "Somalia", True, 3, "Africa", ("Mogadishu",), None),
    ("Asmara", "Eritrea", True, 3, "Africa", ("Asmara",), None),
    ("Djibouti", "Djibouti", True, 3, "Africa", ("Djibouti",), None),
    ("Kigali", "Rwanda", True, 3, "Africa", ("Kigali",), None),
    ("Brazzaville", "Republic of the Congo", True, 3, "Africa", ("Brazzaville",), None),
    ("Windhoek", "Namibia", True, 3, "Africa", ("Windhoek",), None),
    ("Gaborone", "Botswana", True, 3, "Africa", ("Gaborone",), None),
    ("Conakry", "Guinea", True, 3, "Africa", ("Conakry",), None),
    ("N'Djamena", "Chad", True, 3, "Africa", ("Ndjamena", "N'Djamena"), None),

    # ==================== NORTH & CENTRAL AMERICA + CARIBBEAN (32 cities: T1=8, T2=10, T3=14) ====================
    # Tier 1
    ("New York", "United States", False, 1, "North America", ("New York",), None),
    ("Los Angeles", "United States", False, 1, "North America", ("Los Angeles",), None),
    ("Chicago", "United States", False, 1, "North America", ("Chicago",), None),
    ("Washington, D.C.", "United States", True, 1, "North America", ("Washington,  D.C.", "Washington, D.C."), None),
    ("Toronto", "Canada", False, 1, "North America", ("Toronto",), None),
    ("Mexico City", "Mexico", True, 1, "North America", ("Mexico City",), None),
    ("Havana", "Cuba", True, 1, "North America", ("Havana",), None),
    ("Miami", "United States", False, 1, "North America", ("Miami",), None),
    # Tier 2
    ("Ottawa", "Canada", True, 2, "North America", ("Ottawa",), None),
    ("Vancouver", "Canada", False, 2, "North America", ("Vancouver",), None),
    ("Houston", "United States", False, 2, "North America", ("Houston",), None),
    ("Boston", "United States", False, 2, "North America", ("Boston",), None),
    ("Guadalajara", "Mexico", False, 2, "North America", ("Guadalajara",), None),
    ("Monterrey", "Mexico", False, 2, "North America", ("Monterrey",), None),
    ("Guatemala City", "Guatemala", True, 2, "North America", ("Guatemala City",), None),
    ("Panama City", "Panama", True, 2, "North America", ("Panama City",), None),
    ("Santo Domingo", "Dominican Republic", True, 2, "North America", ("Santo Domingo",), None),
    ("San José", "Costa Rica", True, 2, "North America", ("San Jose", "San José"), None),
    # Tier 3
    ("San Francisco", "United States", False, 3, "North America", ("San Francisco",), None),
    ("Seattle", "United States", False, 3, "North America", ("Seattle",), None),
    ("Philadelphia", "United States", False, 3, "North America", ("Philadelphia",), None),
    ("New Orleans", "United States", False, 3, "North America", ("New Orleans",), None),
    ("Atlanta", "United States", False, 3, "North America", ("Atlanta",), None),
    ("Denver", "United States", False, 3, "North America", ("Denver",), None),
    ("Honolulu", "United States", False, 3, "North America", ("Honolulu",), None),
    ("Montreal", "Canada", False, 3, "North America", ("Montréal", "Montreal"), None),
    ("Quebec City", "Canada", False, 3, "North America", ("Québec", "Quebec"), None),
    ("Oaxaca", "Mexico", False, 3, "North America", ("Oaxaca",), None),
    ("Mérida", "Mexico", False, 3, "North America", ("Merida", "Mérida"), None),
    ("Kingston", "Jamaica", True, 3, "North America", ("Kingston",), None),
    ("San Juan", "Puerto Rico", False, 3, "North America", ("San Juan",), None),
    ("Managua", "Nicaragua", True, 3, "North America", ("Managua",), None),

    # ==================== SOUTH AMERICA (21 cities: T1=6, T2=7, T3=8) ====================
    # Tier 1
    ("São Paulo", "Brazil", False, 1, "South America", ("São Paulo",), None),
    ("Rio de Janeiro", "Brazil", False, 1, "South America", ("Rio de Janeiro",), None),
    ("Buenos Aires", "Argentina", True, 1, "South America", ("Buenos Aires",), None),
    ("Bogotá", "Colombia", True, 1, "South America", ("Bogota", "Bogotá"), None),
    ("Lima", "Peru", True, 1, "South America", ("Lima",), None),
    ("Santiago", "Chile", True, 1, "South America", ("Santiago",), None),
    # Tier 2
    ("Brasília", "Brazil", True, 2, "South America", ("Brasilia", "Brasília"), None),
    ("Caracas", "Venezuela", True, 2, "South America", ("Caracas",), None),
    ("Quito", "Ecuador", True, 2, "South America", ("Quito",), None),
    ("La Paz", "Bolivia", True, 2, "South America", ("La Paz",), None),
    ("Montevideo", "Uruguay", True, 2, "South America", ("Montevideo",), None),
    ("Medellín", "Colombia", False, 2, "South America", ("Medellin", "Medellín"), None),
    ("Asunción", "Paraguay", True, 2, "South America", ("Asuncion", "Asunción"), None),
    # Tier 3
    ("Cusco", "Peru", False, 3, "South America", ("Cusco",), None),
    ("Salvador", "Brazil", False, 3, "South America", ("Salvador",), None),
    ("Manaus", "Brazil", False, 3, "South America", ("Manaus",), None),
    ("Córdoba", "Argentina", False, 3, "South America", ("Cordoba", "Córdoba"), None),
    ("Mendoza", "Argentina", False, 3, "South America", ("Mendoza",), None),
    ("Cartagena", "Colombia", False, 3, "South America", ("Cartagena",), None),
    ("Georgetown", "Guyana", True, 3, "South America", ("Georgetown",), None),
    ("Valparaíso", "Chile", False, 3, "South America", ("Valparaiso", "Valparaíso"), None),

    # ==================== OCEANIA (10 cities: T1=3, T2=3, T3=4) ====================
    # Tier 1
    ("Sydney", "Australia", False, 1, "Oceania", ("Sydney",), None),
    ("Melbourne", "Australia", False, 1, "Oceania", ("Melbourne",), None),
    ("Auckland", "New Zealand", False, 1, "Oceania", ("Auckland",), None),
    # Tier 2
    ("Canberra", "Australia", True, 2, "Oceania", ("Canberra",), None),
    ("Wellington", "New Zealand", True, 2, "Oceania", ("Wellington",), None),
    ("Brisbane", "Australia", False, 2, "Oceania", ("Brisbane",), None),
    # Tier 3
    ("Perth", "Australia", False, 3, "Oceania", ("Perth",), None),
    ("Adelaide", "Australia", False, 3, "Oceania", ("Adelaide",), None),
    ("Port Moresby", "Papua New Guinea", True, 3, "Oceania", ("Port Moresby",), None),
    ("Suva", "Fiji", True, 3, "Oceania", ("Suva",), None),
]

# Disambiguate cities that appear in multiple countries in Natural Earth 50m
COUNTRY_HINTS: dict[str, tuple[str, ...]] = {
    "Kingston": ("Jamaica",),
    "Cartagena": ("Colombia",),
    "Santiago": ("Chile",),
    "Tripoli": ("Libya",),
    "Hyderabad": ("India",),
    "Alexandria": ("Egypt",),
    "San Jose": ("Costa Rica",),
    "San José": ("Costa Rica",),
    "Cordoba": ("Argentina",),
    "Córdoba": ("Argentina",),
    "Georgetown": ("Guyana",),
    "La Paz": ("Bolivia",),
    "San Juan": ("Puerto Rico", "United States of America"),
    "Vancouver": ("Canada",),
    "Birmingham": ("United Kingdom",),
    "Naples": ("Italy",),
    "Mérida": ("Mexico",),
    "Merida": ("Mexico",),
    "Salvador": ("Brazil",),
    "Panama City": ("Panama",),
}


def normalize_key(text: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode("ascii")
    return " ".join(ascii_text.lower().replace("'", "").replace(".", "").split())


def fetch_natural_earth_50m() -> dict:
    req = urllib.request.Request(
        NE_50M_URL,
        headers={"User-Agent": "ChronoCodex-DataBuilder/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def index_ne_features(ne_geojson: dict) -> dict[str, list[dict]]:
    index: dict[str, list[dict]] = {}
    for feat in ne_geojson.get("features", []):
        props = feat.get("properties", {})
        for field in ("name", "nameascii"):
            val = props.get(field)
            if val:
                index.setdefault(normalize_key(val), []).append(feat)
    return index


def pick_best_ne_feature(
    candidates: list[dict],
    city_name: str,
    country: str,
) -> dict | None:
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]

    hints = COUNTRY_HINTS.get(city_name)
    if hints:
        for feat in candidates:
            adm0 = feat["properties"].get("adm0name", "")
            if any(h.lower() in adm0.lower() for h in hints):
                return feat

    country_norm = country.lower()
    for feat in candidates:
        adm0 = (feat["properties"].get("adm0name") or "").lower()
        sov0 = (feat["properties"].get("sov0name") or "").lower()
        if country_norm in adm0 or adm0 in country_norm or country_norm in sov0:
            return feat

    # Fallback: highest population candidate
    return max(candidates, key=lambda f: f["properties"].get("pop_max") or 0)


def build_modern_cities() -> tuple[dict, dict[str, dict[str, int]]]:
    ne_data = fetch_natural_earth_50m()
    ne_index = index_ne_features(ne_data)

    features: list[dict] = []
    seen_names: set[str] = set()
    tier_counts = {1: 0, 2: 0, 3: 0}
    continent_counts: dict[str, int] = {}
    fallback_used: list[str] = []

    for name, country, is_capital, tier, continent, aliases, fallback_coords in CURATED_CITIES:
        if name in seen_names:
            raise ValueError(f"Duplicate city in curated list: {name}")
        seen_names.add(name)

        matched_feat = None
        for alias in aliases:
            matches = ne_index.get(normalize_key(alias), [])
            matched_feat = pick_best_ne_feature(matches, name, country)
            if matched_feat is not None:
                break

        if matched_feat is not None:
            lng, lat = matched_feat["geometry"]["coordinates"][:2]
        elif fallback_coords is not None:
            lng, lat = fallback_coords
            fallback_used.append(name)
        else:
            raise RuntimeError(f"City '{name}' ({country}) not found in Natural Earth 50m and no fallback provided.")

        lng_r = round(float(lng), 3)
        lat_r = round(float(lat), 3)
        if not (-180.0 <= lng_r <= 180.0 and -85.0 <= lat_r <= 85.0):
            raise ValueError(f"Out-of-bounds coordinates for {name}: [{lng_r}, {lat_r}]")

        features.append(
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [lng_r, lat_r],
                },
                "properties": {
                    "name": name,
                    "country": country,
                    "isCapital": bool(is_capital),
                    "tier": int(tier),
                },
            }
        )

        tier_counts[tier] += 1
        continent_counts[continent] = continent_counts.get(continent, 0) + 1

    geojson = {
        "type": "FeatureCollection",
        "features": features,
    }

    stats = {
        "tiers": {str(k): v for k, v in tier_counts.items()},
        "continents": continent_counts,
        "fallback_count": len(fallback_used),
        "fallback_cities": fallback_used,
    }
    return geojson, stats


def validate_geojson(path: Path) -> None:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    assert data.get("type") == "FeatureCollection", "Root must be FeatureCollection"
    features = data.get("features", [])
    assert 200 <= len(features) <= 250, f"Expected 200..250 features, got {len(features)}"

    required_keys = {"name", "country", "isCapital", "tier"}
    seen = set()
    for feat in features:
        assert feat.get("type") == "Feature"
        geom = feat.get("geometry", {})
        assert geom.get("type") == "Point"
        coords = geom.get("coordinates")
        assert isinstance(coords, list) and len(coords) == 2
        lng, lat = coords
        assert isinstance(lng, (int, float)) and -180 <= lng <= 180
        assert isinstance(lat, (int, float)) and -85 <= lat <= 85
        assert round(lng, 3) == lng and round(lat, 3) == lat

        props = feat.get("properties", {})
        assert set(props.keys()) == required_keys, f"Unexpected keys: {props.keys()}"
        assert isinstance(props["name"], str) and props["name"]
        assert isinstance(props["country"], str) and props["country"]
        assert isinstance(props["isCapital"], bool)
        assert props["tier"] in (1, 2, 3)
        assert props["name"] not in seen, f"Duplicate name: {props['name']}"
        seen.add(props["name"])


def main() -> int:
    try:
        geojson, stats = build_modern_cities()
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"ERROR: Failed to fetch Natural Earth data: {exc}", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(geojson, f, ensure_ascii=False, indent=2)
        f.write("\n")

    validate_geojson(OUTPUT_PATH)

    total = len(geojson["features"])
    print(f"Wrote {OUTPUT_PATH} ({total} features)")
    print(f"Tier breakdown: {stats['tiers']}")
    print(f"Continent breakdown: {stats['continents']}")
    print(f"Natural Earth matched: {total - stats['fallback_count']}/{total}; Curated coordinates used: {stats['fallback_cities']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
