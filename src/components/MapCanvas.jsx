import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import * as maplibregl from 'maplibre-gl';
import 'maplibre-gl/dist/maplibre-gl.css';
import {
  Compass,
  Crown,
  Flame,
  FlaskConical,
  Minus,
  Palette,
  Plus,
  RotateCcw,
  Swords,
} from 'lucide-react';
import { CATEGORY_MAP, EMPIRE_PALETTE, formatYearAD, resolveAssetUrl } from '../utils/constants';
import '../styles/map-canvas.css';

// Module-level caches for instant (<5ms) era switching with zero flicker
const borderGeoCache = new Map();
const labelGeoCache = new Map();
const cityGeoCache = new Map();
const riverGeoCache = new Map();

function getAtlasFillOpacities(mode) {
  if (mode === 'satellite') {
    return { base: 0.36, hover: 0.62, uncharted: 0.0, coast: 0.35 };
  }
  if (mode === 'terrain') {
    return { base: 0.44, hover: 0.68, uncharted: 0.14, coast: 0.55 };
  }
  return { base: 0.78, hover: 0.93, uncharted: 0.94, coast: 0.85 };
}

const XRAY_LAYER_IDS = [
  'xray-borders-hit',
  'xray-borders-glow',
  'xray-borders-line',
  'xray-country-labels',
  'xray-cities-dot-t1',
  'xray-cities-dot-t2',
  'xray-cities-dot-t3',
  'xray-cities-label-t1',
  'xray-cities-label-t2',
  'xray-cities-label-t3',
];

const INITIAL_VIEW = {
  center: [18, 24],
  zoom: 1.85,
};

const EMPTY_FC = {
  type: 'FeatureCollection',
  features: [],
};

const CATEGORY_ICON_MAP = {
  conflict: Swords,
  politics: Crown,
  science: FlaskConical,
  culture: Palette,
  exploration: Compass,
  disaster: Flame,
};

/**
 * Build procedural Da Vinci portolan graticules (20° grid + major parallels/meridian)
 * and two 16-ray rhumb-line compass networks over the Atlantic and Pacific oceans.
 */
function buildCartographicOverlayGeoJSON() {
  const features = [];

  // Longitude meridians every 20°
  for (let lon = -180; lon <= 180; lon += 20) {
    const coords = [];
    for (let lat = -82; lat <= 82; lat += 4) {
      coords.push([lon, lat]);
    }
    features.push({
      type: 'Feature',
      properties: { kind: lon === 0 ? 'major' : 'grid' },
      geometry: { type: 'LineString', coordinates: coords },
    });
  }

  // Latitude parallels every 20°
  for (let lat = -80; lat <= 80; lat += 20) {
    const coords = [];
    for (let lon = -180; lon <= 180; lon += 5) {
      coords.push([lon, lat]);
    }
    features.push({
      type: 'Feature',
      properties: { kind: lat === 0 ? 'major' : 'grid' },
      geometry: { type: 'LineString', coordinates: coords },
    });
  }

  // Tropics of Cancer & Capricorn + Arctic/Antarctic circles
  for (const lat of [23.436, -23.436, 66.56, -66.56]) {
    const coords = [];
    for (let lon = -180; lon <= 180; lon += 5) {
      coords.push([lon, lat]);
    }
    features.push({
      type: 'Feature',
      properties: { kind: 'tropic' },
      geometry: { type: 'LineString', coordinates: coords },
    });
  }

  // Two 16-ray Renaissance portolan rhumb-line compass roses
  const compassCenters = [
    { lng: -32, lat: 18, radiusDeg: 72 },
    { lng: -145, lat: 5, radiusDeg: 78 },
  ];

  for (const rose of compassCenters) {
    for (let i = 0; i < 16; i += 1) {
      const angle = (i * Math.PI) / 8;
      const dx = Math.cos(angle);
      const dy = Math.sin(angle);
      const steps = 18;
      const coords = [];
      for (let s = 0; s <= steps; s += 1) {
        const dist = (rose.radiusDeg * s) / steps;
        const pLng = rose.lng + dx * dist;
        const pLat = Math.max(-82, Math.min(82, rose.lat + dy * dist * 0.72));
        coords.push([Number(pLng.toFixed(2)), Number(pLat.toFixed(2))]);
      }
      features.push({
        type: 'Feature',
        properties: { kind: i % 4 === 0 ? 'rhumb-cardinal' : 'rhumb' },
        geometry: { type: 'LineString', coordinates: coords },
      });
    }
  }

  return {
    type: 'FeatureCollection',
    features,
  };
}

/**
 * Fetch and cache a JSON GeoJSON asset in the provided module-level Map.
 */
async function fetchCachedGeoJSON(url, cacheMap) {
  if (!url) {
    return EMPTY_FC;
  }
  const resolvedUrl = resolveAssetUrl(url);
  if (cacheMap.has(resolvedUrl)) {
    return cacheMap.get(resolvedUrl);
  }
  const resp = await fetch(resolvedUrl);
  if (!resp.ok) {
    throw new Error(`Failed to fetch ${resolvedUrl}: HTTP ${resp.status}`);
  }
  const json = await resp.json();
  cacheMap.set(resolvedUrl, json);
  return json;
}

/**
 * Create the blank Da Vinci vellum base style with MapLibre verified glyphs.
 */
function createParchmentBaseStyle() {
  return {
    version: 8,
    glyphs: 'https://demotiles.maplibre.org/font/{fontstack}/{range}.pbf',
    sources: {},
    layers: [
      {
        id: 'ocean-vellum-bg',
        type: 'background',
        paint: {
          'background-color': '#E3D0AE',
        },
      },
    ],
  };
}

/**
 * Cluster events spatially when zoom < 5.5, and spiral-offset overlapping
 * coordinates when zoom >= 5.5 so every historical pin remains clickable.
 */
function computePinClusters(events, zoom, selectedEventId, selectedYear) {
  if (!Array.isArray(events) || events.length === 0) {
    return [];
  }

  const validEvents = events.filter(
    (evt) =>
      evt &&
      typeof evt.lat === 'number' &&
      typeof evt.lng === 'number' &&
      Number.isFinite(evt.lat) &&
      Number.isFinite(evt.lng)
  );

  // High-zoom mode: show every individual pin, spiraling identical coordinates
  if (zoom >= 5.5) {
    const coordGroups = new Map();
    for (const evt of validEvents) {
      const key = `${evt.lat.toFixed(2)}:${evt.lng.toFixed(2)}`;
      const list = coordGroups.get(key);
      if (list) {
        list.push(evt);
      } else {
        coordGroups.set(key, [evt]);
      }
    }

    const items = [];
    const spiralRadius = Math.max(0.035, 0.28 / Math.pow(2, zoom - 5.5));

    for (const group of coordGroups.values()) {
      if (group.length === 1) {
        const evt = group[0];
        items.push({
          type: 'pin',
          id: evt.id,
          lat: evt.lat,
          lng: evt.lng,
          event: evt,
        });
      } else {
        const sorted = [...group].sort(
          (a, b) => (b.significance || 5) - (a.significance || 5)
        );
        sorted.forEach((evt, idx) => {
          const angle = (2 * Math.PI * idx) / sorted.length;
          const ringMult = 1 + Math.floor(idx / 8) * 0.65;
          const offsetLat = evt.lat + Math.sin(angle) * spiralRadius * ringMult * 0.78;
          const offsetLng = evt.lng + Math.cos(angle) * spiralRadius * ringMult;
          items.push({
            type: 'pin',
            id: evt.id,
            lat: Math.max(-85, Math.min(85, offsetLat)),
            lng: offsetLng,
            event: evt,
          });
        });
      }
    }
    return items;
  }

  // Low/Mid-zoom spatial grid clustering
  const cellDeg = 28 / Math.pow(2, zoom);
  const cells = new Map();

  for (const evt of validEvents) {
    const cellX = Math.floor((evt.lng + 180) / cellDeg);
    const cellY = Math.floor((evt.lat + 90) / cellDeg);
    const key = `${cellX}:${cellY}`;
    const bucket = cells.get(key);
    if (bucket) {
      bucket.push(evt);
    } else {
      cells.set(key, [evt]);
    }
  }

  const items = [];
  for (const [key, bucket] of cells.entries()) {
    if (bucket.length === 1) {
      const evt = bucket[0];
      items.push({
        type: 'pin',
        id: evt.id,
        lat: evt.lat,
        lng: evt.lng,
        event: evt,
      });
      continue;
    }

    const selectedInBucket = selectedEventId
      ? bucket.find((evt) => evt.id === selectedEventId)
      : null;

    const remaining = selectedInBucket
      ? bucket.filter((evt) => evt.id !== selectedEventId)
      : bucket;

    if (selectedInBucket) {
      items.push({
        type: 'pin',
        id: selectedInBucket.id,
        lat: selectedInBucket.lat,
        lng: selectedInBucket.lng,
        event: selectedInBucket,
      });
    }

    if (remaining.length === 1) {
      const only = remaining[0];
      const nudge = selectedInBucket ? cellDeg * 0.18 : 0;
      items.push({
        type: 'pin',
        id: only.id,
        lat: only.lat + nudge,
        lng: only.lng + nudge,
        event: only,
      });
    } else if (remaining.length > 1) {
      let sumLat = 0;
      let sumLng = 0;
      let topEvent = remaining[0];
      let hasCurrentYear = false;
      for (const evt of remaining) {
        sumLat += evt.lat;
        sumLng += evt.lng;
        const isCurr = evt.year === selectedYear;
        if (isCurr) hasCurrentYear = true;
        const topIsCurr = topEvent.year === selectedYear;
        if (
          (isCurr && !topIsCurr) ||
          (isCurr === topIsCurr && (evt.significance || 5) > (topEvent.significance || 5))
        ) {
          topEvent = evt;
        }
      }
      const centerLat = sumLat / remaining.length;
      const centerLng = sumLng / remaining.length;

      items.push({
        type: 'cluster',
        id: `cluster-${key}`,
        lat: selectedInBucket ? centerLat - cellDeg * 0.16 : centerLat,
        lng: selectedInBucket ? centerLng + cellDeg * 0.16 : centerLng,
        count: remaining.length,
        topCategory: topEvent.category || 'politics',
        topTitle: topEvent.title,
        topSignificance: topEvent.significance || 5,
        hasCurrentYear,
        eventIds: remaining.map((e) => e.id),
      });
    }
  }

  return items;
}

/**
 * Pure React content rendered inside a MapLibre Marker DOM root.
 */
function EventPinContent({ event, isSelected, isCurrentYear, onSelect, onHoverChange }) {
  const Icon = CATEGORY_ICON_MAP[event.category] || Compass;
  const sig = Math.max(1, Math.min(10, Number(event.significance) || 5));
  const isMajor = sig >= 9;
  const yearLabel = event.dateDisplay || formatYearAD(event.year);
  const temporalClass = isCurrentYear ? ' is-current-year' : ' is-past-window';

  return (
    <div
      className={`codex-pin-wrapper${isSelected ? ' is-selected' : ''}${temporalClass}`}
      onMouseEnter={() => onHoverChange?.([event.id])}
      onMouseLeave={() => onHoverChange?.([])}
    >
      <button
        type="button"
        className={`vfx-burst-pin${isMajor ? ' is-major' : ''}${isSelected ? ' is-selected' : ''}${temporalClass}`}
        data-category={event.category}
        aria-label={`${yearLabel} — ${event.title} (Significance ${sig}/10)${isCurrentYear ? ' — Current year' : ''}`}
        onClick={(e) => {
          e.stopPropagation();
          onSelect(event);
        }}
      >
        <Icon size={isMajor ? 18 : 15} strokeWidth={2.5} aria-hidden="true" />
      </button>
      <div className="codex-pin-tooltip" role="tooltip">
        <span className="codex-pin-tooltip-year">{yearLabel}</span>
        <span className="codex-pin-tooltip-title">— {event.title}</span>
        <span className={`codex-pin-tooltip-sig${isMajor ? ' is-major' : ''}`}>
          ★ {sig}/10
        </span>
      </div>
    </div>
  );
}

/**
 * Pure React content rendered inside a MapLibre Cluster Marker DOM root.
 */
function ClusterBadgeContent({
  count,
  topCategory,
  topTitle,
  topSignificance,
  hasCurrentYear,
  eventIds,
  onZoomCluster,
  onHoverChange,
}) {
  const catMeta = CATEGORY_MAP[topCategory];
  const bgColor = catMeta?.color || '#F2A900';
  const textColor =
    topCategory === 'politics' || !catMeta ? '#14110F' : '#FFFDF8';
  const temporalClass = hasCurrentYear ? ' is-current-year' : ' is-past-window';
  const sig = Math.max(1, Math.min(10, Number(topSignificance) || 5));

  return (
    <div
      className={`codex-pin-wrapper${temporalClass}`}
      onMouseEnter={() => onHoverChange?.(eventIds || [])}
      onMouseLeave={() => onHoverChange?.([])}
    >
      <button
        type="button"
        className={`vfx-cluster-badge${temporalClass}`}
        style={{ backgroundColor: bgColor, color: textColor }}
        aria-label={`Cluster of ${count} historical events near ${topTitle} (Top significance ${sig}/10). Click to zoom in.`}
        onClick={(e) => {
          e.stopPropagation();
          onZoomCluster();
        }}
      >
        {count}
      </button>
      <div className="codex-pin-tooltip" role="tooltip">
        <span className="codex-pin-tooltip-title">
          {count} events (e.g. {topTitle})
        </span>
        <span className={`codex-pin-tooltip-sig${sig >= 9 ? ' is-major' : ''}`}>
          ★ Top {sig}/10
        </span>
      </div>
    </div>
  );
}

export default function MapCanvas({
  selectedYear,
  activeSnapshot,
  events,
  selectedEvent,
  onSelectEvent,
  flyToTarget,
  isXrayActive = false,
  atlasMode = 'parchment',
  highlightedEventIds = [],
  onHighlightEvents,
  onSelectPolity,
}) {
  const containerRef = useRef(null);
  const mapRef = useRef(null);
  const markersRef = useRef([]);
  const hoveredPolityRef = useRef('');
  const xrayDataLoadedRef = useRef(false);
  const riversLoadedRef = useRef(false);
  const isXrayActiveRef = useRef(isXrayActive);
  useEffect(() => {
    isXrayActiveRef.current = isXrayActive;
  }, [isXrayActive]);

  const atlasModeRef = useRef(atlasMode);
  useEffect(() => {
    atlasModeRef.current = atlasMode;
  }, [atlasMode]);

  const onSelectEventRef = useRef(onSelectEvent);
  useEffect(() => {
    onSelectEventRef.current = onSelectEvent;
  }, [onSelectEvent]);

  const onHighlightEventsRef = useRef(onHighlightEvents);
  useEffect(() => {
    onHighlightEventsRef.current = onHighlightEvents;
  }, [onHighlightEvents]);

  const onSelectPolityRef = useRef(onSelectPolity);
  useEffect(() => {
    onSelectPolityRef.current = onSelectPolity;
  }, [onSelectPolity]);

  const [mapReady, setMapReady] = useState(false);
  const [zoomLevel, setZoomLevel] = useState(INITIAL_VIEW.zoom);
  const [hoveredPolity, setHoveredPolity] = useState(null);
  const [isLoadingSnapshot, setIsLoadingSnapshot] = useState(false);

  const graticulesGeoJSON = useMemo(() => buildCartographicOverlayGeoJSON(), []);

  // Initialize MapLibre GL map once
  useEffect(() => {
    const container = containerRef.current;
    if (!container || mapRef.current) {
      return undefined;
    }

    maplibregl.setWorkerUrl(resolveAssetUrl('/maplibre-gl-worker.mjs'));

    const map = new maplibregl.Map({
      container,
      style: createParchmentBaseStyle(),
      center: INITIAL_VIEW.center,
      zoom: INITIAL_VIEW.zoom,
      minZoom: 1.2,
      maxZoom: 10.5,
      attributionControl: false,
      dragRotate: false,
      pitchWithRotate: false,
      renderWorldCopies: true,
    });

    map.touchZoomRotate.disableRotation();

    const handleLoad = () => {
      // 0. Geographic Underlays (Esri Physical Topography & World Satellite Imagery)
      map.addSource('esri-terrain', {
        type: 'raster',
        tiles: [
          'https://server.arcgisonline.com/ArcGIS/rest/services/World_Physical_Map/MapServer/tile/{z}/{y}/{x}',
        ],
        tileSize: 256,
        maxzoom: 8,
      });

      map.addLayer({
        id: 'underlay-terrain',
        type: 'raster',
        source: 'esri-terrain',
        layout: { visibility: 'none' },
        paint: {
          'raster-opacity': 0.96,
          'raster-saturation': -0.14,
          'raster-contrast': 0.08,
        },
      });

      map.addSource('esri-satellite', {
        type: 'raster',
        tiles: [
          'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        ],
        tileSize: 256,
        maxzoom: 17,
      });

      map.addLayer({
        id: 'underlay-satellite',
        type: 'raster',
        source: 'esri-satellite',
        layout: { visibility: 'none' },
        paint: {
          'raster-opacity': 0.96,
          'raster-saturation': -0.08,
        },
      });

      // 1. Da Vinci Cartographic Graticules & Rhumb Lines
      map.addSource('graticules', {
        type: 'geojson',
        data: graticulesGeoJSON,
      });

      map.addLayer({
        id: 'graticules-grid',
        type: 'line',
        source: 'graticules',
        filter: ['==', ['get', 'kind'], 'grid'],
        paint: {
          'line-color': '#6B5340',
          'line-opacity': 0.26,
          'line-width': 0.85,
          'line-dasharray': [4, 4],
        },
      });

      map.addLayer({
        id: 'graticules-tropic',
        type: 'line',
        source: 'graticules',
        filter: ['==', ['get', 'kind'], 'tropic'],
        paint: {
          'line-color': '#8C6118',
          'line-opacity': 0.3,
          'line-width': 1.0,
          'line-dasharray': [6, 3, 2, 3],
        },
      });

      map.addLayer({
        id: 'graticules-major',
        type: 'line',
        source: 'graticules',
        filter: ['==', ['get', 'kind'], 'major'],
        paint: {
          'line-color': '#4A3728',
          'line-opacity': 0.36,
          'line-width': 1.35,
        },
      });

      map.addLayer({
        id: 'graticules-rhumb',
        type: 'line',
        source: 'graticules',
        filter: ['in', ['get', 'kind'], ['literal', ['rhumb', 'rhumb-cardinal']]],
        paint: {
          'line-color': '#6B5340',
          'line-opacity': [
            'case',
            ['==', ['get', 'kind'], 'rhumb-cardinal'],
            0.22,
            0.13,
          ],
          'line-width': [
            'case',
            ['==', ['get', 'kind'], 'rhumb-cardinal'],
            1.1,
            0.7,
          ],
        },
      });

      // 2. Historical Borders Source & Cel-Shaded Layer Stack
      map.addSource('borders', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      // Uncharted Landmass Fill (isPolity == false)
      map.addLayer({
        id: 'landmass-uncharted-fill',
        type: 'fill',
        source: 'borders',
        filter: ['==', ['get', 'isPolity'], false],
        paint: {
          'fill-color': '#EFE1C6',
          'fill-opacity': 0.94,
        },
      });

      map.addLayer({
        id: 'landmass-uncharted-coast',
        type: 'line',
        source: 'borders',
        filter: ['==', ['get', 'isPolity'], false],
        layout: {
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#7A6048',
          'line-width': 1.2,
          'line-opacity': 0.85,
        },
      });

      // Cel-Shaded Empire Polygons (isPolity == true)
      map.addLayer({
        id: 'polities-fill',
        type: 'fill',
        source: 'borders',
        filter: ['==', ['get', 'isPolity'], true],
        paint: {
          'fill-color': [
            'match',
            ['get', 'colorIndex'],
            0, EMPIRE_PALETTE[0],
            1, EMPIRE_PALETTE[1],
            2, EMPIRE_PALETTE[2],
            3, EMPIRE_PALETTE[3],
            4, EMPIRE_PALETTE[4],
            5, EMPIRE_PALETTE[5],
            6, EMPIRE_PALETTE[6],
            7, EMPIRE_PALETTE[7],
            EMPIRE_PALETTE[0],
          ],
          'fill-opacity': 0.78,
        },
      });

      // 2b. Major World Rivers Overlay (visible in Terrain & Satellite modes)
      map.addSource('world-rivers', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      map.addLayer({
        id: 'world-rivers-line',
        type: 'line',
        source: 'world-rivers',
        layout: {
          visibility: 'none',
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#1D6CA6',
          'line-width': [
            'interpolate',
            ['linear'],
            ['zoom'],
            1.5,
            ['case', ['<=', ['get', 'rank'], 2], 1.15, 0.55],
            6,
            ['case', ['<=', ['get', 'rank'], 2], 2.5, 1.4],
          ],
          'line-opacity': [
            'interpolate',
            ['linear'],
            ['zoom'],
            1.5,
            ['case', ['<=', ['get', 'rank'], 3], 0.72, 0.2],
            3.5,
            0.84,
          ],
        },
      });

      map.addLayer({
        id: 'world-rivers-labels',
        type: 'symbol',
        source: 'world-rivers',
        minzoom: 3.4,
        layout: {
          visibility: 'none',
          'symbol-placement': 'line',
          'text-field': ['get', 'name'],
          'text-font': ['Open Sans Semibold'],
          'text-size': ['interpolate', ['linear'], ['zoom'], 3.4, 9.5, 7, 12],
          'text-letter-spacing': 0.08,
          'text-max-angle': 30,
          'text-padding': 10,
        },
        paint: {
          'text-color': '#0E4B78',
          'text-halo-color': 'rgba(248, 240, 223, 0.9)',
          'text-halo-width': 1.6,
        },
      });

      // Subtle inner light cel-highlight along polity edges
      map.addLayer({
        id: 'polities-cel-highlight',
        type: 'line',
        source: 'borders',
        filter: ['==', ['get', 'isPolity'], true],
        layout: {
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#F8F0DF',
          'line-opacity': 0.42,
          'line-offset': 1.2,
          'line-width': ['interpolate', ['linear'], ['zoom'], 1.5, 0.7, 6, 1.4],
        },
      });

      // Viewtiful Comic Bold Black Ink Outlines
      map.addLayer({
        id: 'polities-ink-outline',
        type: 'line',
        source: 'borders',
        filter: ['==', ['get', 'isPolity'], true],
        layout: {
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#14110F',
          'line-width': ['interpolate', ['linear'], ['zoom'], 1.5, 1.5, 6, 3.2],
          'line-opacity': 0.94,
        },
      });

      // 3. Deduplicated Empire Labels Source & Symbol Layer
      map.addSource('border-labels', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      map.addLayer({
        id: 'polities-labels',
        type: 'symbol',
        source: 'border-labels',
        layout: {
          'text-field': ['upcase', ['get', 'name']],
          'text-font': ['Open Sans Semibold'],
          'text-letter-spacing': 0.12,
          'text-max-width': 9,
          'text-padding': 6,
          'symbol-sort-key': ['-', 0, ['coalesce', ['get', 'areaProxy'], 1]],
          'text-size': [
            'interpolate',
            ['linear'],
            ['zoom'],
            1.5,
            [
              'case',
              ['>=', ['coalesce', ['get', 'areaProxy'], 0], 180],
              11.5,
              ['>=', ['coalesce', ['get', 'areaProxy'], 0], 45],
              9.5,
              8,
            ],
            4.5,
            [
              'case',
              ['>=', ['coalesce', ['get', 'areaProxy'], 0], 180],
              15,
              ['>=', ['coalesce', ['get', 'areaProxy'], 0], 45],
              12.5,
              10.5,
            ],
            7.5,
            15.5,
          ],
          'text-allow-overlap': false,
        },
        paint: {
          'text-color': '#14110F',
          'text-halo-color': '#F8F0DF',
          'text-halo-width': 2,
          'text-halo-blur': 0.3,
          'text-opacity': [
            'step',
            ['zoom'],
            ['case', ['>=', ['coalesce', ['get', 'areaProxy'], 0], 35], 0.92, 0],
            3.0,
            ['case', ['>=', ['coalesce', ['get', 'areaProxy'], 0], 6], 0.94, 0],
            4.5,
            0.96,
          ],
        },
      });

      // 4. Modern World X-Ray Overlay (Borders, Country Ghost Labels & Major Cities)
      map.addSource('xray-borders', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      map.addSource('xray-country-labels', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      map.addSource('xray-cities', {
        type: 'geojson',
        data: EMPTY_FC,
      });

      map.addLayer({
        id: 'xray-borders-hit',
        type: 'fill',
        source: 'xray-borders',
        filter: ['==', ['get', 'isPolity'], true],
        layout: { visibility: 'none' },
        paint: {
          'fill-color': '#000000',
          'fill-opacity': 0,
        },
      });

      map.addLayer({
        id: 'xray-borders-glow',
        type: 'line',
        source: 'xray-borders',
        filter: ['==', ['get', 'isPolity'], true],
        layout: {
          visibility: 'none',
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#E6F9FF',
          'line-width': ['interpolate', ['linear'], ['zoom'], 1.5, 2.8, 6, 4.6],
          'line-opacity': 0.72,
        },
      });

      map.addLayer({
        id: 'xray-borders-line',
        type: 'line',
        source: 'xray-borders',
        filter: ['==', ['get', 'isPolity'], true],
        layout: {
          visibility: 'none',
          'line-join': 'round',
          'line-cap': 'round',
        },
        paint: {
          'line-color': '#005A9C',
          'line-width': ['interpolate', ['linear'], ['zoom'], 1.5, 1.35, 6, 2.3],
          'line-dasharray': [3, 2.2],
          'line-opacity': 0.94,
        },
      });

      map.addLayer({
        id: 'xray-country-labels',
        type: 'symbol',
        source: 'xray-country-labels',
        layout: {
          visibility: 'none',
          'text-field': ['concat', '[', ['get', 'name'], ']'],
          'text-font': ['Open Sans Semibold'],
          'text-letter-spacing': 0.06,
          'text-max-width': 9,
          'text-padding': 8,
          'symbol-sort-key': ['-', 0, ['coalesce', ['get', 'areaProxy'], 1]],
          'text-size': ['interpolate', ['linear'], ['zoom'], 1.6, 9, 5, 12.5],
          'text-allow-overlap': false,
        },
        paint: {
          'text-color': '#004A80',
          'text-halo-color': 'rgba(235, 250, 255, 0.92)',
          'text-halo-width': 1.8,
          'text-opacity': [
            'step',
            ['zoom'],
            ['case', ['>=', ['coalesce', ['get', 'areaProxy'], 0], 45], 0.86, 0],
            3.0,
            ['case', ['>=', ['coalesce', ['get', 'areaProxy'], 0], 8], 0.88, 0],
            4.5,
            0.9,
          ],
        },
      });

      const cityTiers = [
        { tier: 1, minzoom: 1.2 },
        { tier: 2, minzoom: 2.8 },
        { tier: 3, minzoom: 4.3 },
      ];

      for (const { tier, minzoom } of cityTiers) {
        map.addLayer({
          id: `xray-cities-dot-t${tier}`,
          type: 'circle',
          source: 'xray-cities',
          minzoom,
          filter: ['==', ['get', 'tier'], tier],
          layout: { visibility: 'none' },
          paint: {
            'circle-radius': [
              'interpolate',
              ['linear'],
              ['zoom'],
              1.5,
              ['case', ['==', ['get', 'isCapital'], true], 3.4, 2.6],
              6,
              ['case', ['==', ['get', 'isCapital'], true], 5.4, 4.2],
            ],
            'circle-color': [
              'case',
              ['==', ['get', 'isCapital'], true],
              '#FFFDF8',
              '#2CE0FF',
            ],
            'circle-stroke-color': '#004A80',
            'circle-stroke-width': 1.8,
            'circle-opacity': 0.95,
          },
        });

        map.addLayer({
          id: `xray-cities-label-t${tier}`,
          type: 'symbol',
          source: 'xray-cities',
          minzoom,
          filter: ['==', ['get', 'tier'], tier],
          layout: {
            visibility: 'none',
            'text-field': [
              'case',
              ['==', ['get', 'isCapital'], true],
              ['concat', '★ ', ['get', 'name']],
              ['get', 'name'],
            ],
            'text-font': ['Open Sans Semibold'],
            'text-size': [
              'interpolate',
              ['linear'],
              ['zoom'],
              1.5,
              tier === 1 ? 9.8 : 9,
              6,
              tier === 1 ? 12.6 : 11.4,
            ],
            'text-offset': [0, 0.72],
            'text-anchor': 'top',
            'text-padding': 4,
            'text-allow-overlap': false,
          },
          paint: {
            'text-color': '#082B47',
            'text-halo-color': 'rgba(238, 252, 255, 0.95)',
            'text-halo-width': 1.8,
          },
        });
      }

      setMapReady(true);
    };

    const handleZoomMove = () => {
      setZoomLevel(map.getZoom());
    };

    const inspectMapPoint = (point) => {
      if (!map.getLayer('polities-fill')) {
        return false;
      }
      const histHits = map.queryRenderedFeatures(point, { layers: ['polities-fill'] });
      const histProps = histHits?.[0]?.properties || null;

      let modernName = '';
      if (isXrayActiveRef.current && map.getLayer('xray-borders-hit')) {
        const modHits = map.queryRenderedFeatures(point, { layers: ['xray-borders-hit'] });
        modernName = modHits?.[0]?.properties?.name || '';
      }

      if (!histProps?.name && !modernName) {
        return false;
      }

      const histName = histProps?.name || 'Uncharted Territory';
      const polityObj = {
        name: histName,
        subjecto: histProps?.subjecto || histName,
        colorIndex: Number.isFinite(Number(histProps?.colorIndex))
          ? Number(histProps.colorIndex)
          : 1,
        isUncharted: !histProps?.name,
        modernName,
      };
      const cacheKey = `${histName}|${modernName}`;
      if (hoveredPolityRef.current !== cacheKey) {
        hoveredPolityRef.current = cacheKey;
        if (map.getLayer('polities-fill')) {
          const op = getAtlasFillOpacities(atlasModeRef.current);
          map.setPaintProperty(
            'polities-fill',
            'fill-opacity',
            histProps?.name
              ? ['case', ['==', ['get', 'name'], histProps.name], op.hover, op.base]
              : op.base
          );
        }
        setHoveredPolity(polityObj);
      }
      map.getCanvas().style.cursor = 'pointer';
      return polityObj;
    };

    const handleCanvasMouseMove = (e) => {
      if (!inspectMapPoint(e.point)) {
        if (hoveredPolityRef.current) {
          hoveredPolityRef.current = '';
          if (map.getLayer('polities-fill')) {
            const op = getAtlasFillOpacities(atlasModeRef.current);
            map.setPaintProperty('polities-fill', 'fill-opacity', op.base);
          }
          setHoveredPolity(null);
        }
        map.getCanvas().style.cursor = '';
      }
    };

    const handlePolityMouseLeave = () => {
      if (hoveredPolityRef.current) {
        hoveredPolityRef.current = '';
        if (map.getLayer('polities-fill')) {
          const op = getAtlasFillOpacities(atlasModeRef.current);
          map.setPaintProperty('polities-fill', 'fill-opacity', op.base);
        }
        setHoveredPolity(null);
      }
      map.getCanvas().style.cursor = '';
    };

    const handleMapClick = (e) => {
      const hit = inspectMapPoint(e.point);
      if (!hit) {
        handlePolityMouseLeave();
        return;
      }
      if (!hit.isUncharted && onSelectPolityRef.current) {
        onSelectPolityRef.current({
          ...hit,
          lat: e.lngLat?.lat ?? 0,
          lng: e.lngLat?.lng ?? 0,
        });
      }
    };

    map.on('load', handleLoad);
    map.on('zoomend', handleZoomMove);
    map.on('moveend', handleZoomMove);
    map.on('mousemove', handleCanvasMouseMove);
    map.on('mouseout', handlePolityMouseLeave);
    map.on('click', handleMapClick);

    mapRef.current = map;

    return () => {
      map.off('load', handleLoad);
      map.off('zoomend', handleZoomMove);
      map.off('moveend', handleZoomMove);
      map.off('mousemove', handleCanvasMouseMove);
      map.off('mouseout', handlePolityMouseLeave);
      map.off('click', handleMapClick);

      for (const entry of markersRef.current) {
        entry.root.unmount();
        entry.marker.remove();
      }
      markersRef.current = [];
      map.remove();
      mapRef.current = null;
      xrayDataLoadedRef.current = false;
      riversLoadedRef.current = false;
      setMapReady(false);
    };
  }, [graticulesGeoJSON]);

  // Sync Geographic Underlay mode (Parchment / Physical Terrain & Rivers / Satellite Imagery)
  useEffect(() => {
    const map = mapRef.current;
    if (!mapReady || !map) {
      return undefined;
    }

    let cancelled = false;
    const isTerrain = atlasMode === 'terrain';
    const isSatellite = atlasMode === 'satellite';
    const showRivers = isTerrain || isSatellite;
    const op = getAtlasFillOpacities(atlasMode);

    if (map.getLayer('underlay-terrain')) {
      map.setLayoutProperty('underlay-terrain', 'visibility', isTerrain ? 'visible' : 'none');
    }
    if (map.getLayer('underlay-satellite')) {
      map.setLayoutProperty('underlay-satellite', 'visibility', isSatellite ? 'visible' : 'none');
    }
    if (map.getLayer('landmass-uncharted-fill')) {
      map.setPaintProperty('landmass-uncharted-fill', 'fill-opacity', op.uncharted);
    }
    if (map.getLayer('landmass-uncharted-coast')) {
      map.setPaintProperty('landmass-uncharted-coast', 'line-opacity', op.coast);
    }
    if (map.getLayer('polities-fill')) {
      map.setPaintProperty('polities-fill', 'fill-opacity', op.base);
    }
    if (map.getLayer('polities-cel-highlight')) {
      map.setPaintProperty(
        'polities-cel-highlight',
        'line-opacity',
        isSatellite ? 0.68 : isTerrain ? 0.52 : 0.42
      );
    }

    const setRiversVisibility = (v) => {
      if (map.getLayer('world-rivers-line')) {
        map.setLayoutProperty('world-rivers-line', 'visibility', v);
        map.setPaintProperty(
          'world-rivers-line',
          'line-color',
          isSatellite ? '#63DCFF' : '#1D6CA6'
        );
      }
      if (map.getLayer('world-rivers-labels')) {
        map.setLayoutProperty('world-rivers-labels', 'visibility', v);
        map.setPaintProperty(
          'world-rivers-labels',
          'text-color',
          isSatellite ? '#0A2540' : '#0E4B78'
        );
      }
    };

    if (!showRivers) {
      setRiversVisibility('none');
      return undefined;
    }

    if (riversLoadedRef.current) {
      setRiversVisibility('visible');
      return undefined;
    }

    (async () => {
      try {
        const riversData = await fetchCachedGeoJSON('/data/world_rivers.geojson', riverGeoCache);
        if (cancelled || !mapRef.current) return;
        map.getSource('world-rivers')?.setData(riversData);
        riversLoadedRef.current = true;
        setRiversVisibility('visible');
      } catch (err) {
        console.error('[MapCanvas] Failed to load world rivers overlay:', err);
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [mapReady, atlasMode]);

  // Toggle Modern X-Ray overlay visibility & lazily load modern borders + cities once
  useEffect(() => {
    const map = mapRef.current;
    if (!mapReady || !map) {
      return undefined;
    }

    let cancelled = false;

    const setXrayVisibility = (v) => {
      for (const layerId of XRAY_LAYER_IDS) {
        if (map.getLayer(layerId)) {
          map.setLayoutProperty(layerId, 'visibility', v);
        }
      }
    };

    if (!isXrayActive) {
      setXrayVisibility('none');
      hoveredPolityRef.current = '';
      return undefined;
    }

    if (xrayDataLoadedRef.current) {
      setXrayVisibility('visible');
      return undefined;
    }

    (async () => {
      try {
        const [modernBorders, modernLabels, modernCities] = await Promise.all([
          fetchCachedGeoJSON('/data/borders/world_2010.geojson', borderGeoCache),
          fetchCachedGeoJSON('/data/borders/labels_2010.geojson', labelGeoCache),
          fetchCachedGeoJSON('/data/modern_cities.geojson', cityGeoCache),
        ]);

        if (cancelled || !mapRef.current) return;

        map.getSource('xray-borders')?.setData(modernBorders);
        map.getSource('xray-country-labels')?.setData(modernLabels);
        map.getSource('xray-cities')?.setData(modernCities);
        xrayDataLoadedRef.current = true;
        setXrayVisibility('visible');
      } catch (err) {
        console.error('[MapCanvas] Failed to load Modern X-Ray overlay:', err);
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [mapReady, isXrayActive]);

  // Swap historical borders & empire labels whenever activeSnapshot changes
  useEffect(() => {
    const map = mapRef.current;
    if (!mapReady || !map || !activeSnapshot) {
      return undefined;
    }

    let cancelled = false;
    const borderUrl = activeSnapshot.file;
    const labelsUrl =
      activeSnapshot.labelsFile ||
      (activeSnapshot.year ? `/data/borders/labels_${activeSnapshot.year}.geojson` : null);

    const applySnapshot = async () => {
      const bothCached =
        borderGeoCache.has(borderUrl) && (!labelsUrl || labelGeoCache.has(labelsUrl));

      if (!bothCached) {
        setIsLoadingSnapshot(true);
      }

      try {
        const [bordersData, labelsData] = await Promise.all([
          fetchCachedGeoJSON(borderUrl, borderGeoCache),
          fetchCachedGeoJSON(labelsUrl, labelGeoCache),
        ]);

        if (cancelled || !mapRef.current) {
          return;
        }

        const bordersSource = map.getSource('borders');
        if (bordersSource) {
          bordersSource.setData(bordersData);
        }

        const labelsSource = map.getSource('border-labels');
        if (labelsSource) {
          labelsSource.setData(labelsData);
        }

        // Reset any stale hover highlight from previous era
        if (hoveredPolityRef.current) {
          hoveredPolityRef.current = '';
          setHoveredPolity(null);
          if (map.getLayer('polities-fill')) {
            map.setPaintProperty(
              'polities-fill',
              'fill-opacity',
              getAtlasFillOpacities(atlasModeRef.current).base
            );
          }
        }
      } catch (err) {
        console.error('[MapCanvas] Failed to load border snapshot:', err);
      } finally {
        if (!cancelled) {
          setIsLoadingSnapshot(false);
        }
      }
    };

    applySnapshot();

    return () => {
      cancelled = true;
    };
  }, [mapReady, activeSnapshot]);

  // Compute spatial clusters / individual pins for the active event window
  const clusteredItems = useMemo(
    () => computePinClusters(events, zoomLevel, selectedEvent?.id || null, selectedYear),
    [events, zoomLevel, selectedEvent?.id, selectedYear]
  );

  // Render MapLibre DOM Markers for event pins and clusters
  useEffect(() => {
    const map = mapRef.current;
    if (!mapReady || !map) {
      return undefined;
    }

    // Tear down previous markers cleanly
    for (const entry of markersRef.current) {
      entry.root.unmount();
      entry.marker.remove();
    }
    markersRef.current = [];

    const nextEntries = [];

    for (const item of clusteredItems) {
      const el = document.createElement('div');
      const root = createRoot(el);
      const isCurrentYearMarker =
        item.type === 'pin'
          ? item.event.year === selectedYear
          : Boolean(item.hasCurrentYear);

      if (isCurrentYearMarker) {
        el.classList.add('is-current-year-marker');
      } else {
        el.classList.add('is-past-window-marker');
      }

      if (item.type === 'pin') {
        const isSelected = selectedEvent?.id === item.event.id;
        root.render(
          <EventPinContent
            event={item.event}
            isSelected={isSelected}
            isCurrentYear={isCurrentYearMarker}
            onSelect={(evt) => onSelectEventRef.current?.(evt)}
            onHoverChange={(ids) => onHighlightEventsRef.current?.(ids, 'map')}
          />
        );
      } else {
        root.render(
          <ClusterBadgeContent
            count={item.count}
            topCategory={item.topCategory}
            topTitle={item.topTitle}
            topSignificance={item.topSignificance}
            hasCurrentYear={Boolean(item.hasCurrentYear)}
            eventIds={item.eventIds}
            onHoverChange={(ids) => onHighlightEventsRef.current?.(ids, 'map')}
            onZoomCluster={() => {
              const targetZoom = Math.min(8.5, map.getZoom() + 2.2);
              map.easeTo({
                center: [item.lng, item.lat],
                zoom: targetZoom,
                duration: 600,
              });
            }}
          />
        );
      }

      const marker = new maplibregl.Marker({
        element: el,
        anchor: 'center',
      })
        .setLngLat([item.lng, item.lat])
        .addTo(map);

      nextEntries.push({
        marker,
        root,
        el,
        eventIds: item.type === 'pin' ? [item.event.id] : item.eventIds || [],
      });
    }

    markersRef.current = nextEntries;

    return () => {
      for (const entry of nextEntries) {
        entry.root.unmount();
        entry.marker.remove();
      }
    };
  }, [mapReady, clusteredItems, selectedEvent?.id, selectedYear]);

  // Zero-flicker spotlight sync between Era Ledger and Map Markers (works for pins & clusters)
  useEffect(() => {
    const highlightSet = new Set(highlightedEventIds || []);
    for (const entry of markersRef.current) {
      const matched =
        highlightSet.size > 0 &&
        entry.eventIds.some((id) => highlightSet.has(id));
      entry.el.classList.toggle('is-ledger-highlighted', matched);
    }
  }, [highlightedEventIds, clusteredItems]);

  // Watch flyToTarget prop and smoothly animate camera
  useEffect(() => {
    const map = mapRef.current;
    if (!mapReady || !map || !flyToTarget) {
      return;
    }
    if (
      typeof flyToTarget.lat !== 'number' ||
      typeof flyToTarget.lng !== 'number' ||
      !Number.isFinite(flyToTarget.lat) ||
      !Number.isFinite(flyToTarget.lng)
    ) {
      return;
    }

    map.flyTo({
      center: [flyToTarget.lng, flyToTarget.lat],
      zoom: flyToTarget.zoom || 5.2,
      duration: 1100,
      essential: true,
    });
  }, [mapReady, flyToTarget]);

  const handleZoomIn = useCallback(() => {
    const map = mapRef.current;
    if (map) {
      map.zoomIn({ duration: 300 });
    }
  }, []);

  const handleZoomOut = useCallback(() => {
    const map = mapRef.current;
    if (map) {
      map.zoomOut({ duration: 300 });
    }
  }, []);

  const handleResetAtlas = useCallback(() => {
    const map = mapRef.current;
    if (map) {
      map.flyTo({
        center: INITIAL_VIEW.center,
        zoom: INITIAL_VIEW.zoom,
        duration: 850,
        essential: true,
      });
    }
  }, []);

  return (
    <div
      className="codex-map-root"
      data-selected-year={selectedYear}
      aria-label={`Interactive World History Map for ${formatYearAD(selectedYear)}`}
    >
      <div ref={containerRef} className="codex-map-viewport" />

      {/* Non-blocking Renaissance Cartography Frame & Sepia Vignette */}
      <div className="codex-map-frame" aria-hidden="true" />

      {/* Subtle Border Snapshot Loading Pill (only on uncached fetch) */}
      {isLoadingSnapshot && (
        <div className="codex-map-loading-pill" role="status">
          Charting {activeSnapshot?.year ? formatYearAD(activeSnapshot.year) : 'Atlas'}...
        </div>
      )}

      {/* Empire Hover Readout Badge (Bottom-Left) */}
      {hoveredPolity && (isXrayActive || !hoveredPolity.isUncharted) && (
        <div className="codex-empire-readout" role="status" aria-live="polite">
          <span
            className="codex-empire-swatch"
            style={{
              backgroundColor: hoveredPolity.isUncharted
                ? '#DEC79B'
                : EMPIRE_PALETTE[hoveredPolity.colorIndex % EMPIRE_PALETTE.length],
            }}
            aria-hidden="true"
          />
          <div className="codex-empire-meta">
            <span className="codex-empire-eyebrow">
              Polity · {activeSnapshot?.year ? formatYearAD(activeSnapshot.year) : formatYearAD(selectedYear)}
            </span>
            <span className="codex-empire-name">{hoveredPolity.name}</span>
            {hoveredPolity.subjecto &&
              hoveredPolity.subjecto !== hoveredPolity.name && (
                <span className="codex-empire-vassal">
                  Vassal / Realm of: {hoveredPolity.subjecto}
                </span>
              )}
            {isXrayActive && hoveredPolity.modernName && (
              <span className="codex-empire-xray">
                Modern X-Ray: {hoveredPolity.modernName}
              </span>
            )}
          </div>
        </div>
      )}

      {/* Custom Comic-Styled Floating Map Controls (Bottom-Right) */}
      <div className="codex-map-controls" role="group" aria-label="Map zoom and reset controls">
        <button
          type="button"
          className="comic-btn codex-map-ctrl-btn"
          onClick={handleZoomIn}
          title="Zoom In"
          aria-label="Zoom in"
        >
          <Plus size={18} strokeWidth={2.6} aria-hidden="true" />
        </button>
        <button
          type="button"
          className="comic-btn codex-map-ctrl-btn"
          onClick={handleZoomOut}
          title="Zoom Out"
          aria-label="Zoom out"
        >
          <Minus size={18} strokeWidth={2.6} aria-hidden="true" />
        </button>
        <button
          type="button"
          className="comic-btn comic-btn-gold codex-map-ctrl-btn"
          onClick={handleResetAtlas}
          title="Reset World Atlas"
          aria-label="Reset world atlas view"
        >
          <RotateCcw size={17} strokeWidth={2.5} aria-hidden="true" />
        </button>
      </div>
    </div>
  );
}
