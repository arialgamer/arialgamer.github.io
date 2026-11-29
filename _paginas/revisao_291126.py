# Revisão dos jogos no site (29/11/2026), depois da 1.2 do Deicida: o que ficou para trás nas páginas dos outros jogos.
# - Gol de Placa: está no Google Play desde 23/11, mas a descrição (busca, dados estruturados e sitemap) dizia só iPhone.
# Uso: python _paginas/revisao_291126.py  (pode rodar de novo: só troca o que ainda estiver antigo)
import io, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ['pt', 'en', 'es', 'fr', 'de', 'it', 'ja', 'zh']

GOL = {
    'pt': ('R$ 3,90 no iPhone. Sem anúncios.', 'R$ 3,90 no iPhone e no Android. Sem anúncios.'),
    'en': ('On iPhone, no ads.', 'iPhone and Android, no ads.'),
    'es': ('En iPhone, sin anuncios.', 'En iPhone y Android, sin anuncios.'),
    'fr': ('Sur iPhone, sans publicité.', 'Sur iPhone et Android, sans publicité.'),
    'de': ('Auf dem iPhone, ohne Werbung.', 'Auf iPhone und Android, ohne Werbung.'),
    'it': ('Su iPhone, senza pubblicità.', 'Su iPhone e Android, senza pubblicità.'),
    'ja': ('iPhone 版、広告なし。', 'iPhone・Android 版、広告なし。'),
    'zh': ('iPhone 版，无广告。', 'iPhone 和 Android 版，无广告。'),
}

# Esconde-Esconde: o jogo tem 24 lugares, mas a faixa de fotos parou nos 18 de 05/11. As fotos dos 6 que faltavam saem do
# próprio jogo (hora de esconder contra um amigo, como as outras) em media/lugares/<lugar>-dia.jpg e -noite.jpg.
NOVOS = [('ferias', '🍉'), ('zoo', '🦁'), ('doces', '🍭'), ('cidade', '🚂'), ('estadio', '⚽'), ('aeroporto', '✈️')]
NOME = {  # nomes do próprio jogo (src/game/i18n.ts do Esconde)
    'pt': ['Férias de verão', 'Zoológico', 'Terra dos doces', 'Cidade', 'Estádio de futebol', 'Aeroporto'],
    'en': ['Summer holidays', 'Zoo', 'Candy land', 'City', 'Football stadium', 'Airport'],
    'es': ['Vacaciones de verano', 'Zoológico', 'Tierra de los dulces', 'Ciudad', 'Estadio de fútbol', 'Aeropuerto'],
    'de': ['Sommerferien', 'Zoo', 'Süßigkeitenland', 'Stadt', 'Fußballstadion', 'Flughafen'],
    'fr': ['Vacances d’été', 'Zoo', 'Pays des bonbons', 'Ville', 'Stade de foot', 'Aéroport'],
    'it': ['Vacanze estive', 'Zoo', 'Terra dei dolci', 'Città', 'Stadio di calcio', 'Aeroporto'],
    'zh': ['暑假', '动物园', '糖果王国', '城市', '足球场', '机场'],
    'ja': ['夏休み', 'どうぶつえん', 'おかしの国', 'まち', 'サッカー場', 'くうこう'],
}
HORA = {'pt': ('{} de dia', '{} à noite'), 'en': ('{} by day', '{} at night'), 'es': ('{} de día', '{} de noche'),
        'fr': ('{} de jour', '{} de nuit'), 'de': ('{} bei Tag', '{} bei Nacht'), 'it': ('{} di giorno', '{} di notte'),
        'ja': ('{}（昼）', '{}（夜）'), 'zh': ('{}（白天）', '{}（夜晚）')}


def lugares(t, l):
    for k, hora in enumerate(('dia', 'noite')):
        if f'media/lugares/aeroporto-{hora}.jpg' in t: continue
        # a home em português usa "media/..." sem a barra; as outras páginas, "/media/..."
        figs = lambda pre: ''.join(f'<figure><img src="{pre}media/lugares/{v}-{hora}.jpg" alt="{HORA[l][k].format(n)}" loading="lazy" width="150" height="219"><figcaption>{e} {n}</figcaption></figure>'
                                   for (v, e), n in zip(NOVOS, NOME[l]))
        t = re.sub(r'(<figure><img src="(/?)media/lugares/deserto-' + hora + r'\.jpg"[^>]*><figcaption>[^<]*</figcaption></figure>)', lambda m: m.group(1) + figs(m.group(2)), t)
    return t


changed = []


def edit(rel, pairs):
    p = ROOT / rel
    s = io.open(p, encoding='utf-8', newline='').read(); t = s
    for a, b in pairs: t = t.replace(a, b)
    if t != s: io.open(p, 'w', encoding='utf-8', newline='').write(t); changed.append(rel)


for l in LANGS:
    edit('gol-de-placa/index.html' if l == 'pt' else f'{l}/gol-de-placa/index.html', [GOL[l]])
edit('sitemap.xml', list(GOL.values()))

for l in LANGS:
    for rel in ('esconde-esconde/index.html' if l == 'pt' else f'{l}/esconde-esconde/index.html', 'index.html' if l == 'pt' else f'{l}/index.html'):
        p = ROOT / rel
        s = io.open(p, encoding='utf-8', newline='').read(); t = lugares(s, l)
        if t != s: io.open(p, 'w', encoding='utf-8', newline='').write(t); changed.append(rel)
p = ROOT / 'media/lugares/lugares.json'
lista = json.load(io.open(p, encoding='utf-8'))
if not any(x['v'] == 'aeroporto' for x in lista):
    lista += [{'v': v, 'nome': n, 'emoji': e} for (v, e), n in zip(NOVOS, NOME['pt'])]
    io.open(p, 'w', encoding='utf-8', newline='').write(json.dumps(lista, ensure_ascii=False)); changed.append('media/lugares/lugares.json')
print('\n'.join(changed))
