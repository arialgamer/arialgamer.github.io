# Página de download das figurinhas de WhatsApp do Mascote Arial (só em português: as figurinhas têm texto em pt).
# Lê media/mascote/figurinhas/lista.json e grava mascote/figurinhas/index.html.   python _paginas/figurinhas.py
import json, os
from html import escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
M = "/media/mascote/figurinhas/"
LISTA = json.load(open("media/mascote/figurinhas/lista.json", encoding="utf8"))
ZIP_MB = os.path.getsize("media/mascote/figurinhas/figurinhas-mascote-arial.zip") / 1e6
ZIP_TXT = f"{ZIP_MB:.1f}".replace(".", ",")
TOPO = ["oi", "gol", "kkkk"]          # as 3 grandes do topo
POR_CHAVE = {f["chave"]: f for f in LISTA}

def cartao(i, f):
    return (f'        <li class="fig"><a class="fig-ver" href="{M}{f["png"]}" data-i="{i}">'
            f'<img src="{M}{f["mini"]}" alt="{escape(f["alt"])}" width="256" height="256" loading="lazy" decoding="async">'
            f'<span class="fig-nome">{escape(f["nome"])}</span></a>'
            f'<a class="fig-baixar" href="{M}{f["png"]}" download aria-label="Baixar a figurinha {escape(f["nome"])}">⬇ Baixar</a></li>')

topo = "\n".join(f'      <img class="t{k}" src="{M}{POR_CHAVE[c]["png"]}" alt="{escape(POR_CHAVE[c]["alt"])}" width="512" height="512">'
                 for k, c in enumerate(TOPO))
cartoes = "\n".join(cartao(i, f) for i, f in enumerate(LISTA))
dados = json.dumps([[M + f["png"], f["nome"], f["alt"]] for f in LISTA], ensure_ascii=False)
ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Arial Gamer", "item": "https://arialgamer.com.br/"},
    {"@type": "ListItem", "position": 2, "name": "Mascote Arial", "item": "https://arialgamer.com.br/mascote/"},
    {"@type": "ListItem", "position": 3, "name": "Figurinhas", "item": "https://arialgamer.com.br/mascote/figurinhas/"}]}, ensure_ascii=False)

PAGINA = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Figurinhas do Mascote Arial para WhatsApp | Arial Gamer</title>
<meta name="description" content="{len(LISTA)} figurinhas grátis do Mascote Arial, o robozinho da Arial Gamer, para usar no WhatsApp. Baixe e veja como pôr no seu celular.">
<link rel="canonical" href="https://arialgamer.com.br/mascote/figurinhas/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://arialgamer.com.br/mascote/figurinhas/">
<meta property="og:title" content="Figurinhas do Mascote Arial para WhatsApp">
<meta property="og:description" content="{len(LISTA)} figurinhas grátis do robozinho da Arial Gamer: Oi!, GOL!, GG, Bora jogar?, Kkkk e muito mais.">
<meta property="og:image" content="https://arialgamer.com.br{M}capa.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121640">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Figtree:wght@400;500;600;700&display=swap">
<script type="application/ld+json">{ld}</script>
<style>
:root {{ --bg: #0d0a20; --ink: #f6f2ff; --muted: #b8b0d6; --line: rgba(255,255,255,.1); --glass: rgba(255,255,255,.055); --gold: #ffd23f; --pink: #ff4fa3;
  --display: "Baloo 2", "Trebuchet MS", system-ui, sans-serif; --body: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif; color-scheme: dark }}
* {{ box-sizing: border-box }}
html {{ background: var(--bg) }}
body {{ margin: 0; color: var(--ink); font: 17px/1.55 var(--body); background: radial-gradient(1200px 700px at 50% -10%, #2b3a86 0%, #121640 45%, var(--bg) 80%) no-repeat; min-height: 100vh }}
h1, h2, h3 {{ font-family: var(--display); line-height: 1.05; margin: 0 }}
a {{ color: inherit }}
.wrap {{ width: min(1120px, 100% - 40px); margin: 0 auto }}
.nav {{ position: sticky; top: 0; z-index: 20; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); background: rgba(13,10,32,.62); border-bottom: 1px solid var(--line); padding-top: env(safe-area-inset-top, 0px) }}
.nav .wrap {{ display: flex; align-items: center; gap: 16px; min-height: 68px }}
.brand {{ display: flex; align-items: center; gap: 10px; font: 800 21px/1 var(--display); text-decoration: none }}
.brand img {{ width: 38px; height: 38px; border-radius: 10px }}
.nav .voltar {{ margin-left: auto; font-weight: 600; font-size: 15px; color: var(--muted); text-decoration: none }}
.nav .voltar:hover {{ color: var(--ink) }}
.eyebrow {{ font-weight: 700; font-size: 13px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); margin: 0 0 10px }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 52px; padding: 0 22px; border-radius: 16px; font-weight: 700; text-decoration: none; background: var(--glass); border: 1px solid var(--line); color: var(--ink); font-size: 16px; cursor: pointer; transition: transform .2s }}
.btn:hover {{ transform: translateY(-2px) }}
.btn.forte {{ background: linear-gradient(90deg, #ffd23f, #ff8a1f); color: #1b1238; border: 0 }}
.btn small {{ font-weight: 600; opacity: .75 }}
/* topo */
.topo {{ display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; padding: 60px 0 30px }}
.topo h1 {{ font-size: clamp(44px, 6.4vw, 84px); font-weight: 800 }}
.topo h1 span {{ color: var(--gold) }}
.topo .lead {{ color: var(--muted); font-size: clamp(18px, 2vw, 21px); max-width: 38ch; margin: 18px 0 26px }}
.acoes {{ display: flex; flex-wrap: wrap; gap: 12px }}
.trio {{ display: flex; align-items: flex-start; justify-content: center; gap: 2% }}
.trio img {{ width: 32%; height: auto; filter: drop-shadow(0 18px 30px rgba(0,0,0,.45)) }}
.trio .t0 {{ margin-top: 9%; transform: rotate(-7deg) }}
.trio .t1 {{ width: 36% }}
.trio .t2 {{ margin-top: 9%; transform: rotate(7deg) }}
/* grade */
.grade-sec {{ padding: 40px 0 10px; text-align: center }}
.grade-sec h2, .como h2 {{ font-size: clamp(32px, 4.4vw, 52px); font-weight: 800; margin-bottom: 8px }}
.grade-sec .sub {{ color: var(--muted); margin: 0 auto 28px; max-width: 52ch }}
/* linhas incompletas ficam centralizadas (26 = 4 x 6 + 2) */
.grade {{ --n: 6; --g: 14px; list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; justify-content: center; gap: var(--g) }}
.fig {{ flex: 0 0 calc((100% - (var(--n) - 1) * var(--g)) / var(--n)); min-width: 0; display: flex; flex-direction: column; border-radius: 22px; background: var(--glass); border: 1px solid var(--line); overflow: hidden; transition: transform .2s, border-color .2s }}
.fig:hover, .fig:focus-within {{ transform: translateY(-3px); border-color: rgba(255,210,63,.55) }}
.fig-ver {{ display: block; padding: 14px 14px 4px; text-decoration: none }}
.fig-ver img {{ display: block; width: 100%; height: auto; aspect-ratio: 1; transition: transform .2s }}
.fig-ver:hover img {{ transform: scale(1.05) rotate(-2deg) }}
.fig-nome {{ display: block; margin-top: 4px; font: 700 16px/1.2 var(--display) }}
.fig-baixar {{ display: block; margin: 8px 10px 10px; padding: 8px 0; border-radius: 12px; background: rgba(255,210,63,.14); color: #ffd98a; font-weight: 700; font-size: 14.5px; text-decoration: none }}
.fig-baixar:hover {{ background: var(--gold); color: #1b1238 }}
.fig a:focus-visible, .btn:focus-visible {{ outline: 3px solid var(--gold); outline-offset: 3px }}
/* como usar */
.como {{ padding: 80px 0 20px; scroll-margin-top: 70px }}
.como > .eyebrow, .como > h2 {{ text-align: center }}
.passos {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 26px }}
.passo {{ padding: 26px 26px 18px; border-radius: 24px; background: var(--glass); border: 1px solid var(--line) }}
.passo h3 {{ font-size: 25px; margin-bottom: 12px }}
.passo ol {{ margin: 0; padding-left: 22px }}
.passo li {{ margin: 0 0 10px; color: #ddd6f5 }}
.passo li::marker {{ color: var(--gold); font-weight: 800 }}
.dica {{ margin: 18px auto 0; max-width: 70ch; text-align: center; color: var(--muted) }}
.fecho {{ text-align: center; padding: 50px 0 60px }}
.fecho p {{ font: 700 clamp(22px, 3vw, 30px)/1.25 var(--display); margin: 0 0 18px }}
footer {{ text-align: center; color: var(--muted); font-size: 14px; padding: 30px 0 calc(40px + env(safe-area-inset-bottom, 0px)); border-top: 1px solid var(--line) }}
footer img {{ display: block; width: 150px; margin: 0 auto 10px; opacity: .9 }}
/* figurinha grande */
.ver {{ padding: 0; border: 0; background: transparent; color: var(--ink); max-width: none; max-height: none; overflow: visible; text-align: center }}
.ver::backdrop {{ background: rgba(8,6,22,.86); backdrop-filter: blur(4px) }}
.ver-caixa {{ position: relative; width: min(420px, 88vw); padding: 22px 22px 20px; border-radius: 28px; background: #1a1640; border: 1px solid var(--line); box-shadow: 0 30px 80px rgba(0,0,0,.6) }}
.ver-caixa img {{ display: block; width: 100%; height: auto; aspect-ratio: 1; -webkit-touch-callout: default; user-select: auto }}
.ver-caixa h3 {{ font-size: 26px; margin: 6px 0 12px }}
.ver-caixa .btn {{ width: 100% }}
.ver-dica {{ color: var(--muted); font-size: 14px; margin: 10px 0 0 }}
.ver-fechar, .ver-seta {{ position: absolute; display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; border: 3px solid #1b1238; background: var(--gold); color: #1b1238; font: 800 24px/1 system-ui, sans-serif; cursor: pointer }}
.ver-fechar {{ top: -14px; right: -14px }}
.ver-seta {{ top: 42%; background: #fff }}
.ver-seta.ant {{ left: -22px }} .ver-seta.prox {{ right: -22px }}
@media (max-width: 900px) {{
  .topo {{ grid-template-columns: 1fr; text-align: center; padding-top: 34px; gap: 10px }}
  .topo .lead {{ margin-inline: auto }}
  .acoes {{ justify-content: center }}
  .trio {{ order: -1; width: min(400px, 100%); margin: 0 auto }}
  .passos {{ grid-template-columns: 1fr }}
  .grade {{ --n: 4 }}
}}
@media (max-width: 520px) {{
  .grade {{ --n: 3; --g: 8px }}
  .fig {{ border-radius: 16px }}
  .fig-ver {{ padding: 8px 6px 2px }}
  .fig-nome {{ font-size: 13.5px }}
  .fig-baixar {{ margin: 6px 6px 7px; padding: 6px 0; font-size: 12.5px; border-radius: 10px }}
  .acoes .btn {{ width: 100% }}
  .passo {{ padding: 22px 18px 12px }}
  .ver-seta.ant {{ left: -8px }} .ver-seta.prox {{ right: -8px }}
  .ver-fechar {{ top: -16px; right: -6px }}
}}
@media (prefers-reduced-motion: reduce) {{ .btn, .fig, .fig-ver img {{ transition: none }} .btn:hover, .fig:hover {{ transform: none }} }}
</style>
</head>
<body>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="/"><img src="/logo.png" alt="" width="38" height="38">Arial Gamer</a>
    <a class="voltar" href="/mascote/">← Mascote Arial</a>
  </div>
</header>

<main>
  <section class="wrap topo">
    <div>
      <p class="eyebrow">💬 Para o WhatsApp</p>
      <h1>Figurinhas do <span>Mascote Arial</span></h1>
      <p class="lead">{len(LISTA)} figurinhas grátis do robozinho da Arial Gamer para animar as suas conversas: Oi!, GOL!, GG, Bora jogar?, Kkkk e muito mais.</p>
      <div class="acoes">
        <a class="btn forte" href="{M}figurinhas-mascote-arial.zip" download>⬇ Baixar todas (ZIP) <small>{ZIP_TXT} MB</small></a>
        <a class="btn" href="#como-usar">Como pôr no WhatsApp</a>
      </div>
    </div>
    <div class="trio" aria-hidden="true">
{topo}
    </div>
  </section>

  <section class="wrap grade-sec" id="figurinhas">
    <p class="eyebrow">🤖 {len(LISTA)} figurinhas</p>
    <h2>Escolha as suas</h2>
    <p class="sub">Toque numa figurinha para ver grande, ou em <b>Baixar</b> para salvar. Todas já vêm sem fundo, prontas para o WhatsApp.</p>
    <ul class="grade">
{cartoes}
    </ul>
  </section>

  <section class="wrap como" id="como-usar">
    <p class="eyebrow">Passo a passo</p>
    <h2>Como pôr no seu WhatsApp</h2>
    <div class="passos">
      <div class="passo">
        <h3>📱 No celular (Android ou iPhone)</h3>
        <ol>
          <li>Toque na figurinha que você quer e depois em <b>Baixar</b>. No iPhone, toque e segure a figurinha grande e escolha <b>Salvar em Fotos</b>.</li>
          <li>No WhatsApp, abra uma conversa, toque no ícone de figurinhas e depois em <b>Criar</b>.</li>
          <li>Escolha a imagem que você salvou. Ela já vem sem fundo: é só enviar.</li>
          <li>Toque na figurinha que você enviou e escolha <b>Adicionar às favoritas</b>. Pronto: ela fica na estrela das suas figurinhas.</li>
        </ol>
      </div>
      <div class="passo">
        <h3>💻 No computador (WhatsApp Web ou o app)</h3>
        <ol>
          <li>Baixe a figurinha ou o ZIP com todas.</li>
          <li>Na conversa, clique no ícone de emoji, vá em <b>Figurinhas</b> e clique em <b>Criar</b>.</li>
          <li>Escolha o arquivo e envie. Depois, no celular, toque nela e escolha <b>Adicionar às favoritas</b>.</li>
        </ol>
      </div>
    </div>
    <p class="dica"><b>Dica:</b> se a opção <b>Criar</b> não aparecer, atualize o WhatsApp. No iPhone, ela precisa do iOS 17 ou mais novo.</p>
  </section>

  <section class="wrap fecho">
    <p>Grátis para usar nas suas conversas. Mande para os amigos! 🤖</p>
    <div class="acoes" style="justify-content:center">
      <button class="btn forte" type="button" id="compartilhar">📤 Mandar esta página</button>
      <a class="btn" href="/mascote/">Conheça o Mascote Arial</a>
    </div>
  </section>
</main>

<dialog class="ver" aria-label="Figurinha">
  <div class="ver-caixa">
    <button class="ver-fechar" type="button" aria-label="Fechar">×</button>
    <button class="ver-seta ant" type="button" aria-label="Figurinha anterior">‹</button>
    <button class="ver-seta prox" type="button" aria-label="Próxima figurinha">›</button>
    <img alt="" width="512" height="512">
    <h3></h3>
    <a class="btn forte" download>⬇ Baixar figurinha</a>
    <p class="ver-dica">No celular, também dá para tocar e segurar a imagem para salvar.</p>
  </div>
</dialog>

<footer>
  <img src="/assinatura.svg" alt="Arial" width="150" height="52">
  <a href="/">arialgamer.com.br</a> · Jogos para celular feitos no Brasil, sem anúncios
</footer>
<script src="/contador.js" defer></script>
<script>
(() => {{
  const F = {dados};
  const d = document.querySelector('.ver'), img = d.querySelector('img'), tit = d.querySelector('h3'), baixar = d.querySelector('.btn');
  let i = 0;
  const mostra = (k) => {{ i = (k + F.length) % F.length; const [png, nome, alt] = F[i]; img.src = png; img.alt = alt; tit.textContent = nome; baixar.href = png; baixar.setAttribute('aria-label', 'Baixar a figurinha ' + nome); }};
  if (typeof d.showModal === 'function') {{
    document.querySelectorAll('.fig-ver').forEach((a) => a.addEventListener('click', (e) => {{ e.preventDefault(); mostra(+a.dataset.i); d.showModal(); }}));
    d.querySelector('.ver-fechar').addEventListener('click', () => d.close());
    d.querySelector('.ant').addEventListener('click', () => mostra(i - 1));
    d.querySelector('.prox').addEventListener('click', () => mostra(i + 1));
    d.addEventListener('click', (e) => {{ if (e.target === d) d.close(); }});
    d.addEventListener('keydown', (e) => {{ if (e.key === 'ArrowLeft') mostra(i - 1); if (e.key === 'ArrowRight') mostra(i + 1); }});
  }}
  const b = document.getElementById('compartilhar'), url = 'https://arialgamer.com.br/mascote/figurinhas/';
  b.addEventListener('click', async () => {{
    if (navigator.share) {{ try {{ await navigator.share({{ title: 'Figurinhas do Mascote Arial', text: 'Figurinhas grátis do Mascote Arial para o WhatsApp 🤖', url }}); }} catch (e) {{}} return; }}
    try {{ await navigator.clipboard.writeText(url); b.textContent = '✔ Link copiado'; setTimeout(() => (b.textContent = '📤 Mandar esta página'), 2500); }} catch (e) {{ location.href = url; }}
  }});
}})();
</script>
</body>
</html>
"""
os.makedirs("mascote/figurinhas", exist_ok=True)
open("mascote/figurinhas/index.html", "w", encoding="utf8", newline="").write(PAGINA.replace("\n", "\r\n"))
print("ok mascote/figurinhas/index.html", len(LISTA), "figurinhas, ZIP %.1f MB" % ZIP_MB)
