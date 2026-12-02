import { useEffect, useRef, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  Compass,
  Crown,
  ExternalLink,
  Layers,
  MapPin,
  Shield,
  X,
} from 'lucide-react';
import { CATEGORY_MAP, EMPIRE_PALETTE, formatYearAD } from '../utils/constants.js';
import { fetchPolityProfile, normalizePolityKey } from '../utils/polityCache.js';
import '../styles/polity-drawer.css';

function formatCoordinates(lat, lng) {
  if (
    typeof lat !== 'number' ||
    typeof lng !== 'number' ||
    !Number.isFinite(lat) ||
    !Number.isFinite(lng)
  ) {
    return null;
  }
  const latHemisphere = lat >= 0 ? 'N' : 'S';
  const lngHemisphere = lng >= 0 ? 'E' : 'W';
  return `${Math.abs(lat).toFixed(2)}° ${latHemisphere}, ${Math.abs(lng).toFixed(2)}° ${lngHemisphere}`;
}

function isLightTerritoryColor(colorIndex) {
  // Index 1 (#E8B130 Imperial Amber) pairs sharpest with ink-black text
  return colorIndex === 1;
}

function DaVinciCompassWatermark() {
  return (
    <svg
      className="polity-compass-watermark"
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
    <div className="polity-plate-loader" role="status" aria-live="polite">
      <div className="astrolabe-gear astrolabe-gear-fast" aria-hidden="true">
        <svg width="58" height="58" viewBox="0 0 64 64" fill="none">
          <circle cx="32" cy="32" r="26" stroke="currentColor" strokeWidth="2.4" strokeDasharray="4 3" />
          <circle cx="32" cy="32" r="18" stroke="currentColor" strokeWidth="2" />
          <circle cx="32" cy="32" r="7" stroke="currentColor" strokeWidth="2" fill="#F8F0DF" />
          <line x1="32" y1="2" x2="32" y2="62" stroke="currentColor" strokeWidth="1.8" />
          <line x1="2" y1="32" x2="62" y2="32" stroke="currentColor" strokeWidth="1.8" />
          <polygon
            points="32,8 36,28 56,32 36,36 32,56 28,36 8,32 28,28"
            fill="currentColor"
            opacity="0.25"
          />
        </svg>
      </div>
      <span className="polity-plate-loader-label">Consulting the Cartographic Archives...</span>
    </div>
  );
}

function DaVinciHeraldicShieldPlate({ territoryColor, polityName, eraLabel }) {
  return (
    <div
      className="polity-shield-plate"
      aria-label={`Da Vinci heraldic cartography shield plate for ${polityName}`}
    >
      <svg
        className="polity-shield-svg"
        viewBox="0 0 400 240"
        preserveAspectRatio="xMidYMid slice"
        aria-hidden="true"
      >
        <defs>
          <pattern id="polityCrosshatch" width="12" height="12" patternUnits="userSpaceOnUse">
            <path d="M0 12 L12 0" stroke="#4A3728" strokeWidth="0.6" opacity="0.16" />
          </pattern>
          <clipPath id="polityShieldClip">
            <path d="M142 38 H258 V118 C258 158 228 184 200 198 C172 184 142 158 142 118 Z" />
          </clipPath>
        </defs>

        <rect width="400" height="240" fill="url(#polityCrosshatch)" />

        {/* Renaissance rhumb & drafting construction lines */}
        <g stroke="#4A3728" strokeWidth="0.9" opacity="0.32">
          <line x1="16" y1="116" x2="384" y2="116" />
          <line x1="200" y1="10" x2="200" y2="228" />
          <line x1="68" y1="18" x2="332" y2="214" strokeDasharray="4 4" />
          <line x1="332" y1="18" x2="68" y2="214" strokeDasharray="4 4" />
        </g>

        {/* Astrolabe outer halo */}
        <circle
          cx="200"
          cy="116"
          r="90"
          fill={territoryColor}
          fillOpacity="0.12"
          stroke="#14110F"
          strokeWidth="1.6"
          strokeDasharray="5 4"
        />
        <circle
          cx="200"
          cy="116"
          r="72"
          fill="none"
          stroke="#4A3728"
          strokeWidth="1.2"
          opacity="0.6"
        />

        {/* Flanking Da Vinci compass calipers */}
        <path
          d="M112 72 Q90 116 112 162"
          fill="none"
          stroke="#4A3728"
          strokeWidth="1.6"
          strokeDasharray="3 3"
        />
        <path
          d="M288 72 Q310 116 288 162"
          fill="none"
          stroke="#4A3728"
          strokeWidth="1.6"
          strokeDasharray="3 3"
        />

        {/* Cel-Shaded Offset Drop Shadow for Heraldic Shield */}
        <path
          d="M146 42 H262 V122 C262 162 232 188 204 202 C176 188 146 162 146 122 Z"
          fill="#14110F"
          opacity="0.9"
        />

        {/* Quartered Heraldic Cartography Escutcheon */}
        <g clipPath="url(#polityShieldClip)">
          <rect x="142" y="38" width="116" height="160" fill="#F8F0DF" />
          <rect x="142" y="38" width="58" height="78" fill={territoryColor} />
          <rect x="200" y="116" width="58" height="82" fill={territoryColor} />
          <path
            d="M142 116 H258 M200 38 V198"
            stroke="#14110F"
            strokeWidth="2.4"
          />
        </g>

        {/* Bold 3px Cel-Shaded Shield Outline */}
        <path
          d="M142 38 H258 V118 C258 158 228 184 200 198 C172 184 142 158 142 118 Z"
          fill="none"
          stroke="#14110F"
          strokeWidth="3.2"
          strokeLinejoin="round"
        />

        {/* Central Brass Compass Rose Boss */}
        <circle
          cx="200"
          cy="116"
          r="24"
          fill="#F8F0DF"
          stroke="#14110F"
          strokeWidth="2.4"
        />
        <polygon
          points="200,94 205,111 222,116 205,121 200,138 195,121 178,116 195,111"
          fill="#F2A900"
          stroke="#14110F"
          strokeWidth="1.8"
          strokeLinejoin="round"
        />
        <circle cx="200" cy="116" r="4" fill="#14110F" />

        {/* Corner scale brackets */}
        <g stroke="#14110F" strokeWidth="1.5" opacity="0.58">
          <path d="M22 28 H56 M22 28 V54" fill="none" />
          <path d="M378 28 H344 M378 28 V54" fill="none" />
          <path d="M22 204 H56 M22 204 V178" fill="none" />
          <path d="M378 204 H344 M378 204 V178" fill="none" />
        </g>
      </svg>

      <div className="polity-shield-label">
        <span className="polity-shield-label-name">{polityName}</span>
        <span className="polity-shield-label-era">{eraLabel}</span>
      </div>
    </div>
  );
}

export default function PolityDrawer({
  polity,
  selectedYear,
  snapshotYear,
  nearbyEvents,
  onClose,
  onSelectEvent,
}) {
  const [loadedState, setLoadedState] = useState({
    forKey: null,
    profile: null,
    wikiData: null,
  });
  const [imgErrorForKey, setImgErrorForKey] = useState(null);
  const bodyRef = useRef(null);

  const isOpen = Boolean(polity);
  const polityName = polity?.name || '';
  const politySubjecto = polity?.subjecto || '';
  const requestKey = polity
    ? `${polityName}::${politySubjecto}::${snapshotYear ?? ''}`
    : null;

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

  // Fetch curated profile & Wikipedia archival context with race cancellation
  useEffect(() => {
    if (!polity || !requestKey) {
      return undefined;
    }

    let cancelled = false;

    if (bodyRef.current) {
      bodyRef.current.scrollTop = 0;
    }

    fetchPolityProfile(polityName, politySubjecto, selectedYear)
      .then((result) => {
        if (!cancelled) {
          setLoadedState({
            forKey: requestKey,
            profile: result?.profile || null,
            wikiData: result?.wikiData || null,
          });
        }
      })
      .catch(() => {
        if (!cancelled) {
          setLoadedState({
            forKey: requestKey,
            profile: null,
            wikiData: null,
          });
        }
      });

    return () => {
      cancelled = true;
    };
  }, [polity, polityName, politySubjecto, requestKey, selectedYear]);

  const isLoading = Boolean(requestKey && loadedState.forKey !== requestKey);
  const profile = requestKey && loadedState.forKey === requestKey ? loadedState.profile : null;
  const wikiData = requestKey && loadedState.forKey === requestKey ? loadedState.wikiData : null;
  const imgError = Boolean(requestKey && imgErrorForKey === requestKey);

  const safeColorIndex = Math.abs(Math.floor(Number(polity?.colorIndex) || 0)) % EMPIRE_PALETTE.length;
  const territoryColor = EMPIRE_PALETTE[safeColorIndex];
  const bannerFgClass = isLightTerritoryColor(safeColorIndex) ? 'is-dark-fg' : 'is-light-fg';

  const displayName = profile?.displayName || polityName;
  const showMapAlias =
    Boolean(profile?.displayName) &&
    normalizePolityKey(profile.displayName) !== normalizePolityKey(polityName);

  const showSubjecto =
    Boolean(politySubjecto) &&
    normalizePolityKey(politySubjecto) !== normalizePolityKey(polityName);

  const modernName = typeof polity?.modernName === 'string' ? polity.modernName.trim() : '';
  const coordsText = polity ? formatCoordinates(polity.lat, polity.lng) : null;
  const effectiveSnapshotYear = snapshotYear || selectedYear;
  const eraDisplay = formatYearAD(selectedYear);
  const snapshotDisplay = formatYearAD(effectiveSnapshotYear);

  const showWikiImage = Boolean(!isLoading && wikiData?.thumbnailUrl && !imgError);
  const wikiSearchUrl = polityName
    ? `https://en.wikipedia.org/w/index.php?search=${encodeURIComponent(polityName)}`
    : null;
  const articleUrl = wikiData?.pageUrl || wikiSearchUrl;

  const profileChapters = profile
    ? [
        {
          roman: 'I',
          title: 'People, Origins & Homeland',
          text: profile.overview,
        },
        {
          roman: 'II',
          title: 'Culture, Beliefs & Daily Life',
          text: profile.cultureAndSociety,
        },
        {
          roman: 'III',
          title: 'Society, Trade & Governance',
          text: profile.economyAndGovernance,
        },
      ].filter((ch) => typeof ch.text === 'string' && ch.text.trim().length > 0)
    : [];

  const wikiExtract = typeof wikiData?.extract === 'string' ? wikiData.extract.trim() : '';
  const wikiDesc = typeof wikiData?.description === 'string' ? wikiData.description.trim() : '';
  const nearbyList = Array.isArray(nearbyEvents) ? nearbyEvents.slice(0, 4) : [];

  return (
    <>
      <div
        className={`polity-drawer-backdrop ${isOpen ? 'is-open' : ''}`}
        onClick={() => onClose?.()}
        aria-hidden="true"
      />

      <aside
        className={`polity-drawer ${isOpen ? 'is-open' : ''}`}
        role="dialog"
        aria-modal="false"
        aria-hidden={!isOpen}
        aria-label={polity ? `Realm & Culture Folio: ${displayName}` : 'Realm & Culture Folio'}
      >
        {/* Top Sticky Folio Masthead */}
        <header className="polity-drawer-masthead">
          <div className="polity-drawer-masthead-left">
            <div className="polity-drawer-issue-tag">
              <span>
                <Shield size={14} strokeWidth={2.5} aria-hidden="true" />
                REALM &amp; CULTURE FOLIO
              </span>
            </div>
            {polity && (
              <span className="polity-drawer-era-stamp" title={`Active map year: ${eraDisplay}`}>
                <span>{eraDisplay}</span>
              </span>
            )}
          </div>

          <button
            type="button"
            className="comic-btn polity-drawer-close-btn"
            onClick={() => onClose?.()}
            aria-label="Close realm & culture drawer"
            title="Close (Esc)"
          >
            <X size={18} strokeWidth={2.8} aria-hidden="true" />
          </button>
        </header>

        {/* Scrollable Folio Content */}
        {polity && (
          <div ref={bodyRef} className="polity-drawer-body codex-scroll">
            {/* Hero Territory Crest & Swatch Banner */}
            <section className="polity-hero">
              <DaVinciCompassWatermark />

              <div
                className="polity-swatch-banner"
                style={{ backgroundColor: territoryColor }}
              >
                <div className="polity-swatch-banner-top">
                  <span className="polity-crest-medallion" aria-hidden="true">
                    <Crown size={20} strokeWidth={2.4} />
                  </span>
                  <div className="polity-swatch-titles">
                    <h2 className={`polity-hero-title ${bannerFgClass}`}>{displayName}</h2>
                    {showMapAlias && (
                      <div className={`polity-map-alias-note ${bannerFgClass}`}>
                        Atlas border label: {polityName}
                      </div>
                    )}
                  </div>
                </div>

                {(showSubjecto || modernName) && (
                  <div className="polity-banner-pills">
                    {showSubjecto && (
                      <span className="polity-subjecto-badge">
                        <Shield size={12} strokeWidth={2.5} aria-hidden="true" />
                        Vassal / Realm of: {politySubjecto}
                      </span>
                    )}
                    {modernName && (
                      <span className="polity-xray-pill">
                        <Layers size={12} strokeWidth={2.4} aria-hidden="true" />
                        Modern X-Ray: {modernName}
                      </span>
                    )}
                  </div>
                )}
              </div>

              <div className="polity-meta-row">
                <span className="polity-snapshot-ref">
                  <MapPin size={13} strokeWidth={2.4} aria-hidden="true" />
                  Recorded in {snapshotDisplay} World Atlas
                </span>
                {coordsText && <span className="polity-coords">{coordsText}</span>}
              </div>
            </section>

            {/* Archival Illustration Plate */}
            <figure className="polity-plate-frame">
              <span className="polity-plate-corner polity-plate-corner--tl" aria-hidden="true" />
              <span className="polity-plate-corner polity-plate-corner--tr" aria-hidden="true" />
              <span className="polity-plate-corner polity-plate-corner--bl" aria-hidden="true" />
              <span className="polity-plate-corner polity-plate-corner--br" aria-hidden="true" />

              <div className="polity-plate-viewport">
                {isLoading ? (
                  <SpinningAstrolabeSkeleton />
                ) : showWikiImage ? (
                  <img
                    className="polity-plate-img"
                    src={wikiData.thumbnailUrl}
                    alt={wikiData.title || displayName}
                    loading="lazy"
                    onError={() => setImgErrorForKey(requestKey)}
                  />
                ) : (
                  <DaVinciHeraldicShieldPlate
                    territoryColor={territoryColor}
                    polityName={displayName}
                    eraLabel={`${snapshotDisplay} Atlas`}
                  />
                )}
              </div>

              <figcaption className="polity-plate-caption">
                <span className="polity-plate-caption-text">
                  {showWikiImage
                    ? wikiDesc || wikiData.title || displayName
                    : `Heraldic Cartography Plate — ${displayName}`}
                </span>
                <span className="polity-plate-source-tag">
                  {showWikiImage ? 'Archive Plate' : 'Heraldic Shield'}
                </span>
              </figcaption>
            </figure>

            {/* People & Culture Background Content */}
            {profileChapters.length > 0 ? (
              <>
                <div className="polity-chapters">
                  {profileChapters.map((chapter) => (
                    <article key={chapter.roman} className="polity-chapter">
                      <header className="polity-chapter-header">
                        <span className="polity-chapter-roman">{chapter.roman}</span>
                        <h3 className="polity-chapter-title">{chapter.title}</h3>
                      </header>
                      <p className="polity-chapter-prose">{chapter.text}</p>
                    </article>
                  ))}
                </div>

                {wikiExtract ? (
                  <section className="polity-archive-box" aria-label="From the Historical Archives">
                    <div className="polity-archive-header">
                      <span className="polity-archive-header-title">
                        <BookOpen size={15} strokeWidth={2.4} aria-hidden="true" />
                        From the Historical Archives
                      </span>
                    </div>
                    <div className="polity-archive-content">
                      <p className="polity-archive-extract">{wikiExtract}</p>
                      {articleUrl && (
                        <a
                          className="comic-btn comic-btn-cobalt polity-archive-link"
                          href={articleUrl}
                          target="_blank"
                          rel="noopener noreferrer"
                        >
                          Read Full Encyclopedia Article
                          <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                        </a>
                      )}
                    </div>
                  </section>
                ) : (
                  articleUrl && (
                    <div className="polity-archive-link-wrap">
                      <a
                        className="comic-btn comic-btn-cobalt polity-archive-link"
                        href={articleUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        Read Full Encyclopedia Article
                        <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                      </a>
                    </div>
                  )
                )}
              </>
            ) : wikiExtract ? (
              <>
                {wikiDesc && <p className="polity-lead-subtitle">{wikiDesc}</p>}

                <div className="polity-chapters">
                  <article className="polity-chapter">
                    <header className="polity-chapter-header">
                      <span className="polity-chapter-roman">I</span>
                      <h3 className="polity-chapter-title">Historical &amp; Cultural Background</h3>
                    </header>
                    <p className="polity-chapter-prose">{wikiExtract}</p>
                  </article>
                </div>

                {articleUrl && (
                  <div className="polity-archive-link-wrap">
                    <a
                      className="comic-btn comic-btn-cobalt polity-archive-link"
                      href={articleUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      Read Full Encyclopedia Article
                      <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                    </a>
                  </div>
                )}
              </>
            ) : isLoading ? (
              <div className="polity-loading-note" role="status">
                <Compass size={16} strokeWidth={2.4} aria-hidden="true" />
                <span>Inscribing cultural chronicles for {displayName}...</span>
              </div>
            ) : (
              <section className="polity-fallback-note" aria-label="Cartographic Era Note">
                <h3 className="polity-fallback-note-title">
                  <Compass size={15} strokeWidth={2.4} aria-hidden="true" />
                  Cartographic Era Note ({snapshotDisplay})
                </h3>
                <p className="polity-fallback-note-text">
                  <strong>{displayName}</strong> is charted in the {snapshotDisplay} world atlas
                  {showSubjecto ? ` as part of the realm of ${politySubjecto}` : ''}
                  {modernName ? `, spanning lands corresponding today to ${modernName}` : ''}.
                  Live archival encyclopedia excerpts are unavailable offline or unlisted under this
                  historical border name.
                </p>
                {wikiSearchUrl && (
                  <a
                    className="comic-btn comic-btn-cobalt polity-archive-link"
                    href={wikiSearchUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    Search Wikipedia for &ldquo;{polityName}&rdquo;
                    <ExternalLink size={14} strokeWidth={2.5} aria-hidden="true" />
                  </a>
                )}
              </section>
            )}

            {/* Nearby Events in Current Window */}
            {nearbyList.length > 0 && (
              <section className="polity-nearby-section" aria-label="Nearby Events in Current Window">
                <h3 className="polity-nearby-heading">
                  <span>Nearby Events in Window</span>
                  <span className="polity-nearby-count">{nearbyList.length}</span>
                </h3>

                <div className="polity-nearby-grid">
                  {nearbyList.map((evt) => {
                    const evtCat = CATEGORY_MAP[evt.category];
                    return (
                      <button
                        key={evt.id}
                        type="button"
                        className="polity-nearby-card"
                        onClick={() => onSelectEvent?.(evt)}
                      >
                        <div className="polity-nearby-card-main">
                          <div className="polity-nearby-card-meta">
                            <span
                              className="polity-nearby-dot"
                              style={{ backgroundColor: evtCat?.color || '#C8922A' }}
                              aria-hidden="true"
                            />
                            <span className="polity-nearby-year">
                              {evt.dateDisplay || formatYearAD(evt.year)}
                            </span>
                            {evt.locationName && (
                              <span className="polity-nearby-location">• {evt.locationName}</span>
                            )}
                          </div>
                          <span className="polity-nearby-title">{evt.title}</span>
                        </div>
                        <ArrowRight
                          size={16}
                          strokeWidth={2.6}
                          className="polity-nearby-arrow"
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
