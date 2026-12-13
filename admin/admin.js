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
    apps: 'Use ▲ ▼ to move an app, press <b>Hide</b> to take it off the site (press <b>Show again</b> to bring it back), pick a label, then press <b>Save</b>.',
    parts: 'Hide any part of the home page. When you hide a section, the menu links and buttons that jump to it are hidden too. Press <b>Save</b> when done.',
    pages: 'Hide a whole page. Anyone who opens a hidden page is sent to the home page, and links to it on the site are hidden. Careful: app stores and payment companies may need your privacy, terms and refund pages to stay visible.',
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

  function hideBtn(off) {
    return `<button type="button" class="hide ${off ? 'on' : ''}">${off ? 'Show again' : 'Hide'}</button>`;
  }

  function counts() {
    $('c-apps').textContent = state.hidden.length ? `(${state.hidden.length} hidden)` : '';
    $('c-parts').textContent = state.off.length ? `(${state.off.length} hidden)` : '';
    $('c-pages').textContent = state.pages_off.length ? `(${state.pages_off.length} hidden)` : '';
  }

  function render() {
    document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.tab === tab));
    note.innerHTML = NOTES[tab];
    list.innerHTML = '';
    if (tab === 'apps') renderApps();
    else if (tab === 'parts') renderSimple(parts.map(p => ({ id: p.key, name: p.name })), 'off');
    else renderSimple(pages.map(p => ({ id: p.path, name: p.name, sub: p.path })), 'pages_off', true);
    counts();
    save.disabled = !changed();
    if (changed()) say('Unsaved changes');
    else if (!msg.classList.contains('ok')) say('');
  }

  function renderApps() {
    state.order.forEach((id, i) => {
      const a = apps[id], off = state.hidden.includes(id);
      const li = document.createElement('li');
      if (off) li.className = 'off';
      li.innerHTML = `
        <span class="num">${i + 1}</span>
        <div><div class="name">${esc(a.name)}</div>
          <div class="ctl">
            ${off ? '<span class="hid">Hidden from site</span>' : ''}
            <span>Label <select>${tagKeys.map(t => `<option value="${t}"${state.tags[id] === t ? ' selected' : ''}>${TAG_NAMES[t] || t}</option>`).join('')}</select></span>
          </div></div>
        <div class="mv">${hideBtn(off)}<button type="button" aria-label="Move up" ${i === 0 ? 'disabled' : ''}>▲</button><button type="button" aria-label="Move down" ${i === state.order.length - 1 ? 'disabled' : ''}>▼</button></div>`;
      li.querySelector('.hide').onclick = () => { state.hidden = toggle(state.hidden, id); render(); };
      li.querySelector('select').onchange = e => { state.tags[id] = e.target.value; render(); };
      const [up, down] = li.querySelectorAll('.mv button[aria-label]');
      up.onclick = () => move(i, -1);
      down.onclick = () => move(i, 1);
      list.appendChild(li);
    });
  }

  function renderSimple(items, key, showPath) {
    if (!items.length) { list.innerHTML = '<li class="msgrow">Nothing here yet.</li>'; return; }
    items.forEach((it, i) => {
      const off = state[key].includes(it.id);
      const li = document.createElement('li');
      if (off) li.className = 'off';
      li.innerHTML = `
        <span class="num">${i + 1}</span>
        <div><div class="name">${esc(it.name)}</div>
          <div class="ctl">${off ? '<span class="hid">Hidden from site</span>' : ''}${showPath ? `<a href="${esc(it.sub)}" target="_blank" rel="noopener">${esc(it.sub)} ↗</a>` : ''}</div></div>
        <div class="mv">${hideBtn(off)}</div>`;
      li.querySelector('.hide').onclick = () => { state[key] = toggle(state[key], it.id); render(); };
      list.appendChild(li);
    });
  }

  function move(i, d) {
    const j = i + d;
    [state.order[i], state.order[j]] = [state.order[j], state.order[i]];
    render();
    list.children[j].querySelectorAll('.mv button[aria-label]')[d < 0 ? 0 : 1].focus();
  }

  document.querySelectorAll('.tabs button').forEach(b => b.onclick = () => { tab = b.dataset.tab; if (state) render(); });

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
      say('Saved. The site shows it within a few seconds.', 'ok');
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
