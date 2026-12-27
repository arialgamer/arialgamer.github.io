/* Fotos embaixo de cada jogo viram vídeo: clicar (ou tocar) numa foto abre uma janela com o vídeo daquela cena.
   Vale também para as lutas contra o deus final de cada mitologia do Deicida (faixa .mitos e cartões .mito-foto).
   O vídeo só carrega no clique e começa sem som (dá para ligar nos controles). Fecha no X, clicando fora ou com Esc.
   Foto sem vídeo na lista continua como está.
   No computador (mouse), passar o mouse na foto já toca o vídeo ali mesmo, sem som e em loop, como os cartões da home;
   o clique continua abrindo a janela grande. No celular e com "reduzir movimento" fica só o clique. */
(() => {
  // foto (nome do arquivo, sem .jpg) → vídeo (em /media, sem .mp4)
  const VIDEO = {
    'deicida-foto-heroi': 'deicida-sobek', 'deicida-foto-anubis': 'deicida-julgamento', 'deicida-foto-mercado': 'deicida-mumias',
    'deicida-foto-sobek': 'deicida-sobek', 'deicida-foto-marduk': 'mitos/deicida-mito-02', 'deicida-foto-tonatiuh': 'deicida-batalha', 'deicida-foto-morrigan': 'mitos/deicida-mito-06', 'deicida-foto-jupiter': 'mitos/deicida-mito-09', 'deicida-foto-jardim': 'deicida-mumias', 'deicida-foto-templo': 'deicida-barca',
    'golaco-quadra': 'golaco-gol-quadra', 'golaco-areia': 'golaco-gol-areia', 'golaco-craque': 'fotos/golaco-craque', 'golaco-times': 'fotos/golaco-times',
    'rota-shot-mapa': 'fotos/rota-mapa', 'rota-shot-hangar': 'fotos/rota-hangar', 'rota-shot-catalogo': 'fotos/rota-catalogo', 'rota-shot-guardiao': 'rota-guardiao',
    'volei-quadra': 'volei-jogo-quadra-2', 'volei-praia': 'volei-jogo-praia-2', 'volei-craque': 'fotos/volei-craque', 'volei-conquistas': 'fotos/volei-conquistas',
    'gol-shot-craque': 'gol-craque', 'gol-shot-gol': 'gol-noite', 'gol-shot-falta': 'gol-falta-neve', 'gol-shot-goleiro': 'gol-defesa-chuva',
    'xodo-retro': 'xodo-jogo-retro-2', 'xodo-minijogos': 'xodo-jogo-minijogo-2', 'xodo-album': 'fotos/xodo-album', 'xodo-inicio': 'xodo-jogo-moderno-2',
    'acervo-shot-detalhe': 'fotos/acervo-detalhe', 'acervo-shot-identificar': 'fotos/acervo-identificar', 'acervo-shot-relatorio': 'fotos/acervo-relatorio', 'acervo-shot-colecao': 'fotos/acervo-colecao',
    'financas-shot-assistente': 'fotos/financas-assistente', 'financas-shot-lancamentos': 'fotos/financas-lancamento',
    'labirinto-foto-escudo': 'labirinto-video-dragao', 'labirinto-foto-papel': 'labirinto-video-papel', 'labirinto-foto-mundos': 'labirinto-video-mundos', 'labirinto-foto-floresta': 'labirinto-video-floresta', 'labirinto-foto-personagem': 'labirinto-video-personagem', 'labirinto-foto-vulcao': 'labirinto-video-vulcao', 'labirinto-foto-bola': 'labirinto-video-bola', 'labirinto-foto-criar': 'labirinto-video-criar',
  };
  // o Finanças e o Acervo têm os vídeos gravados em cada idioma do site (fotos/financas-assistente-de.mp4, fotos/acervo-colecao-de.mp4): fora do português, abre o do idioma da página
  const POR_IDIOMA = /^fotos\/(financas|acervo)-/;
  // o Labirinto tem os vídeos em português e em inglês (labirinto-video-gelo-en.mp4): fora do português, abre o inglês
  const SO_INGLES = /^labirinto-video-/;
  // a luta contra o deus final de cada uma das 11 mitologias do Deicida
  for (let i = 1; i <= 11; i++) { const n = String(i).padStart(2, '0'); VIDEO['deicida-mito-' + n] = 'mitos/deicida-mito-' + n; }
  const TXT = {
    pt: ['Fechar', 'Ver o vídeo'], en: ['Close', 'Watch the video'], es: ['Cerrar', 'Ver el vídeo'], de: ['Schließen', 'Video ansehen'],
    fr: ['Fermer', 'Voir la vidéo'], it: ['Chiudi', 'Guarda il video'], ja: ['閉じる', '動画を見る'], zh: ['关闭', '观看视频'],
  };
  // nome da foto sem pasta, sem extensão e sem o sufixo do idioma (xodo-album-en.jpg → xodo-album)
  const chave = (img) => img.getAttribute('src').split('/').pop().replace(/\.\w+$/, '').replace(/-(en|es|de|fr|it|ja|zh)$/, '');
  const IDIOMA = (document.documentElement.lang || 'pt').slice(0, 2);
  const [FECHAR, VER] = TXT[IDIOMA] || TXT.pt;

  const figuras = [...document.querySelectorAll('.shots figure, .mitos figure')].filter((f) => {
    const img = f.querySelector('img');
    return img && VIDEO[chave(img)];
  });
  // cartões das mitologias na página do Deicida: a foto fica dentro do <summary>, então ganha uma moldura própria
  const cartoes = [...document.querySelectorAll('img.mito-foto')].filter((img) => VIDEO[chave(img)]);
  if (!figuras.length && !cartoes.length) return;

  const css = document.createElement('style');
  css.textContent = `
  .tem-video { cursor: pointer; position: relative }
  .gv-previa { position: absolute; object-fit: cover; opacity: 0; transition: opacity .25s; pointer-events: none; z-index: 1; background: #000 }
  .tem-video.previa .gv-previa { opacity: 1 }
  .tem-video > figcaption { z-index: 2 } /* a legenda fica por cima do vídeo, como fica por cima da foto */
  .tem-video.previa::after { opacity: 0 }
  .gv-foto { display: block; position: relative; margin: 0 0 14px; border-radius: 14px }
  .gv-foto .mito-foto { margin: 0 }
  .tem-video::after { z-index: 2; content: ""; position: absolute; left: 50%; top: 50%; width: 58px; height: 58px; margin: -29px 0 0 -29px; border-radius: 50%;
    background: rgba(0,0,0,.5) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='white' d='M8 5.5v13l11-6.5z'/%3E%3C/svg%3E") 56% 50% / 30px no-repeat;
    border: 2px solid rgba(255,255,255,.85); box-shadow: 0 8px 24px rgba(0,0,0,.4); transition: transform .25s, background-color .25s; pointer-events: none }
  .mitos .tem-video::after { width: 46px; height: 46px; margin: -30px 0 0 -23px; background-size: 24px }
  /* celular e tablet: a foto deitada fica com uns 90 px de altura; o botão menor e no alto não cobre a legenda */
  @media (max-width: 960px) { .wide .shots .tem-video::after { width: 28px; height: 28px; top: 4px; margin: 0 0 0 -16px; background-size: 16px } }
  .tem-video:hover::after, .tem-video:focus-visible::after { transform: scale(1.12); background-color: rgba(0,0,0,.7) }
  .tem-video:focus-visible { outline: 3px solid var(--gold, #ffd23f); outline-offset: 3px }
  .gv { border: 0; padding: 0; background: transparent; max-width: min(94vw, 1100px); max-height: 92vh; overflow: visible; color: #fff }
  .gv::backdrop { background: rgba(5,4,12,.82); backdrop-filter: blur(6px) }
  .gv[open] { display: grid; gap: 10px; justify-items: center; animation: gv-entra .25s ease-out }
  @keyframes gv-entra { from { opacity: 0; transform: scale(.96) } }
  .gv video { display: block; max-width: min(94vw, 1100px); max-height: calc(92vh - 60px); width: auto; height: auto; border-radius: 18px; background: #000;
    box-shadow: 0 30px 80px rgba(0,0,0,.6), 0 0 0 1px rgba(255,255,255,.12) }
  .gv p { margin: 0; font: 700 16px/1.3 var(--body, system-ui, sans-serif); text-align: center; text-shadow: 0 2px 8px rgba(0,0,0,.6) }
  .gv button { position: absolute; top: 10px; right: 10px; z-index: 1; width: 42px; height: 42px; border-radius: 50%; border: 0; cursor: pointer;
    background: rgba(255,255,255,.94); color: #111; font: 700 20px/1 system-ui, sans-serif; box-shadow: 0 6px 18px rgba(0,0,0,.45) }
  @media (prefers-reduced-motion: reduce) { .gv[open] { animation: none } .tem-video::after { transition: none } }`;
  document.head.appendChild(css);

  const dlg = document.createElement('dialog');
  dlg.className = 'gv';
  dlg.innerHTML = `<button type="button" aria-label="${FECHAR}">✕</button><video controls muted loop playsinline preload="none"></video><p></p>`;
  document.body.appendChild(dlg);
  const video = dlg.querySelector('video');
  const legenda = dlg.querySelector('p');
  const fechar = () => dlg.close();
  dlg.querySelector('button').addEventListener('click', fechar);
  dlg.addEventListener('click', (e) => { if (e.target === dlg) fechar(); });
  dlg.addEventListener('close', () => { video.pause(); video.removeAttribute('src'); video.load(); });

  // nos mitos a legenda é o texto da foto ("Luta contra Rá no Deicida"); a cópia da faixa (alt vazio) usa o da original
  const ALT = {};
  for (const f of figuras) { const img = f.querySelector('img'); if (img.alt) ALT[chave(img)] = img.alt; }
  const legendaDe = (fig) => {
    const img = fig.querySelector('img');
    const cap = (fig.querySelector('figcaption') || {}).textContent || '';
    return (fig.closest('.mitos') && ALT[chave(img)]) || cap || img.alt || '';
  };

  function abrir(fig) {
    const img = fig.querySelector('img');
    abrirVideo(img, chave(img), legendaDe(fig));
  }

  const arquivoDe = (nome) => VIDEO[nome] + (IDIOMA === 'pt' || !TXT[IDIOMA] ? '' : POR_IDIOMA.test(VIDEO[nome]) ? '-' + IDIOMA : SO_INGLES.test(VIDEO[nome]) ? '-en' : '');

  // prévia ao passar o mouse (só computador com mouse e sem "reduzir movimento")
  const COM_MOUSE = matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  const previas = [];
  function previa(caixa, img) {
    if (!COM_MOUSE) return;
    let v = null, dentro = false;
    caixa.addEventListener('mouseenter', () => {
      dentro = true;
      if (!v) {
        v = document.createElement('video');
        v.className = 'gv-previa';
        v.muted = true; v.defaultMuted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
        v.setAttribute('aria-hidden', 'true');
        v.src = '/media/' + arquivoDe(chave(img)) + '.mp4';
        caixa.appendChild(v);
        previas.push(() => { dentro = false; caixa.classList.remove('previa'); v.pause(); });
      }
      // cobre exatamente a foto (a legenda embaixo continua à mostra)
      Object.assign(v.style, { left: img.offsetLeft + 'px', top: img.offsetTop + 'px', width: img.offsetWidth + 'px', height: img.offsetHeight + 'px',
        borderRadius: getComputedStyle(img).borderRadius });
      v.currentTime = 0;
      v.play().then(() => { if (dentro) caixa.classList.add('previa'); else v.pause(); }).catch(() => {});
    });
    caixa.addEventListener('mouseleave', () => { dentro = false; caixa.classList.remove('previa'); if (v) v.pause(); });
  }

  function abrirVideo(img, nome, texto) {
    previas.forEach((parar) => parar());
    video.poster = img.currentSrc || img.src;
    video.src = '/media/' + arquivoDe(nome) + '.mp4';
    video.setAttribute('aria-label', texto);
    legenda.textContent = texto;
    dlg.showModal();
    video.muted = true;
    video.play().catch(() => {});
  }

  for (const fig of figuras) {
    const texto = legendaDe(fig);
    fig.classList.add('tem-video');
    fig.addEventListener('click', () => abrir(fig));
    previa(fig, fig.querySelector('img'));
    // a cópia da faixa que gira (aria-hidden) também abre no clique, mas fica fora do teclado e do leitor de tela
    if (fig.closest('[aria-hidden="true"]')) continue;
    fig.tabIndex = 0;
    fig.setAttribute('role', 'button');
    fig.setAttribute('aria-label', `${VER}: ${texto}`);
    fig.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); abrir(fig); } });
  }

  for (const img of cartoes) {
    const moldura = document.createElement('span');
    moldura.className = 'gv-foto tem-video';
    img.replaceWith(moldura);
    moldura.appendChild(img);
    moldura.tabIndex = 0;
    moldura.setAttribute('role', 'button');
    moldura.setAttribute('aria-label', `${VER}: ${img.alt}`);
    // a foto abre o vídeo; o resto do cartão continua abrindo a lista de deuses
    const ver = (e) => { e.preventDefault(); e.stopPropagation(); abrirVideo(img, chave(img), img.alt); };
    moldura.addEventListener('click', ver);
    previa(moldura, img);
    moldura.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') ver(e); });
  }
})();
