# Leque de celulares do topo da página inicial, nos 8 idiomas: TODOS os jogos, com o Deicida no meio e os mais novos junto dele
# (direita e esquerda se alternam: 1º à direita, 2º à esquerda...). A ordem vem de confere_ordem.py. Pode rodar mais de uma vez.
#   python _paginas/leque_topo.py
# Jogo novo: pôr em ORDEM (confere_ordem.py), acrescentar a linha dele em NOVO e trocar o número em ROTULO.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from confere_ordem import IDI, NOMES, ORDEM
ROTULO = {'': 'Vídeos de onze jogos', 'en/': 'Videos of eleven games', 'es/': 'Videos de once juegos', 'fr/': 'Vidéos de onze jeux', 'de/': 'Videos von elf Spielen',
          'it/': 'Video di undici giochi', 'ja/': '11のゲームの動画', 'zh/': '十一款游戏的视频'}
FRASE = {'': 'crie o modelo e desfile', 'en/': 'create the model and walk the runway', 'es/': 'crea tu modelo y desfila', 'fr/': 'crée le mannequin et défile', 'de/': 'Model gestalten und über den Laufsteg gehen',
         'it/': 'crea la modella e sfila', 'ja/': 'モデルを作ってランウェイへ', 'zh/': '打造模特，走上 T 台'}
NOVO = {'estilo-moda-arial': lambda i: ('estilo-topo' + ('' if not i else '-en'), 'estilo-desfile' + ('' if not i else '-en'), 'Estilo e Moda Arial: ' + FRASE[i])}
assert len(ORDEM) == 11
LUGAR = [None] * 11; LUGAR[5] = 'deicida'
for k, j in enumerate(ORDEM[1:]): LUGAR[5 + (k // 2 + 1) * (1 if k % 2 == 0 else -1)] = j
# do meio para fora: (lado %, giro, descida px, escala); o outro lado é o espelho
TELA = [(0, 0, -14, 1), (46, 5.5, 20, .9), (84, 10, 50, .8), (116, 14, 81, .71), (142, 18, 112, .63), (164, 22, 142, .56)]
CIMA = [(0, 0, -34, 1.04), (46, 1.65, -26, 1.06), (84, 3, 4, 1.04), (116, 4.2, 35, .95), (142, 5.4, 66, .87), (164, 6.6, 96, .8)]
CEL = [(0, 0, -14, 1), (38, 4.5, 13, .87), (69, 9, 30, .77), (93, 12.5, 47, .68), (112, 16, 64, .6), (128, 19, 80, .54)]
# Nas telas de notebook e tablet, o leque encolhe e anda para a esquerda, para nenhum celular passar da borda da tela
CABE = '/* leque inteiro na tela */ ' + ' '.join(f'@media ({q}) {{ .fan {{ scale: {e}; translate: {x}px }} }}' for q, e, x in [
    ('min-width: 1366px) and (max-width: 1535px', .87, -34), ('min-width: 1261px) and (max-width: 1365px', .8, -52), ('min-width: 1100px) and (max-width: 1260px', .7, -70), ('min-width: 961px) and (max-width: 1099px', .6, -70), ('max-width: 372px', .86, 0)])
def regras(tab, hover=False):
    r = []
    for n in range(11):
        d = n - 5; x, g, y, s = tab[abs(d)]; m = '-' if d < 0 else ''
        t = f'translateX({m}{x}%) rotate({m}{g}deg) translateY({y}px) scale({s})' if d else f'translateY({y}px)' + (f' scale({s})' if s != 1 else '')
        z = '' if hover or tab is CEL else f'; z-index: {10 - 2 * abs(d) + (1 if d > 0 else 0)}'
        r.append(f'.fan .phone:nth-child({n + 1}){":hover" if hover else ""} {{ transform: {t}{z} }}')
    return r
for i in IDI:
    p = i + 'index.html'; s = open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
    a = s.index('<div class="fan"'); b = s.index('</div>', s.rindex('<div class="phone"', a, s.index('</section>', a))); ini = s.rindex('\n', 0, a) + 1
    linhas = re.findall(r'[ \t]*<div class="phone">.*?</video></div></div>', s[a:s.index('</section>', a)]); rec = re.match(r'[ \t]*', linhas[0]).group(0); por = {}
    for l in linhas:
        j = next(j for j, n in NOMES.items() if f'aria-label="{n}' in l); por[j] = l
    for j, f in NOVO.items():
        poster, video, rot = f(i); por[j] = f'{rec}<div class="phone"><div class="screen"><video data-auto muted loop playsinline preload="none" poster="/media/{poster}.jpg" aria-label="{rot}"><source src="/media/topo/{video}.mp4" type="video/mp4"></video></div></div>'
        for m in (f'media/{poster}.jpg', f'media/topo/{video}.mp4'): assert os.path.exists(m), m
    fim = s.index(linhas[-1], a) + len(linhas[-1]); s = s[:a] + f'<div class="fan" aria-label="{ROTULO[i]}">' + nl + nl.join(por[j] for j in LUGAR) + s[fim:]
    # estilos: troca o bloco inteiro de posições e o de "mouse em cima"
    bloco = re.search(r'(?:\.fan \.phone:nth-child\(\d+\) \{ transform: translateX\(-164%\)[^\n]*\n)(?:\.fan \.phone:nth-child\(\d+\) \{[^\n]*\n)+@media \(max-width: 480px\) \{ \.fan \.phone \{ width: 120px \}[^\n]*\n', s); assert bloco, p
    s = s[:bloco.start()] + nl.join(regras(TELA)) + nl + '@media (max-width: 480px) { .fan .phone { width: 120px } ' + ' '.join(regras(CEL)) + ' }' + nl + s[bloco.end():]
    s = re.sub(r'/\* leque inteiro na tela \*/[^\n]*\n', '', s).replace('.fan .screen img {', CABE + nl + '.fan .screen img {', 1); assert s.count(CABE) == 1, p
    bloco = re.search(r'(?:\.fan \.phone:nth-child\(\d+\):hover \{[^\n]*\n)+', s); assert bloco, p; s = s[:bloco.start()] + nl.join(regras(CIMA, True)) + nl + s[bloco.end():]
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('leque:', ' '.join(j.split('-')[0] for j in LUGAR))
