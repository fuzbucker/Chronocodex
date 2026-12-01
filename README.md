# ChronoCodex — World History Time Machine Map (`1 AD – Present`)

An interactive World History Time Machine web application styled as a fusion of **Leonardo da Vinci's Renaissance Sketchbook** and **Viewtiful Joe's cel-shaded comic art**.

## Features
- **36 Historical World Border Eras (`1 AD – Present`):** Powered by normalized GeoJSON snapshots (`historical-basemaps`) with deduplicated single-point empire labels, rendered on MapLibre GL JS with aged vellum oceans, portolan compass rhumb lines, cel-shaded territories, and bold comic ink outlines.
- **1,087 Geocoded Historical Events (`1 AD – 2026 AD`):** Harvested via Wikidata SPARQL & curated world milestones across all 21 centuries and 6 categories (*Conflict & Sieges*, *Empires & Treaties*, *Science & Invention*, *Art, Faith & Ideas*, *Voyages & Trade*, *Cataclysms & Plagues*).
- **100-Year Leading Time Window:** Dial any exact year `Y` (`1 AD` to `2026 AD`) to explore world borders in year `Y` alongside all major events from `[max(1, Y - 100), Y]`.
- **In-Depth Codex × Comic Story Folio:** Three-chapter historical narratives (*Historical Context & Spark*, *What Unfolded*, *World-Shaping Legacy*) plus live cached archival paintings, portraits, and encyclopedia extracts from the Wikipedia REST API.

## Local Development
```bash
npm install
npm run dev
```

## Production Build
```bash
npm run build
```
