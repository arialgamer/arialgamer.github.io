/* Promoção de fim de ano 2026: mostra no site o que está no ar nas lojas e some sozinha na data.
   Valores conferidos nas lojas em 23/12/2026 (Brasil e exterior):
   - Deicida, jogo completo: 50% nas duas lojas, em todos os países, até 08/01/2027. No Google Play o desconto está no
     preço padrão (o jogo não lê ofertas); conferido no celular em 23/12: a compra sai por R$ 24,90.
   - Golaço, Rota, Vôlei e Gol de Placa: 30% no Google Play, em todos os países, até 02/01/2027;
     no iPhone o desconto é só no Brasil, até 08/01/2027.
   Sem JavaScript, ou depois das datas, a página mostra o preço normal que já está no HTML. */
(function () {
  const FIM_PLAY = Date.parse('2027-01-03T00:00:00-03:00');
  const FIM_TUDO = Date.parse('2027-01-08T00:00:00-03:00'); // a App Store volta ao preço normal no dia 08/01
  const DEICIDA_ANDROID = true;
  const agora = Date.now();
  if (agora >= FIM_TUDO) return;
  const play = agora < FIM_PLAY;

  const partes = location.pathname.split('/').filter(p => p && p !== 'index.html');
  const idiomas = ['en', 'es', 'fr', 'de', 'it', 'ja', 'zh'];
  const lang = idiomas.includes(partes[0]) ? partes.shift() : 'pt';
  const pagina = partes[0] || '';
  const br = lang === 'pt';

  // preço normal, no Android e no iPhone (Brasil)
  const JOGOS = {
    'golaco': ['R$ 4,90', 'R$ 3,43', 'R$ 3,50'],
    'rota-estelar': ['R$ 4,90', 'R$ 3,43', 'R$ 3,50'],
    'volei-total': ['R$ 4,90', 'R$ 3,43', 'R$ 3,50'],
    'gol-de-placa': ['R$ 3,90', 'R$ 2,73', 'R$ 2,90']
  };
  const T = {
    pt: { deicida: 'Jogo completo com 50% de desconto até 08/01', faixa: 'Promoção de fim de ano', ate: 'até 08/01' },
    en: { play: '30% off on Google Play until Jan 2', curto: '−30% on Google Play', deicida: 'Full game 50% off until Jan 8', faixa: 'Year-end sale', ate: '50% off until Jan 8' },
    es: { play: '30% de descuento en Google Play hasta el 2/1', curto: '−30% en Google Play', deicida: 'Juego completo con 50% de descuento hasta el 8/1', faixa: 'Promoción de fin de año', ate: '50% de descuento hasta el 8/1' },
    fr: { play: '−30 % sur Google Play jusqu’au 2 janvier', curto: '−30 % sur Google Play', deicida: 'Jeu complet à −50 % jusqu’au 8 janvier', faixa: 'Promo de fin d’année', ate: '−50 % jusqu’au 8 janvier' },
    de: { play: '30 % Rabatt bei Google Play bis 2. Januar', curto: '−30 % bei Google Play', deicida: 'Vollversion mit 50 % Rabatt bis 8. Januar', faixa: 'Jahresend-Aktion', ate: '50 % Rabatt bis 8. Januar' },
    it: { play: '30% di sconto su Google Play fino al 2 gennaio', curto: '−30% su Google Play', deicida: 'Gioco completo al 50% fino all’8 gennaio', faixa: 'Promo di fine anno', ate: '50% di sconto fino all’8 gennaio' },
    ja: { play: 'Google Playで30%オフ（1月2日まで）', curto: 'Google Playで30%オフ', deicida: '完全版が50%オフ（1月8日まで）', faixa: '年末年始セール', ate: '50%オフ（1月8日まで）' },
    zh: { play: 'Google Play 七折，截至 1 月 2 日', curto: 'Google Play 七折', deicida: '完整版五折，截至 1 月 8 日', faixa: '年末促销', ate: '五折，截至 1 月 8 日' }
  }[lang];

  if (!DEICIDA_ANDROID) {
    const so = { pt: ' no iPhone', en: ' on iPhone', es: ' en iPhone', fr: ' sur iPhone', de: ' auf dem iPhone', it: ' su iPhone', ja: '（iPhone）', zh: '（iPhone）' }[lang];
    T.deicida += so;
    T.ate = so.trim() + ' ' + T.ate;
  }

  const css = document.createElement('style');
  css.textContent =
    '.price.promo{display:inline-block;line-height:1.4;background:linear-gradient(135deg,#c8102e,#8e0b20);color:#fff;margin-left:6px}' +
    '.price s,.card-preco s,td.pr s,td.v s{opacity:.65;font-weight:600;margin-right:4px}' +
    '.card-preco .promo-loja{display:block;font-size:.72em;font-weight:700;opacity:.9}' +
    '.promo-faixa{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;margin:0 0 22px;padding:14px 18px;border-radius:14px;background:linear-gradient(135deg,rgba(200,16,46,.34),rgba(142,11,32,.2));border:1px solid rgba(255,120,130,.4);line-height:1.45}' +
    '.promo-faixa a{color:inherit;font-weight:700}' +
    'td.pr small,td.v small{display:block;font-weight:600;font-size:12px;opacity:.85;white-space:normal}' +
    '@media (max-width:820px){.precos-deicida td.v:has(s){white-space:normal}.precos-deicida td.v s{display:block;margin:0}}'; // no celular o preço antigo fica em cima do novo, para a tabela caber na tela
  document.head.appendChild(css);

  const chip = html => { const s = document.createElement('span'); s.className = 'price promo'; s.innerHTML = html; return s; };
  const depoisDosSelos = (raiz, el) => { const l = raiz.querySelectorAll('.price:not(.promo)'); if (l.length) l[l.length - 1].after(el); };
  const precos = j => play ? `${j[1]} no Android e ${j[2]} no iPhone` : `${j[2]} no iPhone`;
  const main = document.querySelector('main');
  if (!main) return;

  // Página do Deicida
  if (pagina === 'deicida') {
    depoisDosSelos(main, chip('🎄 ' + T.deicida + (br ? ': <s>R$ 49,99</s> R$ 24,90' : '')));
    const v = main.querySelector('.precos-deicida tr.passe td.v');
    if (v) v.innerHTML = br ? (DEICIDA_ANDROID ? '<s>R$&nbsp;49,99</s> R$&nbsp;24,90<small>' + T.ate + '</small>' : 'R$&nbsp;49,99<small>🎄 R$&nbsp;24,90 ' + T.ate + '</small>') : v.innerHTML + '<small>🎄 ' + T.ate + '</small>';
    return;
  }

  // Página de um dos 4 jogos pagos
  const jogo = JOGOS[pagina];
  if (jogo) {
    if (br) depoisDosSelos(main, chip(`🎄 <s>${jogo[0]}</s> ` + (play ? `${jogo[1]} no Android até 02/01 · ${jogo[2]} no iPhone até 08/01` : `${jogo[2]} no iPhone até 08/01`)));
    else if (play) depoisDosSelos(main, chip('🎄 ' + T.play));
    return;
  }

  // Página inicial
  if (pagina) return;
  const heroi = main.querySelector('.hero');
  if (heroi) depoisDosSelos(heroi, chip('🎄 ' + T.deicida));
  const base = br ? '/' : '/' + lang + '/';
  if (br || play) {
    for (const slug in JOGOS) {
      const j = JOGOS[slug];
      const link = main.querySelector('.card h3 a[href="' + base + slug + '/"]');
      const selo = link && link.closest('.card').querySelector('.card-preco');
      if (selo) {
        if (br) selo.innerHTML = selo.textContent.trim().split(' ')[0] + ` <s>${j[0]}</s> ${play ? j[1] : j[2]}<span class="promo-loja">${play ? 'Android · iPhone ' + j[2] : 'no iPhone'}</span>`;
        else selo.insertAdjacentHTML('beforeend', '<span class="promo-loja">🎄 ' + T.curto + '</span>');
      }
      const linha = main.querySelector('table.precos a[href="' + base + slug + '/"]');
      const pr = linha && linha.closest('tr').querySelector('td.pr');
      if (pr && br) pr.innerHTML = `<s>${j[0]}</s><small>${precos(j)}</small>`;
    }
  }
  const cartoes = main.querySelector('.cards');
  if (cartoes) {
    const nome = s => { const a = main.querySelector('.card h3 a[href="' + base + s + '/"]'); return a ? '<a href="' + base + s + '/">' + a.textContent + '</a>' : ''; };
    const f = document.createElement('p');
    f.className = 'promo-faixa';
    const quatro = Object.keys(JOGOS).map(nome).filter(Boolean).join(br || !['ja', 'zh'].includes(lang) ? ', ' : '、');
    f.innerHTML = '<b>🎄 ' + T.faixa + '</b><span><a href="' + base + 'deicida/">Deicida</a>: ' + T.deicida + '</span>' +
      (br ? `<span>${quatro}: ${play ? '30% no Android até 02/01 e preço menor no iPhone até 08/01' : 'preço menor no iPhone até 08/01'}</span>` : play ? `<span>${quatro}: ${T.play}</span>` : '');
    cartoes.before(f);
  }
})();
