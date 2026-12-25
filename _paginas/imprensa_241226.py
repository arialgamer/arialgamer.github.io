# 24/12/2026: página de imprensa nos 8 idiomas em dia com o estúdio.
# 25/12/2026: o Estilo saiu no Google Play. Depois deste, rode _paginas/estilo_google_play_251226.py.
# - entram Golaço Total, Turma Arial (nos jogos, como na home) e Estilo e Moda Arial ("em breve");
# - Deicida e Golaço Total aparecem como já lançados no iPhone e no Android;
# - legendas das fotos novas do Deicida (1.3.0) e telas dos três nomes novos na galeria;
# - galeria com duas fotos por linha também no celular de 360 px (era uma, com a página de 43 mil px);
# - sitemap e ZIP do kit refeitos a partir de press/img.
# A página de imprensa é editada direto: _paginas/imprensa.py e _paginas/press.py estão desatualizados, não rodar.
# Quando o Estilo sair nas lojas: trocar o "em breve" pelos botões das lojas aqui e rodar de novo.
# Uso: python3 _paginas/imprensa_241226.py   (pode rodar de novo: o resultado é o mesmo)
import os, re, sys, zipfile

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLACO, TURMA, ESTILO = 'Golaço Total', 'Turma Arial', 'Estilo e Moda Arial'
NOMES = ['Deicida', GOLACO, 'Rota Estelar', 'Vôlei Total', 'Gol de Placa', 'Xodó', 'Esconde-Esconde', 'Gelada']
JOGOS = ', '.join(NOMES)
JOGOS_CJK = '、'.join(NOMES)

T = {
 'pt': dict(
  pagina='imprensa', pre='/',
  desc=f'Kit de imprensa da Arial Gamer, estúdio indie de jogos e apps para celular do Brasil: informações, logos, ícones, telas, vídeos e contato. {JOGOS}, {TURMA}, Acervo, Finanças e, em breve, {ESTILO}.',
  lead='A Arial Gamer é um estúdio independente de jogos para celular, do Brasil. Fazemos jogos curtos e alegres para jogar em família e com os amigos: Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde e Gelada, além da Turma Arial, o app grátis para curtir com a turma. Todos os jogos são sem anúncios, sem cadastro, não coletam dados e estão em 8 idiomas. Em 2026 também lançamos o Acervo, um app para catalogar e avaliar coleções, e o Finanças, um app para controlar os gastos falando. Novidades: Deicida, um hack and slash cinematográfico contra os deuses de 11 mitologias, e Golaço Total, futsal 5 contra 5 na quadra e na areia, os dois já no iPhone e no Android. Em breve nas lojas: Estilo e Moda Arial, um jogo de moda para crianças de 3 a 10 anos.',
  jogos='8, todos já lançados no iPhone e no Android, mais a Turma Arial, grátis',
  breve=('Em breve', f'{ESTILO} (iPhone e Android)'),
  golaco=('Futsal 5 contra 5 · Já no iPhone e no Android', 'Esporte, futsal, arcade',
   'Futsal na quadra e futebol de areia, 5 contra 5, com controle de verdade: você comanda o time inteiro e quem recebe o passe vira o seu jogador. Passe, chute carregado, drible e carrinho, faltas acumuladas, tiro livre sem barreira e goleiro que repõe com a mão. Torneio com 16 seleções, prorrogação com gol de ouro e pênaltis, 2 jogadores no mesmo celular, narração, torcida e replay dos gols. Versão infantil, com bonecos, e versão adulta, com atletas realistas. Jogo pago e completo, sem anúncios e sem compras no app. Já na App Store para iPhone e iPad e no Google Play.'),
  turma=('App grátis para a turma · Já no iPhone e no Android', 'Entretenimento, família',
   'O app grátis da Arial Gamer para curtir com a turma: sorteie times equilibrados pelo nível de cada um, marque o placar e a artilharia e jogue uma provinha rápida dos nossos jogos. São 8 espaços: Pelada, Vôlei, Mitologia, Espaço, Festa (cartas e brinde sem álcool), Esconde, Xodó e Coleção, com medalhas e um desafio novo todo dia. Grátis, sem anúncios, sem compras no app, sem cadastro e sem coleta de dados. Já na App Store para iPhone e iPad e no Google Play.'),
  estilo=('Moda para crianças · Em breve no iPhone e no Android', 'iPhone, Android (em breve)', 'Infantil, moda, criatividade',
   'Um jogo de moda para crianças de 3 a 10 anos: crie o modelo, escolha a ocasião, monte o look com roupas, acessórios e maquiagem e desfile. Três jurados dão a nota em voz alta, chamando a criança pelo nome. São 50 ocasiões, mais de 250 peças e maquiagens, 12 tons de pele, 27 penteados, três corpos e cadeira de rodas, para todo mundo se ver no jogo. Tem desafio do dia, selos, álbum de looks e modo calmo. Jogo pago e completo, sem anúncios, sem compras no app, sem internet e sem coleta de dados. Em breve na App Store para iPhone e iPad e no Google Play.'),
  icone={TURMA: 'Ícone da Turma Arial'},
  deicida=('o herói diante de Sobek, o deus crocodilo', 'combate na fase 1, às margens do Nilo', 'a luta contra Sobek, no fim da fase 1'),
  quadra='futsal na quadra, Brasil x Argentina', areia='futebol de areia na versão adulta',
  casa='os 8 espaços e o desafio do dia', times='sorteio de times equilibrados', penalti='pênalti do dia',
  ocasiao='escolha a ocasião', vestir='vista o modelo', maquiagem='zoom no rosto para a maquiagem', desfile='desfile e nota dos jurados'),

 'en': dict(
  pagina='press', pre='/en/',
  desc=f'Press kit for Arial Gamer, an indie mobile game and app studio from Brazil: facts, logos, icons, screenshots, gameplay videos and contact. {JOGOS}, {TURMA}, Acervo, Finanças and, coming soon, {ESTILO}.',
  og=f'Logos, screenshots, videos and facts about our games and apps: {JOGOS}, {TURMA}, Acervo, Finanças and, coming soon, {ESTILO}.',
  lead='Arial Gamer is an independent mobile game studio from Brazil. We make short, joyful games for phones that families and friends can play together: Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde and Gelada, plus Turma Arial, our free app to enjoy with your crew. All games are ad-free, need no sign-up, collect no data and are available in 8 languages. In 2026 we also launched Acervo, an app to catalog and value collections, and Finanças, an app to track your spending by voice. New: Deicida, a cinematic hack and slash against the gods of 11 mythologies, and Golaço Total, 5-a-side futsal on the court and on the sand, both out now on iPhone and Android. Coming soon to the stores: Estilo e Moda Arial, a fashion game for kids aged 3 to 10.',
  jogos='8, all out now on iPhone and Android, plus the free Turma Arial app',
  breve=('Coming soon', f'{ESTILO} (iPhone and Android)'),
  golaco=('5-a-side futsal · Out now on iPhone and Android', 'Sports, futsal, arcade',
   'Futsal on the court and beach soccer, 5-a-side, with real control: you run the whole team, and whoever gets the pass becomes your player. Pass, charged shot, dribble and slide tackle, accumulated fouls, free kicks without a wall and a keeper who throws the ball back in. A tournament with 16 national teams, golden-goal extra time and penalty shootouts, 2 players on the same phone, commentary, a cheering crowd and goal replays. A kids’ version with toy-like players and a grown-up version with realistic athletes. Paid download, the full game, with no ads and no in-app purchases. Out now on the App Store for iPhone and iPad and on Google Play for Android.'),
  turma=('Free app for your crew · Out now on iPhone and Android', 'Entertainment, family',
   'Arial Gamer’s free app to enjoy with your crew: draw balanced teams by each player’s level, keep the score and the top scorers, and play a quick taste of our games. It has 8 spaces: Pickup soccer, Volleyball, Mythology, Space, Party (cards and an alcohol-free toast), Hide &amp; seek, Xodó and Collection, with medals and a new challenge every day. Free, with no ads, no in-app purchases, no sign-up and no data collection. Out now on the App Store for iPhone and iPad and on Google Play for Android.'),
  estilo=('Fashion game for kids · Coming soon to iPhone and Android', 'iPhone, Android (coming soon)', 'Kids, fashion, creativity',
   'A fashion game for kids aged 3 to 10: create your model, pick the occasion, build the look with clothes, accessories and makeup and walk the runway. Three judges say the score out loud, calling the child by name. It has 50 occasions, more than 250 pieces and makeup looks, 12 skin tones, 27 hairstyles, three body types and a wheelchair, so everyone sees themselves in the game. There is a daily challenge, badges, a look album and a calm mode. Paid download, the full game, with no ads, no in-app purchases, no internet and no data collection. Coming soon to the App Store for iPhone and iPad and to Google Play for Android.'),
  icone={},
  deicida=('the hero facing Sobek, the crocodile god', 'combat in level 1, on the banks of the Nile', 'the fight against Sobek, at the end of level 1'),
  quadra='futsal on the court, Brazil vs Argentina', areia='beach soccer in the grown-up version',
  casa='the 8 spaces and the daily challenge', times='drawing balanced teams', penalti='penalty of the day',
  ocasiao='pick the occasion', vestir='dress the model', maquiagem='zoom on the face for makeup', desfile='runway and the judges’ score'),

 'es': dict(
  pagina='es/press', pre='/es/',
  desc=f'Kit de prensa de Arial Gamer, estudio indie de juegos y apps para móviles de Brasil: datos, logos, iconos, capturas, vídeos y contacto. {JOGOS}, {TURMA}, Acervo, Finanças y, muy pronto, {ESTILO}.',
  lead='Arial Gamer es un estudio independiente de juegos para móviles de Brasil. Hacemos juegos cortos y alegres para jugar en familia y con amigos: Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde y Gelada, además de Turma Arial, la app gratis para disfrutar con tu grupo. Todos los juegos son sin anuncios, sin registro, no recogen datos y están en 8 idiomas. En 2026 también lanzamos Acervo, una app para catalogar y valorar colecciones, y Finanças, una app para controlar los gastos hablando. Novedades: Deicida, un hack and slash cinematográfico contra los dioses de 11 mitologías, y Golaço Total, fútbol sala 5 contra 5 en pista y en la arena, los dos ya en iPhone y Android. Muy pronto en las tiendas: Estilo e Moda Arial, un juego de moda para niños de 3 a 10 años.',
  jogos='8, todos ya disponibles en iPhone y Android, más Turma Arial, gratis',
  breve=('Muy pronto', f'{ESTILO} (iPhone y Android)'),
  golaco=('Fútbol sala 5 contra 5 · Ya en iPhone y Android', 'Deportes, fútbol sala, arcade',
   'Fútbol sala en pista y fútbol playa, 5 contra 5, con control de verdad: manejas a todo el equipo y quien recibe el pase pasa a ser tu jugador. Pase, tiro cargado, regate y barrida, faltas acumuladas, tiro libre sin barrera y portero que saca con la mano. Torneo con 16 selecciones, prórroga con gol de oro y penaltis, 2 jugadores en el mismo móvil, narración, afición y repetición de los goles. Versión infantil con muñecos y versión adulta con atletas realistas. Juego de pago y completo, sin anuncios ni compras en la app. Ya en la App Store para iPhone y iPad y en Google Play.'),
  turma=('App gratis para tu grupo · Ya en iPhone y Android', 'Entretenimiento, familia',
   'La app gratis de Arial Gamer para disfrutar con tu grupo: sortea equipos equilibrados según el nivel de cada uno, lleva el marcador y los goleadores, y juega una probadita de nuestros juegos. Tiene 8 espacios: Fútbol, Vóley, Mitología, Espacio, Fiesta (cartas y brindis sin alcohol), Escondite, Xodó y Colección, con medallas y un reto nuevo cada día. Gratis, sin anuncios, sin compras en la app, sin registro y sin recopilar datos. Ya en la App Store para iPhone y iPad y en Google Play.'),
  estilo=('Moda para niños · Muy pronto en iPhone y Android', 'iPhone, Android (muy pronto)', 'Infantil, moda, creatividad',
   'Un juego de moda para niños de 3 a 10 años: crea tu modelo, elige la ocasión, arma el look con ropa, accesorios y maquillaje y desfila. Tres jurados dicen la nota en voz alta, llamando al niño por su nombre. Tiene 50 ocasiones, más de 250 prendas y maquillajes, 12 tonos de piel, 27 peinados, tres cuerpos y silla de ruedas, para que todos se vean en el juego. Hay reto del día, insignias, álbum de looks y modo tranquilo. Juego de pago y completo, sin anuncios, sin compras en la app, sin internet y sin recopilar datos. Muy pronto en la App Store para iPhone y iPad y en Google Play.'),
  icone={},
  deicida=('el héroe frente a Sobek, el dios cocodrilo', 'combate en la fase 1, a orillas del Nilo', 'la lucha contra Sobek, al final de la fase 1'),
  quadra='fútbol sala en pista, Brasil contra Argentina', areia='fútbol playa en la versión adulta',
  casa='los 8 espacios y el reto del día', times='sorteo de equipos equilibrados', penalti='el penalti del día',
  ocasiao='elige la ocasión', vestir='viste al modelo', maquiagem='zoom en la cara para el maquillaje', desfile='desfile y nota del jurado'),

 'de': dict(
  pagina='de/press', pre='/de/',
  desc=f'Pressekit von Arial Gamer, einem Indie-Studio für Handyspiele und Apps aus Brasilien: Fakten, Logos, Icons, Screenshots, Videos und Kontakt. {JOGOS}, {TURMA}, Acervo, Finanças und demnächst {ESTILO}.',
  lead='Arial Gamer ist ein unabhängiges Studio für Handyspiele aus Brasilien. Wir machen kurze, fröhliche Spiele, die Familien und Freunde zusammen spielen können: Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde und Gelada, dazu Turma Arial, die kostenlose App für deine Clique. Alle Spiele sind werbefrei, brauchen kein Konto, sammeln keine Daten und gibt es in 8 Sprachen. 2026 haben wir außerdem Acervo veröffentlicht, eine App, um Sammlungen zu katalogisieren und zu bewerten, und Finanças, eine App, um Ausgaben per Sprache zu erfassen. Neu: Deicida, ein filmreifes Hack and Slash gegen die Götter von 11 Mythologien, und Golaço Total, Futsal 5 gegen 5 in der Halle und im Sand, beide jetzt für iPhone und Android. Demnächst in den Stores: Estilo e Moda Arial, ein Modespiel für Kinder von 3 bis 10 Jahren.',
  jogos='8, alle erschienen für iPhone und Android, dazu die kostenlose App Turma Arial',
  breve=('Demnächst', f'{ESTILO} (iPhone und Android)'),
  golaco=('Futsal 5 gegen 5 · Jetzt für iPhone und Android', 'Sport, Futsal, Arcade',
   'Futsal in der Halle und Beachsoccer, 5 gegen 5, mit echter Steuerung: Du lenkst das ganze Team, und wer den Pass bekommt, wird dein Spieler. Pass, aufgeladener Schuss, Dribbling und Grätsche, kumulierte Fouls, Freistoß ohne Mauer und ein Torwart, der den Ball mit der Hand abwirft. Turnier mit 16 Nationalteams, Verlängerung mit Golden Goal und Elfmeterschießen, 2 Spieler auf demselben Handy, Kommentar, Fans und Torwiederholungen. Kinderversion mit Spielfiguren und Erwachsenenversion mit realistischen Athleten. Kostenpflichtig und vollständig, ohne Werbung und ohne In-App-Käufe. Jetzt im App Store für iPhone und iPad und bei Google Play.'),
  turma=('Kostenlose App für deine Clique · Jetzt für iPhone und Android', 'Unterhaltung, Familie',
   'Die kostenlose App von Arial Gamer für deine Clique: Lose ausgeglichene Teams nach Spielstärke aus, führe Spielstand und Torschützen und spiel eine Kostprobe unserer Spiele. Es gibt 8 Bereiche: Bolzplatz, Volleyball, Mythologie, Weltall, Party (Karten und alkoholfreies Anstoßen), Verstecken, Xodó und Sammlung, dazu Medaillen und jeden Tag eine neue Herausforderung. Kostenlos, ohne Werbung, ohne In-App-Käufe, ohne Anmeldung und ohne Datenerfassung. Jetzt im App Store für iPhone und iPad und bei Google Play.'),
  estilo=('Modespiel für Kinder · Bald für iPhone und Android', 'iPhone, Android (bald)', 'Kinder, Mode, Kreativität',
   'Ein Modespiel für Kinder von 3 bis 10 Jahren: Model erstellen, Gelegenheit wählen, den Look mit Kleidung, Accessoires und Make-up zusammenstellen und über den Laufsteg gehen. Drei Juroren sagen die Note laut an und nennen das Kind beim Namen. Es gibt 50 Gelegenheiten, mehr als 250 Teile und Make-ups, 12 Hauttöne, 27 Frisuren, drei Körperformen und einen Rollstuhl, damit sich jeder im Spiel wiederfindet. Dazu eine Tagesaufgabe, Abzeichen, ein Look-Album und ein ruhiger Modus. Kostenpflichtig und vollständig, ohne Werbung, ohne In-App-Käufe, ohne Internet und ohne Datenerfassung. Bald im App Store für iPhone und iPad und bei Google Play.'),
  icone={},
  deicida=('der Held vor Sobek, dem Krokodilgott', 'Kampf in Level 1, am Ufer des Nils', 'der Kampf gegen Sobek am Ende von Level 1'),
  quadra='Futsal in der Halle, Brasilien gegen Argentinien', areia='Beachsoccer in der Erwachsenenversion',
  casa='die 8 Bereiche und die Tages-Challenge', times='ausgeglichene Teams auslosen', penalti='der Elfmeter des Tages',
  ocasiao='Gelegenheit wählen', vestir='das Model anziehen', maquiagem='Zoom aufs Gesicht fürs Make-up', desfile='Laufsteg und Note der Jury'),

 'fr': dict(
  pagina='fr/press', pre='/fr/',
  desc=f'Kit presse d’Arial Gamer, studio indépendant de jeux et d’apps mobiles du Brésil : infos, logos, icônes, captures, vidéos et contact. {JOGOS}, {TURMA}, Acervo, Finanças et, bientôt, {ESTILO}.',
  lead='Arial Gamer est un studio indépendant de jeux mobiles basé au Brésil. Nous créons des jeux courts et joyeux, à jouer en famille et entre amis : Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde et Gelada, sans oublier Turma Arial, l’app gratuite à partager entre amis. Tous nos jeux sont sans publicité, sans inscription, ne collectent aucune donnée et sont disponibles en 8 langues. En 2026, nous avons aussi lancé Acervo, une app pour cataloguer et estimer des collections, et Finanças, une app pour suivre ses dépenses à la voix. Nouveautés : Deicida, un hack and slash cinématographique contre les dieux de 11 mythologies, et Golaço Total, du futsal à 5 contre 5 en salle et sur le sable, tous deux disponibles sur iPhone et Android. Bientôt disponible : Estilo e Moda Arial, un jeu de mode pour les enfants de 3 à 10 ans.',
  jogos='8, tous disponibles sur iPhone et Android, plus l’app gratuite Turma Arial',
  breve=('Bientôt', f'{ESTILO} (iPhone et Android)'),
  golaco=('Futsal à 5 contre 5 · Disponible sur iPhone et Android', 'Sport, futsal, arcade',
   'Du futsal en salle et du beach soccer, à 5 contre 5, avec un vrai contrôle : tu diriges toute l’équipe, et celui qui reçoit la passe devient ton joueur. Passe, tir chargé, dribble et tacle glissé, fautes cumulées, coup franc sans mur et gardien qui relance à la main. Un tournoi avec 16 sélections, une prolongation avec but en or et des tirs au but, 2 joueurs sur le même téléphone, des commentaires, un public et les ralentis des buts. Une version enfants avec des figurines et une version adulte avec des athlètes réalistes. Jeu payant et complet, sans publicité ni achats intégrés. Disponible sur l’App Store pour iPhone et iPad et sur Google Play.'),
  turma=('App gratuite entre amis · Disponible sur iPhone et Android', 'Divertissement, famille',
   'L’app gratuite d’Arial Gamer à partager entre amis : tire au sort des équipes équilibrées selon le niveau de chacun, note le score et les buteurs, et joue un avant-goût de nos jeux. Elle a 8 espaces : Foot entre amis, Volley, Mythologie, Espace, Fête (cartes et toast sans alcool), Cache-cache, Xodó et Collection, avec des médailles et un nouveau défi chaque jour. Gratuite, sans publicité, sans achats intégrés, sans inscription et sans collecte de données. Disponible sur l’App Store pour iPhone et iPad et sur Google Play.'),
  estilo=('Jeu de mode pour enfants · Bientôt sur iPhone et Android', 'iPhone, Android (bientôt)', 'Enfants, mode, créativité',
   'Un jeu de mode pour les enfants de 3 à 10 ans : crée ton mannequin, choisis l’occasion, compose le look avec vêtements, accessoires et maquillage et défile. Trois jurés annoncent la note à voix haute, en appelant l’enfant par son prénom. Il y a 50 occasions, plus de 250 pièces et maquillages, 12 teints de peau, 27 coiffures, trois corps et un fauteuil roulant, pour que chacun s’y retrouve. Avec un défi du jour, des badges, un album de looks et un mode calme. Jeu payant et complet, sans publicité, sans achats intégrés, sans internet et sans collecte de données. Bientôt sur l’App Store pour iPhone et iPad et sur Google Play.'),
  icone={},
  deicida=('le héros face à Sobek, le dieu crocodile', 'combat au niveau 1, au bord du Nil', 'le combat contre Sobek, à la fin du niveau 1'),
  quadra='futsal en salle, Brésil contre Argentine', areia='beach soccer dans la version adulte',
  casa='les 8 espaces et le défi du jour', times='tirage d’équipes équilibrées', penalti='le penalty du jour',
  ocasiao='choisis l’occasion', vestir='habille le mannequin', maquiagem='zoom sur le visage pour le maquillage', desfile='défilé et note du jury'),

 'it': dict(
  pagina='it/press', pre='/it/',
  desc=f'Kit stampa di Arial Gamer, studio indie brasiliano di giochi e app per smartphone: dati, loghi, icone, screenshot, video e contatti. {JOGOS}, {TURMA}, Acervo, Finanças e, presto, {ESTILO}.',
  lead='Arial Gamer è uno studio indipendente di giochi per smartphone dal Brasile. Creiamo giochi brevi e allegri da giocare in famiglia e con gli amici: Deicida, Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde e Gelada, oltre a Turma Arial, l’app gratuita da usare con gli amici. Tutti i giochi sono senza pubblicità, senza registrazione, non raccolgono dati e sono disponibili in 8 lingue. Nel 2026 abbiamo lanciato anche Acervo, un’app per catalogare e valutare le collezioni, e Finanças, un’app per tenere traccia delle spese a voce. Novità: Deicida, un hack and slash cinematografico contro gli dèi di 11 mitologie, e Golaço Total, calcio a 5 al chiuso e sulla sabbia, entrambi già su iPhone e Android. Presto negli store: Estilo e Moda Arial, un gioco di moda per bambini da 3 a 10 anni.',
  jogos='8, tutti già usciti su iPhone e Android, più l’app gratuita Turma Arial',
  breve=('In arrivo', f'{ESTILO} (iPhone e Android)'),
  golaco=('Calcio a 5 · Già su iPhone e Android', 'Sport, calcio a 5, arcade',
   'Futsal al chiuso e beach soccer, 5 contro 5, con controllo vero: guidi tutta la squadra, e chi riceve il passaggio diventa il tuo giocatore. Passaggio, tiro caricato, dribbling e scivolata, falli cumulativi, punizione senza barriera e portiere che rilancia con le mani. Torneo con 16 nazionali, supplementari con golden goal e rigori, 2 giocatori sullo stesso telefono, telecronaca, tifo e replay dei gol. Versione per bambini con pupazzetti e versione adulta con atleti realistici. Gioco a pagamento e completo, senza pubblicità né acquisti in-app. Già sull’App Store per iPhone e iPad e su Google Play.'),
  turma=('App gratuita per gli amici · Già su iPhone e Android', 'Intrattenimento, famiglia',
   'L’app gratuita di Arial Gamer da usare con gli amici: sorteggia squadre equilibrate in base al livello di ognuno, segna punteggio e marcatori e gioca un assaggio dei nostri giochi. Ha 8 spazi: Calcetto, Pallavolo, Mitologia, Spazio, Festa (carte e brindisi analcolico), Nascondino, Xodó e Collezione, con medaglie e una sfida nuova ogni giorno. Gratis, senza pubblicità, senza acquisti in-app, senza registrazione e senza raccolta di dati. Già sull’App Store per iPhone e iPad e su Google Play.'),
  estilo=('Gioco di moda per bambini · Presto su iPhone e Android', 'iPhone, Android (presto)', 'Bambini, moda, creatività',
   'Un gioco di moda per bambini da 3 a 10 anni: crea il tuo modello, scegli l’occasione, componi il look con vestiti, accessori e trucco e sfila. Tre giurati dicono il voto ad alta voce, chiamando il bambino per nome. Ha 50 occasioni, più di 250 capi e trucchi, 12 colori della pelle, 27 acconciature, tre corpi e la sedia a rotelle, così ognuno si ritrova nel gioco. Ci sono la sfida del giorno, i distintivi, l’album dei look e la modalità calma. Gioco a pagamento e completo, senza pubblicità, senza acquisti in-app, senza internet e senza raccolta di dati. Presto sull’App Store per iPhone e iPad e su Google Play.'),
  icone={},
  deicida=('l’eroe davanti a Sobek, il dio coccodrillo', 'combattimento nel livello 1, sulle rive del Nilo', 'lo scontro con Sobek, alla fine del livello 1'),
  quadra='calcio a 5 al chiuso, Brasile contro Argentina', areia='beach soccer nella versione adulta',
  casa='gli 8 spazi e la sfida del giorno', times='sorteggio di squadre equilibrate', penalti='il rigore del giorno',
  ocasiao='scegli l’occasione', vestir='vesti il modello', maquiagem='zoom sul viso per il trucco', desfile='sfilata e voto della giuria'),

 'ja': dict(
  pagina='ja/press', pre='/ja/',
  desc=f'ブラジルのインディーモバイルゲーム・アプリスタジオ Arial Gamer のプレスキット：概要、ロゴ、アイコン、スクリーンショット、動画、連絡先。{JOGOS_CJK}、{TURMA}、Acervo、Finanças、近日公開の {ESTILO}。',
  lead='Arial Gamer はブラジルのインディーモバイルゲームスタジオです。家族や友だちと一緒に遊べる、短くて楽しいスマホゲームを作っています：Deicida、Golaço Total、Rota Estelar、Vôlei Total、Gol de Placa、Xodó、Esconde-Esconde、Gelada。仲間と楽しむ無料アプリ Turma Arial もあります。すべてのゲームは広告なし、登録不要、データ収集なしで、8か国語に対応しています。2026年にはコレクションを記録して評価するアプリ Acervo と、話すだけで支出を記録できるアプリ Finanças もリリースしました。新作：11の神話の神々に挑むシネマティックなハックアンドスラッシュ Deicida と、コートとビーチで遊べる5対5のフットサル Golaço Total。どちらも iPhone と Android で配信中です。近日公開：3〜10歳向けのファッションゲーム Estilo e Moda Arial。',
  jogos='8作品、すべて配信中（iPhone と Android）。無料アプリ Turma Arial も',
  breve=('近日公開', f'{ESTILO}（iPhone と Android）'),
  golaco=('5対5のフットサル · iPhone と Android で配信中', 'スポーツ、フットサル、アーケード',
   'コートのフットサルと砂浜のビーチサッカーを、5対5で本格操作。チーム全体を操作し、パスを受けた選手があなたの選手になります。パス、ためシュート、ドリブル、スライディングに加え、累積ファウル、壁なしのフリーキック、手でボールを投げるゴールキーパーも再現。16の代表チームのトーナメント、ゴールデンゴールの延長戦とPK戦、1台のスマホで2人プレイ、実況、観客、ゴールのリプレイ。人形のようなキッズ版と、リアルな選手の大人向け版があります。買い切りの完全版で、広告もアプリ内課金もありません。iPhone・iPad 向け App Store と Google Play で配信中。'),
  turma=('仲間と楽しむ無料アプリ · iPhone と Android で配信中', 'エンターテインメント、ファミリー',
   '仲間と楽しむ Arial Gamer の無料アプリ。実力に合わせてバランスよくチーム分けし、スコアと得点王を記録し、私たちのゲームの「おためし」も遊べます。サッカー、バレー、神話、宇宙、パーティー（カードとノンアルコールの乾杯）、かくれんぼ、Xodó、コレクションの8つのスペースがあり、メダルと毎日の新しいチャレンジも。無料で、広告、アプリ内課金、登録、データ収集はありません。iPhone・iPad 向け App Store と Google Play で配信中。'),
  estilo=('子ども向けファッションゲーム · iPhone と Android で近日公開', 'iPhone、Android（近日公開）', 'キッズ、ファッション、クリエイティブ',
   '3〜10歳向けのファッションゲーム。モデルを作り、場面を選び、服・アクセサリー・メイクでコーデして、ショーに登場。3人の審査員が、子どもの名前を呼びながら点数を声で伝えます。50の場面、250以上のアイテムとメイク、12の肌色、27のヘアスタイル、3つの体型、車いすがあり、だれもがゲームの中で自分に出会えます。毎日のチャレンジ、バッジ、コーデのアルバム、落ち着きモードも。買い切りの完全版で、広告、アプリ内課金、通信、データ収集はありません。iPhone・iPad 向け App Store と Google Play で近日公開。'),
  icone={},
  deicida=('ワニの神セベクに立ち向かう主人公', 'ステージ1、ナイル河畔での戦い', 'ステージ1の最後、セベクとの戦い'),
  quadra='コートのフットサル、ブラジル対アルゼンチン', areia='大人向け版のビーチサッカー',
  casa='8つのスペースと今日のチャレンジ', times='バランスのよいチーム分け', penalti='今日のPK',
  ocasiao='場面を選ぶ', vestir='モデルに着せる', maquiagem='メイクは顔をズーム', desfile='ショーと審査員の点数'),

 'zh': dict(
  pagina='zh/press', pre='/zh/',
  desc=f'Arial Gamer 媒体资料包。Arial Gamer 是来自巴西的独立手机游戏与应用工作室：资料、标志、图标、截图、视频和联系方式。{JOGOS_CJK}、{TURMA}、Acervo、Finanças，以及即将推出的 {ESTILO}。',
  lead='Arial Gamer 是一家来自巴西的独立手机游戏工作室。我们制作简短、欢乐、适合家人和朋友一起玩的手机游戏：Deicida、Golaço Total、Rota Estelar、Vôlei Total、Gol de Placa、Xodó、Esconde-Esconde 和 Gelada，还有和朋友一起玩的免费应用 Turma Arial。所有游戏都没有广告，无需注册，不收集任何数据，并支持 8 种语言。2026 年我们还推出了 Acervo，一款用来整理和估价收藏品的应用，以及 Finanças，一款说一句就能记账的应用。新作：Deicida，一款对抗 11 个神话众神的电影级砍杀动作游戏；以及 Golaço Total，室内和沙滩上的 5 人制足球。两款均已在 iPhone 和 Android 上线。即将推出：Estilo e Moda Arial，一款适合 3 至 10 岁儿童的时装游戏。',
  jogos='8 款，均已上线（iPhone 和 Android），另有免费应用 Turma Arial',
  breve=('即将推出', f'{ESTILO}（iPhone 和 Android）'),
  golaco=('五人制足球 · 已在 iPhone 和 Android 上线', '体育、五人制足球、街机',
   '室内五人制足球和沙滩足球，真正的操控手感：你指挥整支球队，接到传球的球员就由你控制。传球、蓄力射门、盘带和铲球，累计犯规、无人墙任意球，守门员用手发球。16 支国家队的锦标赛、金球制加时赛和点球大战、同一部手机上的双人对战、解说、观众和进球回放。儿童版是可爱的小人，成人版是写实的运动员。付费完整版，没有广告，也没有应用内购买。已在 App Store（iPhone 和 iPad）及 Google Play 上线。'),
  turma=('和朋友一起玩的免费应用 · 已在 iPhone 和 Android 上线', '娱乐、家庭',
   'Arial Gamer 的免费应用，和朋友一起玩：按每个人的水平随机分出实力均衡的队伍，记录比分和射手榜，还能试玩我们的游戏。共有 8 个空间：足球、排球、神话、太空、派对（卡牌和无酒精干杯）、捉迷藏、Xodó 和收藏，还有奖章和每天的新挑战。免费，没有广告，没有应用内购买，无需注册，也不收集数据。已在 App Store（iPhone 和 iPad）及 Google Play 上线。'),
  estilo=('儿童时装游戏 · 即将登陆 iPhone 和 Android', 'iPhone、Android（即将推出）', '儿童、时装、创意',
   '适合 3 至 10 岁儿童的时装游戏：创建模特、选择场合，用衣服、配饰和化妆搭出造型并走秀。三位评委会叫着孩子的名字，大声说出分数。共有 50 个场合、250 多件单品和妆容、12 种肤色、27 种发型、3 种体型和轮椅，让每个人都能在游戏里看到自己。还有每日挑战、徽章、造型相册和平静模式。付费完整版，没有广告，没有应用内购买，无需联网，也不收集数据。即将登陆 App Store（iPhone 和 iPad）及 Google Play。'),
  icone={},
  deicida=('英雄面对鳄鱼神索贝克', '第 1 关的战斗，尼罗河畔', '第 1 关最后，与索贝克的战斗'),
  quadra='室内五人制足球，巴西对阿根廷', areia='成人版的沙滩足球',
  casa='8 个空间和每日挑战', times='随机分出实力均衡的队伍', penalti='每日点球',
  ocasiao='选择场合', vestir='给模特换装', maquiagem='化妆时放大脸部', desfile='走秀与评委评分'),
}


def um(padrao, novo, t, onde):
    """Troca exatamente uma ocorrência; para o script se a página mudou."""
    t, n = re.subn(padrao, lambda m: novo(m) if callable(novo) else novo, t, flags=re.S)
    if n != 1:
        sys.exit(f'{onde}: esperava 1 lugar, achei {n}')
    return t


def artigo(t, nome):
    m = re.search(r'    <article class="pk-game"(?: id="[^"]*")?>(?:(?!</article>).)*<h3>' + re.escape(nome) + r'[^<]*</h3>.*?</article>\n', t, re.S)
    return m.group(0) if m else None


def montar(base, de, nome, icone, alt, eyebrow, texto, pagina, fatos):
    """Copia um artigo da própria página (rótulos, caminhos e botões do idioma) e troca o conteúdo."""
    a = re.sub(r' id="[^"]*"', '', base, count=1)
    a = um(r'(<img src="[^"]*?)[a-z-]+-icon\.png" alt="[^"]*"', lambda m: f'{m.group(1)}{icone}-icon.png" alt="{alt}"', a, nome + ' ícone')
    a = um(r'(<p class="eyebrow">)[^<]*', lambda m: m.group(1) + eyebrow, a, nome + ' chamada')
    a = um(r'<h3>[^<]*', '<h3>' + nome, a, nome + ' nome')
    a = um(r'\n      <p>.*?</p>\n', '\n      <p>' + texto + '</p>\n', a, nome + ' texto')
    a = um(r'(class="btn primary" href=")[^"]*', lambda m: m.group(1) + pagina, a, nome + ' página')
    for i, valor in fatos.items():
        dds = list(re.finditer(r'<dd>([^<]*)</dd>', a))
        m = dds[i]
        a = a[:m.start(1)] + valor + a[m.end(1):]
    return a


def lojas(a, apple, play):
    a = um(r'https://apps\.apple\.com/[^"]*', 'https://apps.apple.com/app/' + apple, a, 'App Store')
    return um(r'(play\.google\.com/store/apps/details\?id=)[a-z.]+', lambda m: m.group(1) + play, a, 'Google Play')


def sem_botao(a, trecho):
    return um(r' <a class="btn ghost" href="[^"]*' + trecho + r'[^"]*"[^>]*>[^<]*</a>', '', a, 'botão ' + trecho)


mudou = []
for lg, x in T.items():
    arq = os.path.join(R, x['pagina'], 'index.html')
    antes = t = open(arq, encoding='utf-8', newline='').read()

    # 1) descrição, texto de abertura e ficha do estúdio
    t = um(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + x['desc'], t, lg + ' description')
    t = um(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + x.get('og', x['desc']), t, lg + ' og:description')
    t = um(r'(<h1>Arial Gamer</h1>\n    <p class="lead">).*?(</p>\n)', lambda m: m.group(1) + x['lead'] + m.group(2), t, lg + ' abertura')
    fatos = re.search(r'<dl class="pk-facts">\n.*?</dl>', t, re.S)
    linhas = [l for l in fatos.group(0).split('\n') if f'<dt>{x["breve"][0]}</dt>' not in l]
    # linhas: 0 abre, 1 estúdio, 2 sede, 3 jogos, 4 apps, 5 idiomas, 6 site, 7 redes, 8 fecha
    if len(linhas) != 9:
        sys.exit(f'{lg}: a ficha mudou ({len(linhas)} linhas)')
    linhas[3] = re.sub(r'<dd>.*</dd>', lambda m: '<dd>' + x['jogos'] + '</dd>', linhas[3])
    linhas.insert(5, f'      <div><dt>{x["breve"][0]}</dt><dd>{x["breve"][1]}</dd></div>')
    t = t[:fatos.start()] + '\n'.join(linhas) + t[fatos.end():]

    # 2) artigos: Golaço logo depois do Deicida; Turma e Estilo no fim dos jogos, como na home
    for nome in (GOLACO, TURMA, ESTILO):
        velho = artigo(t, nome)
        if velho:
            t = t.replace(velho, '')
    volei, xodo, acervo = (artigo(t, n) for n in ('Vôlei Total', 'Xodó', 'Acervo'))
    alt = {n: x['icone'].get(n, re.search(r'alt="([^"]*)"', volei).group(1).replace('Vôlei Total', n)) for n in (GOLACO, TURMA, ESTILO)}
    g = montar(volei, 'Vôlei Total', GOLACO, 'golaco-total', alt[GOLACO], x['golaco'][0], x['golaco'][2], x['pre'] + 'golaco/', {1: x['golaco'][1]})
    g = lojas(g, 'id6839199363', 'com.arial.golacototal')
    g = um(r'/media/[^"]*\.mp4', '/media/golaco-gol-quadra.mp4', g, 'vídeo do Golaço')
    u = montar(xodo, 'Xodó', TURMA, 'turma-arial', alt[TURMA], x['turma'][0], x['turma'][2], x['pre'] + 'turma/', {1: x['turma'][1]})
    u = sem_botao(lojas(u, 'id6839198223', 'com.arial.turma'), r'\.mp4')
    rotulo = re.search(r'class="btn primary" href="[^"]*">([^<]*)', acervo).group(1)
    u = um(r'(class="btn primary" href="[^"]*">)[^<]*', lambda m: m.group(1) + rotulo, u, 'botão da Turma')
    e = montar(xodo, 'Xodó', ESTILO, 'estilo-e-moda-arial', alt[ESTILO], x['estilo'][0], x['estilo'][3], x['pre'] + 'estilo-moda-arial/', {0: x['estilo'][1], 1: x['estilo'][2]})
    for trecho in (r'apps\.apple\.com', r'play\.google\.com', r'\.mp4'):
        e = sem_botao(e, trecho)
    for depois, novo in (('Deicida', g), ('Gelada', u + e)):
        base = artigo(t, depois)
        t = t.replace(base, base + novo)

    # 3) galeria: legendas do Deicida e fotos novas antes das do Acervo
    for foto, legenda in zip(('hero', 'level1-market', 'sobek'), x['deicida']):
        t = um(r'(<a href="[^"]*deicida-' + foto + r'\.jpg" download><img src="[^"]*" alt=")[^"]*("[^>]*><span>)[^<]*',
               lambda m: f'{m.group(1)}Deicida: {legenda}{m.group(2)}Deicida: {legenda}', t, f'{lg} legenda {foto}')
    t = re.sub(r'      <a href="[^"]*(?:golaco-total|turma-arial|estilo-e-moda-arial)-[a-z-]+\.(?:png|jpg)" download>.*?</a>\n', '', t)
    monte = re.search(r'volei-total-build-your-player\.jpg" alt="Vôlei Total: ([^"]*)"', t).group(1)
    icone_gal = re.search(r'volei-total-icon\.png" alt="([^"]*)"', t[t.index('class="pk-gal"'):]).group(1)
    itens = []
    for nome, slug, fotos in (
        (GOLACO, 'golaco-total', (('court', x['quadra']), ('beach', x['areia']), ('build-your-player', monte))),
        (TURMA, 'turma-arial', (('home', x['casa']), ('draw-teams', x['times']), ('penalty', x['penalti']))),
        (ESTILO, 'estilo-e-moda-arial', (('occasions', x['ocasiao']), ('dress-up', x['vestir']), ('makeup', x['maquiagem']), ('runway', x['desfile'])))):
        itens.append((f'{slug}-icon.png', x['icone'].get(nome, icone_gal.replace('Vôlei Total', nome))))
        itens += [(f'{slug}-{f}.jpg', f'{nome}: {legenda}') for f, legenda in fotos]
    m = re.search(r'      <a href="([^"]*)acervo-icon\.png" download>', t)
    novas = ''.join(f'      <a href="{m.group(1)}{f}" download><img src="{m.group(1)}{f}" alt="{leg}" loading="lazy"><span>{leg}</span></a>\n' for f, leg in itens)
    for f, _ in itens:
        if not os.path.exists(os.path.join(R, 'press', 'img', f)):
            sys.exit('falta a imagem ' + f)
    t = t[:m.start()] + novas + t[m.start():]

    # 4) galeria: telas em pé mostram o topo na miniatura; no celular de 360 px, duas fotos por linha, como nos outros
    regra = ('.pk-gal img[src*="turma-arial-"], .pk-gal img[src*="estilo-e-moda-arial-"] { object-position: top }\n'
             '@media (max-width: 363px) { .pk-gal { grid-template-columns: repeat(2, 1fr) } .pk-gal span { overflow-wrap: anywhere } }\n')
    if regra not in t:
        t = um(r'(@media \(max-width: 345px\) \{ \.pk-head img [^\n]*\n)', lambda m: m.group(1) + regra, t, lg + ' estilo da galeria')

    if t != antes:
        open(arq, 'w', encoding='utf-8', newline='').write(t)
        mudou.append(x['pagina'] + '/index.html')

# 5) sitemap
arq = os.path.join(R, 'sitemap.xml')
antes = t = open(arq, encoding='utf-8', newline='').read()
for x in T.values():
    t = um(r'(<loc>https://arialgamer\.com\.br/' + x['pagina'] + r'/</loc><lastmod>)[^<]*', lambda m: m.group(1) + '2026-12-24', t, 'sitemap ' + x['pagina'])
if t != antes:
    open(arq, 'w', encoding='utf-8', newline='').write(t)
    mudou.append('sitemap.xml')

# 6) ZIP do kit: LEIA-ME em inglês e todas as imagens de press/img
arq = os.path.join(R, 'press', 'arialgamer-presskit.zip')
with zipfile.ZipFile(arq) as z:
    leia = z.read('arialgamer-presskit/README.txt').decode('utf-8')
leia = um(r'(our games and apps: )[^\n]*', lambda m: m.group(1) + f'{JOGOS}, {TURMA}, Acervo, Finanças and, coming soon, {ESTILO}.', leia, 'README do kit')
antes = open(arq, 'rb').read()
novo = arq + '.novo'
with zipfile.ZipFile(novo, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    imgs = os.path.join(R, 'press', 'img')
    for nome, dados in [('README.txt', leia.encode('utf-8'))] + [(f, open(os.path.join(imgs, f), 'rb').read()) for f in sorted(os.listdir(imgs))]:
        i = zipfile.ZipInfo('arialgamer-presskit/' + nome, (2026, 12, 24, 0, 0, 0))
        i.compress_type, i.external_attr = zipfile.ZIP_DEFLATED, 0o100644 << 16
        z.writestr(i, dados)
if open(novo, 'rb').read() != antes:
    os.replace(novo, arq)
    mudou.append('press/arialgamer-presskit.zip')
else:
    os.remove(novo)

print('mudou:', mudou or 'nada')
