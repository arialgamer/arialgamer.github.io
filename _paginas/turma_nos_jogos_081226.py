# 08/12/2026: Turma Arial passa para a vitrine de Jogos; Aplicativos fica com Acervo e Financas;
# o botao do card do Acervo passa a dizer "Ver o app" (igual ao Financas). Nos 8 idiomas.
import re, sys, io, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDIOMAS = ['', 'en', 'es', 'de', 'fr', 'it', 'ja', 'zh']

def bloco_artigo(s, classe):
    i = s.index('<article class="card %s"' % classe)
    i = s.rindex('\n', 0, i) + 1
    f = s.index('</article>', i) + len('</article>')
    f = s.index('\n', f) + 1
    return i, f

for idi in IDIOMAS:
    p = os.path.join(RAIZ, idi, 'index.html')
    with io.open(p, encoding='utf-8', newline='') as fh:
        s = fh.read()
    orig = s

    # 1) cartao da Turma sai de Aplicativos e entra no fim dos Jogos
    i, f = bloco_artigo(s, 'turma')
    turma = s[i:f]
    s = s[:i] + s[f:]
    h = s.index('<div class="vitrine-head apps"')
    fim_jogos = s.rindex('</div>', 0, h)
    fim_jogos = s.rindex('\n', 0, fim_jogos) + 1
    s = s[:fim_jogos] + turma + s[fim_jogos:]

    # 2) botao do Acervo com o mesmo texto do Financas
    i, f = bloco_artigo(s, 'financas')
    ver_app = re.search(r'<span class="ver" aria-hidden="true">[^<]*</span>', s[i:f]).group(0)
    i, f = bloco_artigo(s, 'acervo')
    a = s[i:f]
    a2 = re.sub(r'<span class="ver" aria-hidden="true">[^<]*</span>', ver_app, a)
    assert a2 != a, idi
    s = s[:i] + a2 + s[f:]

    # 3) menu: Turma depois do Gelada, sem separador; separador passa para o Acervo
    m = re.search(r'[ \t]*<li class="sep"><a href="(/[a-z]{2})?/turma/">.*?</li>\r?\n', s)
    li = m.group(0)
    s = s[:m.start()] + s[m.end():]
    li = li.replace('<li class="sep">', '<li>')
    m = re.search(r'<li><a href="(/[a-z]{2})?/gelada/">.*?</li>\r?\n', s)
    s = s[:m.end()] + li + s[m.end():]
    s, n = re.subn(r'<li><a href="((/[a-z]{2})?/acervo/)">', r'<li class="sep"><a href="\1">', s, count=1)
    assert n == 1, idi

    # 4) numeros do "Sobre": 2 apps, sem a Turma
    s, n = re.subn(r'(<div class="num"><strong>)3(</strong><span>[^<]*?)Turma Arial(, |、|・| y | e | und | et | and )', r'\g<1>2\2', s, count=1)
    assert n == 1, idi
    s = re.sub(r'(<strong>2</strong><span>[^<]*?)Acervo, ', r'\1Acervo ', s)  # nao deve acontecer, so por garantia

    assert s != orig
    with io.open(p, 'w', encoding='utf-8', newline='') as fh:
        fh.write(s)
    print('ok', idi or 'pt')
