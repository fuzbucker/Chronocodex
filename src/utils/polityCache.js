/**
 * Client-side historical polity/culture profile & Wikipedia archival fetcher.
 * Lazily loads curated regional/cultural profiles from /data/polity_profiles.json
 * and augments any historical territory (2,700+ polities) with cached Wikipedia
 * archival summaries and illustrations on demand.
 */

import { resolveAssetUrl } from './constants.js';
import { fetchWikiArchivalData } from './wikiCache.js';

let profilesIndexPromise = null;
const wikiPolityCache = new Map();

/**
 * Normalize a historical polity/people key for fuzzy dictionary lookup.
 * Trims, normalizes curly apostrophes, strips diacritics, lowercases,
 * and collapses consecutive whitespace.
 * @param {string} str
 * @returns {string}
 */
export function normalizePolityKey(str) {
  if (typeof str !== 'string') return '';
  return str
    .replace(/[ʻ’‘]/g, "'")
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .trim();
}

function registerPrimaryKeys(index, key, profile) {
  if (!profile || typeof profile !== 'object') return;
  const normKey = normalizePolityKey(key);
  if (normKey && !index.has(normKey)) {
    index.set(normKey, profile);
  }
  if (typeof profile.displayName === 'string') {
    const normDisplay = normalizePolityKey(profile.displayName);
    if (normDisplay && !index.has(normDisplay)) {
      index.set(normDisplay, profile);
    }
  }
}

function registerAliases(index, profile) {
  if (!profile || typeof profile !== 'object' || !Array.isArray(profile.aliases)) {
    return;
  }
  for (const alias of profile.aliases) {
    const normAlias = normalizePolityKey(alias);
    if (normAlias && !index.has(normAlias)) {
      index.set(normAlias, profile);
    }
  }
}

async function loadProfilesIndex() {
  if (profilesIndexPromise) {
    return profilesIndexPromise;
  }

  profilesIndexPromise = (async () => {
    const index = new Map();
    try {
      const url = resolveAssetUrl('/data/polity_profiles.json');
      const res = await fetch(url, {
        headers: { Accept: 'application/json' },
      });
      if (!res.ok) {
        return index;
      }

      const data = await res.json();
      const entries = [];

      if (Array.isArray(data)) {
        for (const item of data) {
          if (item && typeof item === 'object') {
            entries.push([item.key || item.name || item.displayName || '', item]);
          }
        }
      } else if (data && typeof data === 'object') {
        if (Array.isArray(data.profiles)) {
          for (const item of data.profiles) {
            if (item && typeof item === 'object') {
              entries.push([item.key || item.name || item.displayName || '', item]);
            }
          }
        } else {
          const container =
            data.profiles && typeof data.profiles === 'object' ? data.profiles : data;
          for (const [key, profile] of Object.entries(container)) {
            if (profile && typeof profile === 'object') {
              entries.push([key, profile]);
            }
          }
        }
      }

      // Pass 1: primary keys & display names
      for (const [key, profile] of entries) {
        registerPrimaryKeys(index, key, profile);
      }
      // Pass 2: aliases (never overwrite primary keys)
      for (const [, profile] of entries) {
        registerAliases(index, profile);
      }
    } catch {
      // Never throw on missing or malformed profiles file
    }
    return index;
  })();

  return profilesIndexPromise;
}

function isDisambiguationRecord(record) {
  if (!record) return false;
  const extract = typeof record.extract === 'string' ? record.extract.toLowerCase() : '';
  const description =
    typeof record.description === 'string' ? record.description.toLowerCase() : '';
  return extract.includes('may refer to:') || description.includes('disambiguation page');
}

async function searchWikipediaTitle(query) {
  const cleanQuery = typeof query === 'string' ? query.trim() : '';
  if (!cleanQuery) return null;

  try {
    const endpoint = `https://en.wikipedia.org/w/api.php?action=opensearch&search=${encodeURIComponent(
      cleanQuery
    )}&limit=3&namespace=0&format=json&origin=*`;
    const res = await fetch(endpoint, {
      headers: { Accept: 'application/json' },
    });
    if (!res.ok) return null;

    const payload = await res.json();
    const titles = Array.isArray(payload) && Array.isArray(payload[1]) ? payload[1] : [];
    if (titles.length === 0) return null;

    const nonDisambig = titles.find(
      (title) => typeof title === 'string' && !title.toLowerCase().includes('(disambiguation)')
    );
    return nonDisambig || titles[0] || null;
  } catch {
    return null;
  }
}

async function resolvePolityWikiData(profile, name) {
  const primaryQuery = profile?.wikiTitle || name;
  if (!primaryQuery) return null;

  const cacheKey = `${normalizePolityKey(primaryQuery)}|${normalizePolityKey(name)}`;
  if (wikiPolityCache.has(cacheKey)) {
    return wikiPolityCache.get(cacheKey);
  }

  try {
    let record = await fetchWikiArchivalData(primaryQuery, name);

    if (!record || isDisambiguationRecord(record)) {
      const searchBase = (name || primaryQuery).trim();
      let firstTitle = await searchWikipediaTitle(`${searchBase} people OR history`);
      if (!firstTitle) {
        firstTitle = await searchWikipediaTitle(searchBase);
      }

      if (firstTitle) {
        const candidate = await fetchWikiArchivalData(firstTitle, name);
        if (candidate && !isDisambiguationRecord(candidate)) {
          record = candidate;
        } else if (!record) {
          record = candidate;
        }
      }

      if (isDisambiguationRecord(record)) {
        record = null;
      }
    }

    const finalRecord = record || null;
    wikiPolityCache.set(cacheKey, finalRecord);
    return finalRecord;
  } catch {
    return null;
  }
}

/**
 * Fetch curated profile & Wikipedia archival context for a clicked map territory.
 * Never throws; returns { profile: object | null, wikiData: object | null }.
 * @param {string} name
 * @param {string} [subjecto]
 * @param {number} [_year]
 * @returns {Promise<{ profile: object | null, wikiData: object | null }>}
 */
export async function fetchPolityProfile(name, subjecto, _year) {
  try {
    const cleanName = typeof name === 'string' ? name.trim() : '';
    const cleanSubjecto = typeof subjecto === 'string' ? subjecto.trim() : '';

    if (!cleanName && !cleanSubjecto) {
      return { profile: null, wikiData: null };
    }

    const index = await loadProfilesIndex();
    const normName = normalizePolityKey(cleanName);
    const normSubjecto = normalizePolityKey(cleanSubjecto);

    const profile =
      (normName ? index.get(normName) : null) ||
      (normSubjecto ? index.get(normSubjecto) : null) ||
      null;

    const wikiTargetName = cleanName || cleanSubjecto;
    const wikiData = await resolvePolityWikiData(profile, wikiTargetName);

    return { profile, wikiData };
  } catch {
    return { profile: null, wikiData: null };
  }
}
