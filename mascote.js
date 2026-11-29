// Mascote Arial: o robozinho "cabeça de console" que conversa com quem visita o site.
// - #mascote-topo: o mascote acena, dá dicas dos jogos e, se a pessoa clicar, recomenda um jogo e mostra o vídeo dele jogando.
// - [data-mascote-video="id"]: abre o vídeo do mascote jogando aquele jogo (com som, numa janela).
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const naHome = !!document.getElementById('turma');
  const link = (id) => (naHome ? `#${id}` : `/#${id}`);

  const JOGOS = {
    gol: { nome: 'Gol de Placa', dica: 'Bate o pênalti no ângulo ou vira goleiro e defende no último minuto! ⚽', rec: 'Pênalti e falta em 3D: você bate ou defende, e ainda joga online com um amigo.' },
    golaco: { nome: 'Golaço Total', dica: 'Futsal e futebol de areia 5 contra 5, com drible e chute carregado! ⚽', rec: 'Futsal raiz: passe, drible, chute carregado e torneio de seleções. Dá para jogar em 2 no mesmo celular.' },
    volei: { nome: 'Vôlei Total', dica: 'Já soltou a Super Cortada no Vôlei Total? 🏐', rec: 'Vôlei de quadra 6 contra 6 e de praia 2 contra 2, com a Super Cortada. Também dá para jogar em 2.' },
    deicida: { nome: 'Deicida', dica: 'Um mortal contra os deuses de 11 mitologias. Encara? ⚔️', rec: 'Ação cinematográfica: um mortal contra os deuses de 11 mitologias. Baixar é grátis.' },
    rota: { nome: 'Rota Estelar', dica: 'São 31 planetas de verdade no Rota Estelar. Partiu espaço? 🚀', rec: 'Nave, chefões gigantes e 31 planetas de verdade, do Sol até o planeta mais distante.' },
    xodo: { nome: 'Xodó', dica: 'O Xodó é um bichinho virtual com bichos do Brasil, e ele nunca morre! 🐾', rec: 'Bichinho virtual igual ao chaveirinho dos anos 90, com capivara, mico e tatu. E ele nunca morre.' },
    esconde: { nome: 'Esconde-Esconde', dica: 'No Esconde-Esconde dá para se esconder até atrás da lua! 🌙', rec: 'Esconde-esconde em 24 lugares, contra a máquina ou contra um amigo no mesmo celular.' },
    turma: { nome: 'Turma Arial', dica: 'A Turma Arial é grátis: sorteia os times e marca o placar da pelada! 👫', rec: 'Grátis: sorteia os times, marca o placar e tem um minijogo de cada jogo da Arial Gamer.' },
    acervo: { nome: 'Acervo', dica: 'Coleciona alguma coisa? O Acervo organiza e mostra quanto vale! 🗂️', rec: 'Organiza relógios, moedas, selos, discos e cards, e mostra quanto a coleção vale.' },
  };
  const GOSTOS = [
    ['⚽ Futebol', ['gol', 'golaco']],
    ['🏐 Vôlei', ['volei']],
    ['⚔️ Aventura', ['deicida']],
    ['🚀 Espaço', ['rota']],
    ['🐾 Bichinho', ['xodo']],
    ['👫 Com a turma', ['turma', 'esconde']],
    ['🗂️ Colecionar', ['acervo']],
  ];

  const ROBO = `<svg viewBox="30 24 240 296" aria-hidden="true" focusable="false">
<defs><linearGradient id="mg-ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#eb9a14"/></linearGradient>
<radialGradient id="mg-tela" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#3b4ca6"/><stop offset="1" stop-color="#121842"/></radialGradient>
<linearGradient id="mg-azul" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f53be"/><stop offset="1" stop-color="#28368c"/></linearGradient></defs>
<g class="m-corpo">
<line x1="150" y1="80" x2="150" y2="54" stroke="#1b1238" stroke-width="5" stroke-linecap="round"/>
<path class="m-estrela" d="M150 30 Q150 44 164 44 Q150 44 150 58 Q150 44 136 44 Q150 44 150 30Z" fill="#ff5fa8" stroke="#1b1238" stroke-width="2.5" stroke-linejoin="round"/>
<g class="m-braco"><path d="M104 232 Q72 222 64 190" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M104 232 Q72 222 64 190" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="63" cy="184" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/></g>
<path d="M196 232 Q226 246 230 270" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M196 232 Q226 246 230 270" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="231" cy="275" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="116" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/><rect x="160" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="108" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/><rect x="154" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="98" y="204" width="104" height="84" rx="28" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="4"/>
<circle cx="150" cy="242" r="15" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3"/><path d="M150 232 Q150 242 160 242 Q150 242 150 252 Q150 242 140 242 Q150 242 150 232Z" fill="#fff"/>
<rect x="40" y="82" width="220" height="122" rx="58" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="4"/>
<rect x="92" y="98" width="116" height="90" rx="18" fill="url(#mg-tela)" stroke="#1b1238" stroke-width="3"/>
<g class="m-rosto">
<g class="m-olhos"><ellipse cx="128" cy="138" rx="13" ry="17" fill="#fff"/><ellipse cx="172" cy="138" rx="13" ry="17" fill="#fff"/>
<g class="m-pupilas"><circle cx="131" cy="141" r="7.5" fill="#1b1238"/><circle cx="175" cy="141" r="7.5" fill="#1b1238"/><circle cx="134" cy="136" r="2.6" fill="#fff"/><circle cx="178" cy="136" r="2.6" fill="#fff"/></g></g>
<ellipse cx="110" cy="164" rx="7" ry="4" fill="#ff5fa8" opacity=".65"/><ellipse cx="190" cy="164" rx="7" ry="4" fill="#ff5fa8" opacity=".65"/>
<path class="m-sorriso" d="M134 164 Q150 178 166 164" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>
<path class="m-fala" d="M136 161 Q150 186 164 161Z" fill="#ff6fae" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>
</g>
<g class="m-feliz"><path d="M115 143 L128 128 L141 143 M159 143 L172 128 L185 143" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M131 155 L169 155 Q169 175 150 175 Q131 175 131 155Z" fill="#ff6fae" stroke="#fff" stroke-width="3"/></g>
<path d="M59 126 h14 v9 h9 v14 h-9 v9 h-14 v-9 h-9 v-14 h9z" fill="#fff" stroke="#1b1238" stroke-width="3" stroke-linejoin="round"/>
<circle cx="234" cy="130" r="8" fill="#f9ce34" stroke="#1b1238" stroke-width="2.5"/><circle cx="222" cy="143" r="8" fill="#ff5fa8" stroke="#1b1238" stroke-width="2.5"/><circle cx="246" cy="143" r="8" fill="#3ccf5a" stroke="#1b1238" stroke-width="2.5"/><circle cx="234" cy="156" r="8" fill="#5b8cff" stroke="#1b1238" stroke-width="2.5"/>
</g></svg>`;

  // ---------- janela do vídeo ----------
  let modal;
  function abrirVideo(id, depois) {
    if (!modal) {
      modal = document.createElement('dialog');
      modal.className = 'masc-modal';
      modal.innerHTML = '<button class="masc-fechar" type="button" aria-label="Fechar o vídeo">×</button><video controls playsinline preload="none"></video><p class="masc-legenda"></p>';
      document.body.appendChild(modal);
      const v = modal.querySelector('video');
      modal.querySelector('.masc-fechar').addEventListener('click', () => modal.close());
      modal.addEventListener('click', (e) => { if (e.target === modal) modal.close(); });
      modal.addEventListener('close', () => { v.pause(); v.removeAttribute('src'); v.load(); });
    }
    const v = modal.querySelector('video');
    const nome = id === 'apresenta' ? 'Prazer, Mascote Arial!' : `O Mascote joga ${JOGOS[id] ? JOGOS[id].nome : ''}`;
    v.poster = `/media/mascote/${id}.jpg`;
    v.src = `/media/mascote/${id}.mp4`;
    v.setAttribute('aria-label', nome);
    const leg = modal.querySelector('.masc-legenda');
    leg.innerHTML = '';
    leg.append(nome);
    if (JOGOS[id]) { const a = document.createElement('a'); a.href = link(id); a.textContent = 'Ver o jogo →'; a.addEventListener('click', () => modal.close()); leg.append(' · ', a); }
    modal.showModal();
    v.play().catch(() => {});
    if (depois) modal.addEventListener('close', depois, { once: true });
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-mascote-video]');
    if (!b) return;
    e.preventDefault();
    abrirVideo(b.dataset.mascoteVideo);
  });

  // ---------- o mascote que conversa ----------
  function montar(el) {
    el.innerHTML = `<button class="masc-bot" type="button" aria-label="Conversar com o Mascote Arial"><span class="masc-pulo">${ROBO}</span></button>
<div class="masc-balao"><p class="masc-fala" aria-live="polite"></p><div class="masc-acoes"></div></div>`;
    const bot = el.querySelector('.masc-bot'), pulo = el.querySelector('.masc-pulo');
    const fala = el.querySelector('.masc-fala'), acoes = el.querySelector('.masc-acoes');
    const pupilas = el.querySelector('.m-pupilas');
    let timer = 0, digita = 0, dicaI = Math.floor(Math.random() * 9);

    const comemora = () => {
      if (reduce) return;
      pulo.classList.remove('pula'); void pulo.offsetWidth; pulo.classList.add('pula');
      bot.classList.add('feliz'); setTimeout(() => bot.classList.remove('feliz'), 1400);
    };
    // escreve a fala aos poucos, com a boca mexendo
    const diz = (html) => {
      clearInterval(digita);
      fala.innerHTML = html;
      if (reduce) return;
      const total = fala.textContent.length;
      const nos = []; const w = document.createTreeWalker(fala, NodeFilter.SHOW_TEXT); while (w.nextNode()) nos.push([w.currentNode, w.currentNode.textContent]);
      nos.forEach(([n]) => (n.textContent = ''));
      let k = 0; bot.classList.add('falando');
      digita = setInterval(() => {
        k += 2; let r = k;
        for (const [n, t] of nos) { n.textContent = t.slice(0, Math.max(0, r)); r -= t.length; }
        if (k >= total) { clearInterval(digita); bot.classList.remove('falando'); }
      }, 22);
    };
    const botao = (rotulo, fn, cls = '') => { const b = document.createElement('button'); b.type = 'button'; b.className = cls; b.textContent = rotulo; b.addEventListener('click', fn); return b; };
    const ancora = (rotulo, href, cls = '') => { const a = document.createElement('a'); a.href = href; a.className = cls; a.textContent = rotulo; return a; };

    const dica = () => {
      const ids = Object.keys(JOGOS); const id = ids[dicaI++ % ids.length];
      diz(JOGOS[id].dica.replace(JOGOS[id].nome, `<b>${JOGOS[id].nome}</b>`));
      acoes.replaceChildren(ancora('Ver o jogo', link(id)), botao('▶ Me ver jogando', () => abrirVideo(id), 'sec'), botao('💬 Me indica um jogo', perguntar, 'sec'));
      clearTimeout(timer); timer = setTimeout(dica, 7000);
    };
    const perguntar = () => {
      clearTimeout(timer); comemora();
      diz('Bora! Que tipo de jogo você curte?');
      acoes.replaceChildren(...GOSTOS.map(([r, ids]) => botao(r, () => indicar(ids, 0))));
    };
    const indicar = (ids, i) => {
      clearTimeout(timer); comemora();
      const id = ids[i % ids.length], j = JOGOS[id];
      diz(`Então o seu é o <b>${j.nome}</b>! ${j.rec}`);
      const lista = [ancora('Ver o jogo', link(id)), botao('▶ Me ver jogando', () => abrirVideo(id), 'sec')];
      if (ids.length > 1) lista.push(botao('Outro', () => indicar(ids, i + 1), 'sec'));
      lista.push(botao('↺ Recomeçar', perguntar, 'sec'));
      acoes.replaceChildren(...lista);
    };

    bot.addEventListener('click', perguntar);
    bot.addEventListener('pointerenter', comemora);
    el.addEventListener('focusin', () => clearTimeout(timer));
    // os olhos seguem o mouse (ou o dedo)
    if (!reduce) addEventListener('pointermove', (e) => {
      const r = bot.getBoundingClientRect(); if (!r.width) return;
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height * 0.36);
      const d = Math.hypot(dx, dy) || 1, m = Math.min(1, d / 300);
      pupilas.setAttribute('transform', `translate(${((dx / d) * 4.5 * m).toFixed(1)} ${((dy / d) * 5 * m).toFixed(1)})`);
    }, { passive: true });

    diz(`Oi! Eu sou o <b>Mascote Arial</b> e jogo todos os jogos daqui. Quer uma dica?`);
    acoes.replaceChildren(botao('💬 Me indica um jogo', perguntar), botao('▶ Me conhecer', () => abrirVideo('apresenta'), 'sec'));
    timer = setTimeout(dica, 6500);
  }
  document.querySelectorAll('[data-mascote]').forEach(montar);
})();
