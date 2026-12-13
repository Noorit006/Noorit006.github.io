// Owner dashboard: loads everything the site lets you control from /api/admin/apps and saves it back.
// Tabs: Apps (order, hide, label) · Sections & buttons (hide parts of the home page) · Pages (hide whole pages)
(() => {
  const TAG_NAMES = { free: 'Free', new: 'New', soon: 'Coming soon', biz: 'For business' };
  const $ = id => document.getElementById(id);
  const list = $('list'), msg = $('msg'), save = $('save'), note = $('note');
  let apps = {}, parts = [], pages = [], tagKeys = [], saved = null, state = null, tab = 'apps';

  const say = (text, kind = '') => { msg.textContent = text; msg.className = 'msg ' + kind; };
  const clone = o => JSON.parse(JSON.stringify(o));
  const changed = () => JSON.stringify(state) !== JSON.stringify(saved);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const toggle = (arr, x) => arr.includes(x) ? arr.filter(y => y !== x) : [...arr, x];

  const NOTES = {
    apps: 'Turn an app off to take it off the home page, move it with the arrows, and pick its label. Press Save changes when you are done.',
    parts: 'Turn off any part of the home page. When a section is off, the menu links and buttons that jump to it are hidden too.',
    pages: 'Turn off a whole page: visitors who open it go to the home page instead. Keep privacy, terms and refund pages on if an app store or payment company needs them.',
  };

  async function load() {
    let r;
    try { r = await fetch('/api/admin/apps', { credentials: 'same-origin', cache: 'no-store' }); }
    catch { list.innerHTML = '<li class="msgrow">Could not reach the server. Check your internet and reload.</li>'; return; }
    if (r.status === 401) {
      list.innerHTML = '<li class="msgrow"><div class="box">You are not signed in. <a href="/admin/">Reload this page</a> to sign in with your email code.</div></li>';
      return;
    }
    if (!r.ok) { list.innerHTML = `<li class="msgrow">Server error (${r.status}). Try again later.</li>`; return; }
    const data = await r.json();
    $('who').textContent = data.user === 'dev' ? 'Local test mode' : (data.user ? 'Signed in as ' + data.user : '');
    tagKeys = data.tags;
    apps = Object.fromEntries(data.apps.map(a => [a.id, a]));
    const RANK = ['Section', 'Top button', 'Top numbers', 'Menu link'];
    const rank = n => { const i = RANK.findIndex(r => n.startsWith(r)); return i < 0 ? RANK.length : i; };
    parts = (data.parts || []).slice().sort((x, y) => rank(x.name) - rank(y.name));
    pages = data.pages || [];
    const ids = data.apps.map(a => a.id);
    const cfg = data.config || {};
    const order = [...(cfg.order || []).filter(id => apps[id]), ...ids.filter(id => !(cfg.order || []).includes(id))];
    const tags = {};
    for (const id of ids) tags[id] = (cfg.tags || {})[id] || apps[id].tag;
    const partKeys = new Set(parts.map(p => p.key)), pagePaths = new Set(pages.map(p => p.path));
    saved = {
      order,
      hidden: (cfg.hidden || []).filter(id => apps[id]),
      tags,
      off: (cfg.off || []).filter(k => partKeys.has(k)),
      pages_off: (cfg.pages_off || []).filter(p => pagePaths.has(p)),
    };
    state = clone(saved);
    render();
  }

  const TITLES = { apps: 'Apps', parts: 'Sections & buttons', pages: 'Pages' };
  const COLS = {
    apps: ['#', 'App', 'Status', 'Label', 'On site'],
    parts: ['#', 'Part of the home page', 'Status', '', 'On site'],
    pages: ['#', 'Page', 'Status', '', 'On site'],
  };
  const UP = '<svg viewBox="0 0 24 24"><path d="M6 15l6-6 6 6"/></svg>';
  const DOWN = '<svg viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg>';

  function sw(off, name) {
    return `<button type="button" class="sw" role="switch" aria-checked="${!off}" aria-label="Show ${esc(name)} on the site"></button>`;
  }

  function counts() {
    const n = (a, b) => b ? `${a - b}<em> / ${a}</em>` : String(a);
    $('s-apps').innerHTML = n(state.order.length, state.hidden.length);
    $('s-parts').textContent = state.off.length;
    $('s-pages').innerHTML = n(pages.length, state.pages_off.length);
    $('c-apps').textContent = state.hidden.length ? String(state.hidden.length) : '';
    $('c-parts').textContent = state.off.length ? String(state.off.length) : '';
    $('c-pages').textContent = state.pages_off.length ? String(state.pages_off.length) : '';
  }

  function render() {
    document.querySelectorAll('.nav[data-tab]').forEach(b => b.setAttribute('aria-selected', b.dataset.tab === tab));
    $('title').textContent = TITLES[tab];
    note.innerHTML = NOTES[tab];
    $('cols').innerHTML = COLS[tab].map((c, i) => `<span${i === 4 ? ' style="text-align:right"' : ''}>${c}</span>`).join('');
    list.innerHTML = '';
    if (tab === 'apps') renderApps();
    else if (tab === 'parts') renderSimple(parts.map(p => ({ id: p.key, name: p.name })), 'off');
    else renderSimple(pages.map(p => ({ id: p.path, name: p.name.replace(/ · K\.Noor Tools$/, ''), sub: p.path })), 'pages_off', true);
    counts();
    save.disabled = !changed();
    if (changed()) say('You have unsaved changes', 'warn');
    else if (!msg.classList.contains('ok')) say('All changes saved');
  }

  function row(i, off, name, sub, tagcell, act) {
    const li = document.createElement('li');
    if (off) li.className = 'off';
    li.innerHTML = `
      <span class="num">${i + 1}</span>
      <div><div class="name">${esc(name)}</div>${sub ? `<div class="sub">${sub}</div>` : ''}</div>
      <span class="status">${off ? 'Hidden' : 'Visible'}</span>
      <div class="tagcell">${tagcell}</div>
      <div class="act">${act}</div>`;
    return li;
  }

  function renderApps() {
    state.order.forEach((id, i) => {
      const a = apps[id], off = state.hidden.includes(id);
      const select = `<select aria-label="Label for ${esc(a.name)}">${tagKeys.map(t => `<option value="${t}"${state.tags[id] === t ? ' selected' : ''}>${TAG_NAMES[t] || t}</option>`).join('')}</select>`;
      const act = `<button type="button" class="mvb" aria-label="Move up" ${i === 0 ? 'disabled' : ''}>${UP}</button><button type="button" class="mvb" aria-label="Move down" ${i === state.order.length - 1 ? 'disabled' : ''}>${DOWN}</button>${sw(off, a.name)}`;
      const li = row(i, off, a.name, `Position ${i + 1} on the home page`, select, act);
      li.querySelector('.sw').onclick = () => { state.hidden = toggle(state.hidden, id); render(); };
      li.querySelector('select').onchange = e => { state.tags[id] = e.target.value; render(); };
      const [up, down] = li.querySelectorAll('.mvb');
      up.onclick = () => move(i, -1);
      down.onclick = () => move(i, 1);
      list.appendChild(li);
    });
  }

  function renderSimple(items, key, showPath) {
    if (!items.length) { list.innerHTML = '<li class="msgrow">Nothing to show here.</li>'; return; }
    items.forEach((it, i) => {
      const off = state[key].includes(it.id);
      const sub = showPath ? `<a href="${esc(it.sub)}" target="_blank" rel="noopener">${esc(it.sub)} ↗</a>` : '';
      const li = row(i, off, it.name, sub, '', sw(off, it.name));
      li.querySelector('.sw').onclick = () => { state[key] = toggle(state[key], it.id); render(); };
      list.appendChild(li);
    });
  }

  function move(i, d) {
    const j = i + d;
    [state.order[i], state.order[j]] = [state.order[j], state.order[i]];
    render();
    list.children[j].querySelectorAll('.mvb')[d < 0 ? 0 : 1].focus();
  }

  document.querySelectorAll('.nav[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; if (state) render(); });

  save.onclick = async () => {
    save.disabled = true; say('Saving…');
    try {
      const r = await fetch('/api/admin/apps', {
        method: 'PUT', credentials: 'same-origin',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(state),
      });
      if (r.status === 401) { say('Your sign-in has expired. Reload the page and sign in again.', 'err'); save.disabled = false; return; }
      if (!r.ok) throw new Error(r.status);
      saved = clone(state);
      say('Saved. Your site shows it within a few seconds.', 'ok');
      render();
    } catch (e) {
      say('Could not save (' + e.message + '). Try again.', 'err');
      save.disabled = false;
    }
  };

  $('reset').onclick = () => { if (saved) { state = clone(saved); say(''); render(); } };
  window.addEventListener('beforeunload', e => { if (state && changed()) e.preventDefault(); });
  load();
})();
