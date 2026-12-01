import { useState } from 'react';
import {
  Play,
  Pause,
  ChevronLeft,
  ChevronRight,
  ChevronsLeft,
  ChevronsRight,
} from 'lucide-react';
import {
  MIN_YEAR,
  MAX_YEAR,
  ERA_PRESETS,
  clampYear,
  getEventWindow,
} from '../utils/constants.js';
import '../styles/controls.css';

const RULER_TICKS = [1, 250, 500, 750, 1000, 1250, 1500, 1750, 2026];

function BrassGearSvg({ teeth = 12, angle = 0, className = '' }) {
  const cx = 24;
  const cy = 24;
  const outerR = 20;
  const innerR = 15;
  const points = [];

  for (let i = 0; i < teeth * 2; i += 1) {
    const r = i % 2 === 0 ? outerR : innerR;
    const theta = (i * Math.PI) / teeth;
    const x = (cx + r * Math.cos(theta)).toFixed(2);
    const y = (cy + r * Math.sin(theta)).toFixed(2);
    points.push(`${x},${y}`);
  }

  return (
    <svg
      viewBox="0 0 48 48"
      aria-hidden="true"
      className={className}
      style={{ transform: `rotate(${angle}deg)` }}
    >
      <polygon
        points={points.join(' ')}
        fill="#E8B130"
        stroke="#14110F"
        strokeWidth="2.4"
        strokeLinejoin="round"
      />
      <circle
        cx="24"
        cy="24"
        r="10"
        fill="#F8F0DF"
        stroke="#14110F"
        strokeWidth="2"
      />
      <path
        d="M24 14v20M14 24h20"
        stroke="#4A3728"
        strokeWidth="1.8"
        strokeLinecap="round"
      />
      <circle
        cx="24"
        cy="24"
        r="4"
        fill="#D92B2B"
        stroke="#14110F"
        strokeWidth="1.8"
      />
    </svg>
  );
}

function toTimelinePercent(year) {
  return ((year - MIN_YEAR) / (MAX_YEAR - MIN_YEAR)) * 100;
}

export default function TimeMachineBar({
  selectedYear,
  onYearChange,
  isPlaying,
  onTogglePlay,
  windowEventsCount,
}) {
  const safeYear = clampYear(selectedYear);
  const { startYear, endYear } = getEventWindow(safeYear);
  const [isEditingYear, setIsEditingYear] = useState(false);
  const [draftYear, setDraftYear] = useState(String(safeYear));

  const displayedYearValue = isEditingYear ? draftYear : String(safeYear);

  const commitDraftYear = () => {
    setIsEditingYear(false);
    const digitsOnly = draftYear.replace(/[^\d-]/g, '');
    if (!digitsOnly) {
      setDraftYear(String(safeYear));
      return;
    }
    const nextYear = clampYear(Number(digitsOnly));
    setDraftYear(String(nextYear));
    if (nextYear !== safeYear) {
      onYearChange(nextYear);
    }
  };

  const handleYearFocus = () => {
    setDraftYear(String(safeYear));
    setIsEditingYear(true);
  };

  const handleYearKeyDown = (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      commitDraftYear();
      e.currentTarget.blur();
    } else if (e.key === 'Escape') {
      setDraftYear(String(safeYear));
      setIsEditingYear(false);
      e.currentTarget.blur();
    }
  };

  const stepYear = (delta) => {
    onYearChange(clampYear(safeYear + delta));
  };

  const ribbonStartPct = toTimelinePercent(startYear);
  const ribbonEndPct = toTimelinePercent(endYear);
  const ribbonWidthPct = Math.max(0.6, ribbonEndPct - ribbonStartPct);

  // Mechanical Da Vinci gear angles coupled directly to the selected year
  const primaryGearAngle = ((safeYear - 1) * 1.8) % 360;
  const secondaryGearAngle = (-(safeYear - 1) * 2.7) % 360;

  // Highlight closest preset (within 20 years) or exact match
  let activePresetYear = null;
  let minPresetDiff = Infinity;
  for (let i = 0; i < ERA_PRESETS.length; i += 1) {
    const diff = Math.abs(ERA_PRESETS[i].year - safeYear);
    if (diff <= 20 && diff < minPresetDiff) {
      minPresetDiff = diff;
      activePresetYear = ERA_PRESETS[i].year;
    }
  }

  return (
    <section
      className="time-machine"
      aria-label="ChronoCodex Time Machine Controls"
    >
      <div className="time-machine__deck">
        {/* Top Row: Mechanical Brass Gears, Exact Year Input, Transport, Window Callout */}
        <div className="time-machine__top-row">
          <div className="time-machine__dial-group">
            <div className="time-machine__gear-cluster" aria-hidden="true">
              <BrassGearSvg
                teeth={12}
                angle={primaryGearAngle}
                className="time-machine__gear-primary"
              />
              <BrassGearSvg
                teeth={8}
                angle={secondaryGearAngle}
                className="time-machine__gear-secondary"
              />
            </div>

            <div className="time-machine__year-box" title="Click to type any year from 1 to 2026">
              <div className="time-machine__year-box-inner">
                <input
                  type="text"
                  inputMode="numeric"
                  className="time-machine__year-input"
                  value={displayedYearValue}
                  onFocus={handleYearFocus}
                  onChange={(e) => setDraftYear(e.target.value)}
                  onBlur={commitDraftYear}
                  onKeyDown={handleYearKeyDown}
                  aria-label="Target Year AD"
                />
                <span className="time-machine__year-suffix">AD</span>
              </div>
            </div>

            <div className="time-machine__transport" role="group" aria-label="Year stepping controls">
              <button
                type="button"
                data-step="100"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(-100)}
                disabled={safeYear <= MIN_YEAR}
                title="Jump back 100 years"
              >
                <ChevronsLeft size={13} aria-hidden="true" />
                <span>-100y</span>
              </button>
              <button
                type="button"
                data-step="10"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(-10)}
                disabled={safeYear <= MIN_YEAR}
                title="Step back 10 years"
              >
                -10y
              </button>
              <button
                type="button"
                data-step="1"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(-1)}
                disabled={safeYear <= MIN_YEAR}
                title="Step back 1 year"
                aria-label="Back 1 year"
              >
                <ChevronLeft size={13} aria-hidden="true" />
                <span>-1y</span>
              </button>

              <button
                type="button"
                className={`comic-btn comic-btn-sm time-machine__play-btn ${
                  isPlaying ? 'comic-btn-primary is-active' : 'comic-btn-gold'
                }`}
                onClick={onTogglePlay}
                aria-pressed={isPlaying}
                title={isPlaying ? 'Pause historical time-lapse' : 'Play historical time-lapse'}
              >
                {isPlaying ? (
                  <>
                    <Pause size={13} fill="currentColor" aria-hidden="true" />
                    <span>PAUSE</span>
                  </>
                ) : (
                  <>
                    <Play size={13} fill="currentColor" aria-hidden="true" />
                    <span>PLAY</span>
                  </>
                )}
              </button>

              <button
                type="button"
                data-step="1"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(1)}
                disabled={safeYear >= MAX_YEAR}
                title="Step forward 1 year"
                aria-label="Forward 1 year"
              >
                <span>+1y</span>
                <ChevronRight size={13} aria-hidden="true" />
              </button>
              <button
                type="button"
                data-step="10"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(10)}
                disabled={safeYear >= MAX_YEAR}
                title="Step forward 10 years"
              >
                +10y
              </button>
              <button
                type="button"
                data-step="100"
                className="comic-btn comic-btn-sm time-machine__step-btn"
                onClick={() => stepYear(100)}
                disabled={safeYear >= MAX_YEAR}
                title="Jump forward 100 years"
              >
                <span>+100y</span>
                <ChevronsRight size={13} aria-hidden="true" />
              </button>
            </div>
          </div>

          <div className="time-machine__window-callout" aria-live="polite">
            <span className="time-machine__window-callout-inner">
              ACTIVE WINDOW: <strong>{startYear} AD – {endYear} AD</strong> •{' '}
              <strong>{windowEventsCount}</strong> EVENTS
            </span>
          </div>
        </div>

        {/* Interactive Scrubber with 100-Year Leading Window Ribbon & Da Vinci Ruler */}
        <div className="time-machine__scrubber-area">
          <div className="time-machine__track-rail">
            <div className="time-machine__track-notches" aria-hidden="true" />
            <div
              className="time-machine__window-ribbon"
              style={{
                left: `${ribbonStartPct}%`,
                width: `${ribbonWidthPct}%`,
              }}
              aria-hidden="true"
            />
          </div>

          <input
            type="range"
            min={MIN_YEAR}
            max={MAX_YEAR}
            step={1}
            value={safeYear}
            onChange={(e) => onYearChange(clampYear(Number(e.target.value)))}
            className="time-machine__range"
            aria-label="Scrub world history timeline from 1 AD to 2026 AD"
          />

          <div className="time-machine__ruler" aria-hidden="true">
            {RULER_TICKS.map((tickYear) => {
              const pct = toTimelinePercent(tickYear);
              const edgeClass =
                tickYear === MIN_YEAR
                  ? 'is-start'
                  : tickYear === MAX_YEAR
                    ? 'is-end'
                    : '';
              const label =
                tickYear === MIN_YEAR || tickYear === MAX_YEAR
                  ? `${tickYear} AD`
                  : String(tickYear);

              return (
                <span
                  key={tickYear}
                  className={`time-machine__tick ${edgeClass}`}
                  style={{ left: `${pct}%` }}
                >
                  {label}
                </span>
              );
            })}
          </div>
        </div>

        {/* Era Quick-Jump Stamps */}
        <div className="time-machine__presets" role="group" aria-label="Era quick-jump presets">
          <span className="time-machine__presets-label">ERA JUMPS:</span>
          {ERA_PRESETS.map((preset) => {
            const isActive = preset.year === activePresetYear;
            return (
              <button
                key={preset.year}
                type="button"
                className={`era-stamp ${isActive ? 'is-active' : ''}`}
                onClick={() => onYearChange(preset.year)}
                title={preset.label}
                aria-pressed={isActive}
              >
                <span>{preset.shortLabel}</span>
                <span className="era-stamp__era">{preset.era}</span>
              </button>
            );
          })}
        </div>
      </div>
    </section>
  );
}
