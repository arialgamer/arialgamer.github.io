/* Leva a etiqueta de origem (utm_source, utm_medium, utm_campaign) do endereço da página para os botões do Google Play.
   O Play Console mostra visitas e instalações por etiqueta (Aquisição, canais rastreados por UTM).
   Nada é guardado nem enviado pelo site. */
(() => {
  const q = new URLSearchParams(location.search);
  const limpo = v => (v || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 40);
  const utm = ['utm_source', 'utm_medium', 'utm_campaign'].map(k => [k, limpo(q.get(k))]).filter(p => p[1]);
  if (!utm.some(p => p[0] === 'utm_source')) return;
  const ref = encodeURIComponent(utm.map(p => p.join('=')).join('&'));
  document.querySelectorAll('a[href^="https://play.google.com/store/apps/details?id="]').forEach(a => {
    if (!a.href.includes('referrer=')) a.href += '&referrer=' + ref;
  });
})();
