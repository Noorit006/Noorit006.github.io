// knoortools.com Worker: every request passes through here (run_worker_first: true).
// - "/api/admin/*" : the owner dashboard's API (/admin), only after Cloudflare Access login
// - HTML pages     : changed as set in the dashboard (apps order/labels, hidden parts, hidden pages)
// - anything else  : served straight from the static files
//
// What the dashboard can control is marked in the HTML:
//   App cards in index.html:  <!--app:converter-->  <div class="card">...</div>  ...  <!--/apps-->
//   Any part of any page:     data-adm="sec-faq" data-adm-name="Section: Questions (FAQ)"
//                             (key: a-z 0-9 -, name: what the owner sees in the dashboard)
//   Pages:                    every URL in sitemap.xml except "/" can be hidden
//
// Settings live in D1 (table site_config, key 'apps') as JSON:
//   { "order": [...], "hidden": [...], "tags": {"shahvoice": "new"},   <- app cards
//     "off": ["sec-faq", "nav-faq"],                                   <- hidden parts
//     "pages_off": ["/splitnest/privacy"] }                            <- hidden pages

const TAGS = {
  free: { cls: 'tag', text: 'Free' },
  new: { cls: 'tag', text: 'New' },
  soon: { cls: 'tag s', text: 'Coming soon' },
  biz: { cls: 'tag s', text: 'For business' },
};
const ID_RE = /^[a-z0-9-]{1,40}$/;
const CACHE_MS = 15000;
const HIDE = ';display:none!important';
let cache = { at: 0, cfg: null };

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    // shahvoice.com (and www) only points here: every page goes to knoortools.com/shahvoice/...
    const host = url.hostname.toLowerCase();
    if (host === 'shahvoice.com' || host === 'www.shahvoice.com') {
      const path = url.pathname.replace(/\/index(\.html)?$/, '/').replace(/\.html$/, '');
      const known = ['/', '/terms', '/privacy', '/refund'];
      const to = 'https://knoortools.com/shahvoice' + (known.includes(path) ? path : '/') + url.search;
      return new Response(null, { status: 301, headers: { location: to, 'cache-control': 'public, max-age=3600' } });
    }
    // One address for the whole site, so search engines do not see every page twice.
    if (host === 'www.knoortools.com' && (req.method === 'GET' || req.method === 'HEAD')) {
      return new Response(null, { status: 301, headers: { location: 'https://knoortools.com' + url.pathname + url.search, 'cache-control': 'public, max-age=3600' } });
    }
    if (url.pathname.startsWith('/api/admin/')) return admin(req, env, url);
    if (req.method !== 'GET' && req.method !== 'HEAD') return env.ASSETS.fetch(req);
    if (url.pathname.startsWith('/admin')) return env.ASSETS.fetch(req);

    let cfg = null;
    try { cfg = await getConfig(env); } catch { /* table missing or DB down: serve the site as written */ }
    if (!cfg) return env.ASSETS.fetch(req);

    const pagesOff = new Set(cfg.pages_off || []);
    if (pagesOff.has(normPath(url.pathname))) {
      return new Response(null, { status: 302, headers: { location: '/', 'cache-control': 'no-store' } });
    }

    const res = await env.ASSETS.fetch(req);
    if (!res.ok || !(res.headers.get('content-type') || '').includes('text/html')) return res;
    return rewrite(res, cfg, url.pathname === '/', req.method === 'HEAD');
  },
};

// "/splitnest", "/splitnest/", "/splitnest/index.html" -> "/splitnest/"; "/x.html" -> "/x"
function normPath(p) {
  p = p.replace(/\/index\.html$/, '/').replace(/\.html$/, '');
  return p;
}
function pageVariants(p) {
  const out = new Set([p]);
  if (p.endsWith('/') && p !== '/') { out.add(p.slice(0, -1)); out.add(p + 'index.html'); }
  else if (p !== '/') out.add(p + '.html');
  return out;
}

async function rewrite(res, cfg, isHome, isHead) {
  let html = await res.text();
  if (isHome) html = arrange(html, cfg);

  const off = new Set(cfg.off || []);
  // ids of hidden sections: links pointing at them (#faq) are hidden too
  const offAnchors = new Set();
  for (const m of html.matchAll(/<[a-z]+\b[^>]*\bid="([^"]+)"[^>]*\bdata-adm="([a-z0-9-]+)"/g)) if (off.has(m[2])) offAnchors.add('#' + m[1]);
  const offLinks = new Set();
  for (const p of cfg.pages_off || []) for (const v of pageVariants(p)) { offLinks.add(v); offLinks.add('https://knoortools.com' + v); }

  const headers = new Headers(res.headers);
  headers.delete('content-length');
  headers.delete('etag');
  headers.set('cache-control', 'public, max-age=0, must-revalidate');
  const hide = { element(e) { e.setAttribute('style', (e.getAttribute('style') || '') + HIDE); } };
  const out = new HTMLRewriter()
    .on('[data-adm]', { element(e) { if (off.has(e.getAttribute('data-adm'))) hide.element(e); } })
    .on('a[href]', { element(e) { const h = e.getAttribute('href'); if (offAnchors.has(h) || offLinks.has(h)) hide.element(e); } })
    .transform(new Response(html, { status: res.status, headers }));
  return isHead ? new Response(null, { status: out.status, headers: out.headers }) : out;
}

async function getConfig(env) {
  if (cache.cfg && Date.now() - cache.at < CACHE_MS) return cache.cfg;
  const row = await env.DB.prepare("SELECT value FROM site_config WHERE key = 'apps'").first();
  const cfg = row ? JSON.parse(row.value) : null;
  cache = { at: Date.now(), cfg };
  return cfg;
}

function splitCards(html) {
  const start = html.indexOf('<!--app:');
  const end = html.indexOf('<!--/apps-->');
  if (start < 0 || end < start) return null;
  const cards = new Map();
  for (const chunk of html.slice(start, end).split(/(?=<!--app:)/)) {
    const m = chunk.match(/^<!--app:([a-z0-9-]+)-->/);
    if (m) cards.set(m[1], chunk);
  }
  return { before: html.slice(0, start), cards, after: html.slice(end) };
}

function setTag(chunk, tag) {
  const t = TAGS[tag];
  if (!t) return chunk;
  return chunk.replace(/<span class="tag[^"]*" data-t="[a-z]+">[^<]*<\/span>/,
    `<span class="${t.cls}" data-t="${tag}">${t.text}</span>`);
}

function arrange(html, cfg) {
  const parts = splitCards(html);
  if (!parts) return html;
  const ids = [...parts.cards.keys()];
  const order = [...(cfg.order || []).filter(id => parts.cards.has(id)), ...ids.filter(id => !(cfg.order || []).includes(id))];
  const hidden = new Set(cfg.hidden || []);
  const tags = cfg.tags || {};
  const out = order.filter(id => !hidden.has(id)).map(id => setTag(parts.cards.get(id), tags[id]));
  return parts.before + out.join('') + parts.after;
}

function listApps(html) {
  const parts = splitCards(html);
  if (!parts) return [];
  return [...parts.cards].map(([id, chunk]) => ({
    id,
    name: (chunk.match(/<h3>([^<]+)<\/h3>/) || [, id])[1],
    tag: (chunk.match(/<span class="tag[^"]*" data-t="([a-z]+)">/) || [, ''])[1],
  }));
}

function decode(s) {
  return s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
}

// Everything the dashboard can show: app cards, marked parts (home page) and pages (sitemap).
async function catalog(env, url) {
  const get = p => env.ASSETS.fetch(new Request(new URL(p, url), { method: 'GET' })).then(r => r.ok ? r.text() : '');
  const homeHtml = await get('/');
  const apps = listApps(homeHtml);
  const parts = [];
  const seen = new Set();
  for (const m of homeHtml.matchAll(/data-adm="([a-z0-9-]+)"[^>]*?data-adm-name="([^"]+)"/g)) {
    if (!seen.has(m[1])) { seen.add(m[1]); parts.push({ key: m[1], name: decode(m[2]) }); }
  }
  const sitemap = await get('/sitemap.xml');
  const pages = [];
  for (const m of sitemap.matchAll(/<loc>https?:\/\/[^/<]+(\/[^<]*)<\/loc>/g)) {
    const path = m[1];
    if (path === '/' || path.startsWith('/admin')) continue;
    // Guides in other languages: name them from the address, so the dashboard does not open one more page for each.
    const tr = path.match(/^\/guides\/([a-z]{2})\/([a-z0-9-]*)$/);
    if (tr) { pages.push({ path, name: `Guide (${tr[1]}): ${tr[2] || 'list'}` }); continue; }
    const page = await env.ASSETS.fetch(new Request(new URL(path, url), { method: 'GET', redirect: 'follow' }));
    const title = page.ok ? (((await page.text()).match(/<title>([^<]*)<\/title>/) || [, ''])[1]) : '';
    pages.push({ path, name: decode(title) || path });
  }
  return { apps, parts, pages };
}

// ---------- admin API ----------
function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

async function admin(req, env, url) {
  const user = await checkAccess(req, env);
  if (!user) return json({ error: 'Not signed in' }, 401);

  if (url.pathname === '/api/admin/apps' && req.method === 'GET') {
    const cat = await catalog(env, url);
    let cfg = null;
    try { cfg = await getConfigFresh(env); } catch { cfg = null; }
    return json({ ...cat, config: cfg || {}, tags: Object.keys(TAGS), user });
  }

  if (url.pathname === '/api/admin/apps' && req.method === 'PUT') {
    if (req.headers.get('origin') !== url.origin) return json({ error: 'Bad origin' }, 403);
    if (!(req.headers.get('content-type') || '').includes('application/json')) return json({ error: 'JSON only' }, 415);
    let body;
    try { body = await req.json(); } catch { return json({ error: 'Bad JSON' }, 400); }
    const cat = await catalog(env, url);
    const known = new Set(cat.apps.map(a => a.id));
    const knownParts = new Set(cat.parts.map(p => p.key));
    const knownPages = new Set(cat.pages.map(p => p.path));
    const list = (v, ok) => [...new Set((Array.isArray(v) ? v : []).filter(x => typeof x === 'string' && ok(x)))];
    const clean = {
      order: list(body.order, id => ID_RE.test(id) && known.has(id)),
      hidden: list(body.hidden, id => known.has(id)),
      tags: {},
      off: list(body.off, k => knownParts.has(k)),
      pages_off: list(body.pages_off, p => knownPages.has(p)),
    };
    for (const [id, tag] of Object.entries(body.tags || {})) {
      if (known.has(id) && TAGS[tag]) clean.tags[id] = tag;
    }
    await env.DB.prepare(
      "INSERT INTO site_config (key, value, updated_at) VALUES ('apps', ?1, ?2) " +
      "ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at"
    ).bind(JSON.stringify(clean), new Date().toISOString()).run();
    cache = { at: 0, cfg: null };
    return json({ ok: true, config: clean });
  }

  return json({ error: 'Not found' }, 404);
}

async function getConfigFresh(env) {
  cache = { at: 0, cfg: null };
  return getConfig(env);
}

// ---------- Cloudflare Access check ----------
// Access sits in front of /admin and /api/admin. This check makes sure a request
// really passed Access: the token must be signed by our Access team and made for this app (AUD).
// Without ACCESS_TEAM and ACCESS_AUD set, the admin API stays closed.
let certs = { at: 0, keys: null };

async function checkAccess(req, env) {
  // Local testing only (wrangler dev --var DEV_NO_AUTH:1). Never set this on the live site.
  if (env.DEV_NO_AUTH === '1') return 'dev';
  if (!env.ACCESS_TEAM || !env.ACCESS_AUD) return null;
  const cookie = (req.headers.get('cookie') || '').match(/(?:^|;\s*)CF_Authorization=([^;]+)/);
  const token = req.headers.get('cf-access-jwt-assertion') || (cookie && cookie[1]);
  if (!token) return null;
  const [h, p, s] = token.split('.');
  if (!h || !p || !s) return null;
  let header, payload;
  try { header = JSON.parse(b64text(h)); payload = JSON.parse(b64text(p)); } catch { return null; }
  if (header.alg !== 'RS256') return null;
  const issuer = `https://${env.ACCESS_TEAM}.cloudflareaccess.com`;
  const aud = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
  const now = Math.floor(Date.now() / 1000);
  if (payload.iss !== issuer || !aud.includes(env.ACCESS_AUD) || !(payload.exp > now)) return null;
  const key = await accessKey(issuer, header.kid);
  if (!key) return null;
  const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64bytes(s), new TextEncoder().encode(h + '.' + p));
  return ok ? (payload.email || 'owner') : null;
}

async function accessKey(issuer, kid) {
  if (!certs.keys || Date.now() - certs.at > 3600e3) {
    const r = await fetch(issuer + '/cdn-cgi/access/certs');
    if (!r.ok) return null;
    certs = { at: Date.now(), keys: (await r.json()).keys || [] };
  }
  const jwk = certs.keys.find(k => k.kid === kid);
  if (!jwk) return null;
  return crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
}

function b64bytes(s) {
  const bin = atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4));
  return Uint8Array.from(bin, c => c.charCodeAt(0));
}
function b64text(s) {
  return new TextDecoder().decode(b64bytes(s));
}
