# Labirinto no site inteiro, nos 8 idiomas (27/12/2026).
#
#   python _paginas/labirinto_site_271226.py
#
# NÃO RODAR MAIS sem conferir (30/12/2026): ele não conhece a ordem nova dos jogos nem as contas novas da imprensa. A chegada à App Store entrou por
# trocas de texto tiradas dele (ver o commit de 30/12).
# Podia rodar quantas vezes quisesse: tira o que ele mesmo pôs antes e põe de novo.
# QUANDO SAIR UMA LOJA: mude só as linhas de LOJAS e DATA logo abaixo e rode de novo.
# O script acende o botão da loja certa e ajusta os textos e os dados para os buscadores (a oferta só entra com loja no ar).
# A imprensa fala do Labirinto e do Estilo e Moda Arial na mesma linha: a situação do Estilo sai do cartão dele na home
# (atualize o Estilo antes, se ele já tiver chegado à App Store). Texto que o script não conhece faz ele parar, sem apagar.
#
# Fora daqui, de propósito: página do Mascote, promo.js (só jogos com desconto) e a Turma Arial (os espaços dela são outros).
# As imagens e os vídeos (media/labirinto-*, media/topo/labirinto*, media/voo, press/img/labirinto-*) já estão no site. As fotos são
# das capturas das 84 fases (labirinto/store/capturas da 1.1.0, f6c21798; a dos mundos e a do Fundo do Mar são novas) e, a do personagem, de labirinto/divulgacao/site/personagem (605c27b8);
# os vídeos são da rodada 2026-12-27-1.0.0-nuvem-papel (com o jogo no papel, a Floresta e o personagem), menos os do Gelo e do
# Vulcão, que são da rodada anterior e não mudaram.
# 29/12/2026 (1.1.0): os do Fundo do Mar e dos mundos ("84 labirintos em 7 mundos") são trechos da prévia da App Store da 1.1.0.
# A política (labirinto-privacidade) e a página do desafio (labirinto-desafio, igual byte a byte à do jogo) não passam por este script.
import html, json, os, re, sys, zipfile

PRECO = 'R$ 4,90'                     # decisão do dono em 27/12/2026; o preço aparece mesmo antes das lojas
LOJAS = {'apple': 'id6853052782', 'play': 'com.arial.labirinto'}  # quando sair: {'apple': 'id1234567890', 'play': 'com.arial.labirinto'}
DATA = '2026-12-30'                   # lastmod do sitemap e data do kit de imprensa

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://arialgamer.com.br/'
L = ['pt', 'en', 'es', 'de', 'fr', 'it', 'ja', 'zh']
HL = {'pt': 'pt-BR', 'zh': 'zh-Hans'}  # hreflang e inLanguage; os outros são iguais à pasta
NOME, EMOJI = 'Labirinto', '🐉'
pasta = lambda l: '' if l == 'pt' else l + '/'
suf = lambda l: '' if l == 'pt' else '-' + l
vid = lambda l: '' if l == 'pt' else '-en'   # os vídeos existem em português e em inglês
apple, play = LOJAS['apple'], LOJAS['play']
if apple and not play:
    sys.exit('Só a App Store: escreva antes a frase desse caso em DISP (hoje há: em breve, só Google Play, as duas).')
ESTADO = 'duas' if apple and play else 'play' if play else 'breve'
if ESTADO != 'breve' and not PRECO:
    sys.exit('Tem loja no ar e o PRECO está vazio: preencha os dois juntos.')
SO_BREVE = ESTADO == 'breve' and not PRECO  # sem preço e sem loja, o selo e a tabela dizem "Em breve"

# ---------------------------------------------------------------- situação nas lojas (frase forte, resto, prefixo curto)
DISP = {
    'pt': {'breve': ('Em breve na App Store e no Google Play', ', para iPhone, iPad e Android', 'Em breve no iPhone e no Android'),
           'play': ('Já no Google Play, para Android', '; em breve na App Store, para iPhone e iPad', 'Já no Android, em breve no iPhone'),
           'duas': ('Já na App Store e no Google Play', ', para iPhone, iPad e Android', 'Já no iPhone e no Android')},
    'en': {'breve': ('Coming soon to the App Store and Google Play', ', for iPhone, iPad and Android', 'Coming soon to iPhone and Android'),
           'play': ('Out now on Google Play for Android', '; coming soon to the App Store for iPhone and iPad', 'Out now on Android, coming soon to iPhone'),
           'duas': ('Out now on the App Store and Google Play', ', for iPhone, iPad and Android', 'Out now on iPhone and Android')},
    'es': {'breve': ('Muy pronto en la App Store y en Google Play', ', para iPhone, iPad y Android', 'Muy pronto en iPhone y Android'),
           'play': ('Ya en Google Play para Android', '; muy pronto en la App Store para iPhone y iPad', 'Ya en Android, muy pronto en iPhone'),
           'duas': ('Ya en la App Store y en Google Play', ', para iPhone, iPad y Android', 'Ya en iPhone y Android')},
    'de': {'breve': ('Bald im App Store und bei Google Play', ', für iPhone, iPad und Android', 'Bald für iPhone und Android'),
           'play': ('Jetzt bei Google Play für Android', '; bald im App Store für iPhone und iPad', 'Jetzt für Android, bald für iPhone'),
           'duas': ('Jetzt im App Store und bei Google Play', ', für iPhone, iPad und Android', 'Jetzt für iPhone und Android')},
    'fr': {'breve': ('Bientôt sur l’App Store et Google Play', ', pour iPhone, iPad et Android', 'Bientôt sur iPhone et Android'),
           'play': ('Déjà sur Google Play pour Android', ' ; bientôt sur l’App Store pour iPhone et iPad', 'Déjà sur Android, bientôt sur iPhone'),
           'duas': ('Disponible sur l’App Store et Google Play', ', pour iPhone, iPad et Android', 'Disponible sur iPhone et Android')},
    'it': {'breve': ('Presto sull’App Store e su Google Play', ', per iPhone, iPad e Android', 'Presto su iPhone e Android'),
           'play': ('Già su Google Play per Android', '; presto sull’App Store per iPhone e iPad', 'Già su Android, presto su iPhone'),
           'duas': ('Già sull’App Store e su Google Play', ', per iPhone, iPad e Android', 'Già su iPhone e Android')},
    'ja': {'breve': ('App Store と Google Play で近日公開', '（iPhone・iPad・Android 対応）', 'iPhone・Android で近日公開'),
           'play': ('Google Play で配信中（Android）', '。iPhone・iPad 版は App Store で近日公開', 'Android で配信中、iPhone 版は近日公開'),
           'duas': ('App Store と Google Play で配信中', '（iPhone・iPad・Android 対応）', 'iPhone・Android で配信中')},
    'zh': {'breve': ('即将登陆 App Store 和 Google Play', '，支持 iPhone、iPad 和 Android', '即将登陆 iPhone 和 Android'),
           'play': ('已登陆 Google Play（Android）', '；iPhone 和 iPad 版即将登陆 App Store', '已登陆 Android，即将登陆 iPhone'),
           'duas': ('已登陆 App Store 和 Google Play', '，支持 iPhone、iPad 和 Android', '已登陆 iPhone 和 Android')},
}
junto = lambda s: s.replace(' ✏️🐉', '&nbsp;✏️&#8288;🐉')  # os dois emojis não se separam na quebra de linha
PONTO = {'ja': '。', 'zh': '。'}
PONTO = {l: PONTO.get(l, '.') for l in L}
ESP = {l: '' if l in ('ja', 'zh') else ' ' for l in L}
frase = lambda l: DISP[l][ESTADO][0] + DISP[l][ESTADO][1] + PONTO[l]

# selo no lugar do preço e rótulos das lojas esmaecidas: botão da página (App Store, Google Play) e ícone do cartão
BREVE = {
    'pt': ('Em breve', 'Em breve na', 'Em breve no', 'Em breve na App Store', 'Em breve no Google Play'),
    'en': ('Coming soon', 'Coming soon on the', 'Coming soon on', 'Coming soon on the App Store', 'Coming soon on Google Play'),
    'es': ('Muy pronto', 'Muy pronto en la', 'Muy pronto en', 'Muy pronto en la App Store', 'Muy pronto en Google Play'),
    'de': ('Bald', 'Bald im', 'Bald bei', 'Bald im App Store', 'Bald bei Google Play'),
    'fr': ('Bientôt', 'Bientôt sur l’', 'Bientôt sur', 'Bientôt sur l’App Store', 'Bientôt sur Google Play'),
    'it': ('Presto', 'Presto su', 'Presto su', 'Presto sull’App Store', 'Presto su Google Play'),
    'ja': ('近日公開', '近日公開', '近日公開', 'App Store で近日公開', 'Google Play で近日公開'),
    'zh': ('即将推出', '即将登陆', '即将登陆', '即将登陆 App Store', '即将登陆 Google Play'),
}

# duas perguntas da página que mudam quando sai a primeira loja: (antes, depois) da primeira pergunta e da frase da classificação indicativa
PERG = {
    'pt': (('Quando o Labirinto vai sair?', 'Onde baixo o Labirinto?'),
           ('A classificação indicativa aparece na página de cada loja, no lançamento.', 'A classificação indicativa aparece na página de cada loja.')),
    'en': (('When is Labirinto coming out?', 'Where can I get Labirinto?'),
           ('The age rating will be shown on each store page at launch.', 'The age rating is shown on each store page.')),
    'es': (('¿Cuándo sale Labirinto?', '¿Dónde descargo Labirinto?'),
           ('La clasificación por edad aparecerá en la página de cada tienda, en el lanzamiento.', 'La clasificación por edad aparece en la página de cada tienda.')),
    'de': (('Wann erscheint Labirinto?', 'Wo kann ich Labirinto herunterladen?'),
           ('Die Altersfreigabe steht zum Start auf der Seite des jeweiligen Stores.', 'Die Altersfreigabe steht auf der Seite des jeweiligen Stores.')),
    'fr': (('Quand sort Labirinto ?', 'Où télécharger Labirinto ?'),
           ('La classification par âge sera indiquée sur la page de chaque boutique, au lancement.', 'La classification par âge est indiquée sur la page de chaque boutique.')),
    'it': (('Quando esce Labirinto?', 'Dove scarico Labirinto?'),
           ('La classificazione per età comparirà sulla pagina di ogni store, al lancio.', 'La classificazione per età è indicata sulla pagina di ogni store.')),
    'ja': (('Labirinto はいつ出ますか？', 'Labirinto はどこでダウンロードできますか？'),
           ('対象年齢は、配信開始時に各ストアのページに表示されます。', '対象年齢は、各ストアのページに表示されています。')),
    'zh': (('Labirinto 什么时候推出？', '在哪里下载 Labirinto？'),
           ('年龄分级会在上线时显示在各商店页面。', '年龄分级显示在各商店页面。')),
}

# ---------------------------------------------------------------- textos (só o que o jogo tem de verdade)
T = {
 'pt': {
  'loja': 'Labirinto: Entre no Desenho', 'title': 'Labirinto: entre no desenho e ache a saída · Arial Gamer',
  'desc': 'Labirinto: o labirinto do caderno virou masmorra. São 84 fases em 7 mundos, com dragões, passagens secretas e uma bola gigante atrás de você. Desenhe o seu e desafie um amigo. Sem anúncios e sem internet.',
  'ogd': '84 labirintos em 7 mundos, com dragões e passagens secretas. Depois, desenhe o seu e desafie um amigo.',
  'genero': 'Aventura, Quebra-cabeça', 'olho': 'Aventura no caderno', 'tag': 'O labirinto do caderno virou masmorra ✏️🐉',
  'num': 'labirintos em 7 mundos', 'blurb': 'Entre no desenho, enfrente o dragão e ache a saída ✏️🐉',
  'pf': 'iPhone, iPad e Android. Sem anúncios e sem compras.', 'pfb': 'Em breve para iPhone, iPad e Android. Sem anúncios e sem compras.',
  'feats': [('🏰', '84 labirintos em 7 mundos', ': Castelo, Assombrado, Pirâmide, Gelo, Vulcão, Floresta e Fundo do Mar'),
            ('📄', 'No papel ou em 3D', ': jogue na folha do caderno ou dentro da masmorra, e troque quando quiser'),
            ('🛡️', 'Cada perigo pede um item', ': corda para o buraco, escudo para o fogo do dragão, arco para o guardião e tocha para o escuro'),
            ('🏅', 'O caminho perfeito', ': cada uma das 84 fases tem uma rota secreta que não enfrenta ninguém'),
            ('📅', 'Labirinto do dia', ': o mesmo para todo mundo, fácil na segunda e extremo no domingo'),
            ('✏️', 'Desenhe o seu', ': risque com o dedo, espalhe armadilhas e desafie um amigo com um link'),
            ('🧑🏾', 'Crie o seu personagem', ': homem ou mulher, oito tons de pele e oito cabelos, com tudo liberado desde o começo'),
            ('📴', 'Sem internet e sem cadastro', ': continue de onde parou, em pé ou deitado, em 8 idiomas')],
  'soon': 'sem anúncios, sem cadastro e sem compras dentro do app.',
  'clips': ['Entrada', 'Papel', 'Dragão', 'Gelo', 'Bola', 'Desenhar'],
  'vids': ['do desenho no papel para dentro do labirinto', 'a mesma partida no papel e em 3D', 'o escudo contra o fogo do dragão', 'o mundo do Gelo', 'a fuga da bola gigante', 'desenhando um labirinto com o dedo'], 'grav': 'Gravado no jogo.',
  'shots': [('Enfrente o dragão', 'Herói diante do dragão vermelho no castelo'),
            ('No papel ou em 3D', 'Jogo na folha de papel: o herói desenhado anda pelo labirinto, com baús, bruxas, chaves e a saída'),
            ('84 labirintos em 7 mundos', 'Lista de labirintos com as estrelas e os melhores tempos de cada mundo'),
            ('Perca-se na floresta', 'Herói num labirinto de cercas vivas à noite, com portas de madeira, uma bruxa e um baú'),
            ('Crie o seu personagem', 'Tela Meu personagem: corpo, tom de pele e cabelo, com uma heroína de tranças'),
            ('Explore o fundo do mar', 'Herói num labirinto de ruínas no fundo do mar, com corais, areia e um baú'),
            ('Fuja da bola gigante', 'Bola de pedra gigante rolando atrás do herói no castelo'),
            ('Desenhe e desafie amigos', 'Tela de criar: labirinto desenhado à mão, com baús, chaves, portas e armadilhas')],
  'como': 'Como é o Labirinto', 'como_sub': 'Lembra dos labirintos desenhados no caderno para desafiar os amigos? Aqui você entra no desenho.',
  'cards': [('📝', 'Entre no desenho', 'Primeiro você vê o labirinto no papel. Depois anda lá dentro, guiando o herói com o dedo, e o celular vibra quando há uma parede no caminho. Na primeira vez, uma mão na tela mostra para onde ir. Prefere o papel? Jogue na própria folha: dá para trocar a qualquer momento, na pausa.'),
            ('🏰', 'Sete mundos', 'Castelo, Assombrado, Pirâmide, Gelo, Vulcão, Floresta e Fundo do Mar, com 12 fases cada. Começa com uma folha só e chega aos gigantes de quatro folhas coladas, com andares, pontes e passagens secretas.'),
            ('🛡️', 'Cada perigo pede um item', 'Corda para o buraco, escudo para o fogo do dragão, arco para o guardião, tocha para o escuro. Não tem? Volte e procure. E corra quando a bola gigante começar a rolar.'),
            ('⭐', 'Três estrelas e uma medalha', 'Ache a saída, não perca nenhuma tentativa e bata o tempo. E, em cada uma das 84 fases, existe um caminho perfeito, que não enfrenta ninguém: ele vale a medalha.'),
            ('✏️', 'Desenhe o seu', 'Risque com o dedo e espalhe armadilhas, baús e placas que mentem. Você precisa vencer primeiro: o seu tempo vira a meta de quem recebe o desafio.'),
            ('🔗', 'Desafie com um link', 'Mande um link com o seu labirinto ou com o tempo que você fez. Quem recebe toca nele, abre o mesmo labirinto no jogo e tenta bater você.'),
            ('🧑🏾', 'Do seu jeito', 'Homem ou mulher, oito tons de pele e oito cabelos, do black power às tranças: monte o seu personagem, com tudo liberado desde o começo.'),
            ('🪙', 'Loja das moedas', 'As moedas que você acha jogando liberam roupas, cores, luzes e bichinhos. Sem gastar dinheiro de verdade.'),
            ('👥', 'Dois jogadores', 'No mesmo aparelho, um de cada vez, no mesmo labirinto. Quem sair em menos tempo ganha. E sempre dá para pedir revanche.'),
            ('🎖️', '20 medalhas e papel de verdade', 'São 20 medalhas para ganhar. E qualquer labirinto pode ser impresso para resolver a lápis, com a resposta em outra folha.'),
            ('🎲', 'Labirinto surpresa e do dia', 'Um labirinto novo quando você quiser, em quatro dificuldades. E um por dia, igual para todo mundo: fácil na segunda, extremo no domingo. Quantos dias seguidos você aguenta?'),
            ('🔖', 'Continue de onde parou', 'Precisou sair no meio? O jogo guarda a partida com os itens, as portas abertas, o mapa e o tempo. Na volta, toque em “Continuar”.')],
  'faq_h': 'Perguntas frequentes', 'faq_sub': 'O que mais perguntam sobre o Labirinto.',
  'faq': [('{quando}', '{frase} Siga @arial.gamer no Instagram ou no TikTok para saber as novidades.'),
          ('Quanto custa o Labirinto?', '{preco}'),
          ('Precisa de internet?', 'Não. O jogo funciona sem internet, não pede cadastro e não coleta nenhum dado. O seu progresso e os seus desenhos ficam só no aparelho. Até o labirinto do dia já vem no jogo.'),
          ('Tem anúncios ou compras dentro do app?', 'Não. As roupas extras são liberadas com as moedas que você acha jogando, nunca com dinheiro.'),
          ('Como desafio um amigo?', 'Desenhe um labirinto, vença o seu próprio desafio e mande o link pelo aplicativo de mensagens que você preferir. Quem recebe toca no link, abre o labirinto no jogo e tenta bater o seu tempo. Se o link não abrir, é só copiar a mensagem e colar em “Recebi um desafio”, no jogo.'),
          ('Para quem é o jogo?', 'Para o público em geral. Os perigos são de desenho, sem sangue. {idade}')],
  'lead': ' Vista o modelo e desfile para os jurados. Entre no desenho de um labirinto e ache a saída.', 'lead_ap': 'Cuide de um bichinho com bichos do Brasil.',
  'oito': ('Oito jogos para', 'Dez jogos para', 'Dez jogos (o Labirinto chega em breve) para'), 'fan': 'Vídeos de dez jogos',
  'meta': ('Vôlei Total (vôlei de arcade) e Xodó (bichinho virtual com bichos do Brasil).', 'Vôlei Total (vôlei de arcade), Xodó (bichinho virtual com bichos do Brasil), Estilo e Moda Arial (moda e desfile para crianças) e{b} Labirinto (84 labirintos em 7 mundos).', ', em breve,'),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 e Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 e Labirinto 🐉'),
  'gravar': 'Labirinto: entre no desenho e ache a saída', 'credito': 'Música: ', 'editada': ', editadas',
 },
 'en': {
  'loja': 'Labirinto: Enter the Drawing', 'title': 'Labirinto: step into the drawing and find the way out · Arial Gamer',
  'desc': 'Labirinto: your notebook maze is now a dungeon. 84 levels in 7 worlds, with dragons, secret passages and a giant ball right behind you. Draw your own maze and challenge a friend. No ads, works offline.',
  'ogd': '84 mazes in 7 worlds, with dragons and secret passages. Then draw your own and challenge a friend.',
  'genero': 'Adventure, Puzzle', 'olho': 'Notebook adventure', 'tag': 'Your notebook maze is now a dungeon ✏️🐉',
  'num': 'mazes in 7 worlds', 'blurb': 'Step into the drawing, face the dragon and find the way out ✏️🐉',
  'pf': 'iPhone, iPad and Android. No ads and no in-app purchases.', 'pfb': 'Coming soon to iPhone, iPad and Android. No ads and no in-app purchases.',
  'feats': [('🏰', '84 mazes in 7 worlds', ': Castle, Haunted, Pyramid, Ice, Volcano, Forest and Sea Floor'),
            ('📄', 'On paper or in 3D', ': play on the notebook page or inside the dungeon, and switch whenever you like'),
            ('🛡️', 'Every danger needs an item', ': a rope for the pit, a shield for dragon fire, a bow for the guardian and a torch for the dark'),
            ('🏅', 'The perfect path', ': each of the 84 levels hides a secret route that faces no enemy at all'),
            ('📅', 'Daily maze', ': the same one for everyone, easy on Monday and extreme on Sunday'),
            ('✏️', 'Draw your own', ': sketch with your finger, add traps and challenge a friend with a link'),
            ('🧑🏾', 'Create your character', ': man or woman, eight skin tones and eight hairstyles, all unlocked from the start'),
            ('📴', 'No internet, no sign-up', ': pick up where you left off, portrait or landscape, in 8 languages')],
  'soon': 'no ads, no sign-up and no in-app purchases.',
  'clips': ['Way in', 'Paper', 'Dragon', 'Ice', 'Ball', 'Draw'],
  'vids': ['from the drawing on paper into the maze', 'the same game on paper and in 3D', 'the shield against dragon fire', 'the Ice world', 'running from the giant ball', 'drawing a maze with a finger'], 'grav': 'Recorded in the game.',
  'shots': [('Face the dragon', 'The hero in front of the red dragon in the castle'),
            ('On paper or in 3D', 'Playing on the sheet of paper: the drawn hero walks the maze, with chests, witches, keys and the exit'),
            ('84 mazes in 7 worlds', 'List of mazes with the stars and best times of each world'),
            ('Get lost in the forest', 'The hero in a hedge maze at night, with wooden doors, a witch and a chest'),
            ('Create your character', 'My character screen: body, skin tone and hair, with a heroine in braids'),
            ('Explore the deep sea', 'The hero in a maze of ruins on the sea floor, with coral, sand and a chest'),
            ('Outrun the giant ball', 'A giant stone ball rolling after the hero in the castle'),
            ('Draw and challenge friends', 'Creation screen: a hand-drawn maze with chests, keys, doors and traps')],
  'como': 'What is Labirinto like', 'como_sub': 'Remember the mazes you drew in your notebook to challenge your friends? Here you step inside the drawing.',
  'cards': [('📝', 'Step into the drawing', 'First you see the maze on paper. Then you walk inside it, guiding the hero with your finger, and the phone vibrates when there is a wall in the way. The first time, a hand on the screen shows you where to go. Prefer paper? Play right on the page: you can switch at any time from the pause menu.'),
            ('🏰', 'Seven worlds', 'Castle, Haunted, Pyramid, Ice, Volcano, Forest and Sea Floor, with 12 levels each. It starts with a single sheet and grows into giant mazes made of four joined sheets, with floors, bridges and secret passages.'),
            ('🛡️', 'Every danger needs an item', 'A rope for the pit, a shield for dragon fire, a bow for the guardian, a torch for the dark. Don’t have it? Go back and look. And run when the giant ball starts rolling.'),
            ('⭐', 'Three stars and a medal', 'Find the exit, make it without losing a single try and beat the time. And each of the 84 levels has a perfect path that faces no enemy: that one earns the medal.'),
            ('✏️', 'Draw your own', 'Sketch with your finger and add traps, chests and signs that lie. You must beat it first: your time becomes the target for whoever gets the challenge.'),
            ('🔗', 'Challenge with a link', 'Send a link with your maze or with the time you made. Whoever gets it taps the link, opens the same maze in the game and tries to beat you.'),
            ('🧑🏾', 'Play as you', 'Man or woman, eight skin tones and eight hairstyles, from afro to braids: build your character, all unlocked from the start.'),
            ('🪙', 'The coin shop', 'The coins you find while playing unlock outfits, colors, lights and pets. No real money involved.'),
            ('👥', 'Two players', 'On the same device, taking turns in the same maze. The fastest way out wins. And there is always a rematch.'),
            ('🎖️', '20 medals and real paper', 'There are 20 medals to earn. And any maze can be printed and solved with a pencil, with the answer on a separate sheet.'),
            ('🎲', 'Surprise maze and daily maze', 'A new maze whenever you want, in four difficulty levels. And one a day, the same for everyone: easy on Monday, extreme on Sunday. How many days in a row can you keep going?'),
            ('🔖', 'Pick up where you left off', 'Had to stop halfway? The game keeps your run, with the items, the open doors, the map and the time. When you come back, tap “Continue”.')],
  'faq_h': 'Frequently asked questions', 'faq_sub': 'Everything people ask about Labirinto.',
  'faq': [('{quando}', '{frase} Follow @arial.gamer on Instagram or TikTok for news.'),
          ('Do I need the internet?', 'No. The game works offline, needs no sign-up and collects no data. Your progress and your drawings stay only on your device. Even the daily maze is already inside the game.'),
          ('Are there ads or in-app purchases?', 'No. It is a paid download, bought once, and you get the full game. The extra outfits are unlocked with the coins you find while playing, never with money.'),
          ('How do I challenge a friend?', 'Draw a maze, beat it yourself and send the link in any messaging app you like. Whoever gets it taps the link, opens the maze in the game and tries to beat your time. If the link does not open, copy the message and paste it under “I got a challenge” in the game.'),
          ('Who is the game for?', 'A general audience. The dangers are cartoon ones, with no blood. {idade}')],
  'lead': ' Dress the model and walk the runway for the judges. Step into a maze drawing and find the way out.', 'lead_ap': 'Raise a pet with Brazilian animals.',
  'oito': ('Eight games to', 'Ten games to', 'Ten games (Labirinto is coming soon) to'), 'fan': 'Videos of ten games',
  'meta': ('Vôlei Total (arcade volleyball) and Xodó (a virtual pet with Brazilian animals).', 'Vôlei Total (arcade volleyball), Xodó (a virtual pet with Brazilian animals), Estilo e Moda Arial (fashion and runway for kids) and{b} Labirinto (84 mazes in 7 worlds).', ', coming soon,'),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 and Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 and Labirinto 🐉'),
  'gravar': 'Labirinto: step into the drawing and find the way out', 'credito': 'Music: ', 'editada': ', edited',
 },
 'es': {
  'loja': 'Labirinto: Entra en el Dibujo', 'title': 'Labirinto: entra en el dibujo y encuentra la salida · Arial Gamer',
  'desc': 'Labirinto: el laberinto del cuaderno ahora es una mazmorra. 84 niveles en 7 mundos, con dragones, pasadizos secretos y una bola gigante detrás de ti. Dibuja el tuyo y reta a un amigo. Sin anuncios y sin internet.',
  'ogd': '84 laberintos en 7 mundos, con dragones y pasadizos secretos. Después, dibuja el tuyo y reta a un amigo.',
  'genero': 'Aventura, Puzle', 'olho': 'Aventura en el cuaderno', 'tag': 'El laberinto del cuaderno ahora es una mazmorra ✏️🐉',
  'num': 'laberintos en 7 mundos', 'blurb': 'Entra en el dibujo, enfréntate al dragón y encuentra la salida ✏️🐉',
  'pf': 'iPhone, iPad y Android. Sin anuncios y sin compras.', 'pfb': 'Muy pronto en iPhone, iPad y Android. Sin anuncios y sin compras.',
  'feats': [('🏰', '84 laberintos en 7 mundos', ': Castillo, Embrujado, Pirámide, Hielo, Volcán, Bosque y Fondo del Mar'),
            ('📄', 'En el papel o en 3D', ': juega en la hoja del cuaderno o dentro de la mazmorra, y cambia cuando quieras'),
            ('🛡️', 'Cada peligro pide un objeto', ': cuerda para el foso, escudo para el fuego del dragón, arco para el guardián y antorcha para la oscuridad'),
            ('🏅', 'El camino perfecto', ': cada uno de los 84 niveles esconde una ruta secreta que no se enfrenta a nadie'),
            ('📅', 'Laberinto del día', ': el mismo para todos, fácil el lunes y extremo el domingo'),
            ('✏️', 'Dibuja el tuyo', ': traza con el dedo, pon trampas y reta a un amigo con un enlace'),
            ('🧑🏾', 'Crea tu personaje', ': hombre o mujer, ocho tonos de piel y ocho peinados, todo disponible desde el principio'),
            ('📴', 'Sin internet y sin registro', ': sigue donde lo dejaste, en vertical u horizontal, en 8 idiomas')],
  'soon': 'sin anuncios, sin registro y sin compras dentro de la app.',
  'clips': ['Entrada', 'Papel', 'Dragón', 'Hielo', 'Bola', 'Dibujar'],
  'vids': ['del dibujo en el papel al interior del laberinto', 'la misma partida en el papel y en 3D', 'el escudo contra el fuego del dragón', 'el mundo de Hielo', 'la huida de la bola gigante', 'dibujando un laberinto con el dedo'], 'grav': 'Grabado en el juego.',
  'shots': [('Enfréntate al dragón', 'El héroe frente al dragón rojo en el castillo'),
            ('En el papel o en 3D', 'Partida en la hoja de papel: el héroe dibujado recorre el laberinto, con cofres, brujas, llaves y la salida'),
            ('84 laberintos en 7 mundos', 'Lista de laberintos con las estrellas y los mejores tiempos de cada mundo'),
            ('Piérdete en el bosque', 'El héroe de noche en un laberinto de setos, con puertas de madera, una bruja y un cofre'),
            ('Crea tu personaje', 'Pantalla Mi personaje: cuerpo, tono de piel y pelo, con una heroína con trenzas'),
            ('Explora el fondo del mar', 'El héroe en un laberinto de ruinas en el fondo del mar, con corales, arena y un cofre'),
            ('Huye de la bola gigante', 'Una bola de piedra gigante rueda detrás del héroe en el castillo'),
            ('Dibuja y reta a tus amigos', 'Pantalla de creación: un laberinto dibujado a mano, con cofres, llaves, puertas y trampas')],
  'como': 'Cómo es Labirinto', 'como_sub': '¿Recuerdas los laberintos que dibujabas en el cuaderno para retar a tus amigos? Aquí entras en el dibujo.',
  'cards': [('📝', 'Entra en el dibujo', 'Primero ves el laberinto en el papel. Después caminas por dentro, guiando al héroe con el dedo, y el móvil vibra cuando hay una pared delante. La primera vez, una mano en la pantalla te muestra por dónde ir. ¿Prefieres el papel? Juega en la propia hoja: puedes cambiar en cualquier momento, desde la pausa.'),
            ('🏰', 'Siete mundos', 'Castillo, Embrujado, Pirámide, Hielo, Volcán, Bosque y Fondo del Mar, con 12 niveles cada uno. Empieza con una sola hoja y llega a los gigantes de cuatro hojas unidas, con pisos, puentes y pasadizos secretos.'),
            ('🛡️', 'Cada peligro pide un objeto', 'Cuerda para el foso, escudo para el fuego del dragón, arco para el guardián, antorcha para la oscuridad. ¿No lo tienes? Vuelve y búscalo. Y corre cuando la bola gigante empiece a rodar.'),
            ('⭐', 'Tres estrellas y una medalla', 'Encuentra la salida, llega sin perder ni un intento y supera el tiempo. Y en cada uno de los 84 niveles hay un camino perfecto, que no se enfrenta a nadie: ese da la medalla.'),
            ('✏️', 'Dibuja el tuyo', 'Traza con el dedo y añade trampas, cofres y carteles que mienten. Primero tienes que superarlo tú: tu tiempo será la meta de quien reciba el desafío.'),
            ('🔗', 'Reta con un enlace', 'Envía un enlace con tu laberinto o con el tiempo que hiciste. Quien lo recibe lo toca, abre el mismo laberinto en el juego e intenta ganarte.'),
            ('🧑🏾', 'A tu manera', 'Hombre o mujer, ocho tonos de piel y ocho peinados, del afro a las trenzas: crea tu personaje, todo disponible desde el principio.'),
            ('🪙', 'Tienda de monedas', 'Con las monedas que encuentras jugando consigues trajes, colores, luces y mascotas. Sin gastar dinero real.'),
            ('👥', 'Dos jugadores', 'En el mismo dispositivo, por turnos y en el mismo laberinto. Gana quien salga en menos tiempo. Y siempre puedes pedir la revancha.'),
            ('🎖️', '20 medallas y papel de verdad', 'Hay 20 medallas por ganar. Y cualquier laberinto se puede imprimir para resolverlo a lápiz, con la solución en otra hoja.'),
            ('🎲', 'Laberinto sorpresa y del día', 'Un laberinto nuevo cuando quieras, en cuatro dificultades. Y uno al día, igual para todos: fácil el lunes, extremo el domingo. ¿Cuántos días seguidos aguantas?'),
            ('🔖', 'Sigue donde lo dejaste', '¿Tuviste que parar a medias? El juego guarda la partida con los objetos, las puertas abiertas, el mapa y el tiempo. Al volver, toca “Continuar”.')],
  'faq_h': 'Preguntas frecuentes', 'faq_sub': 'Lo que más preguntan sobre Labirinto.',
  'faq': [('{quando}', '{frase} Sigue a @arial.gamer en Instagram o TikTok para enterarte de las novedades.'),
          ('¿Necesita internet?', 'No. El juego funciona sin internet, no pide registro y no recopila ningún dato. Tu progreso y tus dibujos se quedan solo en el dispositivo. Hasta el laberinto del día ya viene en el juego.'),
          ('¿Tiene anuncios o compras dentro de la app?', 'No. Es un juego de pago, con un solo pago, y viene completo. Los trajes extra se consiguen con las monedas que encuentras jugando, nunca con dinero.'),
          ('¿Cómo reto a un amigo?', 'Dibuja un laberinto, supéralo tú primero y envía el enlace por la app de mensajes que prefieras. Quien lo recibe toca el enlace, abre el laberinto en el juego e intenta superar tu tiempo. Si el enlace no se abre, copia el mensaje y pégalo en “Recibí un desafío”, en el juego.'),
          ('¿Para quién es el juego?', 'Para el público en general. Los peligros son de dibujos animados, sin sangre. {idade}')],
  'lead': ' Viste a tu modelo y desfila ante el jurado. Entra en el dibujo de un laberinto y encuentra la salida.', 'lead_ap': 'Cuida de una mascota con animales de Brasil.',
  'oito': ('Ocho juegos para', 'Diez juegos para', 'Diez juegos (Labirinto llega muy pronto) para'), 'fan': 'Videos de diez juegos',
  'meta': ('Vôlei Total (vóley arcade) y Xodó (mascota virtual con animales de Brasil).', 'Vôlei Total (vóley arcade), Xodó (mascota virtual con animales de Brasil), Estilo e Moda Arial (moda y desfile para niños) y{b} Labirinto (84 laberintos en 7 mundos).', ', muy pronto,'),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 y Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 y Labirinto 🐉'),
  'gravar': 'Labirinto: entra en el dibujo y encuentra la salida', 'credito': 'Música: ', 'editada': ', editadas',
 },
 'de': {
  'loja': 'Labirinto: Ab in die Zeichnung', 'title': 'Labirinto: Tritt in die Zeichnung und finde den Ausgang · Arial Gamer',
  'desc': 'Labirinto: Das Labyrinth aus dem Heft wird zum Verlies. 84 Level in 7 Welten, mit Drachen, Geheimgängen und einer Riesenkugel im Nacken. Zeichne dein eigenes Labyrinth und fordere Freunde heraus. Ohne Werbung, ohne Internet.',
  'ogd': '84 Labyrinthe in 7 Welten, mit Drachen und Geheimgängen. Danach zeichnest du dein eigenes und forderst Freunde heraus.',
  'genero': 'Abenteuer, Rätsel', 'olho': 'Abenteuer im Schulheft', 'tag': 'Das Labyrinth aus dem Heft wird zum Verlies ✏️🐉',
  'num': 'Labyrinthe in 7 Welten', 'blurb': 'Tritt in die Zeichnung, stell dich dem Drachen und finde den Ausgang ✏️🐉',
  'pf': 'iPhone, iPad und Android. Ohne Werbung und ohne In-App-Käufe.', 'pfb': 'Bald für iPhone, iPad und Android. Ohne Werbung und ohne In-App-Käufe.',
  'feats': [('🏰', '84 Labyrinthe in 7 Welten', ': Schloss, Spuk, Pyramide, Eis, Vulkan, Wald und Meeresgrund'),
            ('📄', 'Auf Papier oder in 3D', ': Spiel auf dem Heftblatt oder im Verlies und wechsle, wann du willst'),
            ('🛡️', 'Für jede Gefahr der richtige Gegenstand', ': Seil für die Grube, Schild gegen das Drachenfeuer, Bogen für den Wächter und Fackel für das Dunkel'),
            ('🏅', 'Der perfekte Weg', ': Jedes der 84 Level versteckt eine geheime Route ganz ohne Kampf'),
            ('📅', 'Tageslabyrinth', ': für alle dasselbe, montags leicht und sonntags extrem'),
            ('✏️', 'Zeichne dein eigenes', ': mit dem Finger zeichnen, Fallen verteilen und Freunde per Link herausfordern'),
            ('🧑🏾', 'Gestalte deine Figur', ': Mann oder Frau, acht Hauttöne und acht Frisuren, alles von Anfang an frei'),
            ('📴', 'Ohne Internet, ohne Anmeldung', ': weiterspielen, wo du aufgehört hast, im Hoch- oder Querformat, in 8 Sprachen')],
  'soon': 'ohne Werbung, ohne Anmeldung und ohne In-App-Käufe.',
  'clips': ['Eingang', 'Papier', 'Drache', 'Eis', 'Kugel', 'Zeichnen'],
  'vids': ['von der Zeichnung auf dem Papier ins Labyrinth', 'dasselbe Spiel auf Papier und in 3D', 'der Schild gegen das Drachenfeuer', 'die Welt Eis', 'die Flucht vor der Riesenkugel', 'ein Labyrinth mit dem Finger zeichnen'], 'grav': 'Im Spiel aufgenommen.',
  'shots': [('Stell dich dem Drachen', 'Der Held vor dem roten Drachen im Schloss'),
            ('Auf Papier oder in 3D', 'Spiel auf dem Blatt Papier: Der gezeichnete Held läuft durchs Labyrinth, mit Truhen, Hexen, Schlüsseln und dem Ausgang'),
            ('84 Labyrinthe in 7 Welten', 'Liste der Labyrinthe mit Sternen und Bestzeiten jeder Welt'),
            ('Verlauf dich im Wald', 'Der Held nachts in einem Heckenlabyrinth mit Holztüren, einer Hexe und einer Truhe'),
            ('Gestalte deine Figur', 'Bildschirm „Meine Figur“: Körper, Hautton und Haare, mit einer Heldin mit Zöpfen'),
            ('Erkunde den Meeresgrund', 'Der Held in einem Ruinenlabyrinth auf dem Meeresgrund, mit Korallen, Sand und einer Truhe'),
            ('Flieh vor der Riesenkugel', 'Eine riesige Steinkugel rollt im Schloss hinter dem Helden her'),
            ('Zeichne deine eigenen', 'Zeichenbildschirm: ein von Hand gezeichnetes Labyrinth mit Truhen, Schlüsseln, Türen und Fallen')],
  'como': 'So ist Labirinto', 'como_sub': 'Weißt du noch, wie du Labyrinthe ins Heft gezeichnet hast, um deine Freunde herauszufordern? Hier trittst du in die Zeichnung ein.',
  'cards': [('📝', 'Tritt in die Zeichnung ein', 'Zuerst siehst du das Labyrinth auf dem Papier. Dann läufst du hindurch und führst den Helden mit dem Finger. Das Handy vibriert, wenn eine Wand im Weg ist. Beim ersten Mal zeigt dir eine Hand auf dem Bildschirm, wohin es geht. Lieber auf Papier? Spiel direkt auf dem Blatt: In der Pause kannst du jederzeit wechseln.'),
            ('🏰', 'Sieben Welten', 'Schloss, Spuk, Pyramide, Eis, Vulkan, Wald und Meeresgrund mit je 12 Leveln. Es beginnt mit einem einzigen Blatt und führt zu Riesen aus vier verbundenen Blättern, mit Stockwerken, Brücken und Geheimgängen.'),
            ('🛡️', 'Für jede Gefahr ein Gegenstand', 'Ein Seil für die Grube, ein Schild gegen das Drachenfeuer, ein Bogen für den Wächter, eine Fackel für das Dunkel. Fehlt er dir? Geh zurück und such ihn. Und lauf, wenn die Riesenkugel rollt.'),
            ('⭐', 'Drei Sterne und eine Medaille', 'Finde den Ausgang, verliere keinen einzigen Versuch und unterbiete die Zeit. Und in jedem der 84 Level gibt es einen perfekten Weg ganz ohne Kampf: Er bringt die Medaille.'),
            ('✏️', 'Zeichne dein eigenes', 'Zeichne mit dem Finger und verteile Fallen, Truhen und lügende Schilder. Du musst es zuerst selbst schaffen: Deine Zeit wird zum Ziel für alle, die deine Herausforderung bekommen.'),
            ('🔗', 'Herausfordern per Link', 'Schick einen Link mit deinem Labyrinth oder deiner Zeit. Wer ihn bekommt, tippt darauf, öffnet dasselbe Labyrinth im Spiel und versucht, dich zu schlagen.'),
            ('🧑🏾', 'Ganz du', 'Mann oder Frau, acht Hauttöne und acht Frisuren, vom Afro bis zu Zöpfen: Gestalte deine Figur, alles von Anfang an verfügbar.'),
            ('🪙', 'Münzladen', 'Mit den Münzen, die du beim Spielen findest, schaltest du Outfits, Farben, Lichter und Tiere frei. Ganz ohne echtes Geld.'),
            ('👥', 'Zu zweit', 'Auf demselben Gerät, abwechselnd im selben Labyrinth. Wer schneller draußen ist, gewinnt. Und eine Revanche geht immer.'),
            ('🎖️', '20 Medaillen und echtes Papier', '20 Medaillen warten auf dich. Und jedes Labyrinth lässt sich ausdrucken und mit dem Bleistift lösen, mit der Lösung auf einem eigenen Blatt.'),
            ('🎲', 'Überraschung und Tageslabyrinth', 'Ein neues Labyrinth, wann immer du willst, in vier Schwierigkeitsgraden. Und eins pro Tag, für alle gleich: montags leicht, sonntags extrem. Wie viele Tage in Folge schaffst du?'),
            ('🔖', 'Weiter, wo du warst', 'Musstest du mittendrin aufhören? Das Spiel merkt sich deine Partie mit Gegenständen, offenen Türen, Karte und Zeit. Tippe beim nächsten Mal auf „Weiter“.')],
  'faq_h': 'Häufige Fragen', 'faq_sub': 'Was am häufigsten zu Labirinto gefragt wird.',
  'faq': [('{quando}', '{frase} Folge @arial.gamer auf Instagram oder TikTok, um nichts zu verpassen.'),
          ('Brauche ich Internet?', 'Nein. Das Spiel läuft offline, braucht keine Anmeldung und sammelt keine Daten. Dein Fortschritt und deine Zeichnungen bleiben nur auf deinem Gerät. Sogar das Tageslabyrinth steckt schon im Spiel.'),
          ('Gibt es Werbung oder In-App-Käufe?', 'Nein. Es ist ein Einmalkauf und du bekommst das ganze Spiel. Die zusätzlichen Outfits schaltest du mit den Münzen frei, die du beim Spielen findest, nie mit Geld.'),
          ('Wie fordere ich einen Freund heraus?', 'Zeichne ein Labyrinth, schaffe es zuerst selbst und schick den Link mit der Nachrichten-App deiner Wahl. Wer ihn bekommt, tippt darauf, öffnet das Labyrinth im Spiel und versucht, deine Zeit zu unterbieten. Öffnet sich der Link nicht, kopiere die Nachricht und füge sie im Spiel unter „Herausforderung“ ein.'),
          ('Für wen ist das Spiel?', 'Für alle Spieler. Die Gefahren sind wie im Zeichentrick, ohne Blut. {idade}')],
  'lead': ' Style das Model und lauf vor der Jury über den Laufsteg. Tritt in ein gezeichnetes Labyrinth und finde den Ausgang.', 'lead_ap': 'Zieh ein Haustier mit Tieren aus Brasilien groß.',
  'oito': ('Acht Spiele für', 'Zehn Spiele für', 'Zehn Spiele (Labirinto kommt bald) für'), 'fan': 'Videos von zehn Spielen',
  'meta': ('Vôlei Total (Arcade-Volleyball) und Xodó (virtuelles Haustier mit Tieren aus Brasilien).', 'Vôlei Total (Arcade-Volleyball), Xodó (virtuelles Haustier mit Tieren aus Brasilien), Estilo e Moda Arial (Mode und Laufsteg für Kinder) und {b}Labirinto (84 Labyrinthe in 7 Welten).', 'bald '),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 und Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 und Labirinto 🐉'),
  'gravar': 'Labirinto: Tritt in die Zeichnung und finde den Ausgang', 'credito': 'Musik: ', 'editada': ', bearbeitet',
 },
 'fr': {
  'loja': 'Labirinto: Dans le dessin', 'title': 'Labirinto : entre dans le dessin et trouve la sortie · Arial Gamer',
  'desc': 'Labirinto : le labyrinthe du cahier devient un donjon. 84 niveaux dans 7 mondes, avec des dragons, des passages secrets et une boule géante à tes trousses. Dessine le tien et défie un ami. Sans pub et sans internet.',
  'ogd': '84 labyrinthes dans 7 mondes, avec des dragons et des passages secrets. Ensuite, dessine le tien et défie un ami.',
  'genero': 'Aventure, Réflexion', 'olho': 'Aventure dans le cahier', 'tag': 'Le labyrinthe du cahier devient un donjon ✏️🐉',
  'num': 'labyrinthes dans 7 mondes', 'blurb': 'Entre dans le dessin, affronte le dragon et trouve la sortie ✏️🐉',
  'pf': 'iPhone, iPad et Android. Sans publicité et sans achats intégrés.', 'pfb': 'Bientôt sur iPhone, iPad et Android. Sans publicité et sans achats intégrés.',
  'feats': [('🏰', '84 labyrinthes dans 7 mondes', ' : Château, Hanté, Pyramide, Glace, Volcan, Forêt et Fond marin'),
            ('📄', 'Sur papier ou en 3D', ' : joue sur la feuille du cahier ou dans le donjon, et change quand tu veux'),
            ('🛡️', 'À chaque danger son objet', ' : une corde pour le trou, un bouclier contre le feu du dragon, un arc pour le gardien et une torche pour le noir'),
            ('🏅', 'Le chemin parfait', ' : chacun des 84 niveaux cache une route secrète qui n’affronte personne'),
            ('📅', 'Labyrinthe du jour', ' : le même pour tous, facile le lundi et extrême le dimanche'),
            ('✏️', 'Dessine le tien', ' : trace avec le doigt, ajoute des pièges et défie un ami avec un lien'),
            ('🧑🏾', 'Crée ton personnage', ' : homme ou femme, huit teints de peau et huit coiffures, tout est disponible dès le début'),
            ('📴', 'Sans internet et sans inscription', ' : reprends là où tu t’es arrêté, en mode portrait ou paysage, en 8 langues')],
  'soon': 'sans pub, sans inscription et sans achats intégrés.',
  'clips': ['Entrée', 'Papier', 'Dragon', 'Glace', 'Boule', 'Dessiner'],
  'vids': ['du dessin sur papier à l’intérieur du labyrinthe', 'la même partie sur papier et en 3D', 'le bouclier contre le feu du dragon', 'le monde de Glace', 'la fuite devant la boule géante', 'un labyrinthe dessiné au doigt'], 'grav': 'Enregistré dans le jeu.',
  'shots': [('Affronte le dragon', 'Le héros face au dragon rouge dans le château'),
            ('Sur papier ou en 3D', 'Partie sur la feuille de papier : le héros dessiné parcourt le labyrinthe, avec des coffres, des sorcières, des clés et la sortie'),
            ('84 labyrinthes, 7 mondes', 'Liste des labyrinthes avec les étoiles et les meilleurs temps de chaque monde'),
            ('Perds-toi dans la forêt', 'Le héros la nuit dans un labyrinthe de haies, avec des portes en bois, une sorcière et un coffre'),
            ('Crée ton personnage', 'Écran Mon personnage : corps, couleur de peau et cheveux, avec une héroïne à tresses'),
            ('Explore le fond des mers', 'Le héros dans un labyrinthe de ruines au fond de la mer, avec des coraux, du sable et un coffre'),
            ('Fuis la boule géante', 'Une boule de pierre géante roule derrière le héros dans le château'),
            ('Dessine et défie tes amis', 'Écran de création : un labyrinthe dessiné à la main, avec coffres, clés, portes et pièges')],
  'como': 'À quoi ressemble Labirinto', 'como_sub': 'Tu te souviens des labyrinthes dessinés dans ton cahier pour défier tes amis ? Ici, tu entres dans le dessin.',
  'cards': [('📝', 'Entre dans le dessin', 'D’abord, tu vois le labyrinthe sur le papier. Ensuite, tu marches à l’intérieur en guidant le héros avec le doigt, et le téléphone vibre quand un mur te barre la route. La première fois, une main à l’écran te montre où aller. Tu préfères le papier ? Joue directement sur la feuille : tu peux changer à tout moment, dans la pause.'),
            ('🏰', 'Sept mondes', 'Château, Hanté, Pyramide, Glace, Volcan, Forêt et Fond marin, avec 12 niveaux chacun. Tout commence sur une seule feuille et mène aux géants de quatre feuilles collées, avec étages, ponts et passages secrets.'),
            ('🛡️', 'À chaque danger son objet', 'Une corde pour le trou, un bouclier contre le feu du dragon, un arc pour le gardien, une torche pour le noir. Il te manque ? Reviens sur tes pas et cherche. Et cours quand la boule géante se met à rouler.'),
            ('⭐', 'Trois étoiles et une médaille', 'Trouve la sortie, passe sans perdre un seul essai et bats le temps. Et dans chacun des 84 niveaux, il existe un chemin parfait qui n’affronte personne : c’est lui qui donne la médaille.'),
            ('✏️', 'Dessine le tien', 'Trace avec le doigt, ajoute des pièges, des coffres et des panneaux menteurs. Tu dois d’abord le réussir : ton temps devient l’objectif de celui qui reçoit le défi.'),
            ('🔗', 'Défie avec un lien', 'Envoie un lien avec ton labyrinthe ou ton temps. La personne qui le reçoit le touche, ouvre le même labyrinthe dans le jeu et essaie de te battre.'),
            ('🧑🏾', 'À ton image', 'Homme ou femme, huit couleurs de peau et huit coiffures, de l’afro aux tresses : crée ton personnage, tout est disponible dès le début.'),
            ('🪙', 'Boutique de pièces', 'Les pièces trouvées en jouant débloquent des tenues, des couleurs, des lumières et des compagnons. Sans argent réel.'),
            ('👥', 'Deux joueurs', 'Sur le même appareil, chacun son tour, dans le même labyrinthe. Le plus rapide à sortir gagne. Et la revanche est toujours possible.'),
            ('🎖️', '20 médailles et du vrai papier', '20 médailles à gagner. Et chaque labyrinthe peut être imprimé et résolu au crayon, avec la solution sur une autre feuille.'),
            ('🎲', 'Labyrinthe surprise et du jour', 'Un nouveau labyrinthe quand tu veux, en quatre difficultés. Et un par jour, le même pour tous : facile le lundi, extrême le dimanche. Combien de jours d’affilée tiendras-tu ?'),
            ('🔖', 'Reprends où tu en étais', 'Tu as dû t’arrêter en chemin ? Le jeu garde ta partie avec les objets, les portes ouvertes, la carte et le temps. Au retour, touche « Continuer ».')],
  'faq_h': 'Questions fréquentes', 'faq_sub': 'Ce qu’on demande le plus sur Labirinto.',
  'faq': [('{quando}', '{frase} Suis @arial.gamer sur Instagram ou TikTok pour les nouvelles.'),
          ('Faut-il internet ?', 'Non. Le jeu fonctionne sans internet, ne demande pas d’inscription et ne collecte aucune donnée. Ta progression et tes dessins restent uniquement sur ton appareil. Même le labyrinthe du jour est déjà dans le jeu.'),
          ('Y a-t-il des pubs ou des achats intégrés ?', 'Non. C’est un jeu payant, en achat unique, et il est complet. Les tenues supplémentaires se débloquent avec les pièces trouvées en jouant, jamais avec de l’argent.'),
          ('Comment défier un ami ?', 'Dessine un labyrinthe, réussis-le d’abord et envoie le lien avec l’app de messages de ton choix. La personne qui le reçoit touche le lien, ouvre le labyrinthe dans le jeu et essaie de battre ton temps. Si le lien ne s’ouvre pas, copie le message et colle-le dans « J’ai reçu un défi », dans le jeu.'),
          ('À qui s’adresse le jeu ?', 'À tout public. Les dangers sont ceux d’un dessin animé, sans sang. {idade}')],
  'lead': ' Habille le mannequin et défile devant le jury. Entre dans le dessin d’un labyrinthe et trouve la sortie.', 'lead_ap': 'Élève un animal du Brésil.',
  'oito': ('Huit jeux à', 'Dix jeux à', 'Dix jeux (Labirinto arrive bientôt) à'), 'fan': 'Vidéos de dix jeux',
  'meta': ('Vôlei Total (volley arcade) et Xodó (animal virtuel avec les animaux du Brésil).', 'Vôlei Total (volley arcade), Xodó (animal virtuel avec les animaux du Brésil), Estilo e Moda Arial (mode et défilé pour les enfants) et{b} Labirinto (84 labyrinthes dans 7 mondes).', ', bientôt,'),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 et Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 et Labirinto 🐉'),
  'gravar': 'Labirinto : entre dans le dessin et trouve la sortie', 'credito': 'Musique : ', 'editada': ', modifiées',
 },
 'it': {
  'loja': 'Labirinto: Entra nel disegno', 'title': 'Labirinto: entra nel disegno e trova l’uscita · Arial Gamer',
  'desc': 'Labirinto: il labirinto del quaderno diventa un dungeon. 84 livelli in 7 mondi, con draghi, passaggi segreti e una palla gigante alle spalle. Disegna il tuo e sfida un amico. Senza pubblicità e senza internet.',
  'ogd': '84 labirinti in 7 mondi, con draghi e passaggi segreti. Poi disegna il tuo e sfida un amico.',
  'genero': 'Avventura, Rompicapo', 'olho': 'Avventura nel quaderno', 'tag': 'Il labirinto del quaderno diventa un dungeon ✏️🐉',
  'num': 'labirinti in 7 mondi', 'blurb': 'Entra nel disegno, affronta il drago e trova l’uscita ✏️🐉',
  'pf': 'iPhone, iPad e Android. Senza pubblicità e senza acquisti.', 'pfb': 'Presto su iPhone, iPad e Android. Senza pubblicità e senza acquisti.',
  'feats': [('🏰', '84 labirinti in 7 mondi', ': Castello, Stregato, Piramide, Ghiaccio, Vulcano, Foresta e Fondale marino'),
            ('📄', 'Su carta o in 3D', ': gioca sul foglio del quaderno o dentro il dungeon, e cambia quando vuoi'),
            ('🛡️', 'Ogni pericolo vuole un oggetto', ': la corda per la buca, lo scudo per il fuoco del drago, l’arco per il guardiano e la torcia per il buio'),
            ('🏅', 'Il percorso perfetto', ': ognuno dei 84 livelli nasconde una via segreta che non affronta nessuno'),
            ('📅', 'Labirinto del giorno', ': uguale per tutti, facile il lunedì ed estremo la domenica'),
            ('✏️', 'Disegna il tuo', ': traccia con il dito, aggiungi trappole e sfida un amico con un link'),
            ('🧑🏾', 'Crea il tuo personaggio', ': uomo o donna, otto tonalità di pelle e otto acconciature, tutto sbloccato dall’inizio'),
            ('📴', 'Senza internet e senza registrazione', ': riprendi da dove avevi lasciato, in verticale o in orizzontale, in 8 lingue')],
  'soon': 'senza pubblicità, senza registrazione e senza acquisti in-app.',
  'clips': ['Entrata', 'Carta', 'Drago', 'Ghiaccio', 'Palla', 'Disegnare'],
  'vids': ['dal disegno sul foglio all’interno del labirinto', 'la stessa partita su carta e in 3D', 'lo scudo contro il fuoco del drago', 'il mondo del Ghiaccio', 'la fuga dalla palla gigante', 'un labirinto disegnato con il dito'], 'grav': 'Registrato nel gioco.',
  'shots': [('Affronta il drago', 'L’eroe davanti al drago rosso nel castello'),
            ('Su carta o in 3D', 'Partita sul foglio di carta: l’eroe disegnato percorre il labirinto, con bauli, streghe, chiavi e l’uscita'),
            ('84 labirinti in 7 mondi', 'Elenco dei labirinti con le stelle e i tempi migliori di ogni mondo'),
            ('Perditi nella foresta', 'L’eroe di notte in un labirinto di siepi, con porte di legno, una strega e un forziere'),
            ('Crea il tuo personaggio', 'Schermata Il mio personaggio: corpo, tono della pelle e capelli, con un’eroina con le trecce'),
            ('Esplora il fondo del mare', 'L’eroe in un labirinto di rovine sul fondo del mare, con coralli, sabbia e un forziere'),
            ('Scappa dalla palla gigante', 'Una palla di pietra gigante rotola dietro l’eroe nel castello'),
            ('Disegna e sfida gli amici', 'Schermata di creazione: un labirinto disegnato a mano, con forzieri, chiavi, porte e trappole')],
  'como': 'Com’è Labirinto', 'como_sub': 'Ricordi i labirinti disegnati sul quaderno per sfidare gli amici? Qui entri nel disegno.',
  'cards': [('📝', 'Entra nel disegno', 'Prima vedi il labirinto sul foglio. Poi ci cammini dentro, guidando l’eroe con il dito, e il telefono vibra quando c’è un muro davanti. La prima volta, una mano sullo schermo ti mostra dove andare. Preferisci la carta? Gioca direttamente sul foglio: puoi cambiare in qualsiasi momento, dalla pausa.'),
            ('🏰', 'Sette mondi', 'Castello, Stregato, Piramide, Ghiaccio, Vulcano, Foresta e Fondale marino, con 12 livelli ciascuno. Si parte da un solo foglio e si arriva ai giganti di quattro fogli uniti, con piani, ponti e passaggi segreti.'),
            ('🛡️', 'Ogni pericolo vuole un oggetto', 'La corda per la buca, lo scudo per il fuoco del drago, l’arco per il guardiano, la torcia per il buio. Non ce l’hai? Torna indietro e cerca. E corri quando la palla gigante inizia a rotolare.'),
            ('⭐', 'Tre stelle e una medaglia', 'Trova l’uscita, arriva senza perdere nemmeno un tentativo e batti il tempo. E in ognuno dei 84 livelli c’è un percorso perfetto che non affronta nessuno: è quello che vale la medaglia.'),
            ('✏️', 'Disegna il tuo', 'Traccia con il dito e aggiungi trappole, forzieri e cartelli bugiardi. Prima devi superarlo tu: il tuo tempo diventa l’obiettivo di chi riceve la sfida.'),
            ('🔗', 'Sfida con un link', 'Manda un link con il tuo labirinto o con il tuo tempo. Chi lo riceve lo tocca, apre lo stesso labirinto nel gioco e prova a batterti.'),
            ('🧑🏾', 'A modo tuo', 'Uomo o donna, otto tonalità di pelle e otto acconciature, dall’afro alle trecce: crea il tuo personaggio, tutto disponibile da subito.'),
            ('🪙', 'Negozio delle monete', 'Le monete trovate giocando sbloccano costumi, colori, luci e animaletti. Senza spendere soldi veri.'),
            ('👥', 'Due giocatori', 'Sullo stesso dispositivo, a turno, nello stesso labirinto. Vince chi esce in meno tempo. E la rivincita è sempre possibile.'),
            ('🎖️', '20 medaglie e carta vera', 'Ci sono 20 medaglie da vincere. E ogni labirinto si può stampare e risolvere a matita, con la soluzione su un altro foglio.'),
            ('🎲', 'Labirinto a sorpresa e del giorno', 'Un labirinto nuovo quando vuoi, in quattro difficoltà. E uno al giorno, uguale per tutti: facile il lunedì, estremo la domenica. Quanti giorni di fila resisti?'),
            ('🔖', 'Riprendi da dove eri', 'Hai dovuto smettere a metà? Il gioco conserva la partita con gli oggetti, le porte aperte, la mappa e il tempo. Quando torni, tocca “Continua”.')],
  'faq_h': 'Domande frequenti', 'faq_sub': 'Le domande più comuni su Labirinto.',
  'faq': [('{quando}', '{frase} Segui @arial.gamer su Instagram o TikTok per le novità.'),
          ('Serve internet?', 'No. Il gioco funziona senza internet, non chiede registrazione e non raccoglie dati. I tuoi progressi e i tuoi disegni restano solo sul dispositivo. Anche il labirinto del giorno è già nel gioco.'),
          ('Ci sono pubblicità o acquisti in-app?', 'No. È un gioco a pagamento, una tantum, ed è completo. I costumi extra si sbloccano con le monete trovate giocando, mai con i soldi.'),
          ('Come sfido un amico?', 'Disegna un labirinto, superalo prima tu e manda il link con l’app di messaggi che preferisci. Chi lo riceve tocca il link, apre il labirinto nel gioco e prova a battere il tuo tempo. Se il link non si apre, copia il messaggio e incollalo in “Ho ricevuto una sfida”, nel gioco.'),
          ('A chi è adatto il gioco?', 'Al pubblico generale. I pericoli sono da cartone animato, senza sangue. {idade}')],
  'lead': ' Vesti la modella e sfila davanti alla giuria. Entra nel disegno di un labirinto e trova l’uscita.', 'lead_ap': 'Cresci un animaletto del Brasile.',
  'oito': ('Otto giochi da', 'Dieci giochi da', 'Dieci giochi (Labirinto arriva presto) da'), 'fan': 'Video di dieci giochi',
  'meta': ('Vôlei Total (pallavolo arcade) e Xodó (animaletto virtuale con animali del Brasile).', 'Vôlei Total (pallavolo arcade), Xodó (animaletto virtuale con animali del Brasile), Estilo e Moda Arial (moda e sfilata per bambini) e{b} Labirinto (84 labirinti in 7 mondi).', ', presto,'),
  'ogt': ('Xodó, Esconde-Esconde', 'Xodó, Estilo e Moda Arial, Labirinto, Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 e Xodó 🥚', 'Vôlei Total 🏐, Xodó 🥚, Estilo e Moda Arial 👗 e Labirinto 🐉'),
  'gravar': 'Labirinto: entra nel disegno e trova l’uscita', 'credito': 'Musica: ', 'editada': ', modificate',
 },
 'ja': {
  'loja': 'Labirinto: 絵の中へ', 'title': 'Labirinto：絵の中に入って出口を探す迷路アドベンチャー · Arial Gamer',
  'desc': 'Labirinto：ノートの迷路がダンジョンに。7つの世界に84ステージ、竜、秘密の通路、後ろから迫る大きな岩。自分で迷路を描いて、友だちに挑戦状を送ろう。広告なし、オフライン対応。',
  'ogd': '7つの世界に84の迷路。竜と秘密の通路が待っています。クリアしたら、自分で描いて友だちに挑戦状を。',
  'genero': 'アドベンチャー、パズル', 'olho': 'ノートの中の冒険', 'tag': 'ノートの迷路がダンジョンに ✏️🐉',
  'num': 'の迷路、7つの世界', 'blurb': '絵の中に入って、竜に立ち向かい、出口を探そう ✏️🐉',
  'pf': 'iPhone・iPad・Android。広告なし・課金なし。', 'pfb': 'iPhone・iPad・Android で近日公開。広告なし・課金なし。',
  'feats': [('🏰', '7つの世界に84の迷路', '：お城、おばけ、ピラミッド、氷、火山、森、海の底'),
            ('📄', '紙でも、3Dでも', '：ノートの紙の上でも、ダンジョンの中でも遊べます。いつでも切りかえられます'),
            ('🛡️', '危険にはアイテムを', '：穴にはロープ、竜の炎には盾、番人には弓、暗闇にはたいまつ'),
            ('🏅', '完璧な道のり', '：84ステージのすべてに、だれとも戦わない秘密の道があります'),
            ('📅', '今日の迷路', '：みんな同じ迷路に挑戦。月曜はやさしく、日曜は超難関'),
            ('✏️', '自分で描く', '：指で描いて罠を置き、リンクで友だちに挑戦状を送れます'),
            ('🧑🏾', '自分のキャラを作ろう', '：男性か女性、8つの肌の色と8つの髪型を、最初から全部選べます'),
            ('📴', 'インターネット不要、登録なし', '：途中からつづけられ、縦でも横でも遊べて、8言語に対応')],
  'soon': '広告なし、登録なし、アプリ内課金なしです。',
  'clips': ['入り口', '紙', '竜', '氷', '岩', '描く'],
  'vids': ['紙の絵から迷路の中へ', '同じゲームを紙でも3Dでも', '竜の炎を盾で防ぐ', '氷の世界', '大きな岩から逃げる', '指で迷路を描く'], 'grav': 'ゲーム画面を録画。',
  'shots': [('竜に立ち向かえ', 'お城で赤い竜に向き合うヒーロー'),
            ('紙でも、3Dでも', '紙の上で遊ぶ画面：絵のヒーローが、宝箱や魔女、かぎ、出口のある迷路を歩く'),
            ('84の迷路、七つの世界', '世界ごとの星とベストタイムが並ぶ迷路の一覧'),
            ('森の奥へ迷い込もう', '夜の生け垣の迷路にいるヒーロー。木の扉、魔女、宝箱'),
            ('自分のキャラを作ろう', 'マイキャラの画面：体つき、肌の色、髪型の選択肢と、三つ編みのヒロイン'),
            ('海の底を探検しよう', '海の底の遺跡の迷路にいるヒーロー。サンゴ、砂、宝箱'),
            ('大きな岩から逃げろ', 'お城で、ヒーローの後ろから大きな岩が転がってくる'),
            ('描いて友だちに挑戦状', '作成画面：宝箱、カギ、扉、罠を置いた手描きの迷路')],
  'como': 'Labirinto はこんなゲーム', 'como_sub': 'ノートに迷路を描いて、友だちに解いてもらったことはありませんか？このゲームでは、その絵の中に入ります。',
  'cards': [('📝', '絵の中に入る', 'はじめに紙の上の迷路を見て、それから中へ。指でヒーローを動かし、行く手に壁があるとスマホが振動します。はじめてのときは、画面の手が進む方向を教えてくれます。紙のままがいいときは、紙の上でも遊べます。ポーズ画面から、いつでも切りかえられます。'),
            ('🏰', '七つの世界', 'お城、おばけ、ピラミッド、氷、火山、森、海の底。それぞれ12ステージ。1枚の紙から始まり、最後は4枚をつなげた巨大迷路へ。階段、橋、秘密の通路もあります。'),
            ('🛡️', '危険にはアイテムを', '穴にはロープ、竜の炎には盾、番人には弓、暗闇にはたいまつ。持っていなければ、戻って探しましょう。大きな岩が転がり始めたら、走って！'),
            ('⭐', '3つの星とメダル', '出口を見つけ、一度もやられずに、目標タイムを切ろう。84ステージのすべてに、だれとも戦わない完璧な道のりがあり、見つけるとメダルがもらえます。'),
            ('✏️', '自分で描く', '指で道を描いて、罠や宝箱、うそをつく看板を置こう。まず自分でクリア。そのタイムが、挑戦状を受け取った人の目標になります。'),
            ('🔗', 'リンクで挑戦状', '自分の迷路やクリアタイムをリンクで送ろう。受け取った人はリンクを押し、ゲームで同じ迷路を開いて、あなたの記録に挑みます。'),
            ('🧑🏾', '自分らしく', '男性も女性も選べて、肌の色と髪型は8種類ずつ。アフロも三つ編みもあります。キャラ作りは最初から全部使えます。'),
            ('🪙', 'コインのお店', 'ゲームで集めたコインで、服装や色、明かり、ペットを解放できます。本物のお金は使いません。'),
            ('👥', 'ふたり対戦', '1台の端末で、同じ迷路に順番に挑戦。早く脱出したほうが勝ち。もう一回勝負もすぐできます。'),
            ('🎖️', '20個のメダルと本物の紙', '集められるメダルは20個。どの迷路も印刷して鉛筆で解けます。答えは別の紙に出ます。'),
            ('🎲', 'おまかせ迷路と今日の迷路', 'いつでも新しい迷路を、四つの難しさで。さらに毎日ひとつ、みんな同じ迷路に挑戦できます。月曜はやさしく、日曜は超難関。何日続けられる？'),
            ('🔖', '途中からつづける', '途中でやめても大丈夫。アイテム、開けた扉、地図、タイムはそのまま残ります。戻ったら「つづきから」をタッチ。')],
  'faq_h': 'よくある質問', 'faq_sub': 'Labirinto についてよく聞かれること。',
  'faq': [('{quando}', '{frase}最新情報は Instagram や TikTok の @arial.gamer をフォローしてください。'),
          ('インターネットは必要ですか？', 'いいえ。オフラインで動き、登録は不要で、データは一切収集しません。進み具合と描いた迷路は端末の中だけに保存されます。今日の迷路も、はじめからゲームの中に入っています。'),
          ('広告やアプリ内課金はありますか？', 'ありません。買い切りの完全版です。追加の服装はゲームで集めたコインで使えるようになります。お金はかかりません。'),
          ('友だちに挑戦するには？', '迷路を描き、まず自分でクリアしてから、好きなメッセージアプリでリンクを送ります。受け取った人はリンクを押し、ゲームで迷路を開いて、あなたのタイムに挑戦します。開かないときは、メッセージをコピーして、ゲームの「挑戦状が届いた」に貼り付けてください。'),
          ('だれ向けのゲームですか？', '幅広い方に向けたゲームです。危険はアニメのような表現で、流血はありません。{idade}')],
  'lead': 'モデルを着飾ってランウェイへ。迷路の絵の中に入って出口を探そう。', 'lead_ap': 'ブラジルのどうぶつを育てよう。',
  'oito': ('遊べる8つのゲーム。', '遊べる10のゲーム。', '遊べる10のゲーム（Labirinto は近日公開）。'), 'fan': '10のゲームの動画',
  'meta': ('Vôlei Total（アーケードバレー）とXodó（ブラジルのどうぶつの育成ゲーム）。', 'Vôlei Total（アーケードバレー）、Xodó（ブラジルのどうぶつの育成ゲーム）、Estilo e Moda Arial（子ども向けのファッションとショー）、Labirinto（7つの世界に84の迷路{b}）。', '、近日公開'),
  'ogt': ('Xodó、Esconde-Esconde', 'Xodó、Estilo e Moda Arial、Labirinto、Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐、Xodó 🥚', 'Vôlei Total 🏐、Xodó 🥚、Estilo e Moda Arial 👗、Labirinto 🐉'),
  'gravar': 'Labirinto：絵の中に入って出口を探す迷路アドベンチャー', 'credito': '音楽：', 'editada': '（編集あり）',
 },
 'zh': {
  'loja': 'Labirinto: 走进画中', 'title': 'Labirinto：走进画中，找到出口的迷宫冒险 · Arial Gamer',
  'desc': 'Labirinto：本子上的迷宫变成了地牢。7 个世界共 84 关，有巨龙、密道，还有紧追不舍的巨石。画出自己的迷宫，挑战朋友。无广告，可离线玩。',
  'ogd': '7 个世界共 84 座迷宫，有巨龙和密道。然后画出自己的迷宫，挑战朋友。',
  'genero': '冒险, 解谜', 'olho': '本子里的冒险', 'tag': '本子上的迷宫变成了地牢 ✏️🐉',
  'num': '座迷宫，7 个世界', 'blurb': '走进画中，直面巨龙，找到出口 ✏️🐉',
  'pf': 'iPhone、iPad 和 Android。无广告、无内购。', 'pfb': '即将登陆 iPhone、iPad 和 Android。无广告、无内购。',
  'feats': [('🏰', '7 个世界，84 座迷宫', '：城堡、鬼屋、金字塔、冰雪、火山、森林和海底'),
            ('📄', '纸面或 3D，随你选', '：可以在本子的纸面上玩，也可以走进地牢，随时切换'),
            ('🛡️', '每种危险都需要道具', '：深坑用绳子，龙焰用盾牌，守卫用弓箭，黑暗用火把'),
            ('🏅', '完美路线', '：84 关中的每一关都藏着一条不用战斗的秘密路线'),
            ('📅', '每日迷宫', '：人人相同，周一简单，周日极难'),
            ('✏️', '画出自己的迷宫', '：用手指画路，放上陷阱，用链接挑战朋友'),
            ('🧑🏾', '打造你的角色', '：男性或女性，八种肤色、八款发型，一开始就全部开放'),
            ('📴', '无需联网，无需注册', '：可以接着上次继续玩，横屏竖屏都行，支持 8 种语言')],
  'soon': '无广告、无需注册、无应用内购买。',
  'clips': ['入口', '纸面', '巨龙', '冰雪', '巨石', '画迷宫'],
  'vids': ['从纸上的画走进迷宫', '同一局游戏，纸面和 3D 两种玩法', '用盾牌挡住龙焰', '冰雪世界', '逃离巨石', '用手指画迷宫'], 'grav': '游戏内实录。',
  'shots': [('直面巨龙', '英雄在城堡里面对红色巨龙'),
            ('纸面或 3D，随你选', '在纸面上玩：画出来的英雄走在迷宫里，有宝箱、女巫、钥匙和出口'),
            ('7 个世界，84 座迷宫', '迷宫列表，显示每个世界的星星和最佳用时'),
            ('深入神秘森林', '英雄身处夜晚的树篱迷宫，有木门、女巫和宝箱'),
            ('打造你的角色', '“我的角色”界面：体型、肤色和发型，画面中是一位扎辫子的女英雄'),
            ('探索海底世界', '英雄身处海底遗迹的迷宫，有珊瑚、沙地和宝箱'),
            ('躲开巨石', '巨石在城堡里追着英雄滚来'),
            ('画迷宫，挑战朋友', '创作界面：手绘迷宫，放有宝箱、钥匙、门和陷阱')],
  'como': 'Labirinto 怎么玩', 'como_sub': '还记得在本子上画迷宫考朋友的日子吗？在这里，你会走进画里。',
  'cards': [('📝', '走进画中', '先在纸上看到迷宫，然后走进去，用手指引导英雄。前面有墙时，手机会振动。第一次玩时，屏幕上会有一只手告诉你往哪走。更喜欢纸面？直接在纸上玩也行，随时可以在暂停菜单里切换。'),
            ('🏰', '七个世界', '城堡、鬼屋、金字塔、冰雪、火山、森林和海底，每个世界 12 关。从一张纸开始，一直到四张纸相连的巨型迷宫，还有楼层、桥梁和密道。'),
            ('🛡️', '每种危险都需要道具', '深坑用绳子，龙焰用盾牌，守卫用弓箭，黑暗用火把。没有？那就回头去找。巨石滚来时，快跑！'),
            ('⭐', '三颗星和一枚奖牌', '找到出口，一次都不失误，并打破时间目标。84 关中的每一关还有一条不用战斗的完美路线，走通就能赢得奖牌。'),
            ('✏️', '画出自己的迷宫', '用手指画路，放上陷阱、宝箱和会说谎的路牌。你得先通关：你的用时，就是收到挑战的人的目标。'),
            ('🔗', '用链接发起挑战', '把你的迷宫或通关用时做成链接发出去。收到的人点开链接，在游戏中打开同一座迷宫，挑战你的成绩。'),
            ('🧑🏾', '做你自己', '男性或女性，八种肤色，八种发型，从爆炸头到辫子：打造你的角色，开局全部可用。'),
            ('🪙', '金币商店', '用游戏中找到的金币解锁服装、颜色、灯光和宠物，不花真钱。'),
            ('👥', '双人对战', '同一台设备，轮流挑战同一座迷宫，先走出去的人获胜，还能随时再来一局。'),
            ('🎖️', '20 枚奖牌与真正的纸', '共有 20 枚奖牌等你获得。任何迷宫都能打印出来用铅笔解，答案在另一张纸上。'),
            ('🎲', '随机迷宫和每日迷宫', '随时都有新迷宫，共四种难度。每天还有一座人人相同的迷宫：周一简单，周日极难。你能连续坚持多少天？'),
            ('🔖', '接着上次继续玩', '玩到一半要离开？游戏会保存这一局的道具、打开的门、地图和用时。回来后点“继续”即可。')],
  'faq_h': '常见问题', 'faq_sub': '关于 Labirinto，大家最常问的问题。',
  'faq': [('{quando}', '{frase}在 Instagram 或 TikTok 关注 @arial.gamer，了解最新消息。'),
          ('需要联网吗？', '不需要。游戏可以离线玩，无需注册，也不收集任何数据。你的进度和画出的迷宫只保存在设备上。连每日迷宫也早已装在游戏里。'),
          ('有广告或应用内购买吗？', '没有。一次买断，就是完整游戏。额外的服装用游戏中找到的金币解锁，从不需要花钱。'),
          ('怎么挑战朋友？', '画一座迷宫，自己先通关，再用你喜欢的聊天应用把链接发出去。收到的人点开链接，在游戏中打开迷宫，挑战你的用时。如果链接打不开，把消息复制下来，粘贴到游戏里的“收到挑战”即可。'),
          ('适合哪些人玩？', '面向大众玩家。危险场面是卡通风格，没有血腥。{idade}')],
  'lead': '给模特搭配造型，走上 T 台接受评委打分。走进画中的迷宫，找到出口。', 'lead_ap': '养一只巴西动物宠物。',
  'oito': ('八款游戏，', '十款游戏，', '十款游戏（Labirinto 即将推出），'), 'fan': '十款游戏的视频',
  'meta': ('还有 Vôlei Total（街机排球）和 Xodó（巴西动物电子宠物）。', '还有 Vôlei Total（街机排球）、Xodó（巴西动物电子宠物）、Estilo e Moda Arial（儿童时装与走秀）和 Labirinto（7 个世界，84 座迷宫{b}）。', '，即将推出'),
  'ogt': ('Xodó、Esconde-Esconde', 'Xodó、Estilo e Moda Arial、Labirinto、Esconde-Esconde'),
  'ogh': ('Vôlei Total 🏐 和 Xodó 🥚', 'Vôlei Total 🏐、Xodó 🥚、Estilo e Moda Arial 👗 和 Labirinto 🐉'),
  'gravar': 'Labirinto：走进画中，找到出口的迷宫冒险', 'credito': '音乐：', 'editada': '（有编辑）',
 },
}

# ---------------------------------------------------------------- imprensa (uma página por idioma)
# jogos: ficha "Jogos"; novos: ficha "Novo jogo"; lista: última frase da descrição (antes, depois); lead: frase final da abertura
P = {
 'pt': {'pagina': 'imprensa', 'lista': (r'Finanças(?: e|,) Estilo e Moda Arial(?: e Labirinto)?\.', 'Finanças, Estilo e Moda Arial e Labirinto.'),
  'lead': ' {pref}: Labirinto, uma aventura em que você entra no labirinto desenhado no caderno, com 84 fases em 7 mundos e a tela de criar o seu.',
  'jogos': {'breve': '10: 8 no iPhone e no Android, Estilo e Moda Arial no Android (iPhone em breve) e Labirinto em breve, mais a Turma Arial, grátis',
            'play': '10: 8 no iPhone e no Android, Estilo e Moda Arial e Labirinto no Android (iPhone em breve), mais a Turma Arial, grátis',
            'duas': '10: 9 no iPhone e no Android e Estilo e Moda Arial no Android (iPhone em breve), mais a Turma Arial, grátis'},
  'novos': (('Novo jogo', 'Novos jogos'), {'breve': 'Estilo e Moda Arial (Android; iPhone em breve) e Labirinto (em breve)', 'play': 'Estilo e Moda Arial e Labirinto (Android; iPhone em breve)', 'duas': 'Estilo e Moda Arial (Android; iPhone em breve) e Labirinto (iPhone e Android)'}),
  'olho': 'Aventura e quebra-cabeça', 'icone': 'Ícone do Labirinto', 'genero': 'Aventura, quebra-cabeça',
  'plat': {'breve': 'iPhone, iPad e Android (em breve)', 'play': 'Android (iPhone em breve)', 'duas': 'iPhone, iPad e Android'},
  'texto': 'O labirinto desenhado no caderno para desafiar os amigos virou masmorra: você entra no desenho, guia o herói com o dedo e procura a saída. Dá para jogar na folha de papel ou na masmorra em 3D, e trocar quando quiser. São 84 fases em 7 mundos (Castelo, Assombrado, Pirâmide, Gelo, Vulcão, Floresta e Fundo do Mar), de uma folha só até labirintos gigantes de quatro folhas, com andares, pontes, passagens secretas, dragões e uma bola gigante. Cada perigo pede um item, e em cada fase há um caminho perfeito, que não enfrenta ninguém. Quem joga monta o personagem: homem ou mulher, com oito tons de pele e oito cabelos, do black power às tranças. Dá para desenhar o próprio labirinto, vencer e desafiar um amigo com um link, que leva também o tempo a bater. Tem ainda o labirinto do dia, igual para todo mundo, e a partida continua de onde parou. Jogo pago e completo, sem anúncios, sem compras no app, sem internet e sem coleta de dados.',
  'video': 'Vídeo do jogo (MP4)', 'fotos': ['o herói diante do dragão', 'o jogo na folha de papel', 'a lista de labirintos', 'o mundo da Floresta', 'o mundo do Gelo', 'a tela de desenhar o seu labirinto', 'a tela de criar o personagem']},
 'en': {'pagina': 'press', 'lista': (r'Finanças(?: and|,) Estilo e Moda Arial(?: and Labirinto)?\.', 'Finanças, Estilo e Moda Arial and Labirinto.'),
  'lead': ' {pref}: Labirinto, an adventure where you step into a maze drawn in a notebook, with 84 levels in 7 worlds and a screen to draw your own.',
  'jogos': {'breve': '10: 8 on iPhone and Android, Estilo e Moda Arial on Android (iPhone coming soon) and Labirinto coming soon, plus the free Turma Arial app',
            'play': '10: 8 on iPhone and Android, Estilo e Moda Arial and Labirinto on Android (iPhone coming soon), plus the free Turma Arial app',
            'duas': '10: 9 on iPhone and Android and Estilo e Moda Arial on Android (iPhone coming soon), plus the free Turma Arial app'},
  'novos': (('New game', 'New games'), {'breve': 'Estilo e Moda Arial (Android; iPhone coming soon) and Labirinto (coming soon)', 'play': 'Estilo e Moda Arial and Labirinto (Android; iPhone coming soon)', 'duas': 'Estilo e Moda Arial (Android; iPhone coming soon) and Labirinto (iPhone and Android)'}),
  'olho': 'Adventure and puzzle', 'icone': 'Labirinto app icon', 'genero': 'Adventure, puzzle',
  'plat': {'breve': 'iPhone, iPad and Android (coming soon)', 'play': 'Android (iPhone coming soon)', 'duas': 'iPhone, iPad and Android'},
  'texto': 'The maze you drew in your notebook to challenge your friends is now a dungeon: you step into the drawing, guide the hero with your finger and look for the way out. You can play on the sheet of paper or in the 3D dungeon, and switch whenever you like. There are 84 levels in 7 worlds (Castle, Haunted, Pyramid, Ice, Volcano, Forest and Sea Floor), from a single sheet to giant four-sheet mazes, with floors, bridges, secret passages, dragons and a giant ball. Every danger needs an item, and every level hides a perfect path that faces no enemy. Players build their own character, man or woman, with eight skin tones and eight hairstyles, from afro to braids. You can also draw your own maze, beat it and challenge a friend with a link that carries the time to beat. There is a daily maze, the same for everyone, and you can stop halfway and pick up where you left off. Paid download, the full game, with no ads, no in-app purchases, no internet and no data collection.',
  'video': 'Gameplay video (MP4)', 'fotos': ['the hero facing the dragon', 'playing on the sheet of paper', 'the list of mazes', 'the Forest world', 'the Ice world', 'the screen to draw your own maze', 'the screen to create your character']},
 'es': {'pagina': 'es/press', 'lista': (r'Finanças(?: y|,) Estilo e Moda Arial(?: y Labirinto)?\.', 'Finanças, Estilo e Moda Arial y Labirinto.'),
  'lead': ' {pref}: Labirinto, una aventura en la que entras en el laberinto dibujado en el cuaderno, con 84 niveles en 7 mundos y una pantalla para crear el tuyo.',
  'jogos': {'breve': '10: 8 en iPhone y Android, Estilo e Moda Arial en Android (iPhone muy pronto) y Labirinto muy pronto, más Turma Arial, gratis',
            'play': '10: 8 en iPhone y Android, Estilo e Moda Arial y Labirinto en Android (iPhone muy pronto), más Turma Arial, gratis',
            'duas': '10: 9 en iPhone y Android y Estilo e Moda Arial en Android (iPhone muy pronto), más Turma Arial, gratis'},
  'novos': (('Juego nuevo', 'Juegos nuevos'), {'breve': 'Estilo e Moda Arial (Android; iPhone muy pronto) y Labirinto (muy pronto)', 'play': 'Estilo e Moda Arial y Labirinto (Android; iPhone muy pronto)', 'duas': 'Estilo e Moda Arial (Android; iPhone muy pronto) y Labirinto (iPhone y Android)'}),
  'olho': 'Aventura y puzle', 'icone': 'Icono de Labirinto', 'genero': 'Aventura, puzle',
  'plat': {'breve': 'iPhone, iPad y Android (muy pronto)', 'play': 'Android (iPhone muy pronto)', 'duas': 'iPhone, iPad y Android'},
  'texto': 'El laberinto que dibujabas en el cuaderno para retar a tus amigos ahora es una mazmorra: entras en el dibujo, guías al héroe con el dedo y buscas la salida. Se puede jugar en la hoja de papel o en la mazmorra 3D, y cambiar cuando quieras. Son 84 niveles en 7 mundos (Castillo, Embrujado, Pirámide, Hielo, Volcán, Bosque y Fondo del Mar), de una sola hoja a laberintos gigantes de cuatro hojas, con pisos, puentes, pasadizos secretos, dragones y una bola gigante. Cada peligro pide un objeto, y todos los niveles esconden un camino perfecto que no se enfrenta a nadie. Creas tu propio personaje, hombre o mujer, con ocho tonos de piel y ocho peinados, del afro a las trenzas. También puedes dibujar tu propio laberinto, superarlo y retar a un amigo con un enlace que lleva el tiempo a batir. Hay un laberinto del día, igual para todos, y la partida sigue donde la dejaste. Juego de pago y completo, sin anuncios, sin compras en la app, sin internet y sin recopilar datos.',
  'video': 'Vídeo del juego (MP4)', 'fotos': ['el héroe frente al dragón', 'la partida en la hoja de papel', 'la lista de laberintos', 'el mundo del Bosque', 'el mundo de Hielo', 'la pantalla para dibujar tu laberinto', 'la pantalla para crear tu personaje']},
 'de': {'pagina': 'de/press', 'lista': (r'Finanças(?: und|,) Estilo e Moda Arial(?: und Labirinto)?\.', 'Finanças, Estilo e Moda Arial und Labirinto.'),
  'lead': ' {pref}: Labirinto, ein Abenteuer, in dem du in das ins Heft gezeichnete Labyrinth eintrittst, mit 84 Leveln in 7 Welten und einem Bildschirm zum Selberzeichnen.',
  'jogos': {'breve': '10: 8 für iPhone und Android, Estilo e Moda Arial für Android (iPhone bald) und Labirinto bald, dazu die kostenlose App Turma Arial',
            'play': '10: 8 für iPhone und Android, Estilo e Moda Arial und Labirinto für Android (iPhone bald), dazu die kostenlose App Turma Arial',
            'duas': '10: 9 für iPhone und Android und Estilo e Moda Arial für Android (iPhone bald), dazu die kostenlose App Turma Arial'},
  'novos': (('Neues Spiel', 'Neue Spiele'), {'breve': 'Estilo e Moda Arial (Android; iPhone bald) und Labirinto (bald)', 'play': 'Estilo e Moda Arial und Labirinto (Android; iPhone bald)', 'duas': 'Estilo e Moda Arial (Android; iPhone bald) und Labirinto (iPhone und Android)'}),
  'olho': 'Abenteuer und Rätsel', 'icone': 'Labirinto App-Icon', 'genero': 'Abenteuer, Rätsel',
  'plat': {'breve': 'iPhone, iPad und Android (bald)', 'play': 'Android (iPhone bald)', 'duas': 'iPhone, iPad und Android'},
  'texto': 'Das Labyrinth, das man früher ins Heft gezeichnet hat, um Freunde herauszufordern, wird zum Verlies: Du trittst in die Zeichnung ein, führst den Helden mit dem Finger und suchst den Ausgang. Gespielt wird auf dem Blatt Papier oder im 3D-Verlies, und du kannst jederzeit wechseln. Es gibt 84 Level in 7 Welten (Schloss, Spuk, Pyramide, Eis, Vulkan, Wald und Meeresgrund), vom einzelnen Blatt bis zu riesigen Labyrinthen aus vier Blättern, mit Stockwerken, Brücken, Geheimgängen, Drachen und einer Riesenkugel. Für jede Gefahr braucht man den richtigen Gegenstand, und jedes Level versteckt einen perfekten Weg ganz ohne Kampf. Die Figur gestaltet man selbst: Mann oder Frau, mit acht Hauttönen und acht Frisuren, vom Afro bis zu Zöpfen. Man kann auch ein eigenes Labyrinth zeichnen, es schaffen und Freunde mit einem Link herausfordern, der die zu schlagende Zeit enthält. Dazu gibt es ein Tageslabyrinth, für alle dasselbe, und jede Partie geht dort weiter, wo man aufgehört hat. Kostenpflichtig und vollständig, ohne Werbung, ohne In-App-Käufe, ohne Internet und ohne Datenerfassung.',
  'video': 'Gameplay-Video (MP4)', 'fotos': ['der Held vor dem Drachen', 'das Spiel auf dem Blatt Papier', 'die Liste der Labyrinthe', 'die Welt Wald', 'die Welt Eis', 'der Bildschirm zum Selberzeichnen', 'der Bildschirm zum Gestalten der Figur']},
 'fr': {'pagina': 'fr/press', 'lista': (r'Finanças(?: et|,) Estilo e Moda Arial(?: et Labirinto)?\.', 'Finanças, Estilo e Moda Arial et Labirinto.'),
  'lead': ' {pref} : Labirinto, une aventure où l’on entre dans le labyrinthe dessiné sur un cahier, avec 84 niveaux dans 7 mondes et un écran pour créer le sien.',
  'jogos': {'breve': '10 : 8 sur iPhone et Android, Estilo e Moda Arial sur Android (iPhone bientôt) et Labirinto bientôt, plus l’app gratuite Turma Arial',
            'play': '10 : 8 sur iPhone et Android, Estilo e Moda Arial et Labirinto sur Android (iPhone bientôt), plus l’app gratuite Turma Arial',
            'duas': '10 : 9 sur iPhone et Android et Estilo e Moda Arial sur Android (iPhone bientôt), plus l’app gratuite Turma Arial'},
  'novos': (('Nouveau jeu', 'Nouveaux jeux'), {'breve': 'Estilo e Moda Arial (Android ; iPhone bientôt) et Labirinto (bientôt)', 'play': 'Estilo e Moda Arial et Labirinto (Android ; iPhone bientôt)', 'duas': 'Estilo e Moda Arial (Android ; iPhone bientôt) et Labirinto (iPhone et Android)'}),
  'olho': 'Aventure et réflexion', 'icone': 'Icône de Labirinto', 'genero': 'Aventure, réflexion',
  'plat': {'breve': 'iPhone, iPad et Android (bientôt)', 'play': 'Android (iPhone bientôt)', 'duas': 'iPhone, iPad et Android'},
  'texto': 'Le labyrinthe dessiné dans un cahier pour défier ses amis devient un donjon : tu entres dans le dessin, tu guides le héros avec le doigt et tu cherches la sortie. On peut jouer sur la feuille de papier ou dans le donjon en 3D, et changer quand on veut. Il y a 84 niveaux dans 7 mondes (Château, Hanté, Pyramide, Glace, Volcan, Forêt et Fond marin), d’une seule feuille à des labyrinthes géants de quatre feuilles, avec étages, ponts, passages secrets, dragons et une boule géante. À chaque danger son objet, et chaque niveau cache un chemin parfait qui n’affronte personne. On crée son personnage, homme ou femme, avec huit couleurs de peau et huit coiffures, de l’afro aux tresses. On peut aussi dessiner son propre labyrinthe, le réussir et défier un ami avec un lien qui contient le temps à battre. Il y a un labyrinthe du jour, le même pour tous, et la partie reprend là où on l’a laissée. Jeu payant et complet, sans publicité, sans achats intégrés, sans internet et sans collecte de données.',
  'video': 'Vidéo de gameplay (MP4)', 'fotos': ['le héros face au dragon', 'la partie sur la feuille de papier', 'la liste des labyrinthes', 'le monde de la Forêt', 'le monde de Glace', 'l’écran pour dessiner son labyrinthe', 'l’écran pour créer son personnage']},
 'it': {'pagina': 'it/press', 'lista': (r'Finanças(?: ed|,) Estilo e Moda Arial(?: e Labirinto)?\.', 'Finanças, Estilo e Moda Arial e Labirinto.'),
  'lead': ' {pref}: Labirinto, un’avventura in cui entri nel labirinto disegnato sul quaderno, con 84 livelli in 7 mondi e una schermata per creare il tuo.',
  'jogos': {'breve': '10: 8 su iPhone e Android, Estilo e Moda Arial su Android (iPhone presto) e Labirinto presto, più l’app gratuita Turma Arial',
            'play': '10: 8 su iPhone e Android, Estilo e Moda Arial e Labirinto su Android (iPhone presto), più l’app gratuita Turma Arial',
            'duas': '10: 9 su iPhone e Android ed Estilo e Moda Arial su Android (iPhone presto), più l’app gratuita Turma Arial'},
  'novos': (('Nuovo gioco', 'Nuovi giochi'), {'breve': 'Estilo e Moda Arial (Android; iPhone presto) e Labirinto (presto)', 'play': 'Estilo e Moda Arial e Labirinto (Android; iPhone presto)', 'duas': 'Estilo e Moda Arial (Android; iPhone presto) e Labirinto (iPhone e Android)'}),
  'olho': 'Avventura e rompicapo', 'icone': 'Icona di Labirinto', 'genero': 'Avventura, rompicapo',
  'plat': {'breve': 'iPhone, iPad e Android (presto)', 'play': 'Android (iPhone presto)', 'duas': 'iPhone, iPad e Android'},
  'texto': 'Il labirinto disegnato sul quaderno per sfidare gli amici diventa un dungeon: entri nel disegno, guidi l’eroe con il dito e cerchi l’uscita. Si può giocare sul foglio di carta o nel dungeon 3D, e cambiare quando si vuole. Ci sono 84 livelli in 7 mondi (Castello, Stregato, Piramide, Ghiaccio, Vulcano, Foresta e Fondale marino), da un solo foglio a labirinti giganti di quattro fogli, con piani, ponti, passaggi segreti, draghi e una palla gigante. Ogni pericolo vuole un oggetto e ogni livello nasconde un percorso perfetto che non affronta nessuno. Si crea il proprio personaggio, uomo o donna, con otto tonalità di pelle e otto acconciature, dall’afro alle trecce. Si può anche disegnare il proprio labirinto, superarlo e sfidare un amico con un link che contiene il tempo da battere. C’è un labirinto del giorno, uguale per tutti, e la partita riprende da dove l’hai lasciata. Gioco a pagamento e completo, senza pubblicità, senza acquisti in-app, senza internet e senza raccolta di dati.',
  'video': 'Video di gioco (MP4)', 'fotos': ['l’eroe davanti al drago', 'la partita sul foglio di carta', 'l’elenco dei labirinti', 'il mondo della Foresta', 'il mondo del Ghiaccio', 'la schermata per disegnare il tuo labirinto', 'la schermata per creare il personaggio']},
 'ja': {'pagina': 'ja/press', 'lista': (r'Finanças、Estilo e Moda Arial(?:、Labirinto)?。', 'Finanças、Estilo e Moda Arial、Labirinto。'),
  'lead': '{pref}：ノートに描いた迷路の中に入るアドベンチャー Labirinto。7つの世界に84ステージ、自分で迷路を描く画面もあります。',
  'jogos': {'breve': '10作品：8作品は iPhone と Android で配信中、Estilo e Moda Arial は Android で配信中（iPhone は近日公開）、Labirinto は近日公開。無料アプリ Turma Arial も',
            'play': '10作品：8作品は iPhone と Android で配信中、Estilo e Moda Arial と Labirinto は Android で配信中（iPhone は近日公開）。無料アプリ Turma Arial も',
            'duas': '10作品：9作品は iPhone と Android で配信中、Estilo e Moda Arial は Android で配信中（iPhone は近日公開）。無料アプリ Turma Arial も'},
  'novos': (('新作', '新作'), {'breve': 'Estilo e Moda Arial（Android、iPhone は近日公開）、Labirinto（近日公開）', 'play': 'Estilo e Moda Arial、Labirinto（Android、iPhone は近日公開）', 'duas': 'Estilo e Moda Arial（Android、iPhone は近日公開）、Labirinto（iPhone と Android）'}),
  'olho': 'アドベンチャーパズル', 'icone': 'Labirintoのアイコン', 'genero': 'アドベンチャー、パズル',
  'plat': {'breve': 'iPhone・iPad・Android（近日公開）', 'play': 'Android（iPhone は近日公開）', 'duas': 'iPhone・iPad・Android'},
  'texto': '友だちに解いてもらうためにノートに描いた迷路が、ダンジョンになりました。紙の上でも、3Dダンジョンでも遊べて、いつでも切りかえられます。絵の中に入り、指でヒーローを動かして出口を探します。お城、おばけ、ピラミッド、氷、火山、森、海の底の7つの世界に84ステージ。1枚の紙から、階段や橋、秘密の通路のある4枚分の巨大迷路まで、竜や大きな岩が待っています。危険にはそれぞれアイテムが必要で、どのステージにも、だれとも戦わない完璧な道のりが隠れています。主人公は男性も女性も選べ、肌の色と髪型は8種類ずつ、アフロも三つ編みもあります。自分で迷路を描いてクリアし、目標タイム付きのリンクで友だちに挑戦状を送ることもできます。みんなが同じ迷路に挑む「今日の迷路」もあり、途中でやめても続きから遊べます。買い切りの完全版で、広告、アプリ内課金、通信、データ収集はありません。',
  'video': 'プレイ動画（MP4）', 'fotos': ['竜に向き合うヒーロー', '紙の上で遊ぶ画面', '迷路の一覧', '森の世界', '氷の世界', '自分の迷路を描く画面', '主人公を作る画面']},
 'zh': {'pagina': 'zh/press', 'lista': (r'Finanças(?:，以及 |、)Estilo e Moda Arial(?:，以及 Labirinto)?。', 'Finanças、Estilo e Moda Arial，以及 Labirinto。'),
  'lead': '{pref}：Labirinto，一款走进本子上手绘迷宫的冒险游戏，7 个世界共 84 关，还能画出自己的迷宫。',
  'jogos': {'breve': '10 款：8 款已在 iPhone 和 Android 上线，Estilo e Moda Arial 已在 Android 上线（iPhone 即将推出），Labirinto 即将推出，另有免费应用 Turma Arial',
            'play': '10 款：8 款已在 iPhone 和 Android 上线，Estilo e Moda Arial 和 Labirinto 已在 Android 上线（iPhone 即将推出），另有免费应用 Turma Arial',
            'duas': '10 款：9 款已在 iPhone 和 Android 上线，Estilo e Moda Arial 已在 Android 上线（iPhone 即将推出），另有免费应用 Turma Arial'},
  'novos': (('新作', '新作'), {'breve': 'Estilo e Moda Arial（Android，iPhone 即将推出）、Labirinto（即将推出）', 'play': 'Estilo e Moda Arial、Labirinto（Android，iPhone 即将推出）', 'duas': 'Estilo e Moda Arial（Android，iPhone 即将推出）、Labirinto（iPhone 和 Android）'}),
  'olho': '冒险解谜', 'icone': 'Labirinto 图标', 'genero': '冒险、解谜',
  'plat': {'breve': 'iPhone、iPad 和 Android（即将推出）', 'play': 'Android（iPhone 即将推出）', 'duas': 'iPhone、iPad 和 Android'},
  'texto': '当年画在本子上考朋友的迷宫，如今变成了地牢：走进画中，用手指引导英雄，寻找出口。可以在纸面上玩，也可以走进 3D 地牢，随时切换。7 个世界（城堡、鬼屋、金字塔、冰雪、火山、森林和海底）共 84 关，从一张纸到四张纸相连的巨型迷宫，有楼层、桥梁、密道、巨龙和巨石。每种危险都需要相应的道具，每一关都藏着一条不用战斗的完美路线。角色由玩家自己打造：男性或女性，八种肤色，八种发型，从爆炸头到辫子。你还可以画出自己的迷宫，先通关，再用附带目标用时的链接挑战朋友。还有人人相同的每日迷宫，中途离开也能接着玩。付费完整版，没有广告，没有应用内购买，无需联网，也不收集数据。',
  'video': '游戏视频（MP4）', 'fotos': ['英雄面对巨龙', '在纸面上玩的画面', '迷宫列表', '森林世界', '冰雪世界', '画出自己迷宫的界面', '打造角色的界面']},
}
# As mesmas linhas para quando o Estilo e Moda Arial estiver nas duas lojas (o script descobre sozinho, pelo cartão dele na home).
ESTILO_DUAS = {
 'pt': ({'breve': '10: 9 no iPhone e no Android e Labirinto em breve, mais a Turma Arial, grátis',
         'play': '10: 9 no iPhone e no Android e Labirinto no Android (iPhone em breve), mais a Turma Arial, grátis',
         'duas': '10, todos já lançados no iPhone e no Android, mais a Turma Arial, grátis'},
        {'breve': 'Estilo e Moda Arial (iPhone e Android) e Labirinto (em breve)', 'play': 'Estilo e Moda Arial (iPhone e Android) e Labirinto (Android; iPhone em breve)', 'duas': 'Estilo e Moda Arial e Labirinto (iPhone e Android)'}),
 'en': ({'breve': '10: 9 on iPhone and Android and Labirinto coming soon, plus the free Turma Arial app',
         'play': '10: 9 on iPhone and Android and Labirinto on Android (iPhone coming soon), plus the free Turma Arial app',
         'duas': '10, all out now on iPhone and Android, plus the free Turma Arial app'},
        {'breve': 'Estilo e Moda Arial (iPhone and Android) and Labirinto (coming soon)', 'play': 'Estilo e Moda Arial (iPhone and Android) and Labirinto (Android; iPhone coming soon)', 'duas': 'Estilo e Moda Arial and Labirinto (iPhone and Android)'}),
 'es': ({'breve': '10: 9 en iPhone y Android y Labirinto muy pronto, más Turma Arial, gratis',
         'play': '10: 9 en iPhone y Android y Labirinto en Android (iPhone muy pronto), más Turma Arial, gratis',
         'duas': '10, todos ya disponibles en iPhone y Android, más Turma Arial, gratis'},
        {'breve': 'Estilo e Moda Arial (iPhone y Android) y Labirinto (muy pronto)', 'play': 'Estilo e Moda Arial (iPhone y Android) y Labirinto (Android; iPhone muy pronto)', 'duas': 'Estilo e Moda Arial y Labirinto (iPhone y Android)'}),
 'de': ({'breve': '10: 9 für iPhone und Android und Labirinto bald, dazu die kostenlose App Turma Arial',
         'play': '10: 9 für iPhone und Android und Labirinto für Android (iPhone bald), dazu die kostenlose App Turma Arial',
         'duas': '10, alle erschienen für iPhone und Android, dazu die kostenlose App Turma Arial'},
        {'breve': 'Estilo e Moda Arial (iPhone und Android) und Labirinto (bald)', 'play': 'Estilo e Moda Arial (iPhone und Android) und Labirinto (Android; iPhone bald)', 'duas': 'Estilo e Moda Arial und Labirinto (iPhone und Android)'}),
 'fr': ({'breve': '10 : 9 sur iPhone et Android et Labirinto bientôt, plus l’app gratuite Turma Arial',
         'play': '10 : 9 sur iPhone et Android et Labirinto sur Android (iPhone bientôt), plus l’app gratuite Turma Arial',
         'duas': '10, tous disponibles sur iPhone et Android, plus l’app gratuite Turma Arial'},
        {'breve': 'Estilo e Moda Arial (iPhone et Android) et Labirinto (bientôt)', 'play': 'Estilo e Moda Arial (iPhone et Android) et Labirinto (Android ; iPhone bientôt)', 'duas': 'Estilo e Moda Arial et Labirinto (iPhone et Android)'}),
 'it': ({'breve': '10: 9 su iPhone e Android e Labirinto presto, più l’app gratuita Turma Arial',
         'play': '10: 9 su iPhone e Android e Labirinto su Android (iPhone presto), più l’app gratuita Turma Arial',
         'duas': '10, tutti già usciti su iPhone e Android, più l’app gratuita Turma Arial'},
        {'breve': 'Estilo e Moda Arial (iPhone e Android) e Labirinto (presto)', 'play': 'Estilo e Moda Arial (iPhone e Android) e Labirinto (Android; iPhone presto)', 'duas': 'Estilo e Moda Arial e Labirinto (iPhone e Android)'}),
 'ja': ({'breve': '10作品：9作品は iPhone と Android で配信中、Labirinto は近日公開。無料アプリ Turma Arial も',
         'play': '10作品：9作品は iPhone と Android で配信中、Labirinto は Android で配信中（iPhone は近日公開）。無料アプリ Turma Arial も',
         'duas': '10作品、すべて配信中（iPhone と Android）。無料アプリ Turma Arial も'},
        {'breve': 'Estilo e Moda Arial（iPhone と Android）、Labirinto（近日公開）', 'play': 'Estilo e Moda Arial（iPhone と Android）、Labirinto（Android、iPhone は近日公開）', 'duas': 'Estilo e Moda Arial、Labirinto（iPhone と Android）'}),
 'zh': ({'breve': '10 款：9 款已在 iPhone 和 Android 上线，Labirinto 即将推出，另有免费应用 Turma Arial',
         'play': '10 款：9 款已在 iPhone 和 Android 上线，Labirinto 已在 Android 上线（iPhone 即将推出），另有免费应用 Turma Arial',
         'duas': '10 款，均已上线（iPhone 和 Android），另有免费应用 Turma Arial'},
        {'breve': 'Estilo e Moda Arial（iPhone 和 Android）、Labirinto（即将推出）', 'play': 'Estilo e Moda Arial（iPhone 和 Android）、Labirinto（Android，iPhone 即将推出）', 'duas': 'Estilo e Moda Arial、Labirinto（iPhone 和 Android）'}),
}
FOTOS_KIT = ['dragon', 'paper', 'worlds', 'forest', 'ice', 'make-your-own', 'character']
CLIPES = [('entre', 5), ('papel', 4), ('dragao', 6), ('gelo', 3), ('bola', 4), ('criar', 3)]  # nome do vídeo e segundos
# fotos da galeria e o vídeo que cada uma abre (o do Fundo do Mar só aparece aqui)
# (o personagem ficou no lugar da foto do Gelo, como nas lojas: o Gelo continua no vídeo do topo e na imprensa)
SHOTS = {'escudo': 'dragao', 'papel': 'papel', 'mundos': 'mundos', 'floresta': 'floresta', 'personagem': 'personagem', 'mar': 'mar', 'bola': 'bola', 'criar': 'criar'}
SEM_TEXTO = ('floresta', 'mar')  # sem palavra na tela: a mesma foto serve aos 8 idiomas
# a bola com a palavra inteira ("CORRA!") só saiu em português, inglês e espanhol; os outros usam a mesma foto sem palavra
foto = lambda n, l: f'media/labirinto-foto-{n}{"" if n in SEM_TEXTO else "-it" if n == "bola" and l not in ("pt", "en", "es") else suf(l)}.jpg'

# ================================================================ ferramentas
mudou = {}


def ler(a):
    """Texto com quebras simples; o CRLF da cópia do PC volta na hora de gravar."""
    t = open(os.path.join(R, a), encoding='utf-8', newline='').read()
    return t.replace('\r\n', '\n')


def gravar(a, t):
    c = os.path.join(R, a)
    velho = open(c, encoding='utf-8', newline='').read() if os.path.exists(c) else None
    if (velho is None and os.name == 'nt') or (velho and '\r\n' in velho):
        t = t.replace('\n', '\r\n')
    if t != velho:
        os.makedirs(os.path.dirname(c), exist_ok=True)
        open(c, 'w', encoding='utf-8', newline='').write(t)
        mudou[a] = 1


def um(padrao, novo, t, onde, flags=re.S):
    n = len(re.findall(padrao, t, flags))
    if n != 1:
        sys.exit(f'{onde}: esperava 1 trecho e achei {n}: {padrao[:90]}')
    return re.sub(padrao, novo if callable(novo) else (lambda m: novo), t, flags=flags)


def troca(t, velhos, novo, onde):
    """Troca o único trecho entre os possíveis (o original ou o que uma rodada anterior deixou)."""
    achados = [v for v in dict.fromkeys(velhos) if v in t]
    achados = [v for v in achados if not any(v != o and v in o for o in achados)]
    if len(achados) != 1 or t.count(achados[0]) != 1:
        sys.exit(f'{onde}: trecho não achado uma vez só: {achados or velhos[0]}')
    return t.replace(achados[0], novo)


def idioma(a):
    p = a.split('/')[0]
    return 'pt' if p not in L or p == 'pt' else p


esc = lambda s: html.escape(s, quote=True)
emoji_preco = lambda l: f'{EMOJI} {BREVE[l][0]}' if SO_BREVE else (f'{EMOJI} {PRECO}' if l == 'pt' else f'{EMOJI} {SEM[l]}')
SEM = {}  # "Sem anúncios" em cada idioma: sai do cartão do Estilo na home
prefixo = lambda l: DISP[l][ESTADO][2]
link_apple = lambda l: f'https://apps.apple.com/{"br/" if l == "pt" else ""}app/{apple}'
link_play = lambda l: f'https://play.google.com/store/apps/details?id={play}' + ('' if l == 'pt' else '&amp;hl=' + ('zh-CN' if l == 'zh' else l))


# ================================================================ 1) linhas repetidas em todas as páginas
# Cada lista de jogos (menu, "outros jogos", grade do Siga, rodapé e privacidade) ganha o Labirinto logo depois do Estilo e Moda Arial.
MINHA = re.compile(r'^\s*(?:<li>)?<a href="[^"]*(?:labirinto/|labirinto-privacidade/(?:#\w+)?)"(?! hreflang)[^>]*>.*</a>(?:</li>)?\s*$')
OUTROS = re.compile(r'^\s*<a href="[^"]*"><img src="/\w+\.png" alt="" width="72" height="72">')


# O menu das páginas de jogo e de imprensa passou a ter 13 nomes. Medido de 1261 a 1760 px com a barra de rolagem aparecendo.
ANTES_MENU = {'jogo': '@media (min-width: 1440px) and (max-width: 1540px) { .nav:has(li.app) ul a { padding-inline: 5px } }\n',
              'imprensa': '@media (min-width: 1261px) and (max-width: 1365px) { .nav ul { gap: 1px } .nav ul a { padding-inline: 4px; font-size: 12.5px } }\n'}
MENU = {'jogo': '''/* menu com o Labirinto (27/12/2026) */
@media (min-width: 1261px) and (max-width: 1619px) { .nav:has(li.app) ul a { padding-inline: 5px } .nav:has(li.app) .pill { font-size: 0; gap: 0; width: 42px; height: 42px; padding: 0; justify-content: center; flex-shrink: 0 } .nav:has(li.app) .pill svg { margin: 0 } }
@media (min-width: 1261px) and (max-width: 1479px) { .nav:has(li.app) ul { gap: 1px } .nav:has(li.app) ul a { padding-inline: 4px; font-size: 12.5px } }
@media (min-width: 1261px) and (max-width: 1365px) { .nav:has(li.app) ul a { padding-inline: 3px; font-size: 12px } }
''', 'imprensa': '''/* menu com o Labirinto (27/12/2026) */
@media (min-width: 1541px) and (max-width: 1639px) { .nav ul a { padding-inline: 5px } .nav .pill { font-size: 0; gap: 0; padding: 0 14px; flex-shrink: 0 } .nav .pill::before { content: "↓ Kit"; font-size: 15px } }
@media (min-width: 1261px) and (max-width: 1479px) { .nav ul { gap: 1px } .nav ul a { padding-inline: 4px; font-size: 12.5px } }
@media (min-width: 1261px) and (max-width: 1365px) { .nav ul a { padding-inline: 3px; font-size: 12px } }
'''}
GRADE6 = '.grid6 a { flex: 0 0 calc((100% - 60px) / 6) }'  # 12 jogos: duas linhas de 6
GRADE5 = '.grid6 a { flex: 0 0 calc((100% - 48px) / 5) }'  # 13 jogos: 5, 5 e 3 (com 6 por linha o último ficava sozinho)


def menu_e_grade(t, a):
    if ('<ul id="nav-menu">' in t or 'class="pk-' in t) and re.search(r'\n\s*<li><a href="[^"]*labirinto/"[^>]*>' + NOME, t):
        k = 'imprensa' if 'class="pk-' in t else 'jogo'
        t = re.sub(r'/\* menu com o Labirinto \(27/12/2026\) \*/\n(?:@media[^\n]*\n){3}', '', t)
        if t.count(ANTES_MENU[k]) != 1:
            sys.exit(a + ': o estilo do menu mudou')
        t = t.replace(ANTES_MENU[k], ANTES_MENU[k] + MENU[k])
    m = re.search(r'<div class="grid6">\n(.*?)\n\s*</div>', t, re.S)
    if m:
        t = t.replace(GRADE6, GRADE5) if m.group(1).count('<a ') == 13 else t.replace(GRADE5, GRADE6)
    return t


FOCO = '50% 20%'  # altura do dragão na foto: a grade do Siga é deitada no celular e em pé no computador


def linha_nova(ln, l):
    ln = ln.replace(' aria-current="page"', '').replace('estilo-moda-arial/', 'labirinto/').replace('/estilo.png', '/labirinto.png')
    ln = re.sub(r'/media/estilo-[^"]*\.jpg"', '/media/labirinto-foto-dragao.jpg" style="object-position: ' + FOCO + '"', ln)
    ln = re.sub(r'estilo-privacidade/(?:#\w+)?', 'labirinto-privacidade/' + ('' if l == 'pt' else '#' + l), ln)
    return ln.replace('Estilo e Moda Arial', NOME)


def passo_linhas():
    for raiz, dirs, arqs in os.walk(R):
        rel = os.path.relpath(raiz, R).replace('\\', '/')
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ('_paginas', 'divulgacao', 'media', 'mascote', 'labirinto', 'node_modules', 'play-dev-page')]
        for f in arqs:
            if not f.endswith('.html'):
                continue
            a = f if rel == '.' else rel + '/' + f
            t = ler(a)
            if 'estilo-moda-arial' not in t:
                continue
            l = idioma(a)
            linhas = [x for x in t.split('\n') if not MINHA.match(x)]
            sai, outros = [], False
            tem_estilo = any(OUTROS.match(x) and 'estilo-moda-arial/' in x for x in linhas)
            for x in linhas:
                if OUTROS.match(x) and 'esconde-esconde/' in x and not tem_estilo and 'class="others"' in t:
                    # Xodó e a própria página do Estilo não listam o Estilo: entra antes do Esconde-Esconde
                    sai.append(outro_jogo(x, l)); outros = True
                sai.append(x)
                if 'hreflang' in x:
                    continue
                if OUTROS.match(x) and 'estilo-moda-arial/' in x:
                    sai.append(outro_jogo(x, l)); outros = True
                elif re.match(r'^\s*(?:<li>)?<a href="[^"]*(?:estilo-moda-arial/|estilo-privacidade/(?:#\w+)?)"[^>]*>.*</a>(?:</li>)?\s*$', x):
                    sai.append(linha_nova(x, l))
            if 'class="others"' in t and not outros:
                sys.exit(a + ': a lista de outros jogos ficou sem o Labirinto')
            gravar(a, menu_e_grade('\n'.join(sai), a))


def outro_jogo(modelo, l):
    rec = re.match(r'\s*', modelo).group(0)
    return f'{rec}<a href="/{pasta(l)}labirinto/"><img src="/labirinto.png" alt="" width="72" height="72"><span><b>{NOME}</b>{esc(prefixo(l))} · {T[l]["blurb"]}</span></a>'


# ================================================================ 2) home nos 8 idiomas
COR = '.labirinto { --c: #8fb3ff; --c-ink: #0b1a45; --glow: rgba(90,140,255,.24); --gx: 28%; background: linear-gradient(180deg, transparent, rgba(14,28,74,.55), transparent) }'
# leque do topo com 10 celulares: 5 à esquerda (o Labirinto ao lado do Deicida, que segue no meio) e 4 à direita
LEQUE = [(-164, -22, 142, .56, 0), (-141, -18, 112, .63, 2), (-114, -14, 80, .71, 4), (-82, -10, 48, .8, 6), (-44, -5.5, 18, .9, 8), None,
         (50, 6, 22, .88, 7), (94, 12, 60, .76, 5), (132, 17, 100, .66, 3), (164, 22, 142, .56, 1)]
LEQUE_CEL = [(-128, -19, 80, .54), (-111, -16, 64, .6), (-91, -12.5, 46, .68), (-66, -9, 28, .77), (-36, -4.5, 12, .87), None,
             (42, 5, 14, .85), (76, 10, 36, .72), (104, 15, 58, .62), (128, 19, 80, .54)]
g = lambda n: f'{round(n, 2):g}'


def leque_css(t, a):
    normal, cel, passa = '', [], ''
    for i, p in enumerate(LEQUE, 1):
        n = f'.fan .phone:nth-child({i})'
        if p is None:
            normal += n + ' { transform: translateY(-14px); z-index: 9 }\n'
            passa += n + ':hover { transform: translateY(-34px) scale(1.04) }\n'
            cel.append(n + ' { transform: translateY(-14px) }')
            continue
        x, r, y, s, z = p
        normal += f'{n} {{ transform: translateX({x}%) rotate({g(r)}deg) translateY({y}px) scale({g(s)}); z-index: {z} }}\n'
        passa += f'{n}:hover {{ transform: translateX({x}%) rotate({g(r * .3)}deg) translateY({y - 46}px) scale({g(min(1.06, s + .24))}) }}\n'
        x, r, y, s = LEQUE_CEL[i - 1]
        cel.append(f'{n} {{ transform: translateX({x}%) rotate({g(r)}deg) translateY({y}px) scale({g(s)}) }}')
    t = um(r'(@media \(min-width: 1241px\) \{ \.fan \.phone \{ width: 210px \} \}\n)(?:\.fan \.phone:nth-child\(\d+\) \{[^\n]*\n)+@media \(max-width: 480px\) \{ \.fan \.phone \{ width: 120px \}[^\n]*\n',
           lambda m: m.group(1) + normal + '@media (max-width: 480px) { .fan .phone { width: 120px } ' + ' '.join(cel) + ' }\n', t, a + ' leque')
    return um(r'(?:\.fan \.phone:nth-child\(\d+\):hover \{[^\n]*\n)+', passa, t, a + ' leque ao passar o mouse')


def icones_loja(l):
    x = BREVE[l]
    i = lambda link, rot, simb: (f'<a href="{link}" target="_blank" rel="noopener" aria-label="{rot}"><svg><use href="#{simb}"/></svg></a>' if link else None)
    b = lambda rot, simb: f'<span class="breve" role="img" aria-label="{rot}" title="{rot}"><svg><use href="#{simb}"/></svg></span>'
    return (i(link_apple(l), 'App Store', 'i-apple') if apple else b(x[3], 'i-apple')) + (i(link_play(l), 'Google Play', 'i-play') if play else b(x[4], 'i-play'))


def passo_home():
    for l in L:
        a, x, p = pasta(l) + 'index.html', T[l], pasta(l)
        t = ler(a)
        # cartão, logo depois do cartão do Estilo e Moda Arial
        t = re.sub(r'        <article class="card labirinto".*?</article>\n', '', t, flags=re.S)
        m = re.search(r'        <article class="card estilo".*?</article>\n', t, re.S)
        ver = re.search(r'<span class="ver"[^\n]*', m.group(0)).group(0)
        SEM[l] = re.search(r'card-preco">\S+ ([^<]*)', m.group(0)).group(1)
        cartao = f'''        <article class="card labirinto" id="labirinto" data-video="/media/topo/labirinto{vid(l)}.mp4">
          <div class="card-img"><img src="/media/labirinto-foto-dragao.jpg" alt="" loading="lazy" width="540" height="1170"></div>
          <div class="card-body">
            <div class="card-head"><img src="/labirinto.png" alt="" width="58" height="58" loading="lazy"><h3><a href="/{p}labirinto/">{NOME}</a></h3></div>
            <p class="card-tag">{junto(x['tag'])}</p>
            <p class="card-num"><b>84</b>{x['num']}</p>
            <div class="card-pe"><span class="card-preco">{emoji_preco(l)}</span><span class="lojas">{icones_loja(l)}</span></div>
            {ver}
          </div>
        </article>
'''
        t = t[:m.end()] + cartao + t[m.end():]
        # cor do jogo
        t = re.sub(r'\.labirinto \{ --c:[^\n]*\n', '', t)
        t = um(r'(\n\.estilo \{ --c:[^\n]*\n)', lambda m: m.group(1) + COR + '\n', t, a + ' cor')
        # tabela de preços
        t = re.sub(r'<tr><td><a href="[^"]*labirinto/">.*?</tr>', '', t)
        lin = re.search(r'<tr><td><a href="[^"]*estilo-moda-arial/">.*?</tr>', t).group(0)
        nova = linha_nova(lin, l)
        if SO_BREVE or l == 'pt':  # nos outros idiomas o preço da tabela é "compra única", igual ao do Estilo
            nova = um(r'(<td class="pr[^"]*">)[^<]*', lambda m: m.group(1) + (BREVE[l][0] if SO_BREVE else PRECO), nova, a + ' tabela')
        nova = um(r'(<td class="pf">)[^<]*', lambda m: m.group(1) + (x['pfb'] if ESTADO == 'breve' else x['pf']), nova, a + ' tabela')
        t = t.replace(lin, lin + nova)
        # leque do topo
        t = re.sub(r'        <div class="phone"><div class="screen"><video[^\n]*aria-label="Labirinto[^\n]*\n', '', t)
        d = re.search(r'        <div class="phone"><div class="screen"><video data-auto[^\n]*aria-label="Deicida"[^\n]*\n', t)
        cel = d.group(0).replace('aria-label="Deicida"', f'aria-label="{x["gravar"].replace(" : ", ": ").replace("：", ": ")}"').replace('deicida-topo-luta.jpg', 'labirinto-foto-dragao.jpg').replace('topo/deicida-luta.mp4', f'topo/labirinto{vid(l)}.mp4')
        t = t[:d.start()] + cel + t[d.start():]
        t = um(r'(<div class="fan" aria-label=")[^"]*', lambda m: m.group(1) + x['fan'], t, a + ' rótulo do leque')
        t = leque_css(t, a)
        # números e textos que contam os jogos: Deicida, Golaço, Rota, Vôlei, Gol, Xodó, Estilo, Labirinto, Esconde e Gelada
        t = um(r'(<div class="nums"><div class="num"><strong>)\d+', lambda m: m.group(1) + '10', t, a + ' números')
        t = t.replace(x['lead_ap'] + x['lead'], x['lead_ap'])
        t = troca(t, [x['lead_ap']], x['lead_ap'] + x['lead'], a + ' abertura')
        t = troca(t, [x['oito'][0], x['oito'][1], x['oito'][2]], x['oito'][2] if ESTADO == 'breve' else x['oito'][1], a + ' dez jogos')
        velho, novo, breve = x['meta']
        t = troca(t, [velho, novo.replace('{b}', breve), novo.replace('{b}', '')], novo.replace('{b}', breve if ESTADO == 'breve' else ''), a + ' descrição')
        for v, n in (x['ogt'], x['ogh']):
            cab, corpo = t.split('</head>', 1)
            if n not in cab:
                cab = troca(cab, [v], n, a + ' og')
            t = cab + '</head>' + corpo
        # dados para os buscadores
        m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', t, re.S)
        dados = json.loads(m.group(2))
        graf = [n for n in dados['@graph'] if n.get('name') != NOME]
        no = no_jogo(l, S + p + '#labirinto')
        graf.insert(next(i for i, n in enumerate(graf) if str(n.get('name', '')).startswith('Acervo')), no)
        for n in graf:
            if n.get('@id') == S + '#org' and 'description' in n and 'Labirinto' not in n['description']:
                n['description'] = troca(n['description'], ['do Xodó, do Esconde-Esconde e do Gelada'], 'do Xodó, do Estilo e Moda Arial, do Labirinto, do Esconde-Esconde e do Gelada', a + ' estúdio')
        dados['@graph'] = graf
        t = t[:m.start(2)] + json.dumps(dados, ensure_ascii=False, indent=1) + t[m.end(2):]
        gravar(a, t)


def no_jogo(l, ident):
    """O jogo para os buscadores. Sem loja e sem preço não há installUrl, downloadUrl, sameAs nem offers."""
    x = T[l]
    n = {'@type': ['MobileApplication', 'VideoGame'], '@id': ident, 'name': NOME, 'alternateName': x['loja'], 'description': x['desc'] + ESP[l] + frase(l),
         'url': S + pasta(l) + 'labirinto/', 'image': S + 'labirinto.png', 'screenshot': S + 'media/labirinto-foto-dragao.jpg',
         'applicationCategory': 'GameApplication', 'genre': x['genero'], 'operatingSystem': 'iOS, Android', 'inLanguage': HL.get(l, l),
         'author': {'@id': S + '#org'}, 'publisher': {'@id': S + '#org'}}
    lojas = ([link_apple(l)] if apple else []) + ([f'https://play.google.com/store/apps/details?id={play}'] if play else [])
    if lojas:
        n.update(installUrl=lojas, downloadUrl=lojas, sameAs=lojas)
        n['offers'] = {'@type': 'Offer', 'price': PRECO.replace('R$', '').strip().replace(',', '.'), 'priceCurrency': 'BRL', 'availability': 'https://schema.org/InStock'}
    return n


# ================================================================ 3) página do jogo nos 8 idiomas (molde: a do Gol de Placa, também em pé)
def pagina(l):
    x, p = T[l], pasta(l)
    t = ler(p + 'gol-de-placa/index.html')
    url = S + p + 'labirinto/'
    t = re.sub(r'<meta name="apple-itunes-app"[^\n]*\n', '', t)
    if apple:
        t = t.replace('<title>', f'<meta name="apple-itunes-app" content="app-id={apple[2:]}">\n<title>', 1)
    desc, ogd = x['desc'] + ESP[l] + frase(l), x['ogd'] + ESP[l] + frase(l)
    t = um(r'<title>.*?</title>', f'<title>{x["title"]}</title>', t, 'título')
    t = um(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, t, 'descrição')
    t = um(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + x['title'], t, 'og:title')
    t = um(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + ogd, t, 'og:description')
    t = um(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + S + 'media/labirinto-og.jpg', t, 'og:image')
    t = um(r'<link rel="apple-touch-icon" href="[^"]*">', '<link rel="apple-touch-icon" href="/labirinto.png">', t, 'ícone')
    # endereços da própria página: canonical, hreflang, og:url e a lista de idiomas do rodapé (não o menu nem as listas de jogos)
    t = '\n'.join(ln.replace('gol-de-placa/', 'labirinto/') if re.search(r'hreflang=|rel="canonical"|og:url', ln) else ln for ln in t.split('\n'))
    # dados para os buscadores
    m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', t, re.S)
    org = json.loads(m.group(2))['@graph'][0]
    quanto = f'{PRECO} para baixar, ' + ('quando chegar às lojas' if ESTADO == 'breve' else 'no Android' if ESTADO == 'play' else 'no iPhone e no Android') + '. É o jogo completo: sem anúncios, sem assinatura e sem compras dentro do app.'
    quando, idade = (par[0 if ESTADO == 'breve' else 1] for par in PERG[l])
    faq = [(q.replace('{quando}', quando), r.replace('{frase}', frase(l)).replace('{preco}', quanto).replace('{idade}', idade)) for q, r in x['faq'] if PRECO or '{preco}' not in r]
    bv = lambda nome: f'media/labirinto-video-{nome}{vid(l)}'
    dois = {'fr': ' : ', 'ja': '：', 'zh': '：'}.get(l, ': ')
    graf = [org, no_jogo(l, url + '#app'),
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Arial Gamer', 'item': S + p}, {'@type': 'ListItem', 'position': 2, 'name': NOME, 'item': url}]},
            {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in faq]}]
    for (nome, seg), v in zip(CLIPES, x['vids']):
        n = NOME + dois + v
        graf.append({'@type': 'VideoObject', 'name': n, 'description': n + PONTO[l] + ESP[l] + x['grav'], 'thumbnailUrl': S + bv(nome) + '.jpg', 'contentUrl': S + bv(nome) + '.mp4',
                     'uploadDate': '2026-12-27T12:00:00-03:00', 'duration': f'PT0M{seg}S', 'inLanguage': HL.get(l, l), 'about': {'@id': url + '#app'}})
    t = t[:m.start(2)] + json.dumps({'@context': 'https://schema.org', '@graph': graf}, ensure_ascii=False, indent=1) + t[m.end(2):]
    t = re.sub(r'[ \t]*<script src="/promo\.js" defer></script>\n', '', t)  # o Labirinto não entra em promoção
    # cor, crédito da música e uma linha em branco a menos: o resto do estilo é o do molde (o botão de som fica no canto para não cobrir a placa do vídeo de entrada)
    t = um(r'(\n\.gol \{ --c:[^\n]*\n)', lambda m: m.group(1) + COR + '\n.labirinto .store.wait svg { filter: grayscale(1) brightness(1.5) }\n.labirinto .sound { right: 4px; bottom: 4px }\n.labirinto .shots img[src*="-mundos"], .labirinto .shots img[src*="-criar"], .labirinto .shots img[src*="-personagem"] { object-position: top }\n.labirinto .shots img[src*="-escudo"] { object-position: 50% 85% }\n.labirinto .shots figcaption { padding-top: 46px; background: linear-gradient(transparent, rgba(6,12,36,.93) 62%) }\n', t, 'cor')
    if '\n.credito {' not in t:
        t = t.replace('\n/* Galeria do Gol de Placa */\n', '\n.credito { margin: 10px 0 0; font-size: 12px; color: var(--muted); text-align: center }\n.credito a { color: inherit }\n\n/* Galeria de fotos do jogo */\n')
    t = um(r'<!-- Página gerada por [^>]*-->', '<!-- Página gerada por _paginas/labirinto_site_271226.py. Não edite à mão. -->', t, 'aviso')
    # menu: a página aberta agora é a do Labirinto
    t = um(r'(<li><a href="[^"]*gol-de-placa/") aria-current="page">', lambda m: m.group(1) + '>', t, 'menu')
    t = um(r'(<li><a href="[^"]*/labirinto/")>', lambda m: m.group(1) + ' aria-current="page">', t, 'menu')
    # peças do molde que ficam iguais: rótulos dos botões, "Sem anúncios", outros jogos
    som = re.search(r'class="sound" type="button" aria-label="([^"]*)"', t).group(1)
    escolha = re.search(r'class="clips" role="group" aria-label="([^"]*)"', t).group(1).replace('Gol de Placa', NOME)
    aqui = re.search(r'<nav class="crumbs" aria-label="([^"]*)"', t).group(1)
    xodo = ler(p + 'xodo/index.html')
    gratis = re.search(r'<span class="price free">([^<]*)</span>', xodo).group(1)
    outros = re.search(r'  <section class="block">(?:(?!<section).)*?<div class="others">.*?</section>\n', t, re.S).group(0)
    outros = '\n'.join(ln for ln in outros.split('\n') if 'labirinto/' not in ln)
    # o molde não lista a si mesmo: a linha do Gol de Placa vem da página do Xodó, no lugar de sempre (depois do Vôlei Total)
    gol = re.search(r'\n(\s*<a href="[^"]*gol-de-placa/"><img src="/gol\.png"[^\n]*)', xodo).group(1)
    outros = um(r'(\n\s*<a href="[^"]*volei-total/"><img[^\n]*)', lambda m: m.group(1) + '\n' + gol, outros, 'outros jogos')
    bts = [f'<a class="store" href="{link}" target="_blank" rel="noopener"><svg><use href="#{s}"/></svg><span><small>{rot}</small><strong>{nome}</strong></span></a>' if link else
           f'<span class="store outline wait"><svg><use href="#{s}"/></svg><span><small>{b}</small><strong>{nome}</strong></span></span>'
           for link, rot, b, s, nome in ((apple and link_apple(l), re.search(r'#i-apple"/></svg><span><small>([^<]*)', t).group(1), BREVE[l][1], 'i-apple', 'App Store'),
                                         (play and link_play(l), re.search(r'#i-play"/></svg><span><small>([^<]*)', t).group(1), BREVE[l][2], 'i-play', 'Google Play'))]
    selo = f'<span class="price">{emoji_preco(l)}</span>' if SO_BREVE or l == 'pt' else ''
    clips = '\n'.join(f'          <button class="clip" type="button" aria-pressed="{"true" if i == 0 else "false"}" data-src="/{bv(n)}"><img src="/{bv(n)}.jpg" alt="" loading="lazy"><span class="bar"><span></span></span>{c}</button>'
                      for i, ((n, _), c) in enumerate(zip(CLIPES, x['clips'])))
    figs = '\n'.join(f'      <figure><img src="/{foto(n, l)}" alt="{alt}" loading="lazy"><figcaption>{leg}</figcaption></figure>' for n, (leg, alt) in zip(SHOTS, x['shots']))
    feats = '\n'.join(f'          <li><i>{e}</i><span><b>{b}</b>{r}</span></li>' for e, b, r in x['feats'])
    cards = '\n'.join(f'        <article class="reveal"><div class="em">{e}</div><h3>{h}</h3><p>{r}</p></article>' for e, h, r in x['cards'])
    perg = '\n'.join(f'        <details><summary>{q}</summary><p>{r}</p></details>' for q, r in faq)
    icone = P[l]['icone']
    forte, resto, _ = DISP[l][ESTADO]
    if PRECO and l == 'pt':
        resto += f', por {PRECO}'
    junta = {'ja': '。', 'zh': '：'}.get(l, ' : ' if l == 'fr' else ': ')
    corpo = f'''<main id="topo">
  <nav class="crumbs" aria-label="{aqui}"><div class="wrap"><ol><li><a href="/{p}">Arial Gamer</a></li><li aria-current="page">{NOME}</li></ol></div></nav>

  <section class="game solo labirinto" id="labirinto">
    <div class="wrap">
      <div class="info">
        <div class="head">
          <img src="/labirinto.png" alt="{icone}" width="84" height="84">
          <div><p class="eyebrow">{x['olho']}</p><h1>{NOME}</h1></div>
        </div>
        <p class="tag">{junto(x['tag'])}</p>
        {selo}<span class="price free">{gratis}</span>
        <ul class="feats">
{feats}
        </ul>
        <div class="soon">
          <p><b>{forte}</b>{resto}{junta}{x['soon']}</p>
        </div>
        <div class="stores">
          {bts[0]}
          {bts[1]}
        </div>
      </div>
      <div class="player" data-player>
        <div class="phone"><div class="screen">
          <video muted playsinline preload="none" poster="/{bv('entre')}.jpg"><source src="/{bv('entre')}.mp4" type="video/mp4"></video>
          <button class="sound" type="button" aria-label="{som}"><svg><use href="#i-muted"/></svg></button>
        </div></div>
        <div class="clips" role="group" aria-label="{escolha}">
{clips}
        </div>
        <p class="credito">{x['credito']}“Grim Idol”, “Chase”, Kevin MacLeod (<a href="https://incompetech.com" target="_blank" rel="noopener">incompetech.com</a>), <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>{x['editada']}</p>
      </div>
    </div>
    <div class="wrap shots">
{figs}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{x['como']}</h2>
      <p class="sub">{x['como_sub']}</p>
      <div class="cards">
{cards}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{x['faq_h']}</h2>
      <p class="sub">{x['faq_sub']}</p>
      <div class="faq">
{perg}
      </div>
    </div>
  </section>

{outros}
'''
    i, f = t.index('<main id="topo">'), re.search(r'  <!-- =+ REDES =+ -->', t).start()
    t = t[:i] + corpo + t[f:]
    t = um(r'(const data = \{ title: document\.title, text: ")([^"]*)', lambda m: m.group(1) + m.group(2).replace('Gol de Placa', NOME), t, 'compartilhar')
    gravar(p + 'labirinto/index.html', t)


# ================================================================ 4) imprensa: 8 páginas e o ZIP
def estilo_nas_lojas():
    """'duas' quando o cartão do Estilo e Moda Arial na home já tem o link da App Store; 'play' enquanto só há o do Google Play."""
    c = re.search(r'<article class="card estilo".*?</article>', ler('index.html'), re.S).group(0)
    return 'duas' if 'apps.apple.com' in c else 'play'


def passo_imprensa():
    estilo = estilo_nas_lojas()
    for l in L:
        k = P[l]
        a = k['pagina'] + '/index.html'
        t = ler(a)
        cab, corpo = t.split('</head>', 1)
        if len(re.findall(k['lista'][0], cab)) != 2:
            sys.exit(a + ': descrição mudou')
        cab = re.sub(k['lista'][0], k['lista'][1], cab)
        regra = ''.join(f', .pk-gal img[src*="labirinto-{f}"]' for f in ('worlds', 'make', 'character'))  # telas claras: mostram o alto
        cab = re.sub(r'(?:, \.pk-gal img\[src\*="labirinto-[a-z]+"\])+', '', cab)
        cab = um(r'(\.pk-gal img\[src\*="estilo-e-moda-arial-"\]) \{', lambda m: m.group(1) + regra + ' {', cab, a + ' galeria')
        t = cab + '</head>' + corpo
        lead = [k['lead'].replace('{pref}', DISP[l][e][2]) for e in ('breve', 'play', 'duas')]
        for v in lead:
            t = t.replace(v, '')
        t = um(r'(<h1>Arial Gamer</h1>\n    <p class="lead">[^\n]*?)(</p>\n)', lambda m: m.group(1) + k['lead'].replace('{pref}', prefixo(l)) + m.group(2), t, a + ' abertura')
        # ficha do estúdio: linhas dos jogos e do jogo novo
        ficha = re.search(r'<dl class="pk-facts">\n.*?</dl>', t, re.S)
        lin = ficha.group(0).split('\n')
        if len(lin) != 10 or not any(f'<dt>{d}</dt>' in lin[5] for d in k['novos'][0]):
            sys.exit(a + ': a ficha do estúdio mudou')
        textos = {'play': (k['jogos'], k['novos'][1]), 'duas': ESTILO_DUAS[l]}
        for i in (3, 5):  # texto que alguém mudou à mão não se apaga: o script para e avisa
            atual = re.search(r'<dd>(.*)</dd>', lin[i]).group(1)
            dono = [e for e in textos if atual in textos[e][i // 5].values()]
            if NOME in atual and not dono:
                sys.exit(f'{a}: a ficha do estúdio tem um texto que este script não conhece; acerte P ou ESTILO_DUAS: {atual}')
            if dono == ['duas'] and estilo == 'play':
                sys.exit(f'{a}: a ficha diz que o Estilo e Moda Arial está nas duas lojas, mas o cartão dele na home ainda não tem a App Store')
        lin[3] = um(r'<dd>.*</dd>', f'<dd>{textos[estilo][0][ESTADO]}</dd>', lin[3], a)
        lin[5] = f'      <div><dt>{k["novos"][0][1]}</dt><dd>{textos[estilo][1][ESTADO]}</dd></div>'
        t = t[:ficha.start()] + '\n'.join(lin) + t[ficha.end():]
        # o jogo, depois do Estilo e Moda Arial
        art = lambda nome: re.search(r'    <article class="pk-game">\n(?:(?!</article>).)*?<h3>' + nome + r'</h3>.*?</article>\n', t, re.S)
        velho = art(NOME)
        if velho:
            t = t.replace(velho.group(0), '')
        e = art('Estilo e Moda Arial')
        dts = re.findall(r'<dt>([^<]*)</dt><dd>([^<]*)</dd>', e.group(0))
        base = re.search(r'<img src="([^"]*)estilo-e-moda-arial-icon', e.group(0)).group(1)
        botao = re.search(r'class="btn primary" href="[^"]*">([^<]*)', e.group(0)).group(1)
        fatos = [(dts[0][0], k['plat'][ESTADO]), (dts[1][0], k['genero']), dts[2], dts[3]]
        lojas = (f' <a class="btn ghost" href="{link_apple("en")}" target="_blank" rel="noopener">App Store</a>' if apple else '') + \
                (f' <a class="btn ghost" href="https://play.google.com/store/apps/details?id={play}&amp;hl={"pt-BR" if l == "pt" else "zh-CN" if l == "zh" else l}" target="_blank" rel="noopener">Google Play</a>' if play else '')
        sep = {'fr': ' : ', 'ja': '：', 'zh': '：'}.get(l, ': ')
        novo = f'''    <article class="pk-game">
      <div class="pk-head"><img src="{base}labirinto-icon.png" alt="{k['icone']}" width="72" height="72"><div><p class="eyebrow">{k['olho']} · {prefixo(l)}</p><h3>{NOME}</h3></div></div>
      <p>{k['texto']}{ESP[l]}{frase(l)}</p>
      <dl class="pk-facts">{''.join(f'<div><dt>{d}</dt><dd>{v}</dd></div>' for d, v in fatos)}</dl>
      <div class="pk-acts"><a class="btn primary" href="/{pasta(l)}labirinto/">{botao}</a>{lojas} <a class="btn ghost" href="/media/labirinto-video-dragao{vid(l)}.mp4" download>{k['video']}</a></div>
    </article>
'''
        t = t[:e.end()] + novo + t[e.end():]
        # galeria, antes das fotos do Acervo
        t = re.sub(r'      <a href="[^"]*labirinto-[a-z-]+\.(?:png|jpg)" download>.*?</a>\n', '', t)
        m = re.search(r'      <a href="([^"]*)acervo-icon\.png" download>', t)
        itens = [('labirinto-icon.png', k['icone'])] + [(f'labirinto-{f}.jpg', NOME + sep + leg) for f, leg in zip(FOTOS_KIT, k['fotos'])]
        t = t[:m.start()] + ''.join(f'      <a href="{m.group(1)}{f}" download><img src="{m.group(1)}{f}" alt="{leg}" loading="lazy"><span>{leg}</span></a>\n' for f, leg in itens) + t[m.start():]
        gravar(a, t)

    arq = os.path.join(R, 'press', 'arialgamer-presskit.zip')
    with zipfile.ZipFile(arq) as z:
        leia = z.read('arialgamer-presskit/README.txt').decode('utf-8')
    fim = 'Estilo e Moda Arial and, coming soon, Labirinto.' if ESTADO == 'breve' else 'Estilo e Moda Arial and Labirinto.'
    leia = um(r'Finanças(?: and, coming soon,|,) Estilo e Moda Arial(?: and(?:, coming soon,)? Labirinto)?\.', 'Finanças, ' + fim, leia, 'README do kit')
    novo = arq + '.novo'
    imgs = os.path.join(R, 'press', 'img')
    data = tuple(int(n) for n in DATA.split('-')) + (0, 0, 0)
    with zipfile.ZipFile(novo, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nome, dados in [('README.txt', leia.encode('utf-8'))] + [(f, open(os.path.join(imgs, f), 'rb').read()) for f in sorted(os.listdir(imgs))]:
            i = zipfile.ZipInfo('arialgamer-presskit/' + nome, data)
            i.compress_type, i.external_attr = zipfile.ZIP_DEFLATED, 0o100644 << 16
            z.writestr(i, dados)
    if open(novo, 'rb').read() != open(arq, 'rb').read():
        os.replace(novo, arq)
        mudou['press/arialgamer-presskit.zip'] = 1
    else:
        os.remove(novo)


# ================================================================ 5) baixar, 404 (nas linhas), llms, fotos que viram vídeo, figurinhas e sitemap
def passo_avulsos():
    t = ler('baixar/index.html')
    if 'Arial, Labirinto,' not in t:
        t = t.replace('Estilo e Moda Arial, Esconde-Esconde', 'Estilo e Moda Arial, Labirinto, Esconde-Esconde')
    t = re.sub(r'  <div class="app"><img src="/labirinto\.png"[^\n]*\n', '', t)
    lj = (f'<a class="loja ios" href="{link_apple("pt")}">App Store</a>' if apple else '<span class="loja ios breve">App Store: em breve</span>',
          f'<a class="loja and" href="{link_play("pt")}">Google Play</a>' if play else '<span class="loja and breve">Google Play: em breve</span>')
    t = um(r'(  <div class="app"><img src="/estilo\.png"[^\n]*\n)', lambda m: m.group(1) + f'  <div class="app"><img src="/labirinto.png" alt=""><b>{NOME}</b>{lj[0]}{lj[1]}</div>\n', t, 'baixar')
    gravar('baixar/index.html', t)

    t = ler('llms.txt')
    t = re.sub(r'- \[Labirinto\][^\n]*\n', '', t)
    onde = {'breve': 'Coming soon to the App Store and Google Play.', 'play': 'On Google Play for Android; coming soon to the App Store.', 'duas': 'iPhone and Android.'}[ESTADO]
    t = um(r'(- \[Estilo e Moda Arial\][^\n]*\n)', lambda m: m.group(1) + f'- [{NOME}]({S}en/labirinto/): a notebook maze turned into a dungeon: 84 levels in 7 worlds with dragons, secret passages and a giant ball, a character creator (body, skin tone and hair), a daily maze, plus a maze maker to challenge friends with a link. Paid, one-time, no ads, works offline. {onde}\n', t, 'llms')
    gravar('llms.txt', t)

    t = ler('galeria.js')
    t = re.sub(r"    'labirinto-foto-[^\n]*\n", '', t)
    fotos = ', '.join(f"'labirinto-foto-{n}': 'labirinto-video-{v}'" for n, v in SHOTS.items() if v)
    t = um(r"(\n    'financas-shot-assistente'[^\n]*\n)", lambda m: m.group(1) + f'    {fotos},\n', t, 'galeria.js')
    if 'SO_INGLES' not in t:
        t = um(r'(  const POR_IDIOMA = [^\n]*\n)', lambda m: m.group(1) + "  // o Labirinto tem os vídeos em português e em inglês (labirinto-video-gelo-en.mp4): fora do português, abre o inglês\n  const SO_INGLES = /^labirinto-video-/;\n", t, 'galeria.js')
        t = um(r"  const arquivoDe = \(nome\) => VIDEO\[nome\] \+ \(IDIOMA !== 'pt' && TXT\[IDIOMA\] && POR_IDIOMA\.test\(VIDEO\[nome\]\) \? '-' \+ IDIOMA : ''\);",
               "  const arquivoDe = (nome) => VIDEO[nome] + (IDIOMA === 'pt' || !TXT[IDIOMA] ? '' : POR_IDIOMA.test(VIDEO[nome]) ? '-' + IDIOMA : SO_INGLES.test(VIDEO[nome]) ? '-en' : '');", t, 'galeria.js')
    gravar('galeria.js', t)

    t = ler('voo.js')
    if 'labirinto:' not in t:
        t = um(r"(    financas: \['grafico', 'assistente'\],)", lambda m: m.group(1) + " labirinto: ['dragao', 'cavaleiro', 'labirinto'],", t, 'voo.js')
        t = um(r"'cortada', 'capivara'\];", "'cortada', 'capivara', 'dragao', 'cavaleiro', 'labirinto'];", t, 'voo.js')
    gravar('voo.js', t)


def passo_sitemap():
    """Entradas novas (com o vídeo, como os outros jogos) e a data das páginas que mudaram."""
    t = ler('sitemap.xml')
    t = re.sub(r'  <url><loc>[^<]*/labirinto(?:-privacidade)?/</loc>.*?</url>\n', '', t)
    t = um(r'(  <url><loc>[^<]*/estilo-privacidade/</loc>[^\n]*\n)', lambda m: m.group(1) + f'  <url><loc>{S}labirinto-privacidade/</loc><lastmod>{DATA}</lastmod><priority>0.2</priority></url>\n', t, 'sitemap')
    for l in L:
        x, u = T[l], S + pasta(l)
        v = f'{S}media/labirinto-video-entre{vid(l)}'
        e = (f'  <url><loc>{u}labirinto/</loc><lastmod>{DATA}</lastmod><priority>{"0.9" if l == "pt" else "0.8"}</priority><video:video><video:thumbnail_loc>{v}.jpg</video:thumbnail_loc>'
             f'<video:title>{x["gravar"]}</video:title><video:description>{x["desc"]}</video:description><video:content_loc>{v}.mp4</video:content_loc><video:duration>{CLIPES[0][1]}</video:duration></video:video></url>\n')
        t = um(r'(  <url><loc>' + re.escape(u) + r'estilo-moda-arial/</loc>[^\n]*\n)', lambda m: m.group(1) + e, t, 'sitemap ' + l)
    for a in paginas_com_labirinto():
        t = re.sub(r'(<loc>' + re.escape(S + a) + r'</loc><lastmod>)([^<]*)', lambda m: m.group(1) + max(m.group(2), DATA), t)  # nunca volta uma data
    gravar('sitemap.xml', t)


def paginas_com_labirinto():
    """Toda página que tem o Labirinto mudou nesta rodada: é a lista que ganha a data nova."""
    for raiz, dirs, arqs in os.walk(R):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ('_paginas', 'divulgacao', 'media', 'mascote', 'play-dev-page')]
        if 'index.html' in arqs and NOME in open(os.path.join(raiz, 'index.html'), encoding='utf-8').read():
            rel = os.path.relpath(raiz, R).replace('\\', '/')
            yield '' if rel == '.' else rel + '/'


if __name__ == '__main__':
    for f in (['labirinto.png', 'labirinto-privacidade/index.html', 'media/labirinto-og.jpg'] + [f'media/topo/labirinto{v}.mp4' for v in ('', '-en')]
              + [f'media/labirinto-video-{n}{v}.{e}' for n in [c for c, _ in CLIPES] for v in ('', '-en') for e in ('mp4', 'jpg')]
              + ['media/labirinto-foto-dragao.jpg', 'labirinto-desafio/index.html'] + [foto(n, l) for n in SHOTS for l in L] + [f'media/voo/{n}.webp' for n in ('dragao', 'cavaleiro', 'labirinto')]
              + ['press/img/labirinto-icon.png'] + [f'press/img/labirinto-{n}.jpg' for n in FOTOS_KIT]):
        if not os.path.exists(os.path.join(R, f)):
            sys.exit('falta o arquivo ' + f)
    passo_linhas()
    passo_home()
    for l in L:
        pagina(l)
    passo_imprensa()
    passo_avulsos()
    passo_sitemap()
    sys.stdout.reconfigure(encoding='utf-8')
    print(f'Labirinto: {ESTADO}, preço {PRECO or "a decidir"}; {len(mudou)} arquivos mudaram')
    for a in sorted(mudou):
        print('  ', a)
