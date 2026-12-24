# Conferência geral do site (24/12/2026): o que passava da tela ou ficava cortado. Pode rodar de novo: só mexe no que falta.
#  1. menu do topo no computador: com "Estilo e Moda Arial" eram 12 nomes, e o botão "Seguir" saía da tela entre 1261 e 1440 px
#  2. imprensa: o mesmo no menu (13 nomes e o botão do kit); os botões da Apple nos outros idiomas iam para a loja do Brasil
#  3. colunas que não encolhiam: título e ícone do Acervo em alemão fora da tela do celular, vídeo do Deicida em alemão a 1024 px
#     e a lista do que o jogo tem: uma coluna só quando os cartões ficariam com menos de 225 px (de 960 a 1130 px as palavras
#     compridas saíam do cartão); nas abas dos vídeos, um nome comprido não alarga mais a foto por cima da vizinha
#  4. grade dos jogos ("Siga"): de 861 a 1100 px os nomes ficavam cortados; agora são 4 por linha
#  5. telas de 320 px: ícone do jogo, fileira de vídeos e legendas um pouco menores
#  6. chinês: três links do Google Play com hl=zh (nos outros é zh-CN)
#  7. restos de cópia: "Compartilhar este jogo" da Turma e do Golaço falava do Vôlei Total, e o do Estilo falava do Xodó; na
#     página do Estilo, os idiomas do rodapé levavam ao Xodó, o ícone era o do Xodó e os dados do Google traziam 3 vídeos dele
#  8. página inicial: o resumo que aparece no Google e no WhatsApp (og:title, og:description, description) não tinha o Golaço
#     Total nem a Turma Arial; o "Compartilhar" citava só 5 jogos e apps e agora é uma frase que não envelhece
#  9. Turma Arial: de 961 a 1180 px os celulares cobriam o fim da frase; nomes dos espaços um pouco menores onde o bloco é estreito
# 10. Gol de Placa: ainda anunciava o evento que acabou em 13/12; agora, o de Natal, com o nome que o jogo usa em cada idioma.
#     A linha tem a data final (data-ate) e some sozinha depois dela. O próximo no jogo: Pênaltis da Copa, de 10/01 a 07/02/2027
# Um jogo novo no menu: medir de novo de 1261 a 1540 px, com a barra de rolagem aparecendo (ela tira uns 17 px).
import glob, json, re
MARCA = '/* revisão 24/12/2026: '
MENU_VELHO = '@media (min-width: 1261px) and (max-width: 1365px) { .nav:has(li.app) ul a { padding-inline: 5px } .nav:has(li.app) .pill {'
MENU_NOVO = MENU_VELHO.replace('1365px', '1439px')
COMENT_VELHO = '/* menu dos jogos aberto entre 1261 e 1365 px: o "Seguir" fica só com o ícone (como no celular) e os itens mais juntos, para tudo caber */'
COMENT_NOVO = '/* menu dos jogos aberto entre 1261 e 1439 px: o "Seguir" fica só com o ícone (como no celular) e os itens mais juntos, para tudo caber */'
MENU = ['@media (min-width: 1261px) and (max-width: 1365px) { .nav:has(li.app) ul { gap: 1px } .nav:has(li.app) ul a { padding-inline: 4px; font-size: 12.5px } }',
        '@media (min-width: 1440px) and (max-width: 1540px) { .nav:has(li.app) ul a { padding-inline: 5px } }']
GRADE = ['@media (min-width: 861px) and (max-width: 1100px) { .grid6 a { flex-basis: calc((100% - 36px) / 4) } }']
COLUNAS = ['.game .wrap:not(.shots) > *, .info .head > div, .feats li, .feats li > span { min-width: 0 } .feats li { overflow-wrap: break-word } .clip { grid-template-columns: minmax(0, 1fr) }',
           '@media (min-width: 521px) { .feats { grid-template-columns: repeat(auto-fit, minmax(max(225px, calc(50% - 6px)), 1fr)) } }',
           '@media (max-width: 345px) { .info .head { gap: 12px } .info .head img { width: 64px; height: 64px } .price { padding-inline: 10px; font-size: 14px } .clip { font-size: 10px; overflow-wrap: anywhere } .shots figcaption { padding: 26px 8px 8px; font-size: 12.5px } }']
TURMA = ['@media (max-width: 345px), (min-width: 561px) and (max-width: 680px), (min-width: 961px) and (max-width: 1180px) { .tv-tiles a, .tv-tiles span.t { padding-inline: 10px } .tv-tiles b { font-size: 16px } }',
         '@media (min-width: 961px) and (max-width: 1180px) { .tv-fan .phone { width: 180px } }']
IMPRENSA = ['@media (min-width: 1261px) and (max-width: 1540px) { .nav ul a { padding-inline: 5px } .nav .pill { font-size: 0; gap: 0; padding: 0 14px; flex-shrink: 0 } .nav .pill::before { content: "↓ Kit"; font-size: 15px } }',
            '@media (min-width: 1261px) and (max-width: 1365px) { .nav ul { gap: 1px } .nav ul a { padding-inline: 4px; font-size: 12.5px } }',
            '@media (max-width: 360px) { .nav .brand { font-size: 0; gap: 0 } }',
            '@media (max-width: 345px) { .pk-head img { width: 56px; height: 56px } .pk-head .eyebrow { letter-spacing: .04em } }']
SILABAS = {'Briefmarkensammlung': 'Briefmarken&shy;sammlung', 'Schallplattensammlung': 'Schallplatten&shy;sammlung', 'Banknotensammlung': 'Banknoten&shy;sammlung', 'Uhrensammlung': 'Uhren&shy;sammlung'}
ABAS = {'Erwachsenen-Version': 'Erwach&shy;senen-Version', 'Tempestade': 'Tempes&shy;tade', 'Meteoros': 'Meteo&shy;ros'}
# evento do Gol de Placa: (linha que venceu, linha nova)
EVENTO = {
    'pt': ('<b>De 14/11 a 13/12:</b> evento Pênaltis da Copa, temporada das finais 🏆', '<b>De 14/12 a 06/01:</b> evento Pênaltis de Natal, com neve, árvores de Natal e gorro do Papai Noel 🎅'),
    'en': ('<b>Nov 14 to Dec 13:</b> Cup Penalties event, finals season 🏆', '<b>Dec 14 to Jan 6:</b> Christmas Penalties event, with snow, Christmas trees and Santa hats 🎅'),
    'es': ('<b>Del 14/11 al 13/12:</b> evento Penales de la Copa, temporada de finales 🏆', '<b>Del 14/12 al 06/01:</b> evento Penales de Navidad, con nieve, árboles de Navidad y gorro de Papá Noel 🎅'),
    'de': ('<b>14.11. bis 13.12.:</b> Event Pokal-Elfmeter, Finalsaison 🏆', '<b>14.12. bis 06.01.:</b> Event Weihnachts-Elfmeter, mit Schnee, Weihnachtsbäumen und Weihnachtsmütze 🎅'),
    'fr': ('<b>Du 14/11 au 13/12 :</b> événement Penalties de la Coupe, saison des finales 🏆', '<b>Du 14/12 au 06/01 :</b> événement Tirs au but de Noël, avec neige, sapins de Noël et bonnet de Père Noël 🎅'),
    'it': ('<b>Dal 14/11 al 13/12:</b> evento Rigori della Coppa, stagione delle finali 🏆', '<b>Dal 14/12 al 06/01:</b> evento Rigori di Natale, con neve, alberi di Natale e cappello di Babbo Natale 🎅'),
    'ja': ('<b>11/14〜12/13：</b> カップPK戦イベント、決勝シーズン 🏆', '<b>12/14〜1/6：</b> クリスマスPK戦イベント、雪とクリスマスツリーとサンタ帽 🎅'),
    'zh': ('<b>11/14 至 12/13：</b> 杯赛点球活动，决赛季 🏆', '<b>12/14 至 1/6：</b> 圣诞节点球大战活动，有雪、圣诞树和圣诞帽 🎅'),
}
EVENTO_ATE = '2027-01-06'
EVENTO_JS = ("// aviso de evento com data final (data-ate): some sozinho no dia seguinte\n"
             "document.querySelectorAll('[data-ate]').forEach((e) => { if (new Date() > new Date(e.dataset.ate + 'T23:59:59')) e.remove(); });\n\n")
# página feita como cópia de outra: (nome certo, nome que sobrou no "Compartilhar")
COPIA = {'turma': ('Turma Arial', 'Vôlei Total'), 'golaco': ('Golaço Total', 'Vôlei Total'), 'estilo-moda-arial': ('Estilo e Moda Arial', 'Xodó')}
VIDEO_XODO = re.compile(r',\s*\{\s*"@type": "VideoObject",\s*"thumbnailUrl": "https://arialgamer\.com\.br/media/xodo-[^{}]*(?:\{[^{}]*\}[^{}]*)*\}')


def sem_videos_do_xodo(m):
    novo = VIDEO_XODO.sub('', m.group(0))
    if novo != m.group(0): json.loads(novo[novo.index('>') + 1:novo.rindex('<')])
    return novo


# resumo da página inicial: (texto antigo, texto novo); as frases são as mesmas dos cartões do site em cada idioma
INICIAL = {
    'pt': [('feitos no Brasil: Deicida, Rota Estelar,', 'feitos no Brasil: Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo e Finanças">', 'Gelada, Turma Arial, Acervo e Finanças">'),
           ('E o Acervo 📦, para a sua coleção,', 'E a Turma Arial ⭐, grátis, para curtir com a turma, o Acervo 📦, para a sua coleção,'),
           ('11 mitologias), Rota Estelar (nave', '11 mitologias), Golaço Total (futsal 5 contra 5 na quadra e na areia), Rota Estelar (nave'),
           ('E o Acervo: Sua Coleção, app grátis', 'E a Turma Arial, app grátis para curtir com a turma, o Acervo: Sua Coleção, app grátis'),
           ('criador do Deicida, do Rota Estelar,', 'criador do Deicida, do Golaço Total, do Rota Estelar,'), ('e dos apps Acervo e Finanças.', 'e dos apps Turma Arial, Acervo e Finanças.'),
           ('Olha esses jogos e apps: Gelada, Esconde-Esconde, Gol de Placa, o Acervo, para a sua coleção, e o Finanças, para os seus gastos', 'Olha os jogos e apps da Arial Gamer')],
    'en': [('made in Brazil: Deicida, Rota Estelar,', 'made in Brazil: Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo and Finanças">', 'Gelada, Turma Arial, Acervo and Finanças">'),
           ('Plus Acervo 📦 for your collection', 'Plus Turma Arial ⭐, free, to enjoy with your crew, Acervo 📦 for your collection'),
           ('11 mythologies), Rota Estelar (a', '11 mythologies), Golaço Total (5-a-side futsal on the court and on the sand), Rota Estelar (a'),
           ('Plus Acervo: Your Collection, a free app', 'Plus Turma Arial, a free app to enjoy with your crew, Acervo: Your Collection, a free app'),
           ('Check out these games and apps: Gelada, Esconde-Esconde, Gol de Placa, Acervo, for your collection, and Finanças, for your spending', 'Check out the games and apps from Arial Gamer')],
    'es': [('hechos en Brasil: Deicida, Rota Estelar,', 'hechos en Brasil: Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo y Finanças">', 'Gelada, Turma Arial, Acervo y Finanças">'),
           ('Y Acervo 📦, para tu colección,', 'Y Turma Arial ⭐, gratis, para disfrutar con tu grupo, Acervo 📦, para tu colección,'),
           ('11 mitologías), Rota Estelar (una', '11 mitologías), Golaço Total (fútbol sala 5 contra 5 en pista y en la arena), Rota Estelar (una'),
           ('Y Acervo: Tu Colección, app gratis', 'Y Turma Arial, app gratis para disfrutar con tu grupo, Acervo: Tu Colección, app gratis'),
           ('Mira estos juegos y apps: Gelada, Esconde-Esconde, Gol de Placa, Acervo, para tu colección, y Finanças, para tus gastos', 'Mira los juegos y apps de Arial Gamer')],
    'de': [('aus Brasilien: Deicida, Rota Estelar,', 'aus Brasilien: Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo und Finanças">', 'Gelada, Turma Arial, Acervo und Finanças">'),
           ('Dazu Acervo 📦 für deine Sammlung', 'Dazu Turma Arial ⭐, kostenlos für deine Clique, Acervo 📦 für deine Sammlung'),
           ('11 Mythologien), Rota Estelar (Raumschiff', '11 Mythologien), Golaço Total (Futsal 5 gegen 5 in der Halle und im Sand), Rota Estelar (Raumschiff'),
           ('Dazu Acervo: Deine Sammlung, eine kostenlose App', 'Dazu Turma Arial, die kostenlose App für deine Clique, Acervo: Deine Sammlung, eine kostenlose App'),
           ('Schau dir diese Spiele und Apps an: Gelada, Esconde-Esconde, Gol de Placa, Acervo für deine Sammlung und Finanças für deine Ausgaben', 'Schau dir die Spiele und Apps von Arial Gamer an')],
    'fr': [('faits au Brésil : Deicida, Rota Estelar,', 'faits au Brésil : Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo et Finanças">', 'Gelada, Turma Arial, Acervo et Finanças">'),
           ('Et Acervo 📦 pour votre collection,', 'Et Turma Arial ⭐, gratuite, à partager entre amis, Acervo 📦 pour votre collection,'),
           ('11 mythologies), Rota Estelar (un', '11 mythologies), Golaço Total (futsal à 5 contre 5 en salle et sur le sable), Rota Estelar (un'),
           ('Et Acervo : Votre Collection, une app gratuite', "Et Turma Arial, l'app gratuite à partager entre amis, Acervo : Votre Collection, une app gratuite"),
           ('Regarde ces jeux et apps : Gelada, Esconde-Esconde, Gol de Placa, Acervo, pour ta collection, et Finanças, pour tes dépenses', 'Regarde les jeux et apps d’Arial Gamer')],
    'it': [('fatti in Brasile: Deicida, Rota Estelar,', 'fatti in Brasile: Deicida, Golaço Total, Rota Estelar,'), ('Gelada, Acervo e Finanças">', 'Gelada, Turma Arial, Acervo e Finanças">'),
           ('E Acervo 📦 per la tua collezione', 'E Turma Arial ⭐, gratis, da usare con gli amici, Acervo 📦 per la tua collezione'),
           ('11 mitologie), Rota Estelar (un', '11 mitologie), Golaço Total (calcio a 5 al chiuso e sulla sabbia), Rota Estelar (un'),
           ('E Acervo: La Tua Collezione, app gratuita', 'E Turma Arial, app gratuita da usare con gli amici, Acervo: La Tua Collezione, app gratuita'),
           ('Guarda questi giochi e app: Gelada, Esconde-Esconde, Gol de Placa, Acervo, per la tua collezione, e Finanças, per le tue spese', 'Guarda i giochi e le app di Arial Gamer')],
    'ja': [('ゲームとアプリ：Deicida、Rota Estelar、', 'ゲームとアプリ：Deicida、Golaço Total、Rota Estelar、'), ('Gelada、Acervo、Finanças">', 'Gelada、Turma Arial、Acervo、Finanças">'),
           ('広告なしのゲーム。コレクション用の Acervo 📦、', '広告なしのゲーム。仲間と楽しむ無料アプリ Turma Arial ⭐、コレクション用の Acervo 📦、'),
           ('戦うアクション）、Rota Estelar（', '戦うアクション）、Golaço Total（コートとビーチで遊べる5対5のフットサル）、Rota Estelar（'),
           ('育成ゲーム）。コレクション管理アプリ Acervo', '育成ゲーム）。仲間と楽しむ無料アプリ Turma Arial も。コレクション管理アプリ Acervo'),
           ('このゲームとアプリを見て：Gelada、Esconde-Esconde、Gol de Placa、コレクション管理の Acervo、家計簿の Finanças', 'Arial Gamer のゲームとアプリを見て')],
    'zh': [('手机游戏和应用：Deicida、Rota Estelar、', '手机游戏和应用：Deicida、Golaço Total、Rota Estelar、'), ('Gelada、Acervo 和 Finanças">', 'Gelada、Turma Arial、Acervo 和 Finanças">'),
           ('还有 Acervo 📦，管理你的收藏', '还有免费应用 Turma Arial ⭐，和朋友一起玩；Acervo 📦，管理你的收藏'),
           ('动作游戏）、Rota Estelar（', '动作游戏）、Golaço Total（室内和沙滩上的 5 人制足球）、Rota Estelar（'),
           ('还有收藏管理应用 Acervo，可免费开始', '还有和朋友一起玩的免费应用 Turma Arial；收藏管理应用 Acervo，可免费开始'),
           ('看看这些游戏和应用：Gelada、Esconde-Esconde、Gol de Placa，管理收藏的 Acervo，以及记账应用 Finanças', '看看 Arial Gamer 的游戏和应用')],
}
GOLACO = {l: 'Deicida ⚔️' + v + 'Golaço Total 🔥' + v for l, v in dict(pt=', ', en=', ', es=', ', de=', ', fr=', ', it=', ', ja='、', zh='、').items()}


def inicial(s, l):
    v = GOLACO[l][len('Deicida ⚔️'):-len('Golaço Total 🔥') - (1 if l in ('ja', 'zh') else 2)]
    s = s.replace('content="Deicida ⚔️' + v + 'Rota Estelar', 'content="' + GOLACO[l] + 'Rota Estelar')
    for velho, novo in INICIAL[l]: s = s.replace(velho, novo)
    return s


n = 0
for arq in sorted(set(glob.glob('*.html') + glob.glob('**/*.html', recursive=True))):
    s = a = open(arq, encoding='utf8', newline='').read()
    imprensa = re.fullmatch(r'(?:\w\w/)?press/index\.html|imprensa/index\.html', arq)
    ancora = '.game .wrap { display: grid;'
    if MARCA not in s and (imprensa or ancora in s):
        regras = list(IMPRENSA) if imprensa else list(COLUNAS)
        if not imprensa and MENU_VELHO in s and '<li class="app">' in s:
            s = s.replace(COMENT_VELHO, COMENT_NOVO).replace(MENU_VELHO, MENU_NOVO); regras = MENU + regras
        if '.grid6 a { flex: 0 0 calc((100% - 60px) / 6) }' in s: regras += GRADE
        if '.tv-tiles { list-style' in s: regras += TURMA
        i = s.find('</style>', s.find('@media (max-width: 1260px) { .nav ul { display: none }'))
        ini = s.rfind('\n', 0, i) + 1  # começo da linha do </style>
        nl = '\r\n' if s[max(0, ini - 2):ini] == '\r\n' else '\n'
        s = s[:ini] + MARCA + 'nada passa da tela nem fica cortado */' + nl + nl.join(regras) + nl + s[ini:]
    if imprensa and arq != 'imprensa/index.html': s = s.replace('"https://apps.apple.com/br/app/id', '"https://apps.apple.com/app/id')
    if arq.startswith('zh/'): s = re.sub(r'(play\.google\.com/store/apps/details\?id=com\.arial\.\w+(?:&amp;|&)hl=zh)(?=["&])', r'\1-CN', s)
    if arq.startswith('de/acervo/'):
        s = re.sub(r'<h1>[^<]*</h1>', lambda m: re.sub('|'.join(SILABAS), lambda k: SILABAS[k.group(0)], m.group(0)), s)
    s = re.sub(r'(<button class="clip"[^\r\n]*>)(' + '|'.join(ABAS) + ')(?=</button>)', lambda m: m.group(1) + ABAS[m.group(2)], s)
    m = re.fullmatch(r'(?:(\w\w)/)?index\.html', arq)
    if m: s = inicial(s, m.group(1) or 'pt')
    m = re.fullmatch(r'(?:(\w\w)/)?gol-de-placa/index\.html', arq)
    if m:
        velho, novo = EVENTO[m.group(1) or 'pt']
        s = s.replace('<p>' + velho + '</p>', '<p data-ate="' + EVENTO_ATE + '">' + novo + '</p>')
        nl = '\r\n' if '\r\n' in s else '\n'
        ancora = "document.getElementById('share').addEventListener("
        if 'data-ate="' in s and "'[data-ate]'" not in s: s = s.replace(ancora, EVENTO_JS.replace('\n', nl) + ancora, 1)
    slug = re.sub(r'^(?:\w\w/)?|/index\.html$', '', arq)
    if slug in COPIA and re.fullmatch(r'(?:\w\w/)?' + slug + r'/index\.html', arq):
        certo, sobrou = COPIA[slug]
        s = re.sub(r'(const data = \{ title: document\.title, text: "[^"]*?)' + sobrou, lambda m: m.group(1) + certo, s)
        if slug == 'estilo-moda-arial':
            s = re.sub(r'(<a href="/(?:\w\w/)?)xodo/(" hreflang=")', r'\1estilo-moda-arial/\2', s)
            s = s.replace('<link rel="apple-touch-icon" href="/xodo.png">', '<link rel="apple-touch-icon" href="/estilo.png">')
            s = re.sub(r'<script type="application/ld\+json">.*?</script>', sem_videos_do_xodo, s, flags=re.S)
    if s != a: open(arq, 'w', encoding='utf8', newline='').write(s); n += 1
print(n, 'páginas')
