/* Medição de visitas (Google Analytics 4). Só carrega depois do "Aceitar".
   Conversão: whatsapp_click. O link do WhatsApp não é enviado, porque pode levar o nome da pessoa. */
(function () {
  var ID = 'G-FP9GJKV5PS', HOSTS = ['domusjurere.com', 'www.domusjurere.com'], K = 'medicao_ok';
  var teste = /[?&]teste-medicao\b/.test(location.search);
  if (HOSTS.indexOf(location.hostname) < 0 && !teste) return;
  var T = {
    pt: ['Usamos cookies só para medir as visitas ao site.', 'Aceitar', 'Recusar', 'Aviso de cookies'],
    en: ['We use cookies only to measure visits to this site.', 'Accept', 'Decline', 'Cookie notice'],
    es: ['Usamos cookies solo para medir las visitas al sitio.', 'Aceptar', 'Rechazar', 'Aviso de cookies'],
    he: ['אנחנו משתמשים בעוגיות רק כדי למדוד ביקורים באתר.', 'אישור', 'דחייה', 'הודעת עוגיות']
  };
  var lang = (document.documentElement.lang || 'pt').slice(0, 2), t = T[lang] || T.pt;
  var escolha = null; try { escolha = localStorage.getItem(K); } catch (e) {}

  function carrega() {
    if (window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date());
    gtag('config', ID, { allow_google_signals: false });
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID; document.head.appendChild(s);
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="wa.me/"]');
    if (!a || e.defaultPrevented || !window.gtag) return;
    gtag('event', 'whatsapp_click', { botao: (a.id || a.textContent || a.className || 'flutuante').trim().replace(/\s+/g, ' ').slice(0, 60), idioma: lang });
  });

  function aviso() {
    var b = document.createElement('div');
    b.setAttribute('role', 'region'); b.setAttribute('aria-label', t[3]);
    // no celular fica em cima, para não cobrir o botão do WhatsApp
    b.style.cssText = 'position:fixed;left:12px;' + (innerWidth < 700 ? 'right:12px;top:98px;' : 'right:84px;bottom:12px;') + 'z-index:95;max-width:470px;background:#0B3D6B;color:#fff;border-radius:12px;padding:10px 12px 10px 16px;box-shadow:0 12px 34px rgba(0,0,0,.28);font-size:14px;line-height:1.4;display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center';
    var p = document.createElement('span'); p.textContent = t[0]; p.style.cssText = innerWidth < 700 ? 'flex:1 1 100%' : 'flex:1 1 190px'; b.appendChild(p);
    [[t[2], 'nao', 'background:transparent;color:#fff;border:1px solid rgba(255,255,255,.6)'], [t[1], 'sim', 'background:#fff;color:#0B3D6B;border:1px solid #fff']].forEach(function (o) {
      var x = document.createElement('button'); x.type = 'button'; x.textContent = o[0];
      x.style.cssText = o[2] + ';border-radius:22px;min-height:44px;padding:0 16px;font:inherit;font-weight:600;cursor:pointer';
      x.addEventListener('click', function () { try { localStorage.setItem(K, o[1]); } catch (e) {} b.remove(); if (o[1] === 'sim') carrega(); });
      b.appendChild(x);
    });
    document.body.appendChild(b);
  }

  function inicia() { if (escolha === 'sim') carrega(); else if (escolha !== 'nao') setTimeout(aviso, 2600); }
  function pronto() { document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', inicia) : inicia(); }
  // página carregada antes da hora pelo navegador não conta visita
  document.prerendering ? document.addEventListener('prerenderingchange', pronto, { once: true }) : pronto();
})();
