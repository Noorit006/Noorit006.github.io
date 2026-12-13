// Admin dashboard: loads the app list and settings from /api/admin/apps and saves them back.
(() => {
  const TAG_NAMES = { free: 'Free', new: 'New', soon: 'Coming soon', biz: 'For business' };
  const $ = id => document.getElementById(id);
  const list = $('list'), msg = $('msg'), save = $('save');
  let apps = {}, tagKeys = [], saved = null, state = null;

  const say = (text, kind = '') => { msg.textContent = text; msg.className = 'msg ' + kind; };
  const clone = o => JSON.parse(JSON.stringify(o));
  const changed = () => JSON.stringify(state) !== JSON.stringify(saved);

  async function load() {
    let r;
    try { r = await fetch('/api/admin/apps', { credentials: 'same-origin', cache: 'no-store' }); }
    catch { list.innerHTML = '<li style="display:block">Could not reach the server. Check your internet and reload.</li>'; return; }
    if (r.status === 401) {
      list.innerHTML = '<li style="display:block"><div class="box">You are not signed in. <a href="/admin/">Reload this page</a> to sign in with your email code.</div></li>';
      return;
    }
    if (!r.ok) { list.innerHTML = `<li style="display:block">Server error (${r.status}). Try again later.</li>`; return; }
    const data = await r.json();
    $('who').textContent = data.user && data.user !== 'dev' ? 'Signed in as ' + data.user : (data.user === 'dev' ? 'Local test mode' : '');
    tagKeys = data.tags;
    apps = Object.fromEntries(data.apps.map(a => [a.id, a]));
    const ids = data.apps.map(a => a.id);
    const cfg = data.config || {};
    const order = [...(cfg.order || []).filter(id => apps[id]), ...ids.filter(id => !(cfg.order || []).includes(id))];
    const tags = {};
    for (const id of ids) tags[id] = (cfg.tags || {})[id] || apps[id].tag;
    saved = { order, hidden: (cfg.hidden || []).filter(id => apps[id]), tags };
    state = clone(saved);
    render();
  }

  function render() {
    list.innerHTML = '';
    state.order.forEach((id, i) => {
      const a = apps[id], off = state.hidden.includes(id);
      const li = document.createElement('li');
      if (off) li.className = 'off';
      li.innerHTML = `
        <span class="num">${i + 1}</span>
        <div><div class="name"></div>
          <div class="ctl">
            ${off ? '<span class="hid">Hidden from site</span>' : ''}
            <span>Label <select>${tagKeys.map(t => `<option value="${t}"${state.tags[id] === t ? ' selected' : ''}>${TAG_NAMES[t] || t}</option>`).join('')}</select></span>
          </div></div>
        <div class="mv"><button type="button" class="hide ${off ? 'on' : ''}">${off ? 'Show again' : 'Hide'}</button><button type="button" aria-label="Move up" ${i === 0 ? 'disabled' : ''}>▲</button><button type="button" aria-label="Move down" ${i === state.order.length - 1 ? 'disabled' : ''}>▼</button></div>`;
      li.querySelector('.name').textContent = a.name;
      li.querySelector('.hide').onclick = () => {
        state.hidden = off ? state.hidden.filter(x => x !== id) : [...state.hidden, id];
        render();
      };
      li.querySelector('select').onchange = e => { state.tags[id] = e.target.value; render(); };
      const [up, down] = li.querySelectorAll('.mv button[aria-label]');
      up.onclick = () => move(i, -1);
      down.onclick = () => move(i, 1);
      list.appendChild(li);
    });
    save.disabled = !changed();
    if (changed()) say('Unsaved changes');
    else if (!msg.classList.contains('ok')) say('');
  }

  function move(i, d) {
    const j = i + d;
    [state.order[i], state.order[j]] = [state.order[j], state.order[i]];
    render();
    list.children[j].querySelectorAll('.mv button[aria-label]')[d < 0 ? 0 : 1].focus();
  }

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
      say('Saved. The home page shows it within a few seconds.', 'ok');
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
