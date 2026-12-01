# ChronoCodex Master Architecture & Integration Contract (`SCHEMA.md`)

All subagents MUST adhere strictly to these file paths, data shapes, CSS custom properties, and React component prop signatures.

## 1. Core Domain Rules
- **Supported Time Span:** `1` (`1 AD`) to `2026` (`2026 AD`). Never allow years `< 1` or `> 2026`.
- **100-Year Leading Window:** When the user selects year `Y`, the active event window is:
  `windowStart = Math.max(1, Y - 100)` through `windowEnd = Y` (inclusive).
- **Visual Identity ("Da Vinci Sketchbook × Viewtiful Joe"):**
  - **Leonardo da Vinci Layer:** Aged vellum parchment (`#EFE1C6`), sepia cross-hatching, Vitruvian/astrolabe brass gears, compass rhumb lines, Renaissance cartography typography (`Cinzel`, `IM Fell English`).
  - **Viewtiful Joe Layer:** Thick `3px` solid ink-black outlines (`#14110F`), hard offset comic drop shadows (`4px 4px 0 #14110F`), skewed comic action banners (`skewX(-8deg)`), halftone dot patterns, kinetic starburst pins, and punchy cel-shaded territory colors.
  - **No TailwindCSS.** Use semantic Vanilla CSS and the shared CSS custom properties below.

---

## 2. Historical Borders Data Contract

### `public/data/borders/manifest.json`
```json
{
  "snapshots": [
    { "year": 1, "file": "/data/borders/world_1.geojson", "era": "Classical Antiquity", "label": "1 AD — Roman, Parthian & Han Empires" },
    { "year": 100, "file": "/data/borders/world_100.geojson", "era": "Classical Antiquity", "label": "100 AD — Pax Romana & Kushan Era" }
  ]
}
```
- Sorted ascending by `year`.
- **Resolution Rule:** For any `selectedYear` in `1..2026`, pick the snapshot with the greatest `snapshot.year <= selectedYear` (defaulting to `snapshots[0]` for `year === 1`).
- Also provide `public/data/borders/landmass_base.geojson` (or include all landmass polygons in each `world_<year>.geojson` with `isPolity: false` for unmapped/unclaimed land and `isPolity: true` for named historical polities/empires/peoples).

### Normalized Polygon Properties in `public/data/borders/world_<year>.geojson`
Every GeoJSON `Feature` MUST have `properties`:
- `name`: `string` — Clean polity/empire/people name (e.g., `"Roman Empire"`, `"Ming Dynasty"`), or `"Uncharted Territory"` when `isPolity` is `false`.
- `subjecto`: `string` — Overlord/empire group if present, otherwise equal to `name`.
- `isPolity`: `boolean` — `true` if `NAME` in source data is a real named historical entity (not `null`, `""`, `"?"`, or `"unclaimed"`), `false` otherwise.
- `colorIndex`: `integer` (`0` to `7`) — Deterministic hash `(crc/sum of chars of (subjecto || name)) % 8` so the same empire keeps a consistent cel-shaded color across eras!

---

## 3. Historical Events Data Contract

### `public/data/events_base.json` (Wave 1 output) & `public/data/events.json` (Final merged output)
JSON array of event objects sorted ascending by `year`:
```json
[
  {
    "id": "evt-1453-constantinople",
    "title": "Fall of Constantinople",
    "year": 1453,
    "dateDisplay": "1453 AD",
    "lat": 41.0082,
    "lng": 28.9784,
    "locationName": "Constantinople",
    "category": "conflict",
    "significance": 10,
    "summary": "Ottoman forces under Sultan Mehmed II captured the Byzantine capital, transforming global trade and igniting the European Renaissance.",
    "deepDive": {
      "context": "2-3 vivid sentences explaining the historical buildup and geopolitical stakes.",
      "whatHappened": "3-4 vivid sentences narrating the key figures, dramatic turning points, and action.",
      "legacy": "2-3 vivid sentences explaining how this event reshaped borders, culture, or future centuries."
    },
    "wikiTitle": "Fall_of_Constantinople",
    "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_Constantinople"
  }
]
```

### Allowed `category` Values (Exact IDs)
| `category` | Label | Cel-Shaded Accent Hex | CSS Variable |
| :--- | :--- | :--- | :--- |
| `"conflict"` | Conflict & Sieges | `#D92B2B` | `--cat-conflict` |
| `"politics"` | Empires & Treaties | `#E59A10` | `--cat-politics` |
| `"science"` | Science & Invention | `#1B6CA8` | `--cat-science` |
| `"culture"` | Art, Faith & Ideas | `#1E824C` | `--cat-culture` |
| `"exploration"` | Voyages & Trade | `#D95D1E` | `--cat-exploration` |
| `"disaster"` | Cataclysms & Plagues | `#8C2D19` | `--cat-disaster` |

---

## 4. Shared CSS Design Tokens (`src/styles/tokens.css`)
`design_scaffolder` will define these variables on `:root` and load Google Fonts (`Bangers`, `Cinzel`, `IM Fell English`, `Plus Jakarta Sans`, `Crimson Pro`) in `index.html`:
```css
:root {
  --bg-parchment: #EFE1C6;
  --bg-parchment-light: #F8F0DF;
  --bg-parchment-deep: #DEC79B;
  --bg-ocean: #E3D0AE;
  --ink-black: #14110F;
  --ink-sepia: #4A3728;
  --ink-muted: #6B5340;

  --vfx-crimson: #D92B2B;
  --vfx-gold: #F2A900;
  --vfx-cobalt: #1B6CA8;
  --vfx-emerald: #1E824C;
  --vfx-orange: #D95D1E;
  --vfx-ochre: #8C2D19;

  --cat-conflict: #D92B2B;
  --cat-politics: #E59A10;
  --cat-science: #1B6CA8;
  --cat-culture: #1E824C;
  --cat-exploration: #D95D1E;
  --cat-disaster: #8C2D19;

  --border-ink-sm: 2px solid #14110F;
  --border-ink: 3px solid #14110F;
  --border-ink-lg: 4px solid #14110F;
  --shadow-comic-sm: 3px 3px 0px #14110F;
  --shadow-comic: 5px 5px 0px #14110F;
  --shadow-comic-lg: 8px 8px 0px #14110F;

  --font-comic: 'Bangers', cursive;
  --font-codex: 'Cinzel', serif;
  --font-marginalia: 'IM Fell English', serif;
  --font-ui: 'Plus Jakarta Sans', sans-serif;
  --font-reading: 'Crimson Pro', Georgia, serif;
}
```

### 8 Cel-Shaded Empire Polygon Palette (`colorIndex` `0..7`)
0: `#E05347` (Vermilion Red)
1: `#E8B130` (Imperial Amber)
2: `#3B82B6` (Cerulean Ink)
3: `#439A67` (Veronese Green)
4: `#D9793B` (Terracotta Sienna)
5: `#5B9AA0` (Aegean Teal)
6: `#C95B7A` (Venetian Rose)
7: `#9A8C46` (Olive Brass)

---

## 5. React Component Prop Contracts (Wave 3)

### `src/components/MapCanvas.jsx`
```jsx
export default function MapCanvas({
  selectedYear,        // number (1..2026)
  activeSnapshot,      // { year, file, era, label } from manifest.json
  events,              // filtered array of events within [max(1, selectedYear-100), selectedYear] matching category/search
  selectedEvent,       // event object or null
  onSelectEvent,       // (event) => void
  flyToTarget          // { lat, lng, zoom, ts } or null
})
```

### `src/components/TopHud.jsx`
```jsx
export default function TopHud({
  selectedYear,          // number (1..2026)
  activeSnapshot,        // { year, file, era, label }
  visibleEventsCount,    // number of events currently in window & filters
  selectedCategories,    // Set or Array of active category IDs
  onToggleCategory,      // (categoryId) => void
  onSelectAllCategories, // () => void
  searchQuery,           // string
  onSearchChange,        // (q) => void
  onSurpriseMe           // () => void (picks a dramatic historical event & flies there)
})
```

### `src/components/TimeMachineBar.jsx`
```jsx
export default function TimeMachineBar({
  selectedYear,       // number (1..2026)
  onYearChange,       // (newYear: number) => void
  isPlaying,          // boolean (auto-time-lapse mode)
  onTogglePlay,       // () => void
  windowEventsCount   // number
})
```

### `src/components/CodexDrawer.jsx`
```jsx
export default function CodexDrawer({
  event,              // event object or null (drawer closed when null)
  selectedYear,       // current map year
  onClose,            // () => void
  onJumpToEventYear,  // (year: number) => void
  relatedEvents,      // up to 4 other events from the same window/region
  onSelectEvent       // (event) => void
})
```
