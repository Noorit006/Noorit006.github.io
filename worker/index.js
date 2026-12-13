// knoortools.com Worker.
// - "/"              : serves index.html with the app cards arranged as set in the admin dashboard
// - "/api/admin/*"   : read/save that arrangement; only for the owner, behind Cloudflare Access
// Everything else is served straight from the static files (assets).
//
// Cards in index.html are marked like this, and must stay that way:
//   <!--app:converter-->  <div class="card">...</div>   (one marker per app, ids a-z 0-9 -)
//   <!--/apps-->                                        (after the last card)
//
// Settings live in D1 (table site_config, key 'apps') as JSON:
//   { "order": ["salon", "converter", ...], "hidden": ["downloader"], "tags": { "shahvoice": "new" } }

const TAGS = {
  free: { cls: 'tag', text: 'Free' },
  new: { cls: 'tag', text: 'New' },
  soon: { cls: 'tag s', text: 'Coming soon' },
  biz: { cls: 'tag s', text: 'For business' },
};
const ID_RE = /^[a-z0-9-]{1,40}$/;
const CACHE_MS = 15000;
let cache = { at: 0, cfg: null };

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname.startsWith('/api/admin/')) return admin(req, env, url);
    if (url.pathname === '/' && (req.method === 'GET' || req.method === 'HEAD')) return home(req, env);
    return env.ASSETS.fetch(req);
  },
};

// ---------- home page ----------
async function home(req, env) {
  const res = await env.ASSETS.fetch(req);
  if (!res.ok || !(res.headers.get('content-type') || '').includes('text/html')) return res;
  let cfg = null;
  try { cfg = await getConfig(env); } catch { /* table missing or DB down: show the page as written */ }
  if (!cfg) return res;
  const html = arrange(await res.text(), cfg);
  const headers = new Headers(res.headers);
  headers.delete('content-length');
  headers.delete('etag');
  headers.set('cache-control', 'public, max-age=0, must-revalidate');
  return new Response(req.method === 'HEAD' ? null : html, { status: res.status, headers });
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
  // keep the indentation of the first marker for the remaining ones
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
    const page = await env.ASSETS.fetch(new Request(new URL('/', url), { method: 'GET' }));
    const apps = listApps(await page.text());
    let cfg = null;
    try { cfg = await getConfigFresh(env); } catch { cfg = null; }
    return json({ apps, config: cfg || { order: apps.map(a => a.id), hidden: [], tags: {} }, tags: Object.keys(TAGS), user });
  }

  if (url.pathname === '/api/admin/apps' && req.method === 'PUT') {
    if (req.headers.get('origin') !== url.origin) return json({ error: 'Bad origin' }, 403);
    if (!(req.headers.get('content-type') || '').includes('application/json')) return json({ error: 'JSON only' }, 415);
    let body;
    try { body = await req.json(); } catch { return json({ error: 'Bad JSON' }, 400); }
    const page = await env.ASSETS.fetch(new Request(new URL('/', url), { method: 'GET' }));
    const known = new Set(listApps(await page.text()).map(a => a.id));
    const clean = {
      order: (Array.isArray(body.order) ? body.order : []).filter(id => typeof id === 'string' && ID_RE.test(id) && known.has(id)),
      hidden: (Array.isArray(body.hidden) ? body.hidden : []).filter(id => typeof id === 'string' && known.has(id)),
      tags: {},
    };
    for (const [id, tag] of Object.entries(body.tags || {})) {
      if (known.has(id) && TAGS[tag]) clean.tags[id] = tag;
    }
    clean.order = [...new Set(clean.order)];
    clean.hidden = [...new Set(clean.hidden)];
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
