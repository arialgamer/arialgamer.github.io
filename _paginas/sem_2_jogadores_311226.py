# 31/12/2026: o Vôlei Total 1.3.4 e o Golaço Total 1.3.3 saíram sem o modo de 2 jogadores no mesmo aparelho (decisão do dono).
# Tira a promessa das páginas, da imprensa, da privacidade, do mascote e do llms.txt, nos 8 idiomas.
# Uso: python -X utf8 _paginas/sem_2_jogadores_311226.py          (só mostra)
#      python -X utf8 _paginas/sem_2_jogadores_311226.py --grava
import re, sys
GRAVA = '--grava' in sys.argv
B = '' 
def le(p): return open(p, encoding='utf-8', newline='').read()
T = {}; erros = []
def troca(p, velho, novo, vezes=1):
    s = T.setdefault(p, le(p)); n = s.count(velho)
    if n != vezes: erros.append(f'{p}: esperava {vezes}, achei {n}: {velho[:90]!r}')
    T[p] = s.replace(velho, novo)
def pag(l, g): return (f'{l}/' if l != 'pt' else '') + f'{g}/index.html'

# descrição da página (meta + dados estruturados + redes): (velho, novo)
DESC_V = {
 'pt': (', torneio e 2 jogadores no mesmo celular', ' e torneio'),
 'en': (', crowds, a tournament and 2 players on one phone', ', crowds and a tournament'),
 'es': (', afición, torneo y 2 jugadores en el mismo móvil', ', afición y torneo'),
 'de': (', Fans, Turnier und 2 Spielern auf einem Handy', ', Fans und Turnier'),
 'fr': (', le public, un tournoi et 2 joueurs sur un même téléphone', ', le public et un tournoi'),
 'it': (', tifo, torneo e 2 giocatori sullo stesso telefono', ', tifo e torneo'),
 'zh': ('、锦标赛，一台手机两人对战。', '、锦标赛。'),
 'ja': ('、トーナメント、1台で2人プレイ。', '、トーナメント。'),
}
DESC_G = {
 'pt': (', torneio de seleções, pênaltis e 2 jogadores no mesmo celular', ', torneio de seleções e pênaltis'),
 'en': (', a national-team tournament, penalties and 2 players on one phone', ', a national-team tournament and penalties'),
 'es': (', torneo de selecciones, penaltis y 2 jugadores en el mismo móvil', ', torneo de selecciones y penaltis'),
 'de': (', Nationalteam-Turnier, Elfmeterschießen und 2 Spielern auf einem Handy', ', Nationalteam-Turnier und Elfmeterschießen'),
 'fr': (', tournoi des sélections, tirs au but et 2 joueurs sur le même téléphone', ', tournoi des sélections et tirs au but'),
 'it': (', torneo delle nazionali, rigori e 2 giocatori sullo stesso telefono', ', torneo delle nazionali e rigori'),
 'zh': ('、点球大战，一部手机两人对战。', '、点球大战。'),
 'ja': ('、PK戦、1台で2人プレイ。', '、PK戦。'),
}
LI_V = {'pt': '<b>Torneio</b> com 8 seleções', 'en': '<b>Tournament</b> with 8 teams', 'es': '<b>Torneo</b> de 8 selecciones', 'de': '<b>Turnier</b> mit 8 Teams',
 'fr': '<b>Tournoi</b> à 8 équipes', 'it': '<b>Torneo</b> a 8 squadre', 'zh': '<b>8队锦标赛</b>', 'ja': '<b>8チームのトーナメント</b>'}
LI_G = {'pt': '<b>Narração</b>, replay dos gols e versão adulta com atletas realistas', 'en': '<b>Commentary</b>, goal replays and a grown-up version with realistic athletes',
 'es': '<b>Narración</b>, repetición de los goles y versión adulta con atletas realistas', 'de': '<b>Kommentar</b>, Tor-Wiederholungen und eine Version für Erwachsene mit realistischen Athleten',
 'fr': '<b>Commentaires</b>, ralentis des buts et une version adulte aux athlètes réalistes', 'it': '<b>Telecronaca</b>, replay dei gol e versione adulta con atleti realistici',
 'zh': '<b>解说</b>、进球回放，还有写实球员的成人版', 'ja': '<b>実況</b>、ゴールのリプレイ、リアルな選手の大人版も'}
CARD_V = {
 'pt': ('Torneio', 'Dispute o torneio com 8 seleções em 3 dificuldades.'), 'en': ('Tournament', 'Battle through the 8-team tournament in 3 difficulty levels.'),
 'es': ('Torneo', 'Disputa el torneo de 8 selecciones en 3 dificultades.'), 'de': ('Turnier', 'Kämpf dich durchs Turnier mit 8 Teams in 3 Schwierigkeitsgraden.'),
 'fr': ('Tournoi', 'Dispute le tournoi à 8 équipes en 3 niveaux de difficulté.'), 'it': ('Torneo', 'Gioca il torneo a 8 squadre in 3 livelli di difficoltà.'),
 'zh': ('锦标赛', '在3种难度下挑战8队锦标赛。'), 'ja': ('トーナメント', '8チームのトーナメントに3つの難易度で挑戦。')}
CARD_G = {  # novidade da 1.3.3: o passe no espaço
 'pt': ('Passe na frente', 'Aponte, toque a bola no espaço e corra para chegar nela.'), 'en': ('Through balls', 'Aim, play the ball into space and run onto it.'),
 'es': ('Pase al espacio', 'Apunta, juega el balón al hueco y corre para llegar.'), 'de': ('Steilpass', 'Ziele, spiel den Ball in den freien Raum und lauf hinterher.'),
 'fr': ('Passe en profondeur', 'Vise, joue le ballon dans l’espace et cours pour le rattraper.'), 'it': ('Passaggio filtrante', 'Mira, passa la palla nello spazio e corri a prenderla.'),
 'zh': ('直塞球', '指定方向，把球传到空当，再跑上去接球。'), 'ja': ('スルーパス', '方向を決めてスペースへパスし、走り込んで追いつこう。')}
AMIGO = r'amigo|friend|Freund|ami|à deux|amico|朋友|友だち'

for l in ('pt', 'en', 'es', 'de', 'fr', 'it', 'zh', 'ja'):
    for g, DESC, LI, CARD, em in (('volei-total', DESC_V, LI_V, CARD_V, '🏆'), ('golaco', DESC_G, LI_G, CARD_G, '🎯')):
        p = pag(l, g); s = T.setdefault(p, le(p)); a, b = DESC[l]
        if not s.count(a): erros.append(f'{p}: descrição não achada')
        s = s.replace(a, b)
        def um(rx, novo, onde, fl=re.S):
            global_n = len(re.findall(rx, s_[0], fl))
            if global_n != 1: erros.append(f'{p}: {onde}: achei {global_n}')
            s_[0] = re.sub(rx, lambda m: novo, s_[0], flags=fl)
        s_ = [s]
        um(r'<li><i>👥</i><span>(?:(?!</li>).)*</span></li>', f'<li><i>{"🏆" if g != "golaco" else "🎙️"}</i><span>{LI[l]}</span></li>', 'lista')
        t, tx = CARD[l]
        um(r'<div class="em">👥</div><h3>[^<]*</h3><p>[^<]*</p>', f'<div class="em">{em}</div><h3>{t}</h3><p>{tx}</p>', 'cartão')
        um(rf'[ \t]*<details><summary>[^<]*(?:{AMIGO})[^<]*</summary><p>[^<]*</p></details>\r?\n', '', 'pergunta')
        um(rf'[ \t]*\{{\r?\n[ \t]*"@type": "Question",\r?\n[ \t]*"name": "[^"\n]*(?:{AMIGO})[^"\n]*",\r?\n[ \t]*"acceptedAnswer": \{{\r?\n[ \t]*"@type": "Answer",\r?\n[ \t]*"text": "[^"\n]*"\r?\n[ \t]*\}}\r?\n[ \t]*\}},\r?\n', '', 'pergunta (dados)')
        T[p] = s_[0]

# imprensa: (frase do Golaço, frase do Vôlei, jogadores)
IMP = {
 'imprensa/index.html': ((' e pênaltis, 2 jogadores no mesmo celular, narração,', ' e pênaltis, passe no espaço, narração,'), (', torneio com 8 seleções e 2 jogadores no mesmo celular.', ' e torneio com 8 seleções.'), ('<dd>1–2, no mesmo aparelho</dd>', '<dd>1</dd>')),
 'press/index.html': ((' and penalty shootouts, 2 players on the same phone, commentary,', ' and penalty shootouts, through balls, commentary,'), (', a cheering crowd, an 8-team tournament and 2 players on the same phone.', ', a cheering crowd and an 8-team tournament.'), ('<dd>1–2, same device</dd>', '<dd>1</dd>')),
 'es/press/index.html': ((' y penaltis, 2 jugadores en el mismo móvil, narración,', ' y penaltis, pase al espacio, narración,'), (', un torneo de 8 selecciones y 2 jugadores en el mismo móvil.', ' y un torneo de 8 selecciones.'), None),
 'de/press/index.html': ((' und Elfmeterschießen, 2 Spieler auf demselben Handy, Kommentar,', ' und Elfmeterschießen, Steilpass, Kommentar,'), (', jubelndes Publikum, ein Turnier mit 8 Teams und 2 Spieler auf demselben Handy.', ', jubelndes Publikum und ein Turnier mit 8 Teams.'), ('<dd>1–2, auf einem Gerät</dd>', '<dd>1</dd>')),
 'fr/press/index.html': ((' et des tirs au but, 2 joueurs sur le même téléphone, des commentaires,', ' et des tirs au but, des passes en profondeur, des commentaires,'), (', un tournoi à 8 équipes et 2 joueurs sur le même téléphone.', ' et un tournoi à 8 équipes.'), ('<dd>1–2, sur le même appareil</dd>', '<dd>1</dd>')),
 'it/press/index.html': ((' e rigori, 2 giocatori sullo stesso telefono, telecronaca,', ' e rigori, passaggio filtrante, telecronaca,'), (', un torneo a 8 squadre e 2 giocatori sullo stesso telefono.', ' e un torneo a 8 squadre.'), ('<dd>1–2, sullo stesso dispositivo</dd>', '<dd>1</dd>')),
 'zh/press/index.html': (('和点球大战、同一部手机上的双人对战、解说', '和点球大战、直塞球、解说'), ('、欢呼的观众、8 队锦标赛，以及同一部手机上的双人对战。', '、欢呼的观众，以及 8 队锦标赛。'), ('<dd>1–2 人，同一设备</dd>', '<dd>1 人</dd>')),
 'ja/press/index.html': (('とPK戦、1台のスマホで2人プレイ、実況', 'とPK戦、スルーパス、実況'), ('、8チームのトーナメント、1台のスマホで2人プレイ。', '、8チームのトーナメント。'), ('<dd>1〜2人、同じ端末で</dd>', '<dd>1人</dd>')),
}
for p, (gg, vv, jj) in IMP.items():
    troca(p, *gg); troca(p, *vv)
    if jj: troca(p, *jj, vezes=2)
    else:  # espanhol: acha a linha de jogadores dos dois
        s = T[p]; n = re.findall(r'<dd>1–2, en el mismo [^<]*</dd>', s)
        if len(n) != 2: erros.append(f'{p}: jogadores {n}')
        T[p] = re.sub(r'<dd>1–2, en el mismo [^<]*</dd>', '<dd>1</dd>', s)

PRIV = [(' ou com um amigo no mesmo aparelho', ''), (' or with a friend on the same device', ''), (' o con un amigo en el mismo dispositivo', ''), (' oder mit Freunden auf demselben Gerät', ''),
 (' ou avec un ami sur le même appareil', ''), (' o con un amico sullo stesso dispositivo', ''), ('コンピューターや同じ端末の友だちと対戦します', 'コンピューターと対戦します')]
for p, zh in (('volei-privacidade/index.html', ('可与电脑或在同一设备上与朋友对战', '可与电脑对战')), ('golaco-privacidade/index.html', ('与电脑或在同一设备上与朋友对战', '与电脑对战'))):
    for a, b in PRIV + [zh]: troca(p, a, b)

M = 'mascote.js'
for a, b in ((' Dá para jogar em 2 no mesmo celular."', '"'), (' Two can play on the same phone."', '"'), (' Pueden jugar 2 en el mismo celular."', '"'), (' Zu zweit auf einem Handy spielbar."', '"'),
 (' À deux sur le même téléphone."', '"'), (' Si gioca in 2 sullo stesso telefono."', '"'), ('1台のスマホで2人プレイもできるよ。"', '"'), ('一部手机就能两人对战。"', '"'),
 (' Auch zu zweit spielbar."}, "deicida"', '"}, "deicida"'), (' Aussi à deux."}, "deicida"', '"}, "deicida"'), ('2人プレイもできるよ。"}, "deicida"', '"}, "deicida"'), ('也能两人一起玩。"}, "deicida"', '"}, "deicida"')): troca(M, a, b)
troca('llms.txt', ', national-team tournament and 2 players on one phone.', ' and a national-team tournament.')
troca('llms.txt', ', Super Spike, 2 players on one phone.', ', Super Spike and an 8-team tournament.')

mudou = [p for p, s in T.items() if s != le(p)]
print(len(mudou), 'arquivos mudam;', len(erros), 'avisos'); [print('  !', e) for e in erros]
if GRAVA and not erros:
    for p in mudou: open(p, 'w', encoding='utf-8', newline='').write(T[p])
    print('gravado')
