import { useEffect, useRef, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  ChevronDown,
  ChevronUp,
  Clock,
  Compass,
  Crown,
  ExternalLink,
  Flame,
  FlaskConical,
  MapPin,
  Palette,
  ScrollText,
  Star,
  Swords,
  X,
  Zap,
} from 'lucide-react';
import { CATEGORY_MAP, formatYearAD } from '../utils/constants.js';
import { fetchWikiArchivalData } from '../utils/wikiCache.js';
import '../styles/codex-drawer.css';

const CATEGORY_ICONS = {
  Swords,
  Crown,
  FlaskConical,
  Palette,
  Compass,
  Flame,
};

function formatCoordinates(lat, lng) {
  if (typeof lat !== 'number' || typeof lng !== 'number' || !Number.isFinite(lat) || !Number.isFinite(lng)) {
    return null;
  }
  const latHemisphere = lat >= 0 ? 'N' : 'S';
  const lngHemisphere = lng >= 0 ? 'E' : 'W';
  return `${Math.abs(lat).toFixed(2)}° ${latHemisphere}, ${Math.abs(lng).toFixed(2)}° ${lngHemisphere}`;
}

function getCategoryForeground(categoryId) {
  return categoryId === 'politics' ? '#14110F' : '#FFFDF8';
}

function DaVinciCompassWatermark() {
  return (
    <svg
      className="codex-compass-watermark"
      viewBox="0 0 120 120"
      fill="none"
      aria-hidden="true"
    >
      <circle cx="60" cy="60" r="54" stroke="currentColor" strokeWidth="1.4" strokeDasharray="3 3" />
      <circle cx="60" cy="60" r="42" stroke="currentColor" strokeWidth="1.2" />
      <circle cx="60" cy="60" r="26" stroke="currentColor" strokeWidth="1" strokeDasharray="2 3" />
      <line x1="60" y1="2" x2="60" y2="118" stroke="currentColor" strokeWidth="1.1" />
      <line x1="2" y1="60" x2="118" y2="60" stroke="currentColor" strokeWidth="1.1" />
      <line x1="18" y1="18" x2="102" y2="102" stroke="currentColor" strokeWidth="0.8" />
      <line x1="102" y1="18" x2="18" y2="102" stroke="currentColor" strokeWidth="0.8" />
      <polygon
        points="60,12 67,53 108,60 67,67 60,108 53,67 12,60 53,53"
        stroke="currentColor"
        strokeWidth="1.2"
        fill="none"
      />
    </svg>
  );
}

function SpinningAstrolabeSkeleton() {
  return (
    <div className="codex-plate-loader" role="status" aria-live="polite">
      <div className="astrolabe-gear astrolabe-gear-fast" aria-hidden="true">
        <svg width="58" height="58" viewBox="0 0 64 64" fill="none">
          <circle cx="32" cy="32" r="26" stroke="currentColor" strokeWidth="2.4" strokeDasharray="4 3" />
          <circle cx="32" cy="32" r="18" stroke="currentColor" strokeWidth="2" />
          <circle cx="32" cy="32" r="7" stroke="currentColor" strokeWidth="2" fill="#F8F0DF" />
          <line x1="32" y1="2" x2="32" y2="62" stroke="currentColor" strokeWidth="1.8" />
          <line x1="2" y1="32" x2="62" y2="32" stroke="currentColor" strokeWidth="1.8" />
          <polygon points="32,8 36,28 56,32 36,36 32,56 28,36 8,32 28,28" fill="currentColor" opacity="0.25" />
        </svg>
      </div>
      <span className="codex-plate-loader-label">Consulting the Renaissance Archives...</span>
    </div>
  );
}

function DaVinciSketchFallbackPlate({ accentColor, softBg, categoryLabel, dateLabel, coords }) {
  return (
    <div
      className="codex-fallback-plate"
      style={{ backgroundColor: softBg || '#F8F0DF' }}
      aria-label={`Archival geometric illustration plate for ${categoryLabel}`}
    >
      <svg
        className="codex-fallback-svg"
        viewBox="0 0 400 240"
        preserveAspectRatio="xMidYMid slice"
        aria-hidden="true"
      >
        <defs>
          <pattern id="codexCrosshatch" width="12" height="12" patternUnits="userSpaceOnUse">
            <path d="M0 12 L12 0" stroke="#4A3728" strokeWidth="0.6" opacity="0.16" />
          </pattern>
        </defs>

        <rect width="400" height="240" fill="url(#codexCrosshatch)" />

        {/* Rhumb & drafting construction lines */}
        <g stroke="#4A3728" strokeWidth="0.9" opacity="0.32">
          <line x1="20" y1="120" x2="380" y2="120" />
          <line x1="200" y1="14" x2="200" y2="226" />
          <line x1="76" y1="20" x2="324" y2="220" strokeDasharray="4 4" />
          <line x1="324" y1="20" x2="76" y2="220" strokeDasharray="4 4" />
        </g>

        {/* Vitruvian square & outer circle */}
        <rect
          x="122"
          y="42"
          width="156"
          height="156"
          fill="none"
          stroke="#14110F"
          strokeWidth="1.5"
          opacity="0.48"
        />
        <circle
          cx="200"
          cy="116"
          r="84"
          fill={accentColor}
          fillOpacity="0.12"
          stroke="#14110F"
          strokeWidth="2"
        />
        <circle
          cx="200"
          cy="116"
          r="66"
          fill="none"
          stroke="#4A3728"
          strokeWidth="1.3"
          strokeDasharray="5 4"
        />
        <circle
          cx="200"
          cy="116"
          r="42"
          fill="#F8F0DF"
          fillOpacity="0.68"
          stroke={accentColor}
          strokeWidth="2.4"
        />

        {/* Astrolabe compass star */}
        <polygon
          points="200,38 212,104 278,116 212,128 200,194 188,128 122,116 188,104"
          fill={accentColor}
          fillOpacity="0.82"
          stroke="#14110F"
          strokeWidth="2.2"
          strokeLinejoin="round"
        />
        <polygon
          points="200,66 207,109 250,116 207,123 200,166 193,123 150,116 193,109"
          fill="#F2A900"
          stroke="#14110F"
          strokeWidth="1.8"
          strokeLinejoin="round"
        />
        <circle cx="200" cy="116" r="8" fill="#14110F" />
        <circle cx="200" cy="116" r="3.5" fill="#F8F0DF" />

        {/* Corner scale ticks */}
        <g stroke="#14110F" strokeWidth="1.4" opacity="0.55">
          <path d="M24 32 H62 M24 32 V58" fill="none" />
          <path d="M376 32 H338 M376 32 V58" fill="none" />
          <path d="M24 202 H62 M24 202 V176" fill="none" />
          <path d="M376 202 H338 M376 202 V176" fill="none" />
        </g>
      </svg>

      <div className="codex-fallback-label">
        <span>Codex Plate • {dateLabel}</span>
        <span>{coords || categoryLabel}</span>
      </div>
    </div>
  );
}

export default function CodexDrawer({
  event,
  selectedYear,
  onClose,
  onJumpToEventYear,
  relatedEvents,
  onSelectEvent,
}) {
  const [wikiState, setWikiState] = useState({
    forId: null,
    record: null,
  });
  const [imgErrorForId, setImgErrorForId] = useState(null);
  const [archiveOpen, setArchiveOpen] = useState(true);
  const bodyRef = useRef(null);

  const isOpen = Boolean(event);
  const eventId = event?.id || null;
  const eventWikiTitle = event?.wikiTitle || '';
  const eventTitle = event?.title || '';

  // Close drawer cleanly on Escape key
  useEffect(() => {
    if (!isOpen) return undefined;

    function handleKeyDown(e) {
      if (e.key === 'Escape') {
        onClose?.();
      }
    }

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onClose]);

  // Fetch Wikipedia archival summary & portrait asynchronously with race cancellation
  useEffect(() => {
    if (!eventId) {
      return undefined;
    }

    let cancelled = false;

    if (bodyRef.current) {
      bodyRef.current.scrollTop = 0;
    }

    fetchWikiArchivalData(eventWikiTitle, eventTitle)
      .then((record) => {
        if (!cancelled) {
          setWikiState({ forId: eventId, record });
        }
      })
      .catch(() => {
        if (!cancelled) {
          setWikiState({ forId: eventId, record: null });
        }
      });

    return () => {
      cancelled = true;
    };
  }, [eventId, eventWikiTitle, eventTitle]);

  const wikiLoading = Boolean(eventId && wikiState.forId !== eventId);
  const wikiData = eventId && wikiState.forId === eventId ? wikiState.record : null;
  const imgError = Boolean(eventId && imgErrorForId === eventId);

  const categoryMeta = event
    ? CATEGORY_MAP[event.category] || {
        id: event.category || 'culture',
        label: 'Historical Chronicle',
        shortLabel: 'History',
        color: '#8C6118',
        bgLight: '#F8F0DF',
        lucideIcon: 'Compass',
      }
    : null;

  const CategoryIcon = categoryMeta
    ? CATEGORY_ICONS[categoryMeta.lucideIcon] || Compass
    : Compass;

  const dateText = event ? event.dateDisplay || formatYearAD(event.year) : '';
  const coordsText = event ? formatCoordinates(event.lat, event.lng) : null;
  const significance = event
    ? Math.min(10, Math.max(1, Math.round(Number(event.significance) || 5)))
    : 5;

  const yearDiff = event ? selectedYear - event.year : 0;
  const isExactYear = event ? event.year === selectedYear : false;

  const summaryNormalized = (event?.summary || '').trim().toLowerCase();
  const extractTrimmed = (wikiData?.extract || '').trim();
  const hasExtraExtract =
    extractTrimmed.length > 0 &&
    extractTrimmed.toLowerCase() !== summaryNormalized &&
    !summaryNormalized.includes(extractTrimmed.toLowerCase());

  const externalWikiUrl = wikiData?.pageUrl || event?.wikiUrl || null;
  const showWikiImage = Boolean(!wikiLoading && wikiData?.thumbnailUrl && !imgError);

  const chapters = event
    ? [
        {
          roman: 'I',
          title: 'Historical Context & Spark',
          text: event.deepDive?.context,
        },
        {
          roman: 'II',
          title: 'What Unfolded',
          text: event.deepDive?.whatHappened,
        },
        {
          roman: 'III',
          title: 'World-Shaping Legacy',
          text: event.deepDive?.legacy,
        },
      ].filter((ch) => Boolean(ch.text))
    : [];

  return (
    <>
      <div
        className={`codex-drawer-backdrop ${isOpen ? 'is-open' : ''}`}
        onClick={() => onClose?.()}
        aria-hidden="true"
      />

      <aside
        className={`codex-drawer ${isOpen ? 'is-open' : ''}`}
        role="dialog"
        aria-modal="false"
        aria-hidden={!isOpen}
        aria-label={event ? `ChronoCodex Folio: ${event.title}` : 'ChronoCodex Event Folio'}
      >
        {/* Top Sticky Folio Masthead */}
        <header className="codex-drawer-masthead">
          <div className="codex-drawer-masthead-left">
            <div className="codex-drawer-issue-tag">
              <span>
                <ScrollText size={14} strokeWidth={2.5} aria-hidden="true" />
                CODEX FOLIO
              </span>
            </div>
            {event && (
              <span className="codex-drawer-folio-ref">
                Anno {formatYearAD(event.year)} • {categoryMeta?.shortLabel}
              </span>
            )}
          </div>

          <button
            type="button"
            className="comic-btn codex-drawer-close-btn"
            onClick={() => onClose?.()}
            aria-label="Close codex drawer"
            title="Close (Esc)"
          >
            <X size={18} strokeWidth={2.8} aria-hidden="true" />
          </button>
        </header>

        {/* Scrollable Folio Content */}
        {event && (
          <div ref={bodyRef} className="codex-drawer-body codex-scroll">
            {/* Hero Header */}
            <section className="codex-hero">
              <DaVinciCompassWatermark />

              <div className="codex-hero-stamps">
                <span
                  className="codex-category-stamp"
                  style={{
                    backgroundColor: categoryMeta.color,
                    color: getCategoryForeground(event.category),
                  }}
                >
                  <span className="codex-category-stamp-inner">
                    <CategoryIcon size={13} strokeWidth={2.6} aria-hidden="true" />
                    {categoryMeta.label}
                  </span>
                </span>

                <span className="codex-date-stamp">
                  <span>{dateText}</span>
                </span>
              </div>

              <h2 className="codex-hero-title">{event.title}</h2>

              <div className="codex-meta-row">
                <div className="codex-location-meta">
                  {event.locationName && (
                    <span className="codex-location-name">
                      <MapPin size={14} strokeWidth={2.5} aria-hidden="true" />
                      {event.locationName}
                    </span>
                  )}
                  {coordsText && <span className="codex-coords">{coordsText}</span>}
                </div>

                <div
                  className="codex-significance"
                  title={`Historical Significance: ${significance} out of 10`}
                  aria-label={`Significance ${significance} out of 10`}
                >
                  <Star size={12} strokeWidth={2.5} fill="#F2A900" aria-hidden="true" />
                  <span className="codex-significance-label">Sig.</span>
                  <div className="codex-significance-pips" aria-hidden="true">
                    {Array.from({ length: 10 }, (_, idx) => {
                      const filled = idx < significance;
                      return (
                        <span
                          key={idx}
                          className={`codex-sig-pip ${filled ? 'is-filled' : ''} ${
                            significance >= 9 ? 'is-high' : ''
                          }`}
                        />
                      );
                    })}
                  </div>
                  <span className="codex-significance-val">{significance}/10</span>
                </div>
              </div>
            </section>

            {/* Archival Illustration Frame */}
            <figure className="codex-plate-frame">
              <span className="codex-plate-corner codex-plate-corner--tl" aria-hidden="true" />
              <span className="codex-plate-corner codex-plate-corner--tr" aria-hidden="true" />
              <span className="codex-plate-corner codex-plate-corner--bl" aria-hidden="true" />
              <span className="codex-plate-corner codex-plate-corner--br" aria-hidden="true" />

              <div className="codex-plate-viewport">
                {wikiLoading ? (
                  <SpinningAstrolabeSkeleton />
                ) : showWikiImage ? (
                  <img
                    className="codex-plate-img"
                    src={wikiData.thumbnailUrl}
                    alt={wikiData.title || event.title}
                    loading="lazy"
                    onError={() => setImgErrorForId(eventId)}
                  />
                ) : (
                  <DaVinciSketchFallbackPlate
                    accentColor={categoryMeta.color}
                    softBg={categoryMeta.bgLight}
                    categoryLabel={categoryMeta.label}
                    dateLabel={dateText}
                    coords={coordsText}
                  />
                )}
              </div>

              <figcaption className="codex-plate-caption">
                <span className="codex-plate-caption-text">
                  {showWikiImage
                    ? wikiData.description || wikiData.title || event.title
                    : `Sketchbook Plate — ${event.locationName || categoryMeta.label}`}
                </span>
                <span className="codex-plate-source-tag">
                  {showWikiImage ? 'Archive Plate' : 'Codex Sketch'}
                </span>
              </figcaption>
            </figure>

            {/* Time-Warp Action Banner */}
            <section
              className={`codex-timewarp-banner ${isExactYear ? 'is-exact' : ''}`}
              aria-label="Chronological alignment"
            >
              <div className="codex-timewarp-status">
                <Clock size={16} strokeWidth={2.5} className="codex-timewarp-icon" aria-hidden="true" />
                <span>
                  {isExactYear
                    ? `Occurred in exact map year! (${formatYearAD(selectedYear)})`
                    : yearDiff > 0
                      ? `Occurred ${yearDiff} ${yearDiff === 1 ? 'year' : 'years'} before current map date (${formatYearAD(selectedYear)})`
                      : `Occurs ${Math.abs(yearDiff)} ${Math.abs(yearDiff) === 1 ? 'year' : 'years'} after current map date (${formatYearAD(selectedYear)})`}
                </span>
              </div>

              {!isExactYear && (
                <button
                  type="button"
                  className="codex-timewarp-btn"
                  onClick={() => onJumpToEventYear?.(event.year)}
                >
                  <span>
                    <Zap size={16} strokeWidth={2.8} fill="#14110F" aria-hidden="true" />
                    SET WORLD BORDERS TO {formatYearAD(event.year).toUpperCase()}
                  </span>
                </button>
              )}
            </section>

            {/* Lead Deck */}
            {event.summary && <p className="codex-lead-deck">{event.summary}</p>}

            {/* Multi-Section Historical Chronicle */}
            {chapters.length > 0 && (
              <div className="codex-chapters">
                {chapters.map((chapter) => (
                  <article key={chapter.roman} className="codex-chapter">
                    <header className="codex-chapter-header">
                      <span className="codex-chapter-roman">{chapter.roman}</span>
                      <h3 className="codex-chapter-title">{chapter.title}</h3>
                    </header>
                    <p className="codex-chapter-prose">{chapter.text}</p>
                  </article>
                ))}
              </div>
            )}

            {/* Archival Dispatch (Wikipedia Extended Extract) */}
            {hasExtraExtract ? (
              <section className="codex-archive-box" aria-label="From the Historical Archives">
                <button
                  type="button"
                  className="codex-archive-toggle"
                  aria-expanded={archiveOpen}
                  onClick={() => setArchiveOpen((prev) => !prev)}
                >
                  <span className="codex-archive-toggle-left">
                    <BookOpen size={15} strokeWidth={2.4} aria-hidden="true" />
                    From the Historical Archives
                  </span>
                  {archiveOpen ? (
                    <ChevronUp size={16} strokeWidth={2.5} aria-hidden="true" />
                  ) : (
                    <ChevronDown size={16} strokeWidth={2.5} aria-hidden="true" />
                  )}
                </button>

                {archiveOpen && (
                  <div className="codex-archive-content">
                    <p className="codex-archive-extract">{extractTrimmed}</p>
                    {externalWikiUrl && (
                      <a
                        className="comic-btn comic-btn-cobalt codex-archive-link"
                        href={externalWikiUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        Open Full Encyclopedia Entry
                        <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                      </a>
                    )}
                  </div>
                )}
              </section>
            ) : (
              externalWikiUrl && (
                <div className="codex-archive-link-wrap">
                  <a
                    className="comic-btn comic-btn-cobalt codex-archive-link"
                    href={externalWikiUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    Open Full Encyclopedia Entry
                    <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                  </a>
                </div>
              )
            )}

            {/* Contemporary Events Strip */}
            {Array.isArray(relatedEvents) && relatedEvents.length > 0 && (
              <section className="codex-related-section" aria-label="Contemporary Events">
                <h3 className="codex-related-heading">
                  <span>Contemporary Events in Window</span>
                  <span className="codex-related-count">{relatedEvents.length}</span>
                </h3>

                <div className="codex-related-grid">
                  {relatedEvents.slice(0, 4).map((rel) => {
                    const relCat = CATEGORY_MAP[rel.category];
                    return (
                      <button
                        key={rel.id}
                        type="button"
                        className="codex-related-card"
                        onClick={() => onSelectEvent?.(rel)}
                      >
                        <div className="codex-related-card-main">
                          <div className="codex-related-card-meta">
                            <span
                              className="codex-related-dot"
                              style={{ backgroundColor: relCat?.color || '#C8922A' }}
                              aria-hidden="true"
                            />
                            <span className="codex-related-year">
                              {rel.dateDisplay || formatYearAD(rel.year)}
                            </span>
                            {rel.locationName && (
                              <span className="codex-related-location">• {rel.locationName}</span>
                            )}
                          </div>
                          <span className="codex-related-title">{rel.title}</span>
                        </div>
                        <ArrowRight
                          size={16}
                          strokeWidth={2.6}
                          className="codex-related-arrow"
                          aria-hidden="true"
                        />
                      </button>
                    );
                  })}
                </div>
              </section>
            )}
          </div>
        )}
      </aside>
    </>
  );
}
