import { useState } from 'react';
import {
  Swords,
  Crown,
  FlaskConical,
  Palette,
  Compass,
  Flame,
  Search,
  X,
  Zap,
  Filter,
  Eye,
  Mountain,
  Satellite,
  ScrollText,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import { CATEGORIES, formatYearAD } from '../utils/constants.js';
import '../styles/controls.css';

const CATEGORY_ICONS = {
  Swords,
  Crown,
  FlaskConical,
  Palette,
  Compass,
  Flame,
};

function AstrolabeEmblem() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 32 32"
      fill="none"
      aria-hidden="true"
      className="astrolabe-gear"
    >
      <circle
        cx="16"
        cy="16"
        r="12"
        stroke="currentColor"
        strokeWidth="2"
        strokeDasharray="3 2"
      />
      <circle cx="16" cy="16" r="7" stroke="#14110F" strokeWidth="1.75" />
      <path
        d="M16 2v5M16 25v5M2 16h5M25 16h5M6.1 6.1l3.5 3.5M22.4 22.4l3.5 3.5M25.9 6.1l-3.5 3.5M9.6 22.4l-3.5 3.5"
        stroke="#14110F"
        strokeWidth="1.75"
        strokeLinecap="round"
      />
      <circle cx="16" cy="16" r="2.2" fill="#D92B2B" stroke="#14110F" strokeWidth="1.2" />
    </svg>
  );
}

export default function TopHud({
  selectedYear,
  activeSnapshot,
  visibleEventsCount,
  selectedCategories,
  onToggleCategory,
  onSelectAllCategories,
  searchQuery,
  onSearchChange,
  onSurpriseMe,
  isXrayActive,
  onToggleXray,
  atlasMode = 'parchment',
  onCycleAtlasMode,
  isLedgerOpen,
  onToggleLedger,
}) {
  const [mobileFiltersOpen, setMobileFiltersOpen] = useState(false);

  const activeCount =
    selectedCategories instanceof Set
      ? selectedCategories.size
      : Array.isArray(selectedCategories)
        ? selectedCategories.length
        : CATEGORIES.length;

  const isCategoryActive = (categoryId) => {
    if (selectedCategories instanceof Set) {
      return selectedCategories.has(categoryId);
    }
    if (Array.isArray(selectedCategories)) {
      return selectedCategories.includes(categoryId);
    }
    return true;
  };

  const allSelected = activeCount === CATEGORIES.length;
  const snapshotLabel = activeSnapshot?.label || formatYearAD(selectedYear);
  const eraLabel = activeSnapshot?.era || 'World Chronicle';

  return (
    <header className="top-hud" aria-label="ChronoCodex Heads-Up Display">
      {/* Left Crest: CHRONOCODEX Nameplate & Active Era */}
      <div className="top-hud__crest">
        <div className="top-hud__brand-row">
          <div className="top-hud__nameplate">
            <div className="top-hud__nameplate-inner">
              <span className="top-hud__astrolabe-badge" title="ChronoCodex Astrolabe">
                <AstrolabeEmblem />
              </span>
              <h1 className="top-hud__title">CHRONOCODEX</h1>
            </div>
          </div>

          <span className="top-hud__count-pill" title="Events visible in current 100-year window">
            {visibleEventsCount} {visibleEventsCount === 1 ? 'EVENT' : 'EVENTS'}
          </span>
        </div>

        <div className="top-hud__era-card">
          <span className="top-hud__era-tag">{eraLabel}</span>
          <span className="top-hud__snapshot-label">{snapshotLabel}</span>
        </div>
      </div>

      {/* Center: Category Filter Chips + Mobile Era Ledger Button */}
      <div className="top-hud__filters-wrap">
        <div className="top-hud__mobile-bar">
          <button
            type="button"
            className="comic-btn comic-btn-sm top-hud__mobile-filter-toggle"
            onClick={() => setMobileFiltersOpen((prev) => !prev)}
            aria-expanded={mobileFiltersOpen}
            aria-controls="chronocodex-category-filters"
          >
            <Filter size={13} aria-hidden="true" />
            <span>
              Filters ({activeCount}/{CATEGORIES.length})
            </span>
            {mobileFiltersOpen ? (
              <ChevronUp size={13} aria-hidden="true" />
            ) : (
              <ChevronDown size={13} aria-hidden="true" />
            )}
          </button>

          {onCycleAtlasMode && (
            <button
              type="button"
              id="chronocodex-terrain-toggle-mobile"
              className={`comic-btn comic-btn-sm top-hud__atlas-btn is-mode-${atlasMode}`}
              onClick={onCycleAtlasMode}
              title="Cycle map underlay: Parchment → Terrain & Rivers → Satellite"
              aria-label={`Map underlay mode: ${atlasMode}. Tap to switch.`}
            >
              {atlasMode === 'satellite' ? (
                <Satellite size={13} strokeWidth={2.4} aria-hidden="true" />
              ) : (
                <Mountain size={13} strokeWidth={2.4} aria-hidden="true" />
              )}
              <span>
                {atlasMode === 'terrain'
                  ? 'TERRAIN'
                  : atlasMode === 'satellite'
                    ? 'SAT'
                    : 'MAP'}
              </span>
            </button>
          )}

          {onToggleXray && (
            <button
              type="button"
              id="chronocodex-xray-toggle-mobile"
              className={`comic-btn comic-btn-sm top-hud__xray-btn ${isXrayActive ? 'is-on' : ''}`}
              onClick={onToggleXray}
              aria-pressed={Boolean(isXrayActive)}
              title="Overlay modern country borders & major cities"
            >
              <Eye size={13} strokeWidth={2.5} aria-hidden="true" />
              <span>X-RAY</span>
            </button>
          )}

          {onToggleLedger && (
            <button
              type="button"
              id="chronicle-ledger-toggle-mobile"
              className={`comic-btn comic-btn-sm top-hud__ledger-btn ${isLedgerOpen ? 'is-open' : ''}`}
              onClick={onToggleLedger}
              aria-expanded={Boolean(isLedgerOpen)}
              title="Browse chronological list of events in the current window"
            >
              <ScrollText size={13} strokeWidth={2.4} aria-hidden="true" />
              <span>LEDGER</span>
              <span className="top-hud__ledger-count">{visibleEventsCount}</span>
            </button>
          )}
        </div>

        <nav
          id="chronocodex-category-filters"
          className={`top-hud__filters ${mobileFiltersOpen ? 'is-open' : ''}`}
          aria-label="Event category filters"
        >
          {CATEGORIES.map((category) => {
            const active = isCategoryActive(category.id);
            const IconComponent = CATEGORY_ICONS[category.lucideIcon] || Compass;

            return (
              <button
                key={category.id}
                type="button"
                data-category={category.id}
                aria-pressed={active}
                title={category.label}
                className={`filter-chip ${active ? 'is-active' : 'is-inactive'}`}
                style={{ '--chip-color': category.color }}
                onClick={() => onToggleCategory(category.id)}
              >
                <IconComponent size={13} strokeWidth={2.4} aria-hidden="true" />
                <span>{category.shortLabel}</span>
              </button>
            );
          })}

          {!allSelected && (
            <button
              type="button"
              className="filter-chip filter-chip--all"
              onClick={onSelectAllCategories}
              title="Enable all 6 historical categories"
            >
              ALL
            </button>
          )}
        </nav>
      </div>

      {/* Right: Search, Terrain/Satellite Underlay, Modern X-Ray, Desktop Era Ledger & Time Roulette */}
      <div className="top-hud__actions">
        <div className="top-hud__search-box">
          <Search
            size={15}
            strokeWidth={2.4}
            className="top-hud__search-icon"
            aria-hidden="true"
          />
          <input
            id="chronocodex-search"
            type="text"
            className="comic-input top-hud__search-input"
            value={searchQuery}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Search battles, empires, inventions..."
            aria-label="Search historical events"
          />
          {searchQuery && (
            <button
              type="button"
              className="top-hud__search-clear"
              onClick={() => onSearchChange('')}
              aria-label="Clear search query"
              title="Clear search"
            >
              <X size={13} strokeWidth={2.6} aria-hidden="true" />
            </button>
          )}
        </div>

        {onCycleAtlasMode && (
          <button
            type="button"
            id="chronocodex-terrain-toggle"
            className={`comic-btn top-hud__atlas-btn top-hud__atlas-desktop is-mode-${atlasMode}`}
            onClick={onCycleAtlasMode}
            title="Cycle geographic underlay: Parchment → Terrain & Rivers → Satellite (Shortcut: T)"
          >
            {atlasMode === 'satellite' ? (
              <Satellite size={15} strokeWidth={2.4} aria-hidden="true" />
            ) : (
              <Mountain size={15} strokeWidth={2.4} aria-hidden="true" />
            )}
            <span>
              {atlasMode === 'terrain'
                ? 'TERRAIN'
                : atlasMode === 'satellite'
                  ? 'SATELLITE'
                  : 'TERRAIN'}
            </span>
          </button>
        )}

        {onToggleXray && (
          <button
            type="button"
            id="chronocodex-xray-toggle"
            className={`comic-btn top-hud__xray-btn top-hud__xray-desktop ${isXrayActive ? 'is-on' : ''}`}
            onClick={onToggleXray}
            aria-pressed={Boolean(isXrayActive)}
            title="Overlay modern world borders & major cities (Shortcut: X)"
          >
            <Eye size={15} strokeWidth={2.5} aria-hidden="true" />
            <span>X-RAY</span>
          </button>
        )}

        {onToggleLedger && (
          <button
            type="button"
            id="chronicle-ledger-toggle"
            className={`comic-btn top-hud__ledger-btn top-hud__ledger-desktop ${isLedgerOpen ? 'is-open' : ''}`}
            onClick={onToggleLedger}
            aria-expanded={Boolean(isLedgerOpen)}
            title="Browse chronological list of events in the current 100-year window"
          >
            <ScrollText size={15} strokeWidth={2.4} aria-hidden="true" />
            <span>ERA LEDGER</span>
            <span className="top-hud__ledger-count">{visibleEventsCount}</span>
          </button>
        )}

        <button
          type="button"
          className="comic-btn top-hud__roulette-btn"
          onClick={onSurpriseMe}
          title="Jump to a dramatic milestone in world history"
        >
          <Zap size={15} className="top-hud__roulette-icon" aria-hidden="true" />
          <span>TIME ROULETTE</span>
        </button>
      </div>
    </header>
  );
}
