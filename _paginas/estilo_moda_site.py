# Estilo e Moda Arial entra no site (21/12/2026, autorizado pelo dono), nos 8 idiomas, ainda "em breve" nas lojas:
# 25/12/2026: o Estilo saiu no Google Play. Depois deste, rode _paginas/estilo_google_play_251226.py.
# cartão nos Jogos, azulejo da grade, linha da tabela de preços, menus e rodapés de todas as páginas, "outros jogos",
# página própria /estilo-moda-arial/, sitemap e llms.txt. A política de privacidade fica em /estilo-privacidade/ (à parte).
# Preço R$ 2,90 (dono, 21/12). Pode rodar de novo (não duplica).    python _paginas/estilo_moda_site.py
import glob, io, json, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
LANGS = ['pt', 'en', 'es', 'de', 'fr', 'it', 'ja', 'zh']
SLUG = 'estilo-moda-arial'
SITE = 'https://arialgamer.com.br/'
def pre(l): return '' if l == 'pt' else l + '/'
def ler(p):
    with io.open(p, encoding='utf-8', newline='') as f: return f.read()
def gravar(p, s):
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    with io.open(p, 'w', encoding='utf-8', newline='') as f: f.write(s)

NAME = {'pt': 'Estilo e Moda Arial', 'en': 'Style and Fashion Arial', 'es': 'Estilo y Moda Arial', 'de': 'Stil und Mode Arial',
        'fr': 'Style et Mode Arial', 'it': 'Stile e Moda Arial', 'ja': 'Arial スタイル&amp;ファッション', 'zh': 'Arial 时尚造型'}
T = {
 'pt': dict(
  title='Estilo e Moda Arial: jogo de moda, maquiagem e desfile para crianças · Arial Gamer',
  desc='Estilo e Moda Arial: jogo de moda para crianças de 3 a 10 anos. Crie o modelo, escolha a ocasião, monte o look com roupas, acessórios e maquiagem e desfile: a banca fala a nota! Em breve na App Store e no Google Play. Sem anúncios.',
  ogd='Crie o modelo, monte o look e desfile: a banca fala a nota! Em breve para iPhone e Android, sem anúncios.',
  tag='Crie o modelo, monte o look e desfile: a banca fala a nota! 👗✨',
  num='<b>50</b>ocasiões para vestir o modelo',
  pf='iPhone, iPad e Android. Em breve nas lojas. Jogo completo, sem anúncios e sem compras dentro do app.',
  blurb='Em breve · Moda, maquiagem e desfile para crianças, com nota falada pela banca 👗💄',
  genre='Moda, Vestir, Infantil', lang='pt-BR',
  feats=[('👗', '50 ocasiões', ': parque, festa, praia, teatro, casamento e muito mais'),
         ('💄', 'Mais de 250 peças e maquiagens', ': roupas, fantasias, acessórios, batom, pintura de rosto e glitter'),
         ('🎤', 'Desfile com plateia', ' e nota falada por 3 jurados, chamando a criança pelo nome'),
         ('🧒', 'Todo mundo se vê', ': 12 tons de pele, 27 penteados, 3 corpos e cadeira de rodas'),
         ('🔒', 'Feito para crianças de 3 a 10 anos', ': sem anúncios, sem compras, sem internet e sem coleta de dados')],
  soon='<b>Em breve na App Store e no Google Play</b>, para iPhone, iPad e Android, por R$ 2,90: jogo completo, sem anúncios e sem compras dentro do app.',
  shots=['Escolha a ocasião', 'Vista o modelo', 'Zoom no rosto para a maquiagem', 'Desfile e nota dos jurados'],
  alts=['Lista de ocasiões: escola, festa, praia, casamento, teatro e mais', 'Vestindo o modelo com vestido, cores e estampas', 'Zoom no rosto para escolher a maquiagem', 'Desfile com a plateia e a nota falada dos jurados'],
  como='Como é o ' + 'Estilo e Moda Arial', como_sub='Crie o seu modelo, escolha para onde ele vai, monte o look e desfile. Três jurados dão a nota em voz alta.',
  cards=[('👤', 'Crie o modelo', 'Tons de pele, penteados, cores de cabelo e olhos, sardas, três corpos e cadeira de rodas. Todo mundo se vê no jogo.'),
         ('📍', 'Escolha a ocasião', 'Passeio no parque, aniversário, praia, teatro, festival, patinação e mais de 40 outras. A banca avalia se o look combina.'),
         ('👗', 'Monte o look', 'Vestidos, fantasias, roupas do mundo, estampas e cores, chapéus, óculos, colares, bolsas, batons, pinturas de rosto e unhas. Peças para todos.'),
         ('🔍', 'Zoom no que importa', 'Ao escolher uma peça, a tela aproxima do rosto ou do corpo para a criança prestar atenção.'),
         ('🎤', 'Desfile e nota falada', 'O modelo desfila com cenário e musiquinha, a plateia aplaude e os jurados falam a avaliação, no idioma da criança e pelo nome dela.'),
         ('🏅', 'Muito para jogar', 'Desafio do dia, 12 selos, álbum de looks, Meu quarto com guarda-roupa e até 6 perfis para irmãos e amigos. Tem modo calmo, sem estrelas.')],
  faq_h='Perguntas frequentes', faq_sub='Tudo o que perguntam sobre o Estilo e Moda Arial.',
  faq=[('Quando o jogo vai sair?', 'Em breve, para iPhone e iPad na App Store e para Android no Google Play, por R$ 2,90. Siga @arial.gamer no Instagram ou no TikTok para ver as novidades.'),
       ('Para que idade é?', 'Para crianças de 3 a 10 anos. É todo infantil, sem violência, e tem modo calmo, sem estrelas nem selos.'),
       ('Tem anúncios ou compras dentro do jogo?', 'Não. É um jogo completo, sem anúncios, sem compras dentro do app e sem rastreio.'),
       ('O jogo precisa de internet?', 'Não. Tudo funciona sem internet e nada sai do aparelho: o modelo, os looks salvos e os selos ficam só no celular.'),
       ('O microfone grava alguma coisa?', 'Só se você quiser: a criança pode dizer o nome em voz alta, o reconhecimento é no próprio aparelho e nada é gravado nem enviado. Um adulto também pode digitar o nome, na área "Para os pais".')]),
 'en': dict(
  title='Estilo e Moda Arial: fashion, makeup and runway game for kids · Arial Gamer',
  desc='Estilo e Moda Arial: a fashion game for kids aged 3 to 10. Create your model, pick the occasion, build the look with clothes, accessories and makeup and walk the runway: the judges say your score! Coming soon to the App Store and Google Play. No ads.',
  ogd='Create your model, build the look and walk the runway: the judges say your score! Coming soon to iPhone and Android, no ads.',
  tag='Create your model, build the look and walk the runway: the judges say your score! 👗✨',
  num='<b>50</b>occasions to dress up for',
  pf='iPhone, iPad and Android. Coming soon to the stores. Full game, no ads and no in-app purchases.',
  blurb='Coming soon · Fashion, makeup and runway for kids, with the score spoken by the judges 👗💄',
  genre='Fashion, Dress up, Kids', lang='en',
  feats=[('👗', '50 occasions', ': park, party, beach, theater, wedding and much more'),
         ('💄', 'More than 250 pieces and makeup looks', ': clothes, costumes, accessories, lipstick, face paint and glitter'),
         ('🎤', 'Runway with a crowd', ' and a score spoken by 3 judges, calling the child by name'),
         ('🧒', 'Everyone sees themselves', ': 12 skin tones, 27 hairstyles, 3 body types and a wheelchair'),
         ('🔒', 'Made for kids aged 3 to 10', ': no ads, no purchases, no internet and no data collection')],
  soon='<b>Coming soon to the App Store and Google Play</b>, for iPhone, iPad and Android, for R$ 2.90: the full game, no ads and no in-app purchases.',
  shots=['Pick the occasion', 'Dress the model', 'Zoom on the face for makeup', 'Runway and the judges\' score'],
  alts=['List of occasions: school, party, beach, wedding, theater and more', 'Dressing the model with a dress, colors and patterns', 'Zoom on the face to pick makeup', 'Runway with the crowd and the judges\' spoken score'],
  como='What Estilo e Moda Arial is like', como_sub='Create your model, choose where they are going, build the look and walk the runway. Three judges say the score out loud.',
  cards=[('👤', 'Create your model', 'Skin tones, hairstyles, hair and eye colors, freckles, three body types and a wheelchair. Everyone sees themselves in the game.'),
         ('📍', 'Pick the occasion', 'A walk in the park, a birthday, the beach, the theater, a festival, skating and more than 40 others. The judges check whether the look fits.'),
         ('👗', 'Build the look', 'Dresses, costumes, clothes from around the world, patterns and colors, hats, glasses, necklaces, bags, lipsticks, face paint and nails. Pieces for everyone.'),
         ('🔍', 'Zoom on what matters', 'When a piece is chosen, the screen zooms in on the face or body so the child can focus.'),
         ('🎤', 'Runway and spoken score', 'The model walks the runway with a scene and a little tune, the crowd cheers and the judges say their review in the child\'s language, using their name.'),
         ('🏅', 'Lots to play', 'Daily challenge, 12 badges, a look album, My room with a wardrobe and up to 6 profiles for siblings and friends. There is a calm mode, without stars.')],
  faq_h='Frequently asked questions', faq_sub='Everything people ask about Estilo e Moda Arial.',
  faq=[('When will the game come out?', 'Soon, for iPhone and iPad on the App Store and for Android on Google Play, for R$ 2.90. Follow @arial.gamer on Instagram or TikTok for news.'),
       ('What age is it for?', 'For children aged 3 to 10. It is all kid-friendly, with no violence, and it has a calm mode without stars or badges.'),
       ('Are there ads or in-app purchases?', 'No. It is a complete game, with no ads, no in-app purchases and no tracking.'),
       ('Does the game need internet?', 'No. Everything works offline and nothing leaves the device: the model, the saved looks and the badges stay on the phone.'),
       ('Does the microphone record anything?', 'Only if you want it: the child can say their name out loud, recognition happens on the device and nothing is recorded or sent. A grown-up can also type the name in the "For parents" area.')]),
 'es': dict(
  title='Estilo e Moda Arial: juego de moda, maquillaje y desfile para niños · Arial Gamer',
  desc='Estilo e Moda Arial: juego de moda para niños de 3 a 10 años. Crea tu modelo, elige la ocasión, arma el look con ropa, accesorios y maquillaje y desfila: ¡el jurado dice la nota! Muy pronto en la App Store y en Google Play. Sin anuncios.',
  ogd='Crea tu modelo, arma el look y desfila: ¡el jurado dice la nota! Muy pronto en iPhone y Android, sin anuncios.',
  tag='Crea tu modelo, arma el look y desfila: ¡el jurado dice la nota! 👗✨',
  num='<b>50</b>ocasiones para vestir al modelo',
  pf='iPhone, iPad y Android. Muy pronto en las tiendas. Juego completo, sin anuncios y sin compras dentro de la app.',
  blurb='Muy pronto · Moda, maquillaje y desfile para niños, con la nota hablada por el jurado 👗💄',
  genre='Moda, Vestir, Infantil', lang='es',
  feats=[('👗', '50 ocasiones', ': parque, fiesta, playa, teatro, boda y mucho más'),
         ('💄', 'Más de 250 prendas y maquillajes', ': ropa, disfraces, accesorios, labial, pintura facial y brillos'),
         ('🎤', 'Desfile con público', ' y nota hablada por 3 jurados, llamando al niño por su nombre'),
         ('🧒', 'Todos se ven en el juego', ': 12 tonos de piel, 27 peinados, 3 cuerpos y silla de ruedas'),
         ('🔒', 'Hecho para niños de 3 a 10 años', ': sin anuncios, sin compras, sin internet y sin recopilar datos')],
  soon='<b>Muy pronto en la App Store y en Google Play</b>, para iPhone, iPad y Android, por R$ 2,90: juego completo, sin anuncios y sin compras dentro de la app.',
  shots=['Elige la ocasión', 'Viste al modelo', 'Zoom en la cara para el maquillaje', 'Desfile y nota del jurado'],
  alts=['Lista de ocasiones: escuela, fiesta, playa, boda, teatro y más', 'Vistiendo al modelo con vestido, colores y estampados', 'Zoom en la cara para elegir el maquillaje', 'Desfile con el público y la nota hablada del jurado'],
  como='Cómo es Estilo e Moda Arial', como_sub='Crea tu modelo, elige adónde va, arma el look y desfila. Tres jurados dicen la nota en voz alta.',
  cards=[('👤', 'Crea tu modelo', 'Tonos de piel, peinados, colores de pelo y de ojos, pecas, tres cuerpos y silla de ruedas. Todos se ven en el juego.'),
         ('📍', 'Elige la ocasión', 'Paseo por el parque, cumpleaños, playa, teatro, festival, patinaje y más de 40 otras. El jurado evalúa si el look combina.'),
         ('👗', 'Arma el look', 'Vestidos, disfraces, ropa del mundo, estampados y colores, sombreros, gafas, collares, bolsos, labiales, pinturas faciales y uñas. Prendas para todos.'),
         ('🔍', 'Zoom en lo importante', 'Al elegir una prenda, la pantalla se acerca a la cara o al cuerpo para que el niño preste atención.'),
         ('🎤', 'Desfile y nota hablada', 'El modelo desfila con escenario y musiquita, el público aplaude y el jurado dice su evaluación en el idioma del niño y con su nombre.'),
         ('🏅', 'Mucho para jugar', 'Reto del día, 12 insignias, álbum de looks, Mi cuarto con armario y hasta 6 perfiles para hermanos y amigos. Hay modo tranquilo, sin estrellas.')],
  faq_h='Preguntas frecuentes', faq_sub='Todo lo que preguntan sobre Estilo e Moda Arial.',
  faq=[('¿Cuándo sale el juego?', 'Muy pronto, para iPhone y iPad en la App Store y para Android en Google Play, por R$ 2,90. Sigue a @arial.gamer en Instagram o TikTok para ver las novedades.'),
       ('¿Para qué edad es?', 'Para niños de 3 a 10 años. Es todo infantil, sin violencia, y tiene modo tranquilo, sin estrellas ni insignias.'),
       ('¿Tiene anuncios o compras dentro del juego?', 'No. Es un juego completo, sin anuncios, sin compras dentro de la app y sin rastreo.'),
       ('¿El juego necesita internet?', 'No. Todo funciona sin internet y nada sale del dispositivo: el modelo, los looks guardados y las insignias se quedan en el móvil.'),
       ('¿El micrófono graba algo?', 'Solo si quieres: el niño puede decir su nombre en voz alta, el reconocimiento se hace en el propio dispositivo y nada se graba ni se envía. Un adulto también puede escribir el nombre, en la zona "Para los padres".')]),
 'de': dict(
  title='Estilo e Moda Arial: Mode-, Make-up- und Laufstegspiel für Kinder · Arial Gamer',
  desc='Estilo e Moda Arial: ein Modespiel für Kinder von 3 bis 10 Jahren. Model erstellen, Gelegenheit wählen, Look mit Kleidung, Accessoires und Make-up zusammenstellen und über den Laufsteg gehen: Die Jury sagt die Note! Bald im App Store und bei Google Play. Ohne Werbung.',
  ogd='Model erstellen, Look zusammenstellen und über den Laufsteg gehen: Die Jury sagt die Note! Bald für iPhone und Android, ohne Werbung.',
  tag='Model erstellen, Look zusammenstellen, Laufsteg: Die Jury sagt die Note! 👗✨',
  num='<b>50</b>Gelegenheiten zum Anziehen',
  pf='iPhone, iPad und Android. Bald in den Stores. Vollständiges Spiel, ohne Werbung und ohne In-App-Käufe.',
  blurb='Bald · Mode, Make-up und Laufsteg für Kinder, mit gesprochener Note der Jury 👗💄',
  genre='Mode, Anziehen, Kinder', lang='de',
  feats=[('👗', '50 Gelegenheiten', ': Park, Party, Strand, Theater, Hochzeit und vieles mehr'),
         ('💄', 'Mehr als 250 Teile und Make-ups', ': Kleidung, Kostüme, Accessoires, Lippenstift, Gesichtsbemalung und Glitzer'),
         ('🎤', 'Laufsteg mit Publikum', ' und gesprochene Note von 3 Juroren, die das Kind beim Namen nennen'),
         ('🧒', 'Jeder findet sich wieder', ': 12 Hauttöne, 27 Frisuren, 3 Körperformen und ein Rollstuhl'),
         ('🔒', 'Für Kinder von 3 bis 10 Jahren', ': ohne Werbung, ohne Käufe, ohne Internet und ohne Datenerfassung')],
  soon='<b>Bald im App Store und bei Google Play</b>, für iPhone, iPad und Android, für R$ 2,90: vollständiges Spiel, ohne Werbung und ohne In-App-Käufe.',
  shots=['Gelegenheit wählen', 'Das Model anziehen', 'Zoom aufs Gesicht fürs Make-up', 'Laufsteg und Note der Jury'],
  alts=['Liste der Gelegenheiten: Schule, Party, Strand, Hochzeit, Theater und mehr', 'Das Model mit Kleid, Farben und Mustern anziehen', 'Zoom aufs Gesicht, um Make-up zu wählen', 'Laufsteg mit Publikum und gesprochener Note der Jury'],
  como='So ist Estilo e Moda Arial', como_sub='Erstelle dein Model, such aus, wohin es geht, stelle den Look zusammen und lauf über den Laufsteg. Drei Juroren sagen die Note laut an.',
  cards=[('👤', 'Model erstellen', 'Hauttöne, Frisuren, Haar- und Augenfarben, Sommersprossen, drei Körperformen und ein Rollstuhl. Jeder findet sich im Spiel wieder.'),
         ('📍', 'Gelegenheit wählen', 'Spaziergang im Park, Geburtstag, Strand, Theater, Festival, Rollschuhlaufen und mehr als 40 weitere. Die Jury prüft, ob der Look passt.'),
         ('👗', 'Look zusammenstellen', 'Kleider, Kostüme, Kleidung aus aller Welt, Muster und Farben, Hüte, Brillen, Ketten, Taschen, Lippenstifte, Gesichtsbemalung und Nägel. Teile für alle.'),
         ('🔍', 'Zoom aufs Wesentliche', 'Wird ein Teil gewählt, zoomt der Bildschirm auf Gesicht oder Körper, damit das Kind aufmerksam bleibt.'),
         ('🎤', 'Laufsteg und gesprochene Note', 'Das Model läuft mit Kulisse und Melodie über den Laufsteg, das Publikum jubelt und die Jury spricht ihre Bewertung in der Sprache des Kindes und mit seinem Namen.'),
         ('🏅', 'Viel zum Spielen', 'Tagesaufgabe, 12 Abzeichen, Look-Album, Mein Zimmer mit Kleiderschrank und bis zu 6 Profile für Geschwister und Freunde. Mit ruhigem Modus, ohne Sterne.')],
  faq_h='Häufige Fragen', faq_sub='Alles, was man zu Estilo e Moda Arial fragt.',
  faq=[('Wann erscheint das Spiel?', 'Bald, für iPhone und iPad im App Store und für Android bei Google Play, für R$ 2,90. Folge @arial.gamer auf Instagram oder TikTok für Neuigkeiten.'),
       ('Für welches Alter ist es?', 'Für Kinder von 3 bis 10 Jahren. Es ist komplett kindgerecht, ohne Gewalt, und hat einen ruhigen Modus ohne Sterne und Abzeichen.'),
       ('Gibt es Werbung oder In-App-Käufe?', 'Nein. Es ist ein vollständiges Spiel, ohne Werbung, ohne In-App-Käufe und ohne Tracking.'),
       ('Braucht das Spiel Internet?', 'Nein. Alles funktioniert offline und nichts verlässt das Gerät: Model, gespeicherte Looks und Abzeichen bleiben auf dem Handy.'),
       ('Nimmt das Mikrofon etwas auf?', 'Nur wenn du willst: Das Kind kann seinen Namen laut sagen, die Erkennung läuft auf dem Gerät selbst und nichts wird aufgenommen oder gesendet. Ein Erwachsener kann den Namen auch im Bereich "Für Eltern" eintippen.')]),
 'fr': dict(
  title='Estilo e Moda Arial : jeu de mode, maquillage et défilé pour enfants · Arial Gamer',
  desc='Estilo e Moda Arial : un jeu de mode pour les enfants de 3 à 10 ans. Crée ton mannequin, choisis l\'occasion, compose le look avec vêtements, accessoires et maquillage et défile : le jury annonce la note ! Bientôt sur l\'App Store et Google Play. Sans pub.',
  ogd='Crée ton mannequin, compose le look et défile : le jury annonce la note ! Bientôt sur iPhone et Android, sans pub.',
  tag='Crée ton mannequin, compose le look et défile : le jury annonce la note ! 👗✨',
  num='<b>50</b>occasions pour habiller le mannequin',
  pf='iPhone, iPad et Android. Bientôt dans les stores. Jeu complet, sans pub et sans achats intégrés.',
  blurb='Bientôt · Mode, maquillage et défilé pour enfants, avec la note annoncée par le jury 👗💄',
  genre='Mode, Habillage, Enfants', lang='fr',
  feats=[('👗', '50 occasions', ' : parc, fête, plage, théâtre, mariage et bien plus'),
         ('💄', 'Plus de 250 pièces et maquillages', ' : vêtements, déguisements, accessoires, rouge à lèvres, peinture de visage et paillettes'),
         ('🎤', 'Défilé devant le public', ' et note annoncée par 3 jurés, qui appellent l\'enfant par son prénom'),
         ('🧒', 'Chacun s\'y retrouve', ' : 12 teints de peau, 27 coiffures, 3 corps et un fauteuil roulant'),
         ('🔒', 'Pensé pour les enfants de 3 à 10 ans', ' : sans pub, sans achats, sans internet et sans collecte de données')],
  soon='<b>Bientôt sur l\'App Store et Google Play</b>, pour iPhone, iPad et Android, à R$ 2,90 : jeu complet, sans pub et sans achats intégrés.',
  shots=['Choisis l\'occasion', 'Habille le mannequin', 'Zoom sur le visage pour le maquillage', 'Défilé et note du jury'],
  alts=['Liste des occasions : école, fête, plage, mariage, théâtre et plus', 'Habiller le mannequin avec une robe, des couleurs et des motifs', 'Zoom sur le visage pour choisir le maquillage', 'Défilé devant le public et note annoncée par le jury'],
  como='Comment est Estilo e Moda Arial', como_sub='Crée ton mannequin, choisis où il va, compose le look et défile. Trois jurés annoncent la note à voix haute.',
  cards=[('👤', 'Crée ton mannequin', 'Teints de peau, coiffures, couleurs de cheveux et d\'yeux, taches de rousseur, trois corps et un fauteuil roulant. Chacun s\'y retrouve.'),
         ('📍', 'Choisis l\'occasion', 'Balade au parc, anniversaire, plage, théâtre, festival, patinage et plus de 40 autres. Le jury vérifie si le look va bien.'),
         ('👗', 'Compose le look', 'Robes, déguisements, vêtements du monde, motifs et couleurs, chapeaux, lunettes, colliers, sacs, rouges à lèvres, peintures de visage et ongles. Des pièces pour tous.'),
         ('🔍', 'Zoom sur l\'essentiel', 'Quand une pièce est choisie, l\'écran zoome sur le visage ou le corps pour que l\'enfant reste attentif.'),
         ('🎤', 'Défilé et note parlée', 'Le mannequin défile avec décor et petit air, le public applaudit et le jury donne son avis dans la langue de l\'enfant, en l\'appelant par son prénom.'),
         ('🏅', 'De quoi jouer longtemps', 'Défi du jour, 12 badges, album de looks, Ma chambre avec dressing et jusqu\'à 6 profils pour frères, sœurs et amis. Un mode calme, sans étoiles.')],
  faq_h='Questions fréquentes', faq_sub='Tout ce qu\'on demande sur Estilo e Moda Arial.',
  faq=[('Quand le jeu sort-il ?', 'Bientôt, pour iPhone et iPad sur l\'App Store et pour Android sur Google Play, à R$ 2,90. Suis @arial.gamer sur Instagram ou TikTok pour les nouveautés.'),
       ('Pour quel âge ?', 'Pour les enfants de 3 à 10 ans. Tout est adapté aux enfants, sans violence, avec un mode calme sans étoiles ni badges.'),
       ('Y a-t-il de la pub ou des achats intégrés ?', 'Non. C\'est un jeu complet, sans pub, sans achats intégrés et sans pistage.'),
       ('Le jeu a-t-il besoin d\'internet ?', 'Non. Tout fonctionne sans internet et rien ne quitte l\'appareil : le mannequin, les looks enregistrés et les badges restent sur le téléphone.'),
       ('Le micro enregistre-t-il quelque chose ?', 'Seulement si tu le veux : l\'enfant peut dire son prénom à voix haute, la reconnaissance se fait sur l\'appareil et rien n\'est enregistré ni envoyé. Un adulte peut aussi saisir le prénom dans l\'espace « Pour les parents ».')]),
 'it': dict(
  title='Estilo e Moda Arial: gioco di moda, trucco e sfilata per bambini · Arial Gamer',
  desc='Estilo e Moda Arial: un gioco di moda per bambini da 3 a 10 anni. Crea il tuo modello, scegli l\'occasione, componi il look con vestiti, accessori e trucco e sfila: la giuria dice il voto! Presto su App Store e Google Play. Senza pubblicità.',
  ogd='Crea il tuo modello, componi il look e sfila: la giuria dice il voto! Presto su iPhone e Android, senza pubblicità.',
  tag='Crea il tuo modello, componi il look e sfila: la giuria dice il voto! 👗✨',
  num='<b>50</b>occasioni per vestire il modello',
  pf='iPhone, iPad e Android. Presto negli store. Gioco completo, senza pubblicità e senza acquisti in-app.',
  blurb='Presto · Moda, trucco e sfilata per bambini, con il voto detto dalla giuria 👗💄',
  genre='Moda, Vestire, Bambini', lang='it',
  feats=[('👗', '50 occasioni', ': parco, festa, spiaggia, teatro, matrimonio e molto altro'),
         ('💄', 'Più di 250 capi e trucchi', ': vestiti, costumi, accessori, rossetto, pittura del viso e glitter'),
         ('🎤', 'Sfilata con il pubblico', ' e voto detto da 3 giurati, che chiamano il bambino per nome'),
         ('🧒', 'Ognuno si ritrova', ': 12 colori della pelle, 27 acconciature, 3 corpi e la sedia a rotelle'),
         ('🔒', 'Pensato per bambini da 3 a 10 anni', ': senza pubblicità, senza acquisti, senza internet e senza raccolta di dati')],
  soon='<b>Presto su App Store e Google Play</b>, per iPhone, iPad e Android, a R$ 2,90: gioco completo, senza pubblicità e senza acquisti in-app.',
  shots=['Scegli l\'occasione', 'Vesti il modello', 'Zoom sul viso per il trucco', 'Sfilata e voto della giuria'],
  alts=['Elenco delle occasioni: scuola, festa, spiaggia, matrimonio, teatro e altre', 'Vestire il modello con abito, colori e fantasie', 'Zoom sul viso per scegliere il trucco', 'Sfilata con il pubblico e voto parlato della giuria'],
  como='Com\'è Estilo e Moda Arial', como_sub='Crea il tuo modello, scegli dove va, componi il look e sfila. Tre giurati dicono il voto ad alta voce.',
  cards=[('👤', 'Crea il modello', 'Colori della pelle, acconciature, colori di capelli e occhi, lentiggini, tre corpi e la sedia a rotelle. Ognuno si ritrova nel gioco.'),
         ('📍', 'Scegli l\'occasione', 'Passeggiata al parco, compleanno, spiaggia, teatro, festival, pattinaggio e più di 40 altre. La giuria valuta se il look è adatto.'),
         ('👗', 'Componi il look', 'Abiti, costumi, vestiti dal mondo, fantasie e colori, cappelli, occhiali, collane, borse, rossetti, pitture del viso e unghie. Capi per tutti.'),
         ('🔍', 'Zoom su ciò che conta', 'Quando si sceglie un capo, lo schermo si avvicina al viso o al corpo perché il bambino resti attento.'),
         ('🎤', 'Sfilata e voto parlato', 'Il modello sfila con scenario e musichetta, il pubblico applaude e la giuria dà il giudizio nella lingua del bambino, chiamandolo per nome.'),
         ('🏅', 'Tanto da giocare', 'Sfida del giorno, 12 distintivi, album dei look, La mia stanza con l\'armadio e fino a 6 profili per fratelli e amici. C\'è la modalità calma, senza stelle.')],
  faq_h='Domande frequenti', faq_sub='Tutto quello che si chiede su Estilo e Moda Arial.',
  faq=[('Quando esce il gioco?', 'Presto, per iPhone e iPad su App Store e per Android su Google Play, a R$ 2,90. Segui @arial.gamer su Instagram o TikTok per le novità.'),
       ('Per che età è?', 'Per bambini da 3 a 10 anni. È tutto per bambini, senza violenza, con una modalità calma senza stelle né distintivi.'),
       ('Ci sono pubblicità o acquisti in-app?', 'No. È un gioco completo, senza pubblicità, senza acquisti in-app e senza tracciamento.'),
       ('Il gioco ha bisogno di internet?', 'No. Tutto funziona offline e nulla lascia il dispositivo: il modello, i look salvati e i distintivi restano sul telefono.'),
       ('Il microfono registra qualcosa?', 'Solo se vuoi: il bambino può dire il suo nome ad alta voce, il riconoscimento avviene sul dispositivo e nulla viene registrato né inviato. Un adulto può anche scrivere il nome nell\'area "Per i genitori".')]),
 'ja': dict(
  title='Estilo e Moda Arial：子ども向けファッション・メイク・ショーのゲーム · Arial Gamer',
  desc='Estilo e Moda Arial：3〜10歳向けのファッションゲーム。モデルを作り、場面を選び、服・アクセサリー・メイクでコーデして、ショーに登場。審査員が点数を声で伝えます。App Store と Google Play で近日公開。広告なし。',
  ogd='モデルを作って、コーデして、ショーに登場。審査員が点数を声で伝えます。iPhone と Android で近日公開、広告なし。',
  tag='モデルを作って、コーデして、ショーに登場。審査員が点数を声で伝えます 👗✨',
  num='<b>50</b>の場面でコーデを楽しめる',
  pf='iPhone・iPad・Android。ストアで近日公開。完全版、広告なし、アプリ内課金なし。',
  blurb='近日公開 · 子ども向けのファッション・メイク・ショー。審査員が点数を声で伝えます 👗💄',
  genre='ファッション, 着せ替え, 子ども', lang='ja',
  feats=[('👗', '50の場面', '：公園、パーティー、ビーチ、劇場、結婚式などなど'),
         ('💄', '250以上のアイテムとメイク', '：服、コスチューム、アクセサリー、口紅、フェイスペイント、ラメ'),
         ('🎤', '観客の前でショー', '、3人の審査員が子どもの名前を呼びながら点数を声で伝えます'),
         ('🧒', 'だれもが自分に出会える', '：12の肌色、27のヘアスタイル、3つの体型、車いす'),
         ('🔒', '3〜10歳の子どものために', '：広告なし、課金なし、通信なし、データ収集なし')],
  soon='<b>App Store と Google Play で近日公開</b>。iPhone・iPad・Android 向け、R$ 2,90（買い切り）：完全版、広告なし、アプリ内課金なし。',
  shots=['場面を選ぶ', 'モデルに着せる', 'メイクは顔をズーム', 'ショーと審査員の点数'],
  alts=['場面の一覧：学校、パーティー、ビーチ、結婚式、劇場など', 'ワンピースと色・柄でモデルに着せる', 'メイクを選ぶために顔をズーム', '観客の前のショーと審査員の声での採点'],
  como='Estilo e Moda Arialってどんなゲーム？', como_sub='モデルを作って、行き先を選んで、コーデを組んで、ショーに登場。3人の審査員が点数を声に出して伝えます。',
  cards=[('👤', 'モデルを作る', '肌の色、ヘアスタイル、髪と目の色、そばかす、3つの体型、車いす。だれもがゲームの中で自分に出会えます。'),
         ('📍', '場面を選ぶ', '公園でおさんぽ、誕生日、ビーチ、劇場、フェスティバル、スケートなど40以上。審査員がコーデが合っているかを見ます。'),
         ('👗', 'コーデを組む', 'ワンピース、コスチューム、世界の服、柄と色、帽子、メガネ、ネックレス、バッグ、口紅、フェイスペイント、ネイル。みんなのためのアイテムです。'),
         ('🔍', '大事なところをズーム', 'アイテムを選ぶと、顔や体にズームして、子どもが集中しやすくなります。'),
         ('🎤', 'ショーと声での採点', 'モデルは背景と音楽でランウェイを歩き、観客は拍手、審査員は子どもの言語で名前を呼びながら講評します。'),
         ('🏅', 'あそびがいっぱい', '毎日のチャレンジ、12個のバッジ、コーデのアルバム、クローゼット付きの「わたしの部屋」、きょうだいや友だち用の最大6人分のプロフィール。星のない落ち着きモードもあります。')],
  faq_h='よくある質問', faq_sub='Estilo e Moda Arialについてよくある質問です。',
  faq=[('いつ出ますか？', '近日公開です。iPhone・iPad は App Store、Android は Google Play で、R$ 2,90 です。最新情報は Instagram や TikTok の @arial.gamer で。'),
       ('何歳向けですか？', '3〜10歳の子ども向けです。暴力表現はなく、星やバッジのない落ち着きモードもあります。'),
       ('広告やアプリ内課金はありますか？', 'ありません。完全版で、広告も、アプリ内課金も、トラッキングもありません。'),
       ('インターネットは必要ですか？', '必要ありません。すべて通信なしで動き、モデル、保存したコーデ、バッジは端末の中だけに残ります。'),
       ('マイクは録音しますか？', '使いたいときだけです。子どもが名前を声で言うことができ、認識は端末の中で行われ、録音も送信もされません。大人が「保護者向け」エリアで名前を入力することもできます。')]),
 'zh': dict(
  title='Estilo e Moda Arial：儿童时装、化妆与走秀游戏 · Arial Gamer',
  desc='Estilo e Moda Arial：适合3至10岁儿童的时装游戏。创建模特、选择场合，用衣服、配饰和化妆搭出造型并走秀：评委会大声说出分数！即将登陆 App Store 和 Google Play。无广告。',
  ogd='创建模特、搭配造型、走秀：评委会大声说出分数！即将登陆 iPhone 和 Android，无广告。',
  tag='创建模特、搭配造型、走秀：评委会大声说出分数！👗✨',
  num='<b>50</b>个场合可以搭配',
  pf='iPhone、iPad 和 Android。即将上架。完整游戏，无广告，无应用内购买。',
  blurb='即将上线 · 儿童时装、化妆与走秀，评委大声说出分数 👗💄',
  genre='时装, 换装, 儿童', lang='zh-Hans',
  feats=[('👗', '50个场合', '：公园、派对、海滩、剧院、婚礼等等'),
         ('💄', '250多件单品和妆容', '：衣服、装扮服、配饰、口红、脸部彩绘和闪粉'),
         ('🎤', '观众面前走秀', '，3位评委叫着孩子的名字大声说出分数'),
         ('🧒', '每个人都能看到自己', '：12种肤色、27种发型、3种体型和轮椅'),
         ('🔒', '专为3至10岁儿童设计', '：无广告、无购买、无需联网、不收集数据')],
  soon='<b>即将登陆 App Store 和 Google Play</b>，支持 iPhone、iPad 和 Android，价格 R$ 2,90（一次性购买）：完整游戏，无广告，无应用内购买。',
  shots=['选择场合', '给模特换装', '化妆时放大脸部', '走秀与评委评分'],
  alts=['场合列表：学校、派对、海滩、婚礼、剧院等', '用连衣裙、颜色和图案给模特换装', '放大脸部来选择妆容', '观众面前的走秀和评委的语音评分'],
  como='Estilo e Moda Arial是什么样的', como_sub='创建你的模特，选择要去的场合，搭配造型并走秀。三位评委会大声说出分数。',
  cards=[('👤', '创建模特', '多种肤色、发型、发色和眼睛颜色、雀斑、三种体型和轮椅。每个人都能在游戏里看到自己。'),
         ('📍', '选择场合', '公园散步、生日、海滩、剧院、音乐节、滑冰等40多个场合。评委会看造型是否合适。'),
         ('👗', '搭配造型', '连衣裙、装扮服、世界各地的服装、图案和颜色，还有帽子、眼镜、项链、包包、口红、脸部彩绘和美甲。人人可选。'),
         ('🔍', '放大重点', '选中单品时，屏幕会放大到脸部或身体，帮助孩子集中注意力。'),
         ('🎤', '走秀与语音评分', '模特带着布景和小曲子走秀，观众鼓掌，评委用孩子的语言叫着名字点评。'),
         ('🏅', '耐玩好玩', '每日挑战、12枚徽章、造型相册、带衣柜的“我的房间”，最多6个档案供兄弟姐妹和朋友使用。还有没有星星的平静模式。')],
  faq_h='常见问题', faq_sub='关于 Estilo e Moda Arial的常见问题。',
  faq=[('游戏什么时候上线？', '即将上线：iPhone 和 iPad 在 App Store，Android 在 Google Play，价格 R$ 2,90。请在 Instagram 或 TikTok 关注 @arial.gamer 获取最新消息。'),
       ('适合多大的孩子？', '适合3至10岁的儿童。内容全部适合儿童，没有暴力，还有没有星星和徽章的平静模式。'),
       ('有广告或应用内购买吗？', '没有。这是完整的游戏，没有广告、没有应用内购买，也没有跟踪。'),
       ('游戏需要联网吗？', '不需要。一切都可以离线使用，数据不会离开设备：模特、保存的造型和徽章只保存在手机里。'),
       ('麦克风会录音吗？', '只有你愿意时才会用：孩子可以大声说出名字，识别在设备上完成，不录音也不上传。大人也可以在“家长专区”输入名字。')]),
}

SH = ['2', '3', '5', '6']  # capturas usadas nas 4 figuras (ocasiões, vestir, maquiagem com zoom, desfile)
# 23/12/2026: nome em português em todos os idiomas (regra do dono); o da loja fica só no alternateName.
def nome(l): return NAME['pt']
def nome_loja(l): return NAME[l]

# ---------- 1) linhas de menu, rodapé, "outros jogos", azulejos e tabela, em todas as páginas ----------
def derivar_linha(linha, l):
    """Dada uma linha que cita o Xodó, devolve a linha equivalente do Estilo e Moda Arial (ou None)."""
    st = linha.strip()
    L = '/' + pre(l)
    # azulejo da grade: <a href="/en/xodo/"><img src="/media/xodo-moderno-en.jpg" ...><span>Xodó</span></a>
    m = re.match(r'^<a href="([^"]*)xodo/"><img src="/media/xodo-[^"]*" alt="" loading="lazy"><span>Xodó</span></a>$', st)
    if m: return f'<a href="{m.group(1)}{SLUG}/"><img src="/media/estilo-3-{l}.jpg" alt="" loading="lazy"><span>{nome(l)}</span></a>'
    # "outros jogos" das páginas
    m = re.match(r'^<a href="([^"]*)xodo/"><img src="/xodo\.png" alt="" width="72" height="72"><span><b>Xodó</b>.*</span></a>$', st)
    if m: return f'<a href="{m.group(1)}{SLUG}/"><img src="/estilo.png" alt="" width="72" height="72"><span><b>{nome(l)}</b>{T[l]["blurb"]}</span></a>'
    # menu suspenso com ícone
    m = re.match(r'^<li><a href="([^"]*)xodo/"><img src="/xodo\.png" alt="" width="30" height="30" loading="lazy">Xodó</a></li>$', st)
    if m: return f'<li><a href="{m.group(1)}{SLUG}/"><img src="/estilo.png" alt="" width="30" height="30" loading="lazy">{nome(l)}</a></li>'
    # menu do cabeçalho
    m = re.match(r'^<li(?: class="[^"]*")?><a href="([^"]*)xodo/"(?: aria-current="page")?>Xodó</a></li>$', st)
    if m: return f'<li><a href="{m.group(1)}{SLUG}/">{nome(l)}</a></li>'
    # rodapé
    m = re.match(r'^<a href="([^"]*)xodo/">Xodó</a>$', st)
    if m: return f'<a href="{m.group(1)}{SLUG}/">{nome(l)}</a>'
    m = re.match(r'^<a href="([^"]*)xodo-privacidade/([^"]*)">(.*?)Xodó(.*?)</a>$', st)
    if m: return priv_en(f'<a href="{m.group(1)}estilo-privacidade/{m.group(2)}">{m.group(3)}{nome(l)}{m.group(4)}</a>')
    return None

def priv_en(x): return re.sub(r'(estilo-privacidade/)#(?:es|de|fr|it|ja|zh)\b', r'\1#en', x)

def lang_do_arquivo(arq):
    p = arq.replace('\\', '/').split('/')
    return p[0] if p[0] in LANGS and p[0] != 'pt' and len(p) > 1 else 'pt'

def passo_linhas():
    n = 0
    for arq in sorted(glob.glob('*.html') + glob.glob('*/index.html') + glob.glob('*/*/index.html') + glob.glob('*/*/*/index.html')):
        if arq.replace('\\', '/').startswith(('estilo-moda-arial/', 'estilo-privacidade/')) or '/estilo-moda-arial/' in arq.replace('\\', '/'): continue
        s = ler(arq)
        if 'xodo' not in s: continue
        l = lang_do_arquivo(arq)
        linhas = s.split('\n'); novo = []; mudou = False
        for i, ln in enumerate(linhas):
            novo.append(ln)
            if 'xodo' not in ln: continue
            d = derivar_linha(ln.rstrip('\r'), l)
            if d is None: continue
            ind = re.match(r'\s*', ln).group(0)
            fim = '\r' if ln.endswith('\r') else ''
            proxima = linhas[i + 1] if i + 1 < len(linhas) else ''
            if SLUG in proxima or 'estilo-privacidade' in proxima: continue
            novo.append(ind + d + fim); mudou = True
        if mudou:
            gravar(arq, '\n'.join(novo)); n += 1
    print('linhas: páginas alteradas', n)

# ---------- 2) cartão, tabela e CSS da home de cada idioma ----------
def passo_home():
    for l in LANGS:
        p = pre(l) + 'index.html'; s = ler(p)
        if 'class="card estilo"' not in s:
            m = re.search(r'([ \t]*)<article class="card xodo".*?</article>(\r?\n)', s, flags=re.S)
            card = m.group(0)
            c = card.replace('class="card xodo" id="xodo"', 'class="card estilo" id="estilo"')
            c = re.sub(r' data-video="[^"]*"', '', c)
            c = re.sub(r'/media/xodo-topo\.jpg', f'/media/estilo-4-{l}.jpg', c)
            c = c.replace('src="/xodo.png"', 'src="/estilo.png"')
            c = re.sub(r'<a href="([^"]*)xodo/">Xodó</a>', lambda mm: f'<a href="{mm.group(1)}{SLUG}/">{nome(l)}</a>', c)
            c = re.sub(r'(<p class="card-tag">).*?(</p>)', lambda mm: mm.group(1) + T[l]['tag'] + mm.group(2), c, flags=re.S)
            c = re.sub(r'(<p class="card-num">).*?(</p>)', lambda mm: mm.group(1) + T[l]['num'] + mm.group(2), c, flags=re.S)
            c = c.replace('🥚', '👗')
            # lojas: dois "em breve", sem link
            fin = re.search(r'<span class="breve" role="img" aria-label="([^"]*)"', s).group(1)
            play_label = fin.replace('App Store', 'Google Play')
            br = lambda lab, ic: f'<span class="breve" role="img" aria-label="{lab}" title="{lab}"><svg><use href="#{ic}"/></svg></span>'
            c = re.sub(r'<span class="lojas">.*?</span></span>|<span class="lojas">.*?</a></span>', lambda mm: '<span class="lojas">' + br(fin, 'i-apple') + br(play_label, 'i-play') + '</span>', c, count=1, flags=re.S)
            s = s[:m.end()] + c + s[m.end():]
        if f'/{SLUG}/">{nome(l)}</a></td>' not in s:
            m = re.search(r'<tr><td><a href="[^"]*xodo/">Xodó</a></td>.*?</tr>', s, flags=re.S)
            row = m.group(0)
            r = re.sub(r'<a href="([^"]*)xodo/">Xodó</a>', lambda mm: f'<a href="{mm.group(1)}{SLUG}/">{nome(l)}</a>', row)
            r = re.sub(r'(<td class="pf">).*?(</td>)', lambda mm: mm.group(1) + T[l]['pf'] + mm.group(2), r, flags=re.S)
            r = priv_en(r.replace('xodo-privacidade', 'estilo-privacidade'))
            s = s[:m.end()] + r + s[m.end():]
        css = '.estilo { --c: #ff8fd2; --c-ink: #3a0a2c; --glow: rgba(255,120,200,.22); --gx: 72% }\n.estilo .screen img { width: 100%; height: 100%; object-fit: cover; display: block }'
        if '.estilo {' not in s:
            m = re.search(r'^\.xodo \{[^\n]*\n', s, flags=re.M)
            nl = '\r\n' if m.group(0).endswith('\r\n') else '\n'
            s = s[:m.end()] + css.replace('\n', nl) + nl + s[m.end():]
        gravar(p, s)
    print('home ok')

# ---------- 3) página própria ----------
def montar_pagina(l):
    base = ler(pre(l) + 'xodo/index.html'); t = T[l]; nome_l = nome(l)
    crlf = '\r\n' in base
    base = base.replace('\r\n', '\n')
    url = SITE + pre(l) + SLUG + '/'
    # head
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t["title"]}</title>', base, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + t['desc'].replace('"', '&quot;'), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t['title'], s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + t['ogd'], s, count=1)
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + SITE + 'media/estilo-og.jpg', s, count=1)
    s = re.sub(r'<meta name="apple-itunes-app"[^>]*>\n', '', s)
    h0 = s.index('<header class="nav"')
    s = s[:h0].replace('/xodo/', '/' + SLUG + '/') + s[h0:]
    # JSON-LD
    i = s.index('<script type="application/ld+json">'); j = s.index('</script>', i)
    d = json.loads(s[i + len('<script type="application/ld+json">'):j])
    for nodo in d['@graph']:
        tp = nodo.get('@type')
        if isinstance(tp, list) and 'MobileApplication' in tp:
            nodo.update({'image': SITE + 'estilo.png', 'screenshot': SITE + f'media/estilo-3-{l}.jpg', '@id': url + '#app',
                         'name': re.sub('&amp;', '&', nome_l), 'alternateName': re.sub('&amp;', '&', nome_loja(l)), 'description': re.sub('&amp;', '&', t['desc']),
                         'url': url, 'genre': t['genre'], 'inLanguage': t['lang']})
            nodo.pop('installUrl', None); nodo.pop('sameAs', None)
            nodo['offers'] = {'@type': 'Offer', 'price': '2.90', 'priceCurrency': 'BRL', 'availability': 'https://schema.org/PreOrder'}
        elif tp == 'BreadcrumbList':
            nodo['itemListElement'][1].update({'name': re.sub('&amp;', '&', nome_l), 'item': url})
        elif tp == 'FAQPage':
            nodo['mainEntity'] = [{'@type': 'Question', 'name': re.sub('&amp;', '&', q), 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('&amp;', '&', a)}} for q, a in t['faq']]
    s = s[:i] + '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=1) + '\n' + s[j:]
    # menu: tira o aria-current do Xodó e marca o Estilo
    s = s.replace('<a href="%s" aria-current="page">' % ('/' + pre(l) + 'xodo/'), '<a href="%s">' % ('/' + pre(l) + 'xodo/'))
    s = re.sub(r'(<a href="/' + re.escape(pre(l)) + SLUG + r'/")>', r'\1 aria-current="page">', s, count=1)
    # CSS da cor
    css = '.estilo { --c: #ff8fd2; --c-ink: #3a0a2c; --glow: rgba(255,120,200,.22); --gx: 72% }\n.estilo .screen img { width: 100%; height: 100%; object-fit: cover; display: block }'
    m = re.search(r'^\.xodo \{[^\n]*\n', s, flags=re.M)
    s = s[:m.end()] + css + '\n' + s[m.end():]
    # corpo
    a = s.index('<main id="topo">'); b = s.index('  <!-- ================= REDES')
    corpo = s[a:b]
    crumbs = re.search(r'  <nav class="crumbs".*?</nav>\n', corpo, flags=re.S).group(0)
    crumbs = crumbs.replace('>Xodó<', '>' + nome_l + '<')
    eyebrow = re.search(r'<p class="eyebrow">(.*?)</p>', corpo).group(1)
    chips = re.search(r'(<span class="price">.*?</span><span class="price free">.*?</span>)', corpo).group(1)
    chips = chips.replace('🥚', '👗')
    chips = re.sub(r'(<span class="price">)[^<]*?(?:·|:)\s*(.*?)(</span>)', lambda m: m.group(1) + '👗 ' + m.group(2).replace('👗', '').strip() + m.group(3), chips, count=1)
    others = re.search(r'  <section class="block">\n    <div class="wrap">\n      <h2>[^\n]*\n[^\n]*\n      <div class="others">.*?</section>\n', corpo, flags=re.S).group(0)
    # no Estilo: sai a linha do próprio jogo e entra a do Xodó
    turma = ler(pre(l) + 'turma/index.html')
    xodo_ln = [x for x in turma.split('\n') if re.match(r'^\s*<a href="[^"]*xodo/"><img src="/xodo\.png" alt="" width="72"', x)][0].strip('\r')
    ol = others.split('\n'); ol = [x for x in ol if SLUG + '/' not in x]
    k = max(i for i, x in enumerate(ol) if x.strip().startswith('<a href=')) if any(x.strip().startswith('<a href=') for x in ol) else None
    pos = [i for i, x in enumerate(ol) if 'esconde-esconde/' in x and x.strip().startswith('<a')][0]
    ol.insert(pos, '        ' + xodo_ln)
    others = '\n'.join(ol)
    wait = re.search(r'<span class="store outline wait">.*?</span></span>', ler(pre(l) + 'financas/index.html'), flags=re.S).group(0)
    wait_play = wait.replace('i-apple', 'i-play').replace('App Store', 'Google Play')
    feats = ''.join(f'\n          <li><i>{e}</i><span><b>{b_}</b>{r_}</span></li>' for e, b_, r_ in t['feats'])
    shots = ''.join(f'\n      <figure><img src="/media/estilo-{n}-{l}.jpg" alt="{al}" loading="lazy"><figcaption>{cp}</figcaption></figure>' for n, al, cp in zip(SH, t['alts'], t['shots']))
    cards = ''.join(f'\n        <article class="reveal"><div class="em">{e}</div><h3>{h}</h3><p>{p}</p></article>' for e, h, p in t['cards'])
    faq = ''.join(f'\n        <details><summary>{q}</summary><p>{a_}</p></details>' for q, a_ in t['faq'])
    novo = f'''<main id="topo">
{crumbs}
  <section class="game solo estilo" id="estilo">
    <div class="wrap">
      <div class="info">
        <div class="head">
          <img src="/estilo.png" alt="" width="84" height="84">
          <div><p class="eyebrow">{eyebrow}</p><h1>{nome_l}</h1></div>
        </div>
        <p class="tag">{t["tag"]}</p>
        {chips}
        <ul class="feats">{feats}
        </ul>
        <div class="soon">
          <p>{t["soon"]}</p>
        </div>
        <div class="stores">
          {wait}
          {wait_play}
        </div>
      </div>
      <div class="player">
        <div class="phone"><div class="screen">
          <img src="/media/estilo-3-{l}.jpg" alt="{t["alts"][1]}" width="540" height="1170">
        </div></div>
      </div>
    </div>
    <div class="wrap shots">{shots}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{t["como"]}</h2>
      <p class="sub">{t["como_sub"]}</p>
      <div class="cards">{cards}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{t["faq_h"]}</h2>
      <p class="sub">{t["faq_sub"]}</p>
      <div class="faq">{faq}
      </div>
    </div>
  </section>

{others}
'''
    s = s[:a] + novo + s[b:]
    # scripts do player de vídeos do Xodó não se aplicam: o resto da página é igual
    if crlf: s = s.replace('\n', '\r\n')
    gravar(pre(l) + SLUG + '/index.html', s)

# ---------- 4) sitemap e llms.txt ----------
def passo_sitemap():
    s = ler('sitemap.xml'); crlf = '\r\n' in s
    if SLUG in s: print('sitemap: já tem'); return
    nl = '\r\n' if crlf else '\n'
    linhas = s.split(nl); novo = []
    for ln in linhas:
        novo.append(ln)
        m = re.search(r'<loc>https://arialgamer\.com\.br/((?:[a-z]{2}/)?)xodo/</loc>', ln)
        if m:
            l = m.group(1)[:2] if m.group(1) else 'pt'
            pr = '0.9' if l == 'pt' else '0.8'
            novo.append(f'  <url><loc>{SITE}{m.group(1)}{SLUG}/</loc><lastmod>2026-12-21</lastmod><priority>{pr}</priority></url>')
        if 'xodo-privacidade/</loc>' in ln:
            novo.append(f'  <url><loc>{SITE}estilo-privacidade/</loc><lastmod>2026-12-21</lastmod><priority>0.2</priority></url>')
    gravar('sitemap.xml', nl.join(novo))
    t = ler('llms.txt')
    if SLUG not in t:
        ln = f'- [Estilo e Moda Arial]({SITE}en/{SLUG}/): fashion, makeup and runway game for kids aged 3 to 10, with the score spoken by three judges. No ads. Coming soon to iPhone and Android.'
        t = re.sub(r'(- \[Xodó\][^\n]*\n)', lambda m: m.group(1) + ln + '\n', t, count=1)
        gravar('llms.txt', t)
    print('sitemap/llms ok')

if __name__ == '__main__':
    passo_linhas()
    passo_home()
    for l in LANGS: montar_pagina(l)
    passo_sitemap()
