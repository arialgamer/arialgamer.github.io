# 24/12/2026: as duas últimas imagens antigas do Deicida (ainda com o Sobek velho) passam a ser cenas da 1.3.0.
# - media/deicida-foto-heroi.jpg: foto da galeria da página do Deicida e "screenshot" dos dados do Google (home e Deicida);
# - media/deicida-og.jpg: imagem que aparece ao compartilhar o link do Deicida. As redes guardam a imagem pelo endereço,
#   então o endereço ganha ?v=130 para elas buscarem a nova. Ao trocar a imagem de novo, mudar o número aqui.
# As duas saíram da prévia oficial da 1.3.0 (luta contra Sobek, fase 1); a foto abre o vídeo dessa luta (galeria.js).
# As imagens são trocadas à mão em media/; este script acerta legenda, descrição, endereço, vídeo e sitemap.
# Uso: python3 _paginas/deicida_imagens_241226.py   (pode rodar de novo: o resultado é o mesmo)
import html, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = '2026-12-24'
OG = 'https://arialgamer.com.br/media/deicida-og.jpg'
VERSAO = '?v=130'

# idioma: (legenda da foto, descrição para leitor de tela)
T = {
 'pt': ('O herói diante de Sobek', 'O herói, com o arco nas costas, encara Sobek, o deus crocodilo, na margem do Nilo'),
 'en': ('The hero facing Sobek', 'The hero, bow slung across the back, faces Sobek, the crocodile god, on the banks of the Nile'),
 'es': ('El héroe frente a Sobek', 'El héroe, con el arco a la espalda, se enfrenta a Sobek, el dios cocodrilo, a orillas del Nilo'),
 'de': ('Der Held vor Sobek', 'Der Held, den Bogen auf dem Rücken, steht Sobek, dem Krokodilgott, am Ufer des Nils gegenüber'),
 'fr': ('Le héros face à Sobek', "Le héros, l'arc dans le dos, face à Sobek, le dieu crocodile, au bord du Nil"),
 'it': ("L'eroe davanti a Sobek", "L'eroe, con l'arco sulla schiena, affronta Sobek, il dio coccodrillo, sulla riva del Nilo"),
 'ja': ('主人公とセベク', 'ナイル川のほとりで、弓を背負い、ワニの神セベクに立ち向かう主人公'),
 'zh': ('主角迎战索贝克', '尼罗河畔，背着弓的主角直面鳄鱼神索贝克'),
}


def ler(arq):
    with open(os.path.join(R, arq), encoding='utf-8', newline='') as f:
        return f.read()


def gravar(arq, antes, depois):
    if depois != antes:
        with open(os.path.join(R, arq), 'w', encoding='utf-8', newline='') as f:
            f.write(depois)
        mudou.append(arq)


def um(padrao, novo, texto, onde):
    texto, n = re.subn(padrao, lambda m: novo, texto)
    assert n == 1, f'{onde}: esperava 1 lugar, achei {n}'
    return texto


mudou = []
for lg, (legenda, alt) in T.items():
    arq = ('' if lg == 'pt' else lg + '/') + 'deicida/index.html'
    antes = t = ler(arq)
    t = um(r'<figure><img src="/media/deicida-foto-heroi\.jpg" alt="[^"]*" loading="lazy"><figcaption>[^<]*</figcaption></figure>',
           f'<figure><img src="/media/deicida-foto-heroi.jpg" alt="{html.escape(alt)}" loading="lazy"><figcaption>{html.escape(legenda, quote=False)}</figcaption></figure>', t, arq + ' foto')
    t = um(r'(?<=<meta property="og:image" content=")' + re.escape(OG) + r'(?:\?v=\w+)?(?=">)', OG + VERSAO, t, arq + ' og:image')
    gravar(arq, antes, t)

antes = t = ler('galeria.js')
t = um(r"(?<='deicida-foto-heroi': ')[^']+(?=')", 'deicida-sobek', t, 'galeria.js')
gravar('galeria.js', antes, t)

antes = t = ler('sitemap.xml')
for lg in T:
    url = 'https://arialgamer.com.br/' + ('' if lg == 'pt' else lg + '/') + 'deicida/'
    achado = re.findall(r'<loc>' + re.escape(url) + r'</loc><lastmod>([\d-]+)</lastmod>', t)
    assert len(achado) == 1, f'sitemap {url}: {achado}'
    if achado[0] < DATA:
        t = um(r'(?<=<loc>' + re.escape(url) + r'</loc><lastmod>)[\d-]+(?=</lastmod>)', DATA, t, 'sitemap ' + url)
gravar('sitemap.xml', antes, t)
print('mudou:', mudou or 'nada')
