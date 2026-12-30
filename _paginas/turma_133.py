# 30/12/2026: Turma Arial 1.3.3 no site (11 espaços), nas 8 línguas
import json,re,subprocess,os,sys,io
R='C:/CLAUDE/arialgamer.github.io/'; C='433d3ce8ddbe18dcec4e7d25cac9a859be5cbfc4'
F=json.loads(subprocess.run(['git','-C','C:/CLAUDE/Arial','show',C+':turma/store/fichas.json'],capture_output=True,env=dict(os.environ,MSYS_NO_PATHCONV='1')).stdout)
K={'':'pt-BR','en':'en-US','es':'es-ES','de':'de-DE','fr':'fr-FR','it':'it','ja':'ja','zh':'zh-Hans'}
N={'':('Futsal','Moda','Labirinto','Cartas e 10 bebidas simples'),'en':('Futsal','Style','Maze','Cards and 10 simple drinks'),'es':('Fútbol sala','Estilo','Laberinto','Cartas y 10 bebidas sencillas'),'de':('Futsal','Mode','Labyrinth','Karten und 10 einfache Getränke'),
'fr':('Futsal','Style','Labyrinthe','Cartes et 10 boissons simples'),'it':('Calcio a 5','Moda','Labirinto','Carte e 10 bevande semplici'),'ja':('フットサル','おしゃれ','迷路','カードとかんたんな飲み物10種'),'zh':('五人制足球','时尚','迷宫','卡牌和 10 种简单饮品')}
sai={}
for l,k in K.items():
    b=[x.split('\n',1)[1].replace('\n',' ') for x in F[k]['description'].split('\n\n') if '\n' in x]; fut,mit,mod,lab,fes=b[1],b[3],b[4],b[5],b[6]
    p=(l+'/' if l else '')+'turma/index.html'; t=open(R+p,encoding='utf-8',newline='').read(); f,m,a,fs=N[l]
    li=re.findall(r'<li>(?:(?!</li>).)*</li>',re.search(r'<ul class="tv-tiles">(.*?)</ul>',t).group(1)); assert len(li)==8,(p,len(li))
    v=li[1]; assert 'Vôlei Total' in v and 'volei-total' in v,(p,v)
    def novo(slug,cor,nome,jogo): 
        x=v.replace('volei-total',slug).replace('#11778f',cor).replace('Vôlei Total',jogo); return re.sub(r'<b>.*?</b>',f'<b>{nome}</b>',x)
    ficha=lambda s:re.search(r'<title>([^<:：·|–-]+)',open(R+(l+'/' if l else '')+s+'/index.html',encoding='utf-8').read()).group(1).strip()
    fe=re.sub(r'<small>.*?</small>',f'<small>{fs}</small>',li[4]); assert fe!=li[4]
    ord=[li[0],novo('golaco','#1d4ed8',f,'Golaço Total'),li[1],li[2],novo('estilo-moda-arial','#a21caf',m,ficha('estilo-moda-arial')),novo('labirinto','#475569',a,ficha('labirinto')),fe,li[3],li[5],li[6],li[7]]
    t=t.replace(''.join(li),''.join(ord),1)
    i=t.index('<div class="cards">',t.index('<div class="wrap">',t.index('tv-tiles'))); j=t.index('</div>\r\n    </div>',i); bl=t[i:j]; cs=re.findall(r'<article class="reveal"><div class="em">.*?</article>',bl); assert len(cs)==6,(p,len(cs))
    pr=lambda c,x:re.sub(r'<p>.*?</p>',lambda _:f'<p>{x}</p>',c); no=lambda e,n,x:f'<article class="reveal"><div class="em">{e}</div><h3>{n}</h3><p>{x}</p></article>'
    nv=[cs[0],no('🥅',f,fut),cs[1],pr(cs[2],mit),no('👗',m,mod),no('🐉',a,lab),pr(cs[3],fes),cs[4],cs[5]]
    b2=bl.replace(cs[2],nv[3]).replace(cs[3],nv[4]+'\r\n        '+nv[5]+'\r\n        '+nv[6]).replace(cs[0],cs[0]+'\r\n        '+nv[1]); t=t[:i]+b2+t[j:]
    sai[p]=t; h=(l+'/' if l else '')+'index.html'; x=open(R+h,encoding='utf-8',newline='').read(); q=[z for z in re.findall(r'<p class="card-num"><b>8</b>[^<]*</p>',x) if 'Turma Arial' in z]; assert len(q)==1,h; sai[h]=x.replace(q[0],q[0].replace('<b>8</b>','<b>11</b>'))
    print(p,'|',ord[4][-70:],'|',ord[5][-60:])
s=open(R+'sitemap.xml',encoding='utf-8',newline='').read()
for l in K:
    for u in((l+'/' if l else '')+'turma/',(l+'/' if l else '')): s=re.sub(r'(<loc>https://arialgamer\.com\.br/'+re.escape(u)+r'</loc><lastmod>)[^<]*',r'\g<1>2026-12-30',s)
sai['sitemap.xml']=s
if '--faz' in sys.argv:
    for p,t in sai.items(): open(R+p,'w',encoding='utf-8',newline='').write(t)
    from PIL import Image
    im=Image.open('D:/CLAUDE/rascunho/central/turma133-fotos/turma/store/capturas/iphone/pt/1.jpg').convert('RGB'); im.resize((560,1214),Image.LANCZOS).save(R+'media/turma-inicio.jpg',quality=88,optimize=True)
