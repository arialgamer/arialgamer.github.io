# Deicida 1.2 no site (29/11/2026): preços novos (capítulo R$ 9,99 / US$ 1.99, Passe R$ 69,99 / US$ 13.99),
# armas e armaduras de cada mitologia no lugar das "duas khopesh", cartões e pergunta da 1.2, nos 8 idiomas.
# Mexe só nos trechos do Deicida (página do jogo, bloco da home, linha da tabela de preços, kit de imprensa,
# sitemap e llms.txt). Uso: python _paginas/deicida_12.py
# ATENÇÃO (09/12/2026): os preços por capítulo e o Passe acima acabaram em 05/12/2026 (ver _paginas/deicida_preco_0512.py).
# Hoje o prólogo e a luta contra Sobek são grátis e o jogo completo custa R$ 49,99 / US$ 9.99, em compra única, sem anúncios.
# Por isso as trocas de preço (PT_PRICES, US_PRICES) estão vazias e o llms.txt recebe o texto de hoje: rodar de novo não volta os preços velhos.
import io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ['pt', 'en', 'es', 'fr', 'de', 'it', 'ja', 'zh']


def page(l, kind):
    if kind == 'jogo': return ROOT / ('deicida/index.html' if l == 'pt' else f'{l}/deicida/index.html')
    if kind == 'home': return ROOT / ('index.html' if l == 'pt' else f'{l}/index.html')
    if kind == 'imprensa': return ROOT / ('imprensa/index.html' if l == 'pt' else 'press/index.html' if l == 'en' else f'{l}/press/index.html')


def esc(t):  # texto para HTML (as páginas escrevem o apóstrofo como &#x27;)
    return t.replace("'", '&#x27;')


# preços: só dentro dos trechos do Deicida
PT_PRICES = []  # (até 05/12: capítulo R$ 9,99 e Passe R$ 69,99; não existem mais)
US_PRICES = []  # (até 05/12: capítulo US$ 1.99 e Passe US$ 13.99; não existem mais)


def prices(l, t):
    for a, b in (PT_PRICES if l == 'pt' else US_PRICES): t = t.replace(a, b)
    return t


# a frase das armas na descrição (meta, dados estruturados, sitemap)
META = {
    'pt': ('com duas khopesh, combos', 'com armas e armaduras de cada mitologia, combos'),
    'en': ('with twin khopesh, combos', 'with weapons and armor from every mythology, combos'),
    'es': ('con dos khopesh, combos', 'con armas y armaduras de cada mitología, combos'),
    'fr': ('avec deux khépesh, des combos', 'avec des armes et armures de chaque mythologie, des combos'),
    'de': ('mit zwei Khopesch, Kombos', 'mit Waffen und Rüstungen aus jeder Mythologie, Kombos'),
    'it': ('con due khopesh, combo', 'con armi e armature di ogni mitologia, combo'),
    'ja': ('二本のケペシュ、コンボ', '神話ごとの武器と防具、コンボ'),
    'zh': ('双持弯刀、连招', '每个神话的武器与护甲、连招'),
}

# o item das armas na lista do topo e um item novo (três finais e 100 conquistas)
FEAT = {
    'pt': ('<b>Armas e armaduras</b>: de cada mitologia, com combos, parry, golpe final em câmera lenta e a Fúria Deicida',
           '<b>Três finais e 100 conquistas</b>: vídeos entre as mitologias, Crônicas dos 121 deuses e Desafio do Dia'),
    'en': ('<b>Weapons and armor</b>: from every mythology, with combos, parries, slow-motion finishers and the Deicide Fury',
           '<b>Three endings and 100 achievements</b>: cinematics between mythologies, Chronicles of the 121 gods and a Daily Challenge'),
    'es': ('<b>Armas y armaduras</b>: de cada mitología, con combos, parry, golpe final en cámara lenta y la Furia Deicida',
           '<b>Tres finales y 100 logros</b>: videos entre las mitologías, Crónicas de los 121 dioses y Desafío del Día'),
    'fr': ('<b>Armes et armures</b> : de chaque mythologie, avec combos, parades, coups de grâce au ralenti et la Fureur Déicide',
           '<b>Trois fins et 100 succès</b> : cinématiques entre les mythologies, Chroniques des 121 dieux et Défi du Jour'),
    'de': ('<b>Waffen und Rüstungen</b>: aus jeder Mythologie, mit Kombos, Parieren, Finishern in Zeitlupe und dem Zorn des Gottesmörders',
           '<b>Drei Enden und 100 Erfolge</b>: Zwischensequenzen zwischen den Mythologien, Chroniken der 121 Götter und Tagesherausforderung'),
    'it': ('<b>Armi e armature</b>: di ogni mitologia, con combo, parate, colpi finali al rallentatore e la Furia Deicida',
           '<b>Tre finali e 100 obiettivi</b>: filmati tra le mitologie, Cronache dei 121 dèi e Sfida del Giorno'),
    'ja': ('<b>武器と防具</b>：神話ごとに手に入り、コンボ、パリィ、スローモーションのとどめ、神殺しの憤怒で戦う',
           '<b>3つのエンディングと100の実績</b>：神話をつなぐムービー、121柱の神々の記録、デイリーチャレンジ'),
    'zh': ('<b>武器与护甲</b>：每个神话都有，配合连招、格挡反击、慢动作终结技与弑神之怒',
           '<b>三个结局与 100 项成就</b>：连接各神话的过场动画、121 位神的编年与每日挑战'),
}

# o cartão "Armas" e três cartões novos (título, texto)
ARMS = {
    'pt': "As khopesh no começo e mais 13 armas na jornada, como a Macuahuitl asteca, o Martelo de Ilmarinen e a Espada Gram, além do arco de Bastet e da Divina, que muda de forma a cada mitologia.",
    'en': "The khopesh at the start and 13 more weapons along the way, like the Aztec Macuahuitl, the Hammer of Ilmarinen and the Sword Gram, plus Bastet's bow and the Divina, which changes form in every mythology.",
    'es': "Los khopesh al principio y 13 armas más en el camino, como la Macuahuitl azteca, el Martillo de Ilmarinen y la Espada Gram, además del arco de Bastet y la Divina, que cambia de forma en cada mitología.",
    'fr': "Les khépesh au départ et 13 autres armes en chemin, comme la Macuahuitl aztèque, le Marteau d'Ilmarinen et l'Épée Gram, plus l'arc de Bastet et la Divina, qui change de forme à chaque mythologie.",
    'de': "Die Khopesch zu Beginn und 13 weitere Waffen unterwegs, etwa die aztekische Macuahuitl, der Hammer des Ilmarinen und das Schwert Gram, dazu Bastets Bogen und die Divina, die in jeder Mythologie ihre Form ändert.",
    'it': "I khopesh all'inizio e altre 13 armi lungo il viaggio, come la Macuahuitl azteca, il Martello di Ilmarinen e la Spada Gram, più l'arco di Bastet e la Divina, che cambia forma in ogni mitologia.",
    'ja': "最初はケペシュ。旅の途中で、アステカのマカナ、イルマリネンの鎚、グラムなど13の武器が加わり、バステトの弓と、神話ごとに姿を変える伝説の武器「ディヴィナ」も手に入る。",
    'zh': "开局使用弯刀，旅途中再获得 13 把武器，例如阿兹特克的马夸维特、伊尔玛利宁之锤和格拉姆之剑，还有芭丝特之弓，以及在每个神话中都会改变形态的传奇武器“迪维娜”。",
}
CARDS = {
    'pt': [('🛡️', 'Armaduras e aliados', "Cada mitologia dá quatro peças de armadura, comuns, raras ou lendárias, cada uma com a sua história. E um herói daquele povo, como Gilgamesh ou Brunhilda, entra na luta contra o chefe ao seu lado."),
           ('🌳', 'Árvore e fusões', "Gaste Æther na árvore de habilidades e junte poderes de mitologias diferentes em fusões mais fortes. Cada inimigo tem uma fraqueza para descobrir."),
           ('📜', 'Três finais', "Vídeos ligam cada mitologia à próxima, e a jornada termina em um de três finais, com epílogo. E ainda: Crônicas dos 121 deuses, 100 conquistas, Desafio do Dia, Jornada do Caos e três dificuldades.")],
    'en': [('🛡️', 'Armor and allies', "Every mythology gives four armor pieces, common, rare or legendary, each with its own story. And a hero of that people, like Gilgamesh or Brunhild, joins the boss fight at your side."),
           ('🌳', 'Skill tree and fusions', "Spend Æther on the skill tree and combine powers from different mythologies into stronger fusions. Every enemy has a weakness to discover."),
           ('📜', 'Three endings', "Cinematics link each mythology to the next, and the journey ends in one of three endings, with an epilogue. Plus: Chronicles of the 121 gods, 100 achievements, Daily Challenge, Journey of Chaos and three difficulties.")],
    'es': [('🛡️', 'Armaduras y aliados', "Cada mitología da cuatro piezas de armadura, comunes, raras o legendarias, cada una con su historia. Y un héroe de ese pueblo, como Gilgamesh o Brunilda, entra a la pelea contra el jefe a tu lado."),
           ('🌳', 'Árbol y fusiones', "Usa el Æther en el árbol de habilidades y combina poderes de mitologías distintas en fusiones más fuertes. Cada enemigo tiene una debilidad por descubrir."),
           ('📜', 'Tres finales', "Videos unen cada mitología con la siguiente, y el viaje termina en uno de tres finales, con epílogo. Y además: Crónicas de los 121 dioses, 100 logros, Desafío del Día, Travesía del Caos y tres dificultades.")],
    'fr': [('🛡️', 'Armures et alliés', "Chaque mythologie donne quatre pièces d'armure, communes, rares ou légendaires, chacune avec son histoire. Et un héros de ce peuple, comme Gilgamesh ou Brunehilde, rejoint le combat contre le boss à tes côtés."),
           ('🌳', 'Arbre et fusions', "Dépense l'Æther dans l'arbre de compétences et combine des pouvoirs de mythologies différentes en fusions plus fortes. Chaque ennemi a une faiblesse à découvrir."),
           ('📜', 'Trois fins', "Des cinématiques relient chaque mythologie à la suivante, et le voyage s'achève sur l'une de trois fins, avec épilogue. Et aussi : Chroniques des 121 dieux, 100 succès, Défi du Jour, Voyage du Chaos et trois difficultés.")],
    'de': [('🛡️', 'Rüstungen und Verbündete', "Jede Mythologie bringt vier Rüstungsteile, gewöhnlich, selten oder legendär, jedes mit eigener Geschichte. Und ein Held dieses Volkes, etwa Gilgamesch oder Brünhild, kämpft an deiner Seite gegen den Boss."),
           ('🌳', 'Baum und Fusionen', "Investiere Æther in den Fähigkeitenbaum und verbinde Kräfte verschiedener Mythologien zu stärkeren Fusionen. Jeder Gegner hat eine Schwäche, die du entdecken kannst."),
           ('📜', 'Drei Enden', "Zwischensequenzen verbinden jede Mythologie mit der nächsten, und die Reise endet mit einem von drei Enden samt Epilog. Dazu: Chroniken der 121 Götter, 100 Erfolge, Tagesherausforderung, Reise des Chaos und drei Schwierigkeitsgrade.")],
    'it': [('🛡️', 'Armature e alleati', "Ogni mitologia dà quattro pezzi di armatura, comuni, rari o leggendari, ognuno con la sua storia. E un eroe di quel popolo, come Gilgamesh o Brunilde, entra nella lotta contro il boss al tuo fianco."),
           ('🌳', 'Albero e fusioni', "Spendi l'Æther nell'albero delle abilità e unisci poteri di mitologie diverse in fusioni più forti. Ogni nemico ha una debolezza da scoprire."),
           ('📜', 'Tre finali', "Filmati collegano ogni mitologia alla successiva, e il viaggio finisce con uno di tre finali, con epilogo. E poi: Cronache dei 121 dèi, 100 obiettivi, Sfida del Giorno, Viaggio del Caos e tre difficoltà.")],
    'ja': [('🛡️', '防具と仲間', "神話ごとに4つの防具が手に入る。コモン、レア、レジェンダリーがあり、それぞれに物語がある。さらにギルガメシュやブリュンヒルドのような、その地の英雄がボス戦で共に戦う。"),
           ('🌳', 'スキルツリーと融合', "エーテルでスキルツリーを強化し、異なる神話の力を組み合わせて、より強い融合技に。敵にはそれぞれ見つけるべき弱点がある。"),
           ('📜', '3つのエンディング', "ムービーが各神話を次の神話へつなぎ、旅はエピローグ付きの3つのエンディングのどれかで終わる。ほかにも121柱の神々の記録、100の実績、デイリーチャレンジ、混沌の旅、3つの難易度。")],
    'zh': [('🛡️', '护甲与盟友', "每个神话提供四件护甲，分为普通、稀有和传奇，每件都有自己的故事。那个民族的英雄，例如吉尔伽美什或布伦希尔德，会在首领战中与你并肩作战。"),
           ('🌳', '技能树与融合', "用以太升级技能树，并把不同神话的力量组合成更强的融合技。每个敌人都有等你发现的弱点。"),
           ('📜', '三个结局', "过场动画把每个神话连接到下一个，旅程以三个带尾声的结局之一收尾。此外还有 121 位神的编年、100 项成就、每日挑战、混沌之旅和三种难度。")],
}

# pergunta nova: o que tem de novo na 1.2
FAQ = {
    'pt': ('O que tem de novo na versão 1.2?', "Armas e armaduras de cada mitologia, aliados que entram na luta, árvore de habilidades, fusões de poderes, fraquezas dos inimigos, vídeos entre as mitologias, três finais com epílogo, Crônicas dos 121 deuses, 100 conquistas (no Game Center, no iPhone), Fúria Deicida, Desafio do Dia, três dificuldades, um percurso com a cara de cada povo e uma música para cada mitologia, com a trilha para salvar no celular."),
    'en': ("What's new in version 1.2?", "Weapons and armor from every mythology, allies who join the fight, a skill tree, power fusions, enemy weaknesses, cinematics between mythologies, three endings with an epilogue, Chronicles of the 121 gods, 100 achievements (in Game Center on iPhone), the Deicide Fury, a Daily Challenge, three difficulties, a path styled after each people and a theme for every mythology, with a soundtrack you can save to your phone."),
    'es': ('¿Qué hay de nuevo en la versión 1.2?', "Armas y armaduras de cada mitología, aliados que se unen a la pelea, árbol de habilidades, fusiones de poderes, debilidades de los enemigos, videos entre las mitologías, tres finales con epílogo, Crónicas de los 121 dioses, 100 logros (en Game Center, en iPhone), la Furia Deicida, el Desafío del Día, tres dificultades, un recorrido con el estilo de cada pueblo y una música para cada mitología, con la banda sonora para guardar en el celular."),
    'fr': ('Quoi de neuf dans la version 1.2 ?', "Des armes et armures de chaque mythologie, des alliés qui rejoignent le combat, un arbre de compétences, des fusions de pouvoirs, les faiblesses des ennemis, des cinématiques entre les mythologies, trois fins avec épilogue, les Chroniques des 121 dieux, 100 succès (dans Game Center sur iPhone), la Fureur Déicide, le Défi du Jour, trois difficultés, un parcours aux couleurs de chaque peuple et une musique pour chaque mythologie, avec la bande originale à enregistrer sur le téléphone."),
    'de': ('Was ist neu in Version 1.2?', "Waffen und Rüstungen aus jeder Mythologie, Verbündete, die mitkämpfen, ein Fähigkeitenbaum, Fusionen von Kräften, Schwächen der Gegner, Zwischensequenzen zwischen den Mythologien, drei Enden mit Epilog, die Chroniken der 121 Götter, 100 Erfolge (im Game Center auf dem iPhone), der Zorn des Gottesmörders, die Tagesherausforderung, drei Schwierigkeitsgrade, ein Weg im Stil jedes Volkes und ein Thema für jede Mythologie, mit einem Soundtrack zum Speichern auf dem Handy."),
    'it': ("Cosa c'è di nuovo nella versione 1.2?", "Armi e armature di ogni mitologia, alleati che si uniscono alla lotta, albero delle abilità, fusioni di poteri, debolezze dei nemici, filmati tra le mitologie, tre finali con epilogo, Cronache dei 121 dèi, 100 obiettivi (in Game Center su iPhone), la Furia Deicida, la Sfida del Giorno, tre difficoltà, un percorso nello stile di ogni popolo e una musica per ogni mitologia, con la colonna sonora da salvare sul telefono."),
    'ja': ('バージョン1.2の新要素は？', "神話ごとの武器と防具、共に戦う仲間、スキルツリー、力の融合、敵の弱点、神話をつなぐムービー、エピローグ付きの3つのエンディング、121柱の神々の記録、100の実績（iPhoneではGame Center）、神殺しの憤怒、デイリーチャレンジ、3つの難易度、各民族の特色ある道、そして神話ごとの音楽（サウンドトラックはスマホに保存できます）。"),
    'zh': ('1.2 版有哪些新内容？', "每个神话的武器与护甲、并肩作战的盟友、技能树、力量融合、敌人弱点、连接各神话的过场动画、三个带尾声的结局、121 位神的编年、100 项成就（iPhone 上为 Game Center）、弑神之怒、每日挑战、三种难度、具有各民族特色的道路，以及每个神话专属的音乐（原声可保存到手机）。"),
}

# o parágrafo do kit de imprensa: a frase das armas
PRESS = {
    'pt': ('Duas khopesh, combos, esquivas, parry e golpes finais em câmera lenta', 'Armas e armaduras de cada mitologia, aliados na luta, combos, esquivas, parry, golpes finais em câmera lenta, três finais e 100 conquistas'),
    'en': ('Twin khopesh, combos, dodges, parries and slow-motion finishers', 'Weapons and armor from every mythology, allies in battle, combos, dodges, parries, slow-motion finishers, three endings and 100 achievements'),
    'es': ('Dos khopesh, combos, esquivas, bloqueos y remates a cámara lenta', 'Armas y armaduras de cada mitología, aliados en la pelea, combos, esquivas, bloqueos, remates a cámara lenta, tres finales y 100 logros'),
    'fr': ('Deux khopesh, combos, esquives, parades et coups de grâce au ralenti', 'Armes et armures de chaque mythologie, alliés au combat, combos, esquives, parades, coups de grâce au ralenti, trois fins et 100 succès'),
    'it': ('Due khopesh, combo, schivate, parate e colpi finali al rallentatore', 'Armi e armature di ogni mitologia, alleati in battaglia, combo, schivate, parate, colpi finali al rallentatore, tre finali e 100 obiettivi'),
    'de': ('Zwei Khopesch, Combos, Ausweichen, Parieren und Finisher in Zeitlupe', 'Waffen und Rüstungen aus jeder Mythologie, Verbündete im Kampf, Combos, Ausweichen, Parieren, Finisher in Zeitlupe, drei Enden und 100 Erfolge'),
    'ja': ('2本のケペシュ、コンボ、回避、パリィ、スローモーションのフィニッシュ', '神話ごとの武器と防具、共に戦う仲間、コンボ、回避、パリィ、スローモーションのフィニッシュ、3つのエンディングと100の実績'),
    'zh': ('双持赫帕什弯刀、连招、闪避、格挡和慢动作终结技', '每个神话的武器与护甲、并肩作战的盟友、连招、闪避、格挡、慢动作终结技、三个结局与 100 项成就'),
}

# fotos novas da 1.2 (do próprio jogo, TestResults/site): trocam fotos só do Egito na página do jogo e na home
PHOTOS = {  # foto antiga -> (foto nova, {idioma: (alt, legenda)})
    'anubis': ('marduk', {
        'pt': ('Marduk, rei dos deuses, diante do zigurate, contra o herói e o aliado Gilgamesh', 'Marduk e Gilgamesh'),
        'en': ('Marduk, king of the gods, before the ziggurat, against the hero and his ally Gilgamesh', 'Marduk and Gilgamesh'),
        'es': ('Marduk, rey de los dioses, ante el zigurat, contra el héroe y su aliado Gilgamesh', 'Marduk y Gilgamesh'),
        'fr': ('Marduk, roi des dieux, devant la ziggourat, face au héros et à son allié Gilgamesh', 'Marduk et Gilgamesh'),
        'de': ('Marduk, König der Götter, vor der Zikkurat, gegen den Helden und seinen Verbündeten Gilgamesch', 'Marduk und Gilgamesch'),
        'it': ("Marduk, re degli dèi, davanti alla ziggurat, contro l'eroe e il suo alleato Gilgamesh", 'Marduk e Gilgamesh'),
        'ja': ('ジッグラトを背にした神々の王マルドゥクと、主人公と仲間のギルガメシュ', 'マルドゥクとギルガメシュ'),
        'zh': ('金字形神塔前的众神之王马尔杜克，对阵主角与盟友吉尔伽美什', '马尔杜克与吉尔伽美什')}),
    'mercado': ('tonatiuh', {
        'pt': ('Tonatiuh, o quinto sol, contra o herói e o aliado Xólotl, com a pirâmide asteca ao fundo', 'Tonatiuh e Xólotl'),
        'en': ('Tonatiuh, the fifth sun, against the hero and his ally Xolotl, with the Aztec pyramid behind', 'Tonatiuh and Xolotl'),
        'es': ('Tonatiuh, el quinto sol, contra el héroe y su aliado Xólotl, con la pirámide azteca al fondo', 'Tonatiuh y Xólotl'),
        'fr': ('Tonatiuh, le cinquième soleil, face au héros et à son allié Xolotl, avec la pyramide aztèque au fond', 'Tonatiuh et Xolotl'),
        'de': ('Tonatiuh, die fünfte Sonne, gegen den Helden und seinen Verbündeten Xolotl, im Hintergrund die Aztekenpyramide', 'Tonatiuh und Xolotl'),
        'it': ("Tonatiuh, il quinto sole, contro l'eroe e il suo alleato Xolotl, con la piramide azteca sullo sfondo", 'Tonatiuh e Xolotl'),
        'ja': ('アステカのピラミッドを背にした第五の太陽トナティウと、主人公と仲間のショロトル', 'トナティウとショロトル'),
        'zh': ('以阿兹特克金字塔为背景的第五太阳托纳蒂乌，对阵主角与盟友修洛特尔', '托纳蒂乌与修洛特尔')}),
    'jardim': ('morrigan', {
        'pt': ('A Morrígan, a rainha dos corvos, na névoa roxa do pântano celta, contra o herói e o aliado Cú Chulainn', 'A Morrígan e Cú Chulainn'),
        'en': ('The Morrígan, queen of ravens, in the purple mist of the Celtic marsh, against the hero and his ally Cú Chulainn', 'The Morrígan and Cú Chulainn'),
        'es': ('La Morrígan, la reina de los cuervos, en la niebla morada del pantano celta, contra el héroe y su aliado Cú Chulainn', 'La Morrígan y Cú Chulainn'),
        'fr': ('La Morrígan, reine des corbeaux, dans la brume violette du marais celte, face au héros et à son allié Cú Chulainn', 'La Morrígan et Cú Chulainn'),
        'de': ('Die Morrígan, Königin der Raben, im violetten Nebel des keltischen Sumpfs, gegen den Helden und seinen Verbündeten Cú Chulainn', 'Die Morrígan und Cú Chulainn'),
        'it': ("La Morrígan, regina dei corvi, nella nebbia viola della palude celtica, contro l'eroe e il suo alleato Cú Chulainn", 'La Morrígan e Cú Chulainn'),
        'ja': ('ケルトの沼の紫の霧に立つ鴉の女王モリガンと、主人公と仲間のクー・フーリン', 'モリガンとクー・フーリン'),
        'zh': ('凯尔特沼泽紫雾中的鸦之女王摩利甘，对阵主角与盟友库丘林', '摩利甘与库丘林')}),
    'templo': ('jupiter', {
        'pt': ('Júpiter, o rei dos deuses, diante do templo romano, contra o herói e o aliado Enéias', 'Júpiter e Enéias'),
        'en': ('Jupiter, king of the gods, before the Roman temple, against the hero and his ally Aeneas', 'Jupiter and Aeneas'),
        'es': ('Júpiter, el rey de los dioses, ante el templo romano, contra el héroe y su aliado Eneas', 'Júpiter y Eneas'),
        'fr': ('Jupiter, le roi des dieux, devant le temple romain, face au héros et à son allié Énée', 'Jupiter et Énée'),
        'de': ('Jupiter, der König der Götter, vor dem römischen Tempel, gegen den Helden und seinen Verbündeten Äneas', 'Jupiter und Äneas'),
        'it': ("Giove, il re degli dèi, davanti al tempio romano, contro l'eroe e il suo alleato Enea", 'Giove ed Enea'),
        'ja': ('ローマの神殿を背にした神々の王ユピテルと、主人公と仲間のアエネアス', 'ユピテルとアエネアス'),
        'zh': ('罗马神殿前的众神之王朱庇特，对阵主角与盟友埃涅阿斯', '朱庇特与埃涅阿斯')}),
}
# o vídeo novo (a luta contra Tonatiuh, com os poderes, o aliado e o golpe final)
CLIP = {'pt': 'Batalha', 'en': 'Battle', 'es': 'Batalla', 'fr': 'Bataille', 'de': 'Kampf', 'it': 'Battaglia', 'ja': '決戦', 'zh': '决战'}


def media(t, l):
    for old, (new, txt) in PHOTOS.items():
        alt, cap = txt[l]
        t = re.sub(r'<figure( class="reveal")?><img src="(/?)media/deicida-foto-' + old + r'\.jpg" alt="[^"]*" loading="lazy"><figcaption>[^<]*</figcaption></figure>',
                   lambda m: f'<figure{m.group(1) or ""}><img src="{m.group(2)}media/deicida-foto-{new}.jpg" alt="{esc(alt)}" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>', t)
    if 'media/deicida-batalha' not in t:
        t = re.sub(r'(<button class="clip" type="button" aria-pressed="false" data-src="(/?)media/deicida-sobek">.*?</button>)',
                   lambda m: m.group(1) + eol(m.string, m.start()) + f'          <button class="clip" type="button" aria-pressed="false" data-src="{m.group(2)}media/deicida-batalha"><img src="{m.group(2)}media/deicida-batalha.jpg" alt="" loading="lazy"><span class="bar"><span></span></span>{CLIP[l]}</button>',
                   t, count=1, flags=re.S)
    return t

changed = set()


def load(p): return io.open(p, encoding='utf-8', newline='').read()  # mantém as quebras de linha (há arquivos com CRLF e LF misturados)


def eol(text, pos):
    """A quebra de linha da linha em pos, para o que for inserido seguir o arquivo."""
    i = text.find('\n', pos)
    return '\r\n' if i > 0 and text[i - 1] == '\r' else '\n'


def save(p, before, after):
    if after != before:
        io.open(p, 'w', encoding='utf-8', newline='').write(after); changed.add(str(p.relative_to(ROOT)))


def sub_segments(text, pattern, fn):
    return re.sub(pattern, lambda m: fn(m.group(0)), text, flags=re.S)


def ld_faq(text, l):
    """Acrescenta a pergunta da 1.2 aos dados estruturados, logo depois da pergunta do preço."""
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', text, re.S)
    d = json.loads(m.group(2))
    q, a = FAQ[l]
    for node in (d.get('@graph') or [d]):
        if node.get('@type') == 'FAQPage':
            ents = node['mainEntity']
            if any(e['name'] == q for e in ents): return text
            ents.insert(3, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    nl = eol(text, m.start(2))
    raw = nl + json.dumps(d, ensure_ascii=False, indent=1).replace('\n', nl) + nl
    return text[:m.start(2)] + raw + text[m.end(2):]


ALLIES = {
    'pt': '<b>Aliados na luta</b>: um herói de cada povo, como Gilgamesh ou Brunhilda, enfrenta o chefe ao seu lado',
    'en': '<b>Allies in battle</b>: a hero of each people, like Gilgamesh or Brunhild, faces the boss at your side',
    'es': '<b>Aliados en la pelea</b>: un héroe de cada pueblo, como Gilgamesh o Brunilda, enfrenta al jefe a tu lado',
    'fr': '<b>Alliés au combat</b> : un héros de chaque peuple, comme Gilgamesh ou Brunehilde, affronte le boss à tes côtés',
    'de': '<b>Verbündete im Kampf</b>: ein Held jedes Volkes, etwa Gilgamesch oder Brünhild, stellt sich mit dir dem Boss',
    'it': '<b>Alleati in battaglia</b>: un eroe di ogni popolo, come Gilgamesh o Brunilde, affronta il boss al tuo fianco',
    'ja': '<b>共に戦う仲間</b>：ギルガメシュやブリュンヒルドなど、各地の英雄がボス戦で隣に立つ',
    'zh': '<b>并肩作战的盟友</b>：每个民族的英雄，例如吉尔伽美什或布伦希尔德，会与你一起迎战首领',
}


def feats(t, l):
    feat, extra = FEAT[l]
    t, n = re.subn(r'<li><i>⚔️</i><span><b>[^<]*</b>[^<]*</span></li>', f'<li><i>⚔️</i><span>{feat}</span></li>', t)
    if n and '<li><i>🏆</i>' not in t:
        t = re.sub(r'(<li><i>✨</i><span>.*?</span></li>)', lambda m: m.group(1) + eol(m.string, m.start()) + f'          <li><i>🏆</i><span>{extra}</span></li>', t, count=1)
    if n and '<li><i>🤝</i>' not in t:  # seis itens: a lista fica par em duas colunas
        t = re.sub(r'(<li><i>🏆</i><span>.*?</span></li>)', lambda m: m.group(1) + eol(m.string, m.start()) + f'          <li><i>🤝</i><span>{ALLIES[l]}</span></li>', t, count=1)
    return t, n


for l in LANGS:
    old, new = META[l]
    # página do jogo
    p = page(l, 'jogo'); s = load(p); t = prices(l, s)
    t = t.replace(old, new)
    t, n = feats(t, l); assert n == 1, (p, 'item das armas')
    t, n = re.subn(r'(<div class="em">🏹</div><h3>[^<]*</h3><p>)[^<]*(</p></article>)', lambda m: m.group(1) + esc(ARMS[l]) + m.group(2), t)
    assert n == 1, (p, 'cartão das armas')
    if '<div class="em">🛡️</div>' not in t:
        nl = eol(t, t.find('<div class="em">🎮</div>'))
        cards = ''.join(f'{nl}        <article class="reveal"><div class="em">{e}</div><h3>{esc(h)}</h3><p>{esc(x)}</p></article>' for e, h, x in CARDS[l])
        t, n = re.subn(r'(<div class="em">🎮</div><h3>[^<]*</h3><p>[^<]*</p></article>)', lambda m: m.group(1) + cards, t)
        assert n == 1, (p, 'cartões novos')
    q, a = FAQ[l]
    if esc(q) not in t:
        faq = re.search(r'<div class="faq">(.*?)</div>', t, re.S)
        items = list(re.finditer(r'<details><summary>.*?</details>', faq.group(1), re.S))
        at = faq.start(1) + items[2].end()
        t = t[:at] + eol(t, at - 2) + f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' + t[at:]
    t = ld_faq(t, l)
    t = media(t, l)
    save(p, s, t)

    # home: a seção do Deicida (com as fotos e os vídeos), a linha da tabela de preços e a descrição dos dados estruturados
    p = page(l, 'home'); s = load(p); t = s.replace(old, new)
    t, n = re.subn(r'<section class="game[^"]*deicida[^"]*"[^>]*>.*?</section>', lambda m: media(feats(prices(l, m.group(0)), l)[0], l), t, flags=re.S)
    assert n == 1, (p, 'seção do Deicida')
    t = sub_segments(t, r'<tr><td><a href="[^"]*deicida/">Deicida</a>.*?</tr>', lambda x: prices(l, x))
    save(p, s, t)

    # kit de imprensa: o parágrafo do Deicida (o gerador _paginas/imprensa.py está desatualizado desde 25/11; a página é editada direto)
    p = page(l, 'imprensa'); s = load(p)
    assert PRESS[l][0] in s or PRESS[l][1] in s, (p, 'frase das armas na imprensa')
    t = s.replace(*PRESS[l])
    t = sub_segments(t, r'<p>[^<]*(?:Sobek|ソベク|索贝克)[^<]*</p>', lambda x: prices(l, x))
    save(p, s, t)

# sitemap (descrições das páginas) e llms.txt
p = ROOT / 'sitemap.xml'; s = load(p); t = s
for l in LANGS: t = t.replace(*META[l])
save(p, s, t)
p = ROOT / 'llms.txt'; s = load(p)
save(p, s, re.sub(r'Free on iPhone and Android with the prologue and the first level; the other chapters are in-app purchases \([^)]*\)\.',
                  'Free prologue and first battle; full game US$ 9.99 (R$ 49,99), one-time purchase, no ads.', s))

print('\n'.join(sorted(changed)))
