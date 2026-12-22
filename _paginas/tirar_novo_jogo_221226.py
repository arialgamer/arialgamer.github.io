# 22/12/2026: tira "novo jogo" (e equivalentes) do site, menos Estilo e Moda e Deicida.
import os, re, sys
R = sys.argv[1]
LANG = {'': 'pt', 'en/': 'en', 'es/': 'es', 'de/': 'de', 'fr/': 'fr', 'it/': 'it', 'ja/': 'ja', 'zh/': 'zh'}
GEN = {
 'volei-total':  dict(pt='Vôlei de arcade', en='Arcade volleyball', es='Vóley arcade', de='Arcade-Volleyball', fr='Volley arcade', it='Pallavolo arcade', ja='アーケードバレーボール', zh='街机排球'),
 'rota-estelar': dict(pt='Jogo de nave', en='Space shooter', es='Juego de naves', de='Weltraum-Shooter', fr='Shoot spatial', it='Sparatutto spaziale', ja='宇宙シューティング', zh='太空射击'),
 'xodo':         dict(pt='Bichinho virtual', en='Virtual pet', es='Mascota virtual', de='Virtuelles Haustier', fr='Animal virtuel', it='Animaletto virtuale', ja='バーチャルペット', zh='电子宠物'),
 'gol-de-placa': dict(pt='Pênaltis e faltas', en='Penalties and free kicks', es='Penaltis y faltas', de='Elfmeter und Freistöße', fr='Penalties et coups francs', it='Rigori e punizioni', ja='PKとフリーキック', zh='点球和任意球'),
 'golaco':       dict(pt='Futsal', en='Futsal', es='Fútbol sala', de='Futsal', fr='Futsal', it='Calcio a 5', ja='フットサル', zh='五人制足球'),
}
NOVO = r'(?:Novo jogo|New game|Nuevo juego|Juego nuevo|Neues Spiel|Nouveau jeu|Nuovo gioco|新作ゲーム|新作|新游戏)'
GOLACO_EYE = r'(?:Novo no iPhone e no Android|New on iPhone and Android|Nuevo en iPhone y Android|Neu auf iPhone und Android|Nouveau sur iPhone et Android|Nuovo su iPhone e Android|iPhone・Android で配信開始|已登陆 iPhone 和 Android)'
changed = {}
def rw(path, fn):
    p = os.path.join(R, path)
    t = open(p, encoding='utf-8', newline='').read()
    n = fn(t)
    if n != t:
        open(p, 'w', encoding='utf-8', newline='').write(n); changed[path] = changed.get(path, 0) + 1
# 1) paginas dos jogos: eyebrow e selo de preco
for pre, lg in LANG.items():
    for slug, g in GEN.items():
        def f(t, slug=slug, g=g, lg=lg):
            eye = GOLACO_EYE + '|' + NOVO if slug == 'golaco' else NOVO
            t = re.sub(r'(<p class="eyebrow">)(?:' + eye + r')(</p><h1>)', lambda m: m.group(1) + g[lg] + m.group(2), t)
            # pt: "⚽ Novo jogo · R$ 3,90" -> "⚽ R$ 3,90"
            t = re.sub(r'(<span class="price">\S+ )' + NOVO + r' · ', r'\1', t)
            # outros idiomas com selo "sem anuncios" ao lado: tira o selo "New game"
            t = re.sub(r'<span class="price">\S+ ' + NOVO + r'</span>(?=<span class="price free">)', '', t)
            return t
        rw(pre + slug + '/index.html', f)
# 2) home: textos "novos" e "novo Financas"
HOME = {
 'pt': [('. Novos: Vôlei Total', '. E ainda Vôlei Total'), ('e o novo Finanças', 'e o Finanças'), (' e Gelada 🍺, e os novos Vôlei Total 🏐 e Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 e Xodó 🥚')],
 'en': [('. New: Vôlei Total', '. Also Vôlei Total'), ('and the new Finanças', 'and Finanças'), (' and Gelada 🍺, plus the new Vôlei Total 🏐 and Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 and Xodó 🥚')],
 'es': [('. Nuevos: Vôlei Total', '. Y también Vôlei Total'), ('y la nueva Finanças', 'y Finanças'), (' y Gelada 🍺, y los nuevos Vôlei Total 🏐 y Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 y Xodó 🥚')],
 'de': [('. Neu: Vôlei Total', '. Außerdem Vôlei Total'), ('und neu Finanças', 'und Finanças'), (' und Gelada 🍺, dazu neu Vôlei Total 🏐 und Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 und Xodó 🥚')],
 'fr': [('. Nouveaux : Vôlei Total', '. Et aussi Vôlei Total'), ('et la nouvelle Finanças', 'et Finanças'), (' et Gelada 🍺, et les nouveaux Vôlei Total 🏐 et Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 et Xodó 🥚')],
 'it': [('. Nuovi: Vôlei Total', '. E anche Vôlei Total'), ('e la nuova Finanças', 'e Finanças'), (' e Gelada 🍺, e i nuovi Vôlei Total 🏐 e Xodó 🥚', ', Gelada 🍺, Vôlei Total 🏐 e Xodó 🥚')],
 'ja': [('。新作：Vôlei Total', '。さらに Vôlei Total'), ('話すだけで支出を記録できる新しいアプリ Finanças も登場。', '話すだけで支出を記録できるアプリ Finanças もあります。'), ('、そして新作の Vôlei Total 🏐 と Xodó 🥚', '、Vôlei Total 🏐、Xodó 🥚')],
 'zh': [('。新游戏：Vôlei Total', '。还有 Vôlei Total'), ('说一句就能记账的新应用 Finanças', '说一句就能记账的应用 Finanças'), (' 和 Gelada 🍺，还有新作 Vôlei Total 🏐 和 Xodó 🥚', '、Gelada 🍺、Vôlei Total 🏐 和 Xodó 🥚')],
}
# 3) kit de imprensa
PRESS = {
 'pt': [('Novos no iPhone: Vôlei Total', 'No iPhone também: Vôlei Total'), ('Um esconde-esconde novinho, feito para o celular', 'Um esconde-esconde feito para o celular')],
 'en': [('plus the new Vôlei Total, Xodó and Finanças', 'plus Vôlei Total, Xodó and Finanças'), ('New on iPhone: Vôlei Total', 'Also on iPhone: Vôlei Total'), ('A brand-new hide-and-seek game made for the phone', 'A hide-and-seek game made for the phone')],
 'es': [('Nuevos en iPhone: Vôlei Total', 'También en iPhone: Vôlei Total'), ('Un escondite totalmente nuevo hecho para el móvil', 'Un escondite hecho para el móvil')],
 'de': [('Neu auf dem iPhone: Vôlei Total', 'Außerdem auf dem iPhone: Vôlei Total'), ('Ein ganz neues Versteckspiel fürs Handy', 'Ein Versteckspiel fürs Handy')],
 'fr': [('Nouveaux sur iPhone : Vôlei Total', 'Aussi sur iPhone : Vôlei Total'), ('Un tout nouveau cache-cache pensé pour le téléphone', 'Un cache-cache pensé pour le téléphone')],
 'it': [('Nuovi su iPhone: Vôlei Total', 'Anche su iPhone: Vôlei Total'), ('Un nascondino tutto nuovo pensato per il telefono', 'Un nascondino pensato per il telefono')],
 'ja': [('iPhone の新作：', 'iPhone ではさらに：'), ('スマホのために作られた新しいかくれんぼ。', 'スマホのために作られたかくれんぼ。')],
 'zh': [('iPhone 新作：', 'iPhone 上还有：'), ('一款专为手机打造的全新捉迷藏游戏', '一款专为手机打造的捉迷藏游戏')],
}
def rep(pairs):
    def f(t):
        for a, b in pairs: t = t.replace(a, b)
        return t
    return f
for pre, lg in LANG.items():
    rw(pre + 'index.html', rep(HOME[lg]))
PRESS_PATH = {'pt': 'imprensa/index.html', 'en': 'press/index.html'}
for lg in LANG.values():
    rw(PRESS_PATH.get(lg, lg + '/press/index.html'), rep(PRESS[lg]))
# o gerador do kit usa os mesmos textos: troca neles tambem
allp = [p for v in PRESS.values() for p in v] + [("('ESCONDE', 'A brand-new hide')", "('ESCONDE', 'A hide-and-seek game made')")]
rw('_paginas/imprensa.py', rep(allp))
for k, v in sorted(changed.items()): print(k)
print(len(changed), 'arquivos')
