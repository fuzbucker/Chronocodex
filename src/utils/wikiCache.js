/**
 * Client-side Wikipedia REST v1 archival fetcher with in-memory caching.
 * Enhances pre-generated ChronoCodex deep-dives with historical paintings,
 * portraits, maps, and extended archival context on demand (zero AI token cost).
 */

const memoryCache = new Map();

export async function fetchWikiArchivalData(wikiTitle, fallbackTitle) {
  const rawSlug = wikiTitle || fallbackTitle;
  if (!rawSlug) return null;

  const normalizedSlug = rawSlug
    .replace(/^https?:\/\/[a-z]+\.wikipedia\.org\/wiki\//i, '')
    .trim()
    .replace(/\s+/g, '_');

  if (!normalizedSlug) return null;
  if (memoryCache.has(normalizedSlug)) {
    return memoryCache.get(normalizedSlug);
  }

  try {
    const endpoint = `https://en.wikipedia.org/api/rest_v1/page/summary/${encodeURIComponent(normalizedSlug)}`;
    const res = await fetch(endpoint, {
      headers: { Accept: 'application/json' },
    });

    if (!res.ok) {
      memoryCache.set(normalizedSlug, null);
      return null;
    }

    const data = await res.json();
    const record = {
      title: data.title || fallbackTitle,
      extract: data.extract || '',
      description: data.description || '',
      thumbnailUrl: data.originalimage?.source || data.thumbnail?.source || null,
      thumbnailWidth: data.thumbnail?.width || null,
      thumbnailHeight: data.thumbnail?.height || null,
      pageUrl:
        data.content_urls?.desktop?.page ||
        `https://en.wikipedia.org/wiki/${encodeURIComponent(normalizedSlug)}`,
    };

    memoryCache.set(normalizedSlug, record);
    return record;
  } catch {
    return null;
  }
}
