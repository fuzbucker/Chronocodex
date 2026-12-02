import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Crosshair, X } from 'lucide-react';
import MapCanvas from './components/MapCanvas.jsx';
import TopHud from './components/TopHud.jsx';
import TimeMachineBar from './components/TimeMachineBar.jsx';
import CodexDrawer from './components/CodexDrawer.jsx';
import PolityDrawer from './components/PolityDrawer.jsx';
import {
  CATEGORIES,
  CATEGORY_MAP,
  MAX_YEAR,
  WINDOW_SPAN,
  clampWindowSpan,
  clampYear,
  filterEventsForWindow,
  getEventWindow,
  resolveAssetUrl,
  resolveSnapshot,
} from './utils/constants.js';

const ALL_CATEGORY_IDS = CATEGORIES.map((c) => c.id);

function getInitialYearFromUrl() {
  if (typeof window === 'undefined') return 1492;
  const params = new URLSearchParams(window.location.search);
  const raw = params.get('year');
  if (raw !== null && raw.trim() !== '') {
    return clampYear(raw);
  }
  return 1492;
}

function getInitialWindowSpanFromUrl() {
  if (typeof window === 'undefined') return WINDOW_SPAN;
  const params = new URLSearchParams(window.location.search);
  const raw = params.get('window');
  if (raw !== null && raw.trim() !== '') {
    return clampWindowSpan(raw);
  }
  return WINDOW_SPAN;
}

export default function App() {
  const [selectedYear, setSelectedYear] = useState(getInitialYearFromUrl);
  const [windowSpan, setWindowSpan] = useState(getInitialWindowSpanFromUrl);
  const [snapshots, setSnapshots] = useState([]);
  const [allEvents, setAllEvents] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [loadError, setLoadError] = useState(null);

  const [selectedCategories, setSelectedCategories] = useState(
    () => new Set(ALL_CATEGORY_IDS)
  );
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedEvent, setSelectedEvent] = useState(null);
  const [selectedPolity, setSelectedPolity] = useState(null);
  const [flyToTarget, setFlyToTarget] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [isLedgerOpen, setIsLedgerOpen] = useState(false);
  const [isXrayActive, setIsXrayActive] = useState(false);
  const [atlasMode, setAtlasMode] = useState('parchment');
  const [hoverHighlightIds, setHoverHighlightIds] = useState([]);
  const [pinnedHighlightId, setPinnedHighlightId] = useState(null);

  const lastRouletteIdRef = useRef(null);
  const ledgerItemRefs = useRef(new Map());

  const cycleAtlasMode = useCallback(() => {
    setAtlasMode((prev) =>
      prev === 'parchment' ? 'terrain' : prev === 'terrain' ? 'satellite' : 'parchment'
    );
  }, []);

  // Load borders manifest and historical events archive on mount
  useEffect(() => {
    let cancelled = false;

    async function loadArchives() {
      try {
        const [manifestRes, eventsRes] = await Promise.all([
          fetch(resolveAssetUrl('/data/borders/manifest.json')),
          fetch(resolveAssetUrl('/data/events.json')),
        ]);

        if (!manifestRes.ok) {
          throw new Error(`Borders manifest HTTP ${manifestRes.status}`);
        }
        if (!eventsRes.ok) {
          throw new Error(`Events archive HTTP ${eventsRes.status}`);
        }

        const [manifestJson, eventsJson] = await Promise.all([
          manifestRes.json(),
          eventsRes.json(),
        ]);

        if (!cancelled) {
          setSnapshots(manifestJson.snapshots || []);
          setAllEvents(Array.isArray(eventsJson) ? eventsJson : []);
          setIsLoading(false);
        }
      } catch (err) {
        if (!cancelled) {
          setLoadError(err.message || 'Failed to load historical archives.');
          setIsLoading(false);
        }
      }
    }

    loadArchives();
    return () => {
      cancelled = true;
    };
  }, []);

  // Sync selectedYear & windowSpan cleanly into URL query parameters without polluting history stack
  useEffect(() => {
    if (typeof window === 'undefined') return;
    const url = new URL(window.location.href);
    url.searchParams.set('year', String(selectedYear));
    if (windowSpan === WINDOW_SPAN) {
      url.searchParams.delete('window');
    } else {
      url.searchParams.set('window', String(windowSpan));
    }
    window.history.replaceState(null, '', url.toString());
  }, [selectedYear, windowSpan]);

  // Keyboard shortcuts: 'X' toggles Modern X-Ray, 'T' cycles Parchment -> Terrain -> Satellite
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.altKey) return;
      const tag = e.target?.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || e.target?.isContentEditable) {
        return;
      }
      if (e.key === 'x' || e.key === 'X') {
        setIsXrayActive((prev) => !prev);
      } else if (e.key === 't' || e.key === 'T') {
        cycleAtlasMode();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [cycleAtlasMode]);

  // Auto time-lapse playback loop
  useEffect(() => {
    if (!isPlaying) return undefined;

    const timer = window.setInterval(() => {
      setSelectedYear((prev) => {
        if (prev >= MAX_YEAR) {
          setIsPlaying(false);
          return MAX_YEAR;
        }
        // Move briskly through ancient centuries and finer in modern era
        const step = prev < 1500 ? 5 : prev < 1850 ? 3 : 1;
        return clampYear(prev + step);
      });
    }, 320);

    return () => window.clearInterval(timer);
  }, [isPlaying]);

  const handleYearChange = useCallback((nextYear) => {
    setSelectedYear(clampYear(nextYear));
  }, []);

  const handleWindowSpanChange = useCallback((nextSpan) => {
    setWindowSpan(clampWindowSpan(nextSpan));
  }, []);

  const handleTogglePlay = useCallback(() => {
    setIsPlaying((prev) => !prev);
  }, []);

  const handleToggleCategory = useCallback((categoryId) => {
    setSelectedCategories((prev) => {
      const next = new Set(prev);
      if (next.has(categoryId)) {
        // Prevent deselecting the very last category so the map isn't accidentally emptied
        if (next.size > 1) {
          next.delete(categoryId);
        }
      } else {
        next.add(categoryId);
      }
      return next;
    });
  }, []);

  const handleSelectAllCategories = useCallback(() => {
    setSelectedCategories(new Set(ALL_CATEGORY_IDS));
  }, []);

  const activeSnapshot = useMemo(
    () => resolveSnapshot(snapshots, selectedYear),
    [snapshots, selectedYear]
  );

  // All events strictly within [max(1, selectedYear - windowSpan), selectedYear] (before category/search filters)
  const rawWindowEvents = useMemo(
    () => filterEventsForWindow(allEvents, selectedYear, null, '', windowSpan),
    [allEvents, selectedYear, windowSpan]
  );

  // Events visible on map after category + search filtering
  const visibleEvents = useMemo(
    () =>
      filterEventsForWindow(
        allEvents,
        selectedYear,
        selectedCategories,
        searchQuery,
        windowSpan
      ),
    [allEvents, selectedYear, selectedCategories, searchQuery, windowSpan]
  );

  const handleSelectEvent = useCallback((evt) => {
    if (!evt) {
      setSelectedEvent(null);
      return;
    }
    setSelectedPolity(null);
    setSelectedEvent(evt);
    setIsLedgerOpen(false);
    setPinnedHighlightId(null);
    setHoverHighlightIds([]);
    setFlyToTarget({
      lat: evt.lat,
      lng: evt.lng,
      zoom: 5.2,
      ts: Date.now(),
    });
  }, []);

  const handleSelectPolity = useCallback((polity) => {
    if (!polity) {
      setSelectedPolity(null);
      return;
    }
    setSelectedEvent(null);
    setIsLedgerOpen(false);
    setPinnedHighlightId(null);
    setHoverHighlightIds([]);
    setSelectedPolity(polity);
  }, []);

  const handleHighlightEvents = useCallback((ids, source) => {
    const nextIds = Array.isArray(ids) ? ids : [];
    setHoverHighlightIds(nextIds);
    if (source === 'map' && nextIds.length > 0) {
      const targetEl = ledgerItemRefs.current.get(nextIds[0]);
      if (targetEl && typeof targetEl.scrollIntoView === 'function') {
        targetEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    }
  }, []);

  const handleLocateLedgerEvent = useCallback((evt) => {
    if (!evt) return;
    setPinnedHighlightId((prev) => (prev === evt.id ? null : evt.id));
    setFlyToTarget({
      lat: evt.lat,
      lng: evt.lng,
      zoom: 4.5,
      ts: Date.now(),
    });
  }, []);

  const activeHighlightIds = useMemo(() => {
    if (!isLedgerOpen || selectedEvent) return [];
    const combined = new Set(hoverHighlightIds);
    if (pinnedHighlightId) {
      combined.add(pinnedHighlightId);
    }
    return Array.from(combined);
  }, [isLedgerOpen, selectedEvent, hoverHighlightIds, pinnedHighlightId]);

  const handleJumpToEventYear = useCallback((year) => {
    setIsPlaying(false);
    setSelectedYear(clampYear(year));
  }, []);

  // Time Roulette: jump to a landmark world event across eras & open its Codex folio
  const handleSurpriseMe = useCallback(() => {
    if (allEvents.length === 0) return;
    setIsPlaying(false);

    const landmarks = allEvents.filter(
      (e) =>
        (e.significance || 0) >= 9 &&
        e.deepDive?.whatHappened &&
        e.id !== lastRouletteIdRef.current
    );
    const pool = landmarks.length > 0 ? landmarks : allEvents;
    const chosen = pool[Math.floor(Math.random() * pool.length)];
    if (!chosen) return;

    lastRouletteIdRef.current = chosen.id;
    // Ensure all categories are visible if the chosen event's category was hidden
    setSelectedCategories((prev) => {
      if (prev.has(chosen.category)) return prev;
      const next = new Set(prev);
      next.add(chosen.category);
      return next;
    });
    setSearchQuery('');
    setSelectedYear(clampYear(chosen.year));
    setSelectedEvent(chosen);
    setIsLedgerOpen(false);
    setFlyToTarget({
      lat: chosen.lat,
      lng: chosen.lng,
      zoom: 5.0,
      ts: Date.now(),
    });
  }, [allEvents]);

  // Compute up to 4 related contemporary events for the CodexDrawer
  const relatedEvents = useMemo(() => {
    if (!selectedEvent) return [];
    const candidates = rawWindowEvents.filter((e) => e.id !== selectedEvent.id);
    candidates.sort((a, b) => {
      const sameCatA = a.category === selectedEvent.category ? 1 : 0;
      const sameCatB = b.category === selectedEvent.category ? 1 : 0;
      if (sameCatA !== sameCatB) return sameCatB - sameCatA;
      const sigDiff = (b.significance || 5) - (a.significance || 5);
      if (sigDiff !== 0) return sigDiff;
      return Math.abs(a.year - selectedEvent.year) - Math.abs(b.year - selectedEvent.year);
    });
    return candidates.slice(0, 4);
  }, [selectedEvent, rawWindowEvents]);

  // Compute up to 4 active-window events closest to the clicked region/polity
  const nearbyEventsForPolity = useMemo(() => {
    if (!selectedPolity || typeof selectedPolity.lat !== 'number' || typeof selectedPolity.lng !== 'number') {
      return [];
    }
    const withDist = [];
    for (const evt of rawWindowEvents) {
      if (typeof evt.lat !== 'number' || typeof evt.lng !== 'number') continue;
      const dLat = evt.lat - selectedPolity.lat;
      const dLng = evt.lng - selectedPolity.lng;
      const dist = Math.hypot(dLat, dLng);
      if (dist <= 24) {
        withDist.push({ evt, dist });
      }
    }
    withDist.sort((a, b) => a.dist - b.dist || (b.evt.significance || 5) - (a.evt.significance || 5));
    return withDist.slice(0, 4).map((x) => x.evt);
  }, [selectedPolity, rawWindowEvents]);

  const { startYear, endYear } = getEventWindow(selectedYear, windowSpan);

  const sortedLedgerEvents = useMemo(() => {
    return [...visibleEvents].sort(
      (a, b) => b.year - a.year || (b.significance || 0) - (a.significance || 0)
    );
  }, [visibleEvents]);

  return (
    <main className="chronocodex-stage">
      <h1 className="sr-only-h1">
        ChronoCodex — Interactive World History Time Machine Map (1 AD to 2026 AD)
      </h1>

      {isLoading && (
        <div className="chronocodex-splash" role="status" aria-live="polite">
          <div className="splash-card">
            <svg
              className="splash-emblem astrolabe-gear"
              viewBox="0 0 64 64"
              fill="none"
              aria-hidden="true"
            >
              <circle cx="32" cy="32" r="27" stroke="#14110F" strokeWidth="3" strokeDasharray="5 3" />
              <circle cx="32" cy="32" r="18" fill="#E8B130" stroke="#14110F" strokeWidth="2.5" />
              <polygon
                points="32,8 36,28 56,32 36,36 32,56 28,36 8,32 28,28"
                fill="#D92B2B"
                stroke="#14110F"
                strokeWidth="2"
              />
              <circle cx="32" cy="32" r="5" fill="#F8F0DF" stroke="#14110F" strokeWidth="2" />
            </svg>
            <div className="splash-title">CHRONOCODEX</div>
            <p className="splash-subtitle">
              Calibrating Renaissance astrolabes &amp; unrolling 2,026 years of world borders...
            </p>
          </div>
        </div>
      )}

      {loadError && (
        <div className="chronocodex-error-banner" role="alert">
          Archive Load Notice: {loadError}
        </div>
      )}

      <TopHud
        selectedYear={selectedYear}
        activeSnapshot={activeSnapshot}
        visibleEventsCount={visibleEvents.length}
        selectedCategories={selectedCategories}
        onToggleCategory={handleToggleCategory}
        onSelectAllCategories={handleSelectAllCategories}
        searchQuery={searchQuery}
        onSearchChange={setSearchQuery}
        onSurpriseMe={handleSurpriseMe}
        isXrayActive={isXrayActive}
        onToggleXray={() => setIsXrayActive((prev) => !prev)}
        atlasMode={atlasMode}
        onCycleAtlasMode={cycleAtlasMode}
        isLedgerOpen={!selectedEvent && !selectedPolity && isLedgerOpen}
        onToggleLedger={() => {
          setSelectedEvent(null);
          setSelectedPolity(null);
          setIsLedgerOpen((prev) => {
            if (prev) {
              setPinnedHighlightId(null);
              setHoverHighlightIds([]);
            }
            return !prev;
          });
        }}
      />

      <MapCanvas
        selectedYear={selectedYear}
        activeSnapshot={activeSnapshot}
        events={visibleEvents}
        selectedEvent={selectedEvent}
        onSelectEvent={handleSelectEvent}
        flyToTarget={flyToTarget}
        isXrayActive={isXrayActive}
        atlasMode={atlasMode}
        highlightedEventIds={activeHighlightIds}
        onHighlightEvents={handleHighlightEvents}
        onSelectPolity={handleSelectPolity}
      />

      {isLedgerOpen && !selectedEvent && !selectedPolity && (
        <aside className="chronicle-ledger-panel" aria-label={`${windowSpan}-Year Window Event Ledger`}>
          <div className="ledger-header">
            <div>
              <div className="ledger-header-title">
                CHRONICLE: {startYear} AD – {endYear} AD
              </div>
              <div className="ledger-header-sub">
                {visibleEvents.length} events • hover or tap crosshair to spotlight on map
              </div>
            </div>
            <button
              type="button"
              className="ledger-close-btn"
              onClick={() => {
                setIsLedgerOpen(false);
                setPinnedHighlightId(null);
                setHoverHighlightIds([]);
              }}
              aria-label="Close Era Ledger"
            >
              <X size={15} />
            </button>
          </div>
          <div className="ledger-list">
            {sortedLedgerEvents.length === 0 ? (
              <div style={{ padding: '14px', fontSize: '0.88rem', color: 'var(--ink-sepia)' }}>
                No events match your current search or category filters in {startYear}–{endYear} AD.
              </div>
            ) : (
              sortedLedgerEvents.map((evt) => {
                const cat = CATEGORY_MAP[evt.category] || CATEGORIES[0];
                const isHighlighted = activeHighlightIds.includes(evt.id);
                const isPinned = pinnedHighlightId === evt.id;
                const isCurrentYear = evt.year === selectedYear;
                return (
                  <div
                    key={evt.id}
                    ref={(node) => {
                      if (node) ledgerItemRefs.current.set(evt.id, node);
                      else ledgerItemRefs.current.delete(evt.id);
                    }}
                    className={`ledger-item-row ${isHighlighted ? 'is-highlighted' : ''} ${
                      isCurrentYear ? 'is-current-year' : 'is-past-window'
                    } ${selectedEvent?.id === evt.id ? 'is-selected' : ''}`}
                    onMouseEnter={() => handleHighlightEvents([evt.id], 'ledger')}
                    onMouseLeave={() => handleHighlightEvents([], 'ledger')}
                  >
                    <button
                      type="button"
                      className="ledger-item-main"
                      onClick={() => handleSelectEvent(evt)}
                      onFocus={() => handleHighlightEvents([evt.id], 'ledger')}
                      onBlur={() => handleHighlightEvents([], 'ledger')}
                    >
                      <span
                        className={`ledger-item-year ${isCurrentYear ? 'is-current-year' : 'is-past-window'}`}
                        style={{
                          backgroundColor: cat.color,
                          color: evt.category === 'politics' ? '#14110F' : '#FFFDF8',
                        }}
                      >
                        {evt.year} AD
                      </span>
                      <div className="ledger-item-body">
                        <div className="ledger-item-title">
                          {evt.title}
                          {isCurrentYear && (
                            <span className="ledger-item-now-pill">THIS YEAR</span>
                          )}
                          {isHighlighted && (
                            <span className="ledger-item-beacon">ON MAP</span>
                          )}
                        </div>
                        <div className="ledger-item-loc">
                          {evt.locationName} • {cat.shortLabel}
                        </div>
                      </div>
                    </button>
                    <button
                      type="button"
                      className={`ledger-locate-btn ${isPinned ? 'is-pinned' : ''}`}
                      onClick={(e) => {
                        e.stopPropagation();
                        handleLocateLedgerEvent(evt);
                      }}
                      title={
                        isPinned
                          ? 'Clear spotlight on map'
                          : 'Spotlight & pan to this marker on the map'
                      }
                      aria-label={`Spotlight ${evt.title} on map`}
                      aria-pressed={isPinned}
                    >
                      <Crosshair size={15} strokeWidth={2.5} aria-hidden="true" />
                    </button>
                  </div>
                );
              })
            )}
          </div>
        </aside>
      )}

      <TimeMachineBar
        selectedYear={selectedYear}
        onYearChange={handleYearChange}
        windowSpan={windowSpan}
        onWindowSpanChange={handleWindowSpanChange}
        isPlaying={isPlaying}
        onTogglePlay={handleTogglePlay}
        windowEventsCount={rawWindowEvents.length}
      />

      <CodexDrawer
        event={selectedEvent}
        selectedYear={selectedYear}
        onClose={() => setSelectedEvent(null)}
        onJumpToEventYear={handleJumpToEventYear}
        relatedEvents={relatedEvents}
        onSelectEvent={handleSelectEvent}
      />

      <PolityDrawer
        polity={selectedPolity}
        selectedYear={selectedYear}
        snapshotYear={activeSnapshot?.year || selectedYear}
        nearbyEvents={nearbyEventsForPolity}
        onClose={() => setSelectedPolity(null)}
        onSelectEvent={handleSelectEvent}
      />
    </main>
  );
}
