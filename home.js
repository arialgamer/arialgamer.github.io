// Home repaginada: menu "Jogos ▾" e o vídeo curto dos cartões ao passar o mouse (só no computador).
(() => {
  const drop = document.querySelector('.nav .drop');
  if (drop) {
    const b = drop.querySelector('.drop-btn');
    const poe = (a) => { drop.classList.toggle('aberto', a); b.setAttribute('aria-expanded', a); };
    b.addEventListener('click', (e) => { e.stopPropagation(); if (innerWidth > 1260) poe(!drop.classList.contains('aberto')); });
    document.addEventListener('click', (e) => { if (!drop.contains(e.target)) poe(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && drop.classList.contains('aberto')) { poe(false); b.focus(); } });
    drop.querySelectorAll('.sub a').forEach((a) => a.addEventListener('click', () => poe(false)));
  }

  // Cartões dos jogos e apps: clicar em qualquer parte (imagem, texto, "Ver o jogo →") abre a página do jogo.
  // O link do nome sozinho só cobria o cabeçalho do cartão; os ícones das lojas continuam abrindo a loja.
  document.querySelectorAll('.cards .card').forEach((c) => {
    const a = c.querySelector('h3 a[href]');
    if (!a) return;
    c.style.cursor = 'pointer';
    c.addEventListener('click', (e) => {
      if (e.target.closest('a, button') || String(getSelection()).length) return;
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button === 1) open(a.href, '_blank', 'noopener');
      else location.href = a.href;
    });
    c.addEventListener('auxclick', (e) => { if (e.button === 1 && !e.target.closest('a, button')) open(a.href, '_blank', 'noopener'); });
  });

  const comMouse = matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!comMouse) return;
  document.querySelectorAll('.card[data-video]').forEach((c) => {
    let v = null;
    const caixa = c.querySelector('.card-img');
    c.addEventListener('mouseenter', () => {
      if (!v) {
        v = document.createElement('video');
        v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
        v.setAttribute('aria-hidden', 'true');
        v.src = c.dataset.video;
        caixa.appendChild(v);
      }
      v.currentTime = 0;
      v.play().then(() => c.classList.add('tocando')).catch(() => {});
    });
    c.addEventListener('mouseleave', () => { c.classList.remove('tocando'); if (v) v.pause(); });
  });
})();
