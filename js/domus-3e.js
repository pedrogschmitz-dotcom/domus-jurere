/* DOMUS Jurerê · site 3E (18/12/2026). Textos de cada idioma vêm de <script id="i18n"> na página. */
(function () {
  const L = JSON.parse(document.getElementById('i18n').textContent);
  const WA = 'https://wa.me/5548984680088?text=';
  const $ = id => document.getElementById(id);

  // preloader: some sozinho (CSS); toque/tecla pula; trava de segurança em 2,3 s
  const pre = $('pre');
  if (pre) {
    try { sessionStorage.setItem('domus_pre', '1'); } catch (e) {}
    const done = () => { pre.classList.add('done'); setTimeout(() => pre.remove(), 400); };
    pre.addEventListener('click', done);
    addEventListener('keydown', done, { once: true });
    setTimeout(done, 2300);
  }

  document.querySelectorAll('.wa-link').forEach(a => a.href = WA + encodeURIComponent(L.wa_hi));

  // cabeçalho e menu
  const hd = $('hd'); const onS = () => hd.classList.toggle('s', scrollY > 40);
  addEventListener('scroll', onS, { passive: true }); onS();
  const bg = $('burger');
  bg.onclick = () => { const o = document.body.classList.toggle('menu-open'); bg.setAttribute('aria-expanded', o); };
  document.querySelectorAll('.mnav a').forEach(a => a.addEventListener('click', () => { document.body.classList.remove('menu-open'); bg.setAttribute('aria-expanded', false); }));
  addEventListener('keydown', e => { if (e.key === 'Escape') { document.body.classList.remove('menu-open'); bg.setAttribute('aria-expanded', false); } });

  // hero: troca de foto a cada 6 s
  const sl = [...document.querySelectorAll('.hero .sl')], hb = [...document.querySelectorAll('.hbar i')]; let hk = 0;
  if (!matchMedia('(prefers-reduced-motion:reduce)').matches) setInterval(() => {
    sl[hk].classList.remove('on'); hb[hk].classList.remove('on'); hk = (hk + 1) % sl.length;
    const im = sl[hk].querySelector('img'); if (im.loading === 'lazy') im.loading = 'eager';
    sl[hk].classList.add('on'); hb[hk].classList.add('on');
  }, 6000);

  // setas dos carrosséis
  document.querySelectorAll('.arrows').forEach(a => a.querySelectorAll('button').forEach((x, i) => x.onclick = () => {
    const r = $(a.dataset.for); r.scrollBy({ left: (i ? 1 : -1) * r.clientWidth * .8, behavior: 'smooth' });
  }));

  // suítes + galeria de cada uma
  const SU = [{ id: 'zeus', n: 5, c: 3 }, { id: 'poseidon', n: 4, c: 1 }, { id: 'artemis', n: 3, c: 2 }, { id: 'apollo', n: 4, c: 2 },
    { id: 'hera', n: 3, c: 3 }, { id: 'dionisio', n: 4, c: 2 }, { id: 'aphrodite', n: 6, c: 1 }, { id: 'athena', n: 3, c: 1 }];
  // nomes do mar (18/12/2026); os arquivos de foto continuam com o id antigo
  const NM = L.su_names;
  // ícone em azulejo de cada suíte (cores da paleta 3E)
  const IC = {
    zeus: ['#FFD400', '#0B3D6B', '<path d="M14 38 L24 8 L34 38 Z"/><path d="M17 30 Q24 26 31 30 M19 23 Q24 20 29 23 M21 16 Q24 14 27 16"/>'],
    poseidon: ['#0B3D6B', '#FFFFFF', '<ellipse cx="24" cy="28" rx="6" ry="11"/><circle cx="13" cy="14" r="4"/><circle cx="35" cy="14" r="4"/><path d="M19 22 L15 17 M29 22 L33 17 M21 18 L17 5 M27 18 L31 5 M20 39 L24 44 L28 39"/>'],
    artemis: ['#D6EAF7', '#0B3D6B', '<path d="M14 22 A10 10 0 0 1 34 22 V26 H14 Z"/><path d="M15 26 Q12 34 16 40 M21 26 Q19 35 22 42 M27 26 Q29 35 26 42 M33 26 Q36 34 32 40"/>'],
    apollo: ['#FFFFFF', '#1B6CA8', '<path d="M24 6 L28.7 18.5 L42 19 L31.6 27.2 L35.2 40 L24 32.6 L12.8 40 L16.4 27.2 L6 19 L19.3 18.5 Z"/>'],
    hera: ['#FFD400', '#0B3D6B', '<path d="M6 24 Q20 10 34 24 Q20 38 6 24 Z"/><path d="M34 24 L43 16 L43 32 Z"/><circle cx="13" cy="22" r="1.4"/>'],
    dionisio: ['#0B3D6B', '#FFD400', '<path d="M5 24 Q22 16 36 24 Q22 32 5 24 Z"/><path d="M36 24 L44 18 L44 30 Z"/><path d="M12 24 H31"/>'],
    aphrodite: ['#D6EAF7', '#0B3D6B', '<path d="M26 8 Q34 8 33 15 L39 16 L33 19 Q35 26 28 30 Q22 34 27 38 Q31 43 24 43 Q17 42 19 35 Q21 29 25 25 Q28 21 24 17 Q21 12 26 8 Z"/>'],
    athena: ['#FFFFFF', '#1B6CA8', '<path d="M24 8 L42 22 L24 32 L6 22 Z"/><path d="M24 32 Q27 38 22 44"/>']
  };
  const ico = id => `<span class="ico" style="background:${IC[id][0]};color:${IC[id][1]}" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">${IC[id][2]}</svg></span>`;
  $('r-su').innerHTML = SU.map((s, i) => `<button class="su" type="button" data-i="${i}"><div class="ph"><img src="/img/suites/${s.id}-${s.c}.jpg" alt="${L.su_alt} ${NM[s.id]}" loading="lazy" width="600" height="760">${ico(s.id)}<span class="nf">${s.n} ${L.su_fotos}</span></div><h3>${NM[s.id]}${s.id === 'zeus' ? ` <small>${L.su_master}</small>` : ''}</h3><p>${L['s_' + s.id]}</p><span class="mt">${L.su_ver} →</span></button>`).join('');
  (function () {
    const lb = $('lb'), im = $('lbi'), cap = $('lbc'); let cur, k = 1;
    const show = () => { im.src = `/img/suites/${cur.id}-${k}.jpg`; im.alt = L.su_alt + ' ' + NM[cur.id]; cap.innerHTML = `${NM[cur.id]}<span>${k} / ${cur.n}</span>`; };
    const close = () => { lb.hidden = true; document.documentElement.style.overflow = ''; };
    document.querySelectorAll('.su').forEach(b => b.onclick = () => { cur = SU[+b.dataset.i]; k = cur.c; show(); lb.hidden = false; document.documentElement.style.overflow = 'hidden'; $('lbx').focus(); });
    $('lbx').onclick = close;
    $('lbp').onclick = () => { k = ((k - 2 + cur.n) % cur.n) + 1; show(); };
    $('lbn').onclick = () => { k = (k % cur.n) + 1; show(); };
    lb.addEventListener('click', e => { if (e.target === lb) close(); });
    addEventListener('keydown', e => { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') $('lbn').click(); if (e.key === 'ArrowLeft') $('lbp').click(); });
  })();

  // formulário → WhatsApp
  $('fSend').addEventListener('click', e => {
    const v = id => $(id).value.trim();
    if (!v('fNome') || !v('fPer')) { e.preventDefault(); $('fErr').hidden = false; return; }
    $('fErr').hidden = true;
    let m = L.wa_form + '\n' + L.wa_nome + ': ' + v('fNome') + '\n' + L.wa_per + ': ' + v('fPer');
    if (v('fHosp')) m += '\n' + L.wa_hosp + ': ' + v('fHosp');
    if (v('fMsg')) m += '\n' + L.wa_msg + ': ' + v('fMsg');
    e.currentTarget.href = WA + encodeURIComponent(m);
  });

  // ===== calendário de datas e valores (dados em /disponibilidade.json, gerado por tools/sync_airbnb.py) =====
  let OCASIAO = '';
  const months = $('months'), sum = { dt: $('smDt'), nn: $('smNn'), tot: $('smTot'), avg: $('smAvg'), warn: $('smWarn'), go: $('smGo'), clr: $('smClr') };
  const LOC = L.locale;
  const fmt = n => 'R$ ' + n.toLocaleString(LOC === 'en-US' ? 'en-US' : 'pt-BR');
  const kfmt = n => (n / 1000).toLocaleString(LOC === 'en-US' ? 'en-US' : 'pt-BR', { maximumFractionDigits: 1 }) + 'k';
  const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const parse = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const dfmt = s => parse(s).toLocaleDateString(LOC, { day: '2-digit', month: 'short' });
  const dfmtY = s => parse(s).toLocaleDateString(LOC, { day: '2-digit', month: '2-digit', year: 'numeric' });
  let D = null, start = null, end = null, view = null, lastM = null;
  const today = new Date(); today.setHours(0, 0, 0, 0);
  function night(s) {
    const d = parse(s), wd = d.getDay(), we = wd === 5 || wd === 6 || wd === 0; let r = D.padrao;
    D.periodos.forEach(p => { if (s >= p.de && s <= p.ate) r = p; });
    return { price: r.noite || (we ? r.fimdesemana : r.semana), tipo: r.nome, min: r.min || 1, res: D.reservado.some(x => s >= x.de && s <= x.ate) };
  }
  const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
  function render() {
    const per = matchMedia('(max-width:860px)').matches ? 1 : 2; let h = '';
    for (let k = 0; k < per; k++) {
      const m0 = new Date(view.getFullYear(), view.getMonth() + k, 1); if (m0 > lastM) break;
      h += `<div class="mo"><h4>${L.months[m0.getMonth()]} ${m0.getFullYear()}</h4><div class="dow">${L.dows.map(x => `<span>${x}</span>`).join('')}</div><div class="days">`;
      for (let i = 0; i < m0.getDay(); i++) h += '<span class="dd out"></span>';
      const dim = new Date(m0.getFullYear(), m0.getMonth() + 1, 0).getDate();
      for (let d = 1; d <= dim; d++) {
        const dt = new Date(m0.getFullYear(), m0.getMonth(), d), s = iso(dt), n = night(s), past = dt < today; let c = 'dd t-' + n.tipo;
        if (past) c += ' past'; if (n.res && !past) c += ' res'; if (start && s === start) c += ' sel';
        if (start && end && s > start && s < end) c += ' rng'; if (end && s === end) c += ' sel';
        const dis = past || (n.res && !(start && !end && s > start));
        h += `<button type="button" class="${c}" data-d="${s}" ${dis ? 'disabled' : ''} aria-label="${d} ${L.months[m0.getMonth()]}: ${n.res ? L.cal_resv : fmt(n.price)}">${d}<small>${n.res ? L.cal_resv_short : kfmt(n.price)}</small></button>`;
      }
      h += '</div></div>';
    }
    months.innerHTML = h;
    $('calPrev').disabled = view <= new Date(today.getFullYear(), today.getMonth(), 1);
    $('calNext').disabled = new Date(view.getFullYear(), view.getMonth() + per, 1) > lastM;
    months.querySelectorAll('.dd[data-d]').forEach(b => b.addEventListener('click', () => pick(b.dataset.d)));
    summary();
  }
  function pick(s) { if (!start || end || s <= start) { start = s; end = null; } else end = s; render(); }
  function summary() {
    sum.warn.hidden = true; sum.tot.hidden = true; sum.avg.textContent = ''; sum.nn.textContent = ''; sum.clr.hidden = !start;
    if (!start) { sum.dt.textContent = L.sm_empty; sum.go.href = WA + encodeURIComponent(L.wa_hi + (OCASIAO ? '\n' + OCASIAO : '')); return; }
    if (!end) { sum.dt.textContent = dfmt(start) + ' →'; sum.nn.textContent = L.sm_out; sum.go.href = WA + encodeURIComponent(L.wa_datas + '\n' + L.wa_entrada + ': ' + dfmtY(start)); return; }
    let tot = 0, nn = 0, min = 1, res = false;
    for (let d = parse(start); iso(d) < end; d = addDays(d, 1)) { const n = night(iso(d)); tot += n.price; nn++; min = Math.max(min, n.min); if (n.res) res = true; }
    sum.dt.textContent = dfmt(start) + ' → ' + dfmt(end);
    sum.nn.textContent = nn + ' ' + (nn === 1 ? L.sm_noite : L.sm_noites);
    if (res) { sum.warn.textContent = L.sm_res; sum.warn.hidden = false; }
    else {
      sum.tot.textContent = fmt(tot); sum.tot.hidden = false;
      sum.avg.textContent = fmt(Math.round(tot / nn)) + ' ' + L.sm_media + ' · ' + L.sm_tot;
      if (nn < min) { sum.warn.textContent = L.sm_min.replace('{n}', min); sum.warn.hidden = false; }
    }
    let m = L.wa_datas + '\n' + L.wa_entrada + ': ' + dfmtY(start) + '\n' + L.wa_saida + ': ' + dfmtY(end) + ' (' + nn + ' ' + L.sm_noites + ')';
    if (!res) m += '\n' + L.wa_est + ': ' + fmt(tot);
    if (OCASIAO) m += '\n' + OCASIAO;
    sum.go.href = WA + encodeURIComponent(m);
  }
  sum.clr.onclick = () => { start = end = null; render(); };
  $('calPrev').onclick = () => { view = new Date(view.getFullYear(), view.getMonth() - 1, 1); render(); };
  $('calNext').onclick = () => { view = new Date(view.getFullYear(), view.getMonth() + 1, 1); render(); };
  let rw = innerWidth; addEventListener('resize', () => { if (D && innerWidth !== rw) { rw = innerWidth; render(); } });
  document.querySelectorAll('.oc-link').forEach(a => a.addEventListener('click', () => {
    OCASIAO = L.wa_oc + ' ' + a.dataset.oc; if (D) summary();
    if (a.dataset.mes === '1' && D) { view = new Date(today.getFullYear() + (today.getMonth() > 1 ? 1 : 0), 1, 1); render(); }
  }));
  fetch('/disponibilidade.json', { cache: 'no-cache' }).then(r => r.json()).then(j => {
    D = j; view = new Date(today.getFullYear(), today.getMonth(), 1);
    lastM = parse(j.fim); lastM = new Date(lastM.getFullYear(), lastM.getMonth(), 1);
    $('calUpd').textContent = L.cal_upd.replace('{d}', parse(j.atualizado).toLocaleDateString(LOC));
    render();
  }).catch(() => { months.innerHTML = `<p>${L.cal_err}</p>`; document.querySelector('.calnav').hidden = true; });
})();
