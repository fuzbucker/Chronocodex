/* ==========================================================================
   ChronoCodex Domain Constants & Pure Helper Utilities
   Time Span: 1 AD – 2026 AD | 100-Year Leading Event Window
   ========================================================================== */

export const MIN_YEAR = 1;
export const MAX_YEAR = 2026;
export const WINDOW_SPAN = 100;
export const MIN_WINDOW_SPAN = 1;
export const MAX_WINDOW_SPAN = 1000;
export const WINDOW_SPAN_OPTIONS = [1, 5, 10, 25, 50, 100, 200, 500, 1000];

/**
 * 8 Cel-Shaded Empire Polygon Palette (indexed 0..7 matching GeoJSON colorIndex)
 */
export const EMPIRE_PALETTE = [
  '#E05347', // 0: Vermilion Red
  '#E8B130', // 1: Imperial Amber
  '#3B82B6', // 2: Cerulean Ink
  '#439A67', // 3: Veronese Green
  '#D9793B', // 4: Terracotta Sienna
  '#5B9AA0', // 5: Aegean Teal
  '#C95B7A', // 6: Venetian Rose
  '#9A8C46', // 7: Olive Brass
];

/**
 * Historical Event Categories (SCHEMA.md Contract)
 * Note: lucideIcon names match exported components in lucide-react.
 */
export const CATEGORIES = [
  {
    id: 'conflict',
    label: 'Conflict & Sieges',
    shortLabel: 'Conflict',
    color: '#D92B2B',
    bgLight: '#FBE4E4',
    lucideIcon: 'Swords',
  },
  {
    id: 'politics',
    label: 'Empires & Treaties',
    shortLabel: 'Empires',
    color: '#E59A10',
    bgLight: '#FDF1D6',
    lucideIcon: 'Crown',
  },
  {
    id: 'science',
    label: 'Science & Invention',
    shortLabel: 'Science',
    color: '#1B6CA8',
    bgLight: '#E1EFFA',
    lucideIcon: 'FlaskConical',
  },
  {
    id: 'culture',
    label: 'Art, Faith & Ideas',
    shortLabel: 'Culture',
    color: '#1E824C',
    bgLight: '#E1F3E9',
    lucideIcon: 'Palette',
  },
  {
    id: 'exploration',
    label: 'Voyages & Trade',
    shortLabel: 'Voyages',
    color: '#D95D1E',
    bgLight: '#FCEADE',
    lucideIcon: 'Compass',
  },
  {
    id: 'disaster',
    label: 'Cataclysms & Plagues',
    shortLabel: 'Cataclysms',
    color: '#8C2D19',
    bgLight: '#F5E3DF',
    lucideIcon: 'Flame',
  },
];

export const CATEGORY_MAP = Object.fromEntries(
  CATEGORIES.map((category) => [category.id, category])
);

/**
 * Quick Era Time-Jump Presets
 */
export const ERA_PRESETS = [
  {
    year: 117,
    label: '117 AD — Pax Romana & Han',
    shortLabel: '117 AD',
    era: 'Classical Antiquity',
  },
  {
    year: 750,
    label: '750 AD — Abbasid & Tang Golden Age',
    shortLabel: '750 AD',
    era: 'Post-Classical',
  },
  {
    year: 1279,
    label: '1279 AD — Mongol Pax & Song',
    shortLabel: '1279 AD',
    era: 'High Middle Ages',
  },
  {
    year: 1492,
    label: '1492 AD — Renaissance & Age of Voyages',
    shortLabel: '1492 AD',
    era: 'Early Modern',
  },
  {
    year: 1789,
    label: '1789 AD — Age of Revolutions',
    shortLabel: '1789 AD',
    era: 'Revolutionary Era',
  },
  {
    year: 1914,
    label: '1914 AD — Great Powers',
    shortLabel: '1914 AD',
    era: 'Modern Era',
  },
  {
    year: 1945,
    label: '1945 AD — Atomic & Post-War World',
    shortLabel: '1945 AD',
    era: 'Contemporary Era',
  },
  {
    year: 2026,
    label: '2026 AD — Modern World',
    shortLabel: '2026 AD',
    era: 'Information Age',
  },
];

/**
 * Clamp any year input cleanly to an integer within [MIN_YEAR, MAX_YEAR] (1..2026).
 * @param {number|string} y
 * @returns {number}
 */
export function clampYear(y) {
  const parsed = typeof y === 'number' ? y : Number(y);
  if (!Number.isFinite(parsed)) {
    return MIN_YEAR;
  }
  return Math.min(MAX_YEAR, Math.max(MIN_YEAR, Math.round(parsed)));
}

/**
 * Clamp a custom event window span to an integer within [MIN_WINDOW_SPAN, MAX_WINDOW_SPAN].
 * @param {number|string} span
 * @returns {number}
 */
export function clampWindowSpan(span) {
  const parsed = typeof span === 'number' ? span : Number(span);
  if (!Number.isFinite(parsed)) {
    return WINDOW_SPAN;
  }
  return Math.min(MAX_WINDOW_SPAN, Math.max(MIN_WINDOW_SPAN, Math.round(parsed)));
}

/**
 * Compute the leading event window for a selected year and configurable span.
 * @param {number} selectedYear
 * @param {number} [windowSpan=WINDOW_SPAN]
 * @returns {{ startYear: number, endYear: number }}
 */
export function getEventWindow(selectedYear, windowSpan = WINDOW_SPAN) {
  const endYear = clampYear(selectedYear);
  const span = clampWindowSpan(windowSpan);
  const startYear = Math.max(MIN_YEAR, endYear - span);
  return { startYear, endYear };
}

/**
 * Resolve the active historical border snapshot for selectedYear.
 * Picks the snapshot with the greatest snapshot.year <= selectedYear,
 * falling back to snapshots[0].
 * @param {Array<{ year: number, file: string, era?: string, label?: string }>} snapshots
 * @param {number} selectedYear
 * @returns {{ year: number, file: string, era?: string, label?: string } | null}
 */
export function resolveSnapshot(snapshots, selectedYear) {
  if (!Array.isArray(snapshots) || snapshots.length === 0) {
    return null;
  }
  const targetYear = clampYear(selectedYear);
  let best = snapshots[0];
  for (let i = 0; i < snapshots.length; i += 1) {
    const snap = snapshots[i];
    if (snap && typeof snap.year === 'number' && snap.year <= targetYear) {
      if (snap.year >= best.year || best.year > targetYear) {
        best = snap;
      }
    }
  }
  return best;
}

/**
 * Format an integer year in AD notation, e.g. "1453 AD".
 * @param {number} year
 * @returns {string}
 */
export function formatYearAD(year) {
  return `${clampYear(year)} AD`;
}

/**
 * Resolve public static asset URLs cleanly across root domains and subpath hosts (e.g. GitHub Pages).
 * @param {string} assetPath
 * @returns {string}
 */
export function resolveAssetUrl(assetPath) {
  if (!assetPath) return '';
  if (/^https?:\/\//i.test(assetPath)) return assetPath;
  const base = import.meta.env?.BASE_URL || './';
  const normalizedBase = base.endsWith('/') ? base : `${base}/`;
  return `${normalizedBase}${String(assetPath).replace(/^\//, '')}`;
}

/**
 * Filter historical events by the 100-year leading window, active categories,
 * and optional search query across title, locationName, summary, and category label.
 * @param {Array<object>} events
 * @param {number} selectedYear
 * @param {Set<string>|Array<string>|null|undefined} activeCategoriesSet
 * @param {string} [searchQuery='']
 * @returns {Array<object>}
 */
export function filterEventsForWindow(
  events,
  selectedYear,
  activeCategoriesSet,
  searchQuery = '',
  windowSpan = WINDOW_SPAN
) {
  if (!Array.isArray(events) || events.length === 0) {
    return [];
  }

  const { startYear, endYear } = getEventWindow(selectedYear, windowSpan);

  const categoryFilter =
    activeCategoriesSet instanceof Set
      ? activeCategoriesSet
      : Array.isArray(activeCategoriesSet)
        ? new Set(activeCategoriesSet)
        : null;

  const query = typeof searchQuery === 'string' ? searchQuery.trim().toLowerCase() : '';

  return events.filter((evt) => {
    if (!evt || typeof evt.year !== 'number') {
      return false;
    }
    if (evt.year < startYear || evt.year > endYear) {
      return false;
    }
    if (categoryFilter && !categoryFilter.has(evt.category)) {
      return false;
    }
    if (query.length > 0) {
      const title = (evt.title || '').toLowerCase();
      const location = (evt.locationName || '').toLowerCase();
      const summary = (evt.summary || '').toLowerCase();
      const catLabel = (CATEGORY_MAP[evt.category]?.label || '').toLowerCase();
      const dateStr = (evt.dateDisplay || `${evt.year} ad`).toLowerCase();
      return (
        title.includes(query) ||
        location.includes(query) ||
        summary.includes(query) ||
        catLabel.includes(query) ||
        dateStr.includes(query)
      );
    }
    return true;
  });
}
