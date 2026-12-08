# Traduções da política de privacidade do Finanças (frases do texto em inglês) para es, de, fr, it, ja e zh.
# Mesmo tratamento do app: "tú" em espanhol, "du" em alemão, "vous" em francês, "tu" em italiano. Os nomes dos botões
# (Ajustes → Sua conta → Excluir conta, Falar) são os do app em cada idioma. Algumas frases que outras políticas também
# usam estão aqui de novo, no tratamento do Finanças; valem só para a página do Finanças.
N = chr(0xA0)  # espaço que não quebra a linha (francês: antes de : e ;)
Q = '<a href="mailto:arial83gamer@gmail.com">arial83gamer@gmail.com</a>'


def fr(s):
    return s.replace(" :", N + ":").replace(" ;", N + ";")


T = {
"Last updated: December 6, 2026": (
  "Última actualización: 6 de diciembre de 2026",
  "Zuletzt aktualisiert: 6. Dezember 2026",
  fr("Dernière mise à jour : 6 décembre 2026"),
  "Ultimo aggiornamento: 6 dicembre 2026",
  "最終更新日：2026年12月6日",
  "最后更新：2026年12月6日"),
"<strong>Finanças</strong> is a personal finance app: you record expenses and income, accounts, credit cards and budgets, and you can add entries by speaking, typing or sharing an audio message, a receipt photo or a text, with help from an artificial intelligence assistant. This policy explains what data the app uses, why, and how you can delete it, under Brazil's LGPD and the GDPR.": (
  "<strong>Finanças</strong> es una app de finanzas personales: registras gastos e ingresos, cuentas, tarjetas de crédito y presupuestos, y puedes añadir movimientos hablando, escribiendo o compartiendo un audio, la foto de un recibo o un texto, con la ayuda de un asistente de inteligencia artificial. Esta política explica qué datos usa la app, para qué y cómo puedes eliminarlos, según la LGPD de Brasil y el RGPD.",
  "<strong>Finanças</strong> ist eine App für die persönlichen Finanzen: Du erfasst Ausgaben und Einnahmen, Konten, Kreditkarten und Budgets und kannst Buchungen per Sprache, per Texteingabe oder durch Teilen einer Sprachnachricht, eines Belegfotos oder eines Textes hinzufügen – mit Hilfe eines Assistenten mit künstlicher Intelligenz. Diese Erklärung beschreibt, welche Daten die App nutzt, wofür und wie du sie löschen kannst, gemäß dem brasilianischen LGPD und der DSGVO.",
  fr("<strong>Finanças</strong> est une app de finances personnelles : vous enregistrez dépenses et revenus, comptes, cartes de crédit et budgets, et vous pouvez ajouter des opérations en parlant, en écrivant ou en partageant un audio, la photo d’un ticket ou un texte, avec l’aide d’un assistant d’intelligence artificielle. Cette politique explique quelles données l’app utilise, pourquoi et comment vous pouvez les supprimer, conformément à la LGPD brésilienne et au RGPD."),
  "<strong>Finanças</strong> è un’app di finanza personale: registri spese ed entrate, conti, carte di credito e budget, e puoi aggiungere movimenti parlando, scrivendo o condividendo un audio, la foto di uno scontrino o un testo, con l’aiuto di un assistente di intelligenza artificiale. Questa informativa spiega quali dati usa l’app, perché e come puoi eliminarli, secondo la LGPD brasiliana e il GDPR.",
  "<strong>Finanças</strong> は個人の家計管理アプリです。支出と収入、口座、クレジットカード、予算を記録でき、AI アシスタントの助けを借りて、話したり入力したり、音声やレシートの写真、テキストを共有したりして記録を追加できます。このポリシーでは、ブラジルの LGPD と GDPR に基づき、アプリが使うデータ、その目的、削除の方法を説明します。",
  "<strong>Finanças</strong> 是一款个人记账应用：你可以记录支出和收入、账户、信用卡和预算，并在人工智能助手的帮助下，通过说话、输入，或分享语音、收据照片或文字来添加记录。本政策依据巴西 LGPD 和 GDPR，说明应用使用哪些数据、用途是什么，以及你如何删除这些数据。"),
"What data the app uses": (
  "Qué datos usa la app", "Welche Daten die App nutzt", "Données utilisées par l’app", "Quali dati usa l’app",
  "アプリが使うデータ", "应用使用的数据"),
"<strong>Without an account:</strong> entries, accounts, cards and settings stay only on your device and nothing is sent.": (
  "<strong>Sin cuenta:</strong> los movimientos, cuentas, tarjetas y ajustes se quedan solo en tu dispositivo y no se envía nada.",
  "<strong>Ohne Benutzerkonto:</strong> Buchungen, Konten, Karten und Einstellungen bleiben nur auf deinem Gerät, und nichts wird gesendet.",
  fr("<strong>Sans compte :</strong> les opérations, comptes, cartes et réglages restent uniquement sur votre appareil et rien n’est envoyé."),
  "<strong>Senza account:</strong> movimenti, conti, carte e impostazioni restano solo sul tuo dispositivo e non viene inviato nulla.",
  "<strong>アカウントなし：</strong>記録、口座、カード、設定は端末内だけに保存され、何も送信されません。",
  "<strong>不登录账号：</strong>记录、账户、信用卡和设置只保存在你的设备上，不会发送任何内容。"),
"<strong>With an account:</strong> your <strong>email</strong> (for sign-in with a code) and the <strong>finances</strong> you record (entries, accounts, cards, categories, budgets and settings), stored in the cloud to sync between devices.": (
  "<strong>Con cuenta:</strong> tu <strong>correo electrónico</strong> (para iniciar sesión con un código) y las <strong>finanzas</strong> que registras (movimientos, cuentas, tarjetas, categorías, presupuestos y ajustes), guardados en la nube para sincronizarlos entre dispositivos.",
  "<strong>Mit Benutzerkonto:</strong> deine <strong>E-Mail-Adresse</strong> (für die Anmeldung mit einem Code) und die <strong>Finanzen</strong>, die du erfasst (Buchungen, Konten, Karten, Kategorien, Budgets und Einstellungen), in der Cloud gespeichert, um sie zwischen deinen Geräten zu synchronisieren.",
  fr("<strong>Avec un compte :</strong> votre <strong>e-mail</strong> (pour vous connecter avec un code) et les <strong>finances</strong> que vous enregistrez (opérations, comptes, cartes, catégories, budgets et réglages), stockés dans le cloud pour être synchronisés entre vos appareils."),
  "<strong>Con un account:</strong> la tua <strong>email</strong> (per accedere con un codice) e le <strong>finanze</strong> che registri (movimenti, conti, carte, categorie, budget e impostazioni), salvate nel cloud per sincronizzarle tra i dispositivi.",
  "<strong>アカウントあり：</strong><strong>メールアドレス</strong>（コードでのログイン用）と、記録した<strong>家計のデータ</strong>（記録、口座、カード、カテゴリ、予算、設定）。端末間で同期するためにクラウドに保存されます。",
  "<strong>登录账号后：</strong>你的<strong>邮箱</strong>（用于验证码登录）和你记录的<strong>账目</strong>（记录、账户、信用卡、分类、预算和设置），保存在云端，以便在设备之间同步。"),
"<strong>Assistant:</strong> the messages you type or speak and the replies, kept to continue the conversation. To answer, the assistant looks up your finances.": (
  "<strong>Asistente:</strong> los mensajes que escribes o dices y las respuestas, guardados para continuar la conversación. Para responder, el asistente consulta tus finanzas.",
  "<strong>Assistent:</strong> die Nachrichten, die du tippst oder sprichst, und die Antworten, gespeichert, um das Gespräch fortzusetzen. Für die Antworten schaut der Assistent in deine Finanzen.",
  fr("<strong>Assistant :</strong> les messages que vous écrivez ou dites et les réponses, conservés pour poursuivre la conversation. Pour répondre, l’assistant consulte vos finances."),
  "<strong>Assistente:</strong> i messaggi che scrivi o detti e le risposte, conservati per continuare la conversazione. Per rispondere, l’assistente consulta le tue finanze.",
  "<strong>アシスタント：</strong>入力または話したメッセージと返信。会話を続けるために保存されます。回答のために、アシスタントはあなたの家計のデータを参照します。",
  "<strong>助手：</strong>你输入或说出的消息以及回复，会被保存以便继续对话。为了回答问题，助手会查看你的账目。"),
"<strong>Speaking to the assistant:</strong> your phone's own speech recognition (Apple or Google) turns your speech into text; the app only receives the text. The microphone is used only when you tap <strong>Speak</strong>.": (
  "<strong>Hablar con el asistente:</strong> el reconocimiento de voz del propio teléfono (de Apple o Google) convierte lo que dices en texto; la app solo recibe el texto. El micrófono solo se usa cuando tocas <strong>Hablar</strong>.",
  "<strong>Mit dem Assistenten sprechen:</strong> Die Spracherkennung deines Handys (von Apple oder Google) wandelt das Gesprochene in Text um; die App erhält nur den Text. Das Mikrofon wird nur verwendet, wenn du auf <strong>Sprechen</strong> tippst.",
  fr("<strong>Parler à l’assistant :</strong> la reconnaissance vocale de votre téléphone (Apple ou Google) transforme votre voix en texte ; l’app ne reçoit que le texte. Le micro n’est utilisé que lorsque vous touchez <strong>Parler</strong>."),
  "<strong>Parlare con l’assistente:</strong> il riconoscimento vocale del telefono (di Apple o Google) trasforma la voce in testo; l’app riceve solo il testo. Il microfono viene usato solo quando tocchi <strong>Parla</strong>.",
  "<strong>アシスタントに話す：</strong>スマートフォンの音声認識（Apple または Google）が話した言葉をテキストに変換し、アプリが受け取るのはテキストだけです。マイクは<strong>話す</strong>をタップしたときだけ使われます。",
  "<strong>和助手说话：</strong>手机自带的语音识别（Apple 或 Google）会把你说的话转成文字，应用只接收文字。只有在你点按<strong>说话</strong>时才会使用麦克风。"),
"<strong>Share to Finanças:</strong> the audio, photo or text you share from another app is sent to be read and turned into entries. Audio and photos are not kept after reading; the text read and the reply go into the assistant conversation. The device keeps a credential only for this, which is excluded from backups and device transfers.": (
  "<strong>Compartir con Finanças:</strong> el audio, la foto o el texto que compartes desde otra app se envía para leerlo y convertirlo en movimientos. Los audios y las fotos no se guardan después de leerlos; el texto leído y la respuesta pasan a la conversación con el asistente. El dispositivo guarda una credencial solo para esto, que queda fuera de las copias de seguridad y de las transferencias entre dispositivos.",
  "<strong>Mit Finanças teilen:</strong> Die Sprachnachricht, das Foto oder der Text, den du aus einer anderen App teilst, wird gesendet, um ausgelesen und in Buchungen umgewandelt zu werden. Sprachnachrichten und Fotos werden nach dem Auslesen nicht aufbewahrt; der erkannte Text und die Antwort kommen in das Gespräch mit dem Assistenten. Das Gerät speichert nur dafür einen Zugangsschlüssel, der von Backups und Geräteübertragungen ausgeschlossen ist.",
  fr("<strong>Partager avec Finanças :</strong> l’audio, la photo ou le texte que vous partagez depuis une autre app est envoyé pour être lu et transformé en opérations. Les audios et les photos ne sont pas conservés après la lecture ; le texte lu et la réponse rejoignent la conversation avec l’assistant. L’appareil conserve un identifiant uniquement pour cela, exclu des sauvegardes et des transferts entre appareils."),
  "<strong>Condividi con Finanças:</strong> l’audio, la foto o il testo che condividi da un’altra app viene inviato per essere letto e trasformato in movimenti. Audio e foto non vengono conservati dopo la lettura; il testo letto e la risposta finiscono nella conversazione con l’assistente. Il dispositivo conserva una credenziale solo per questo, esclusa dai backup e dai trasferimenti tra dispositivi.",
  "<strong>Finanças に共有：</strong>ほかのアプリから共有した音声、写真、テキストは、読み取って記録にするために送信されます。音声と写真は読み取り後に保存されません。読み取ったテキストと返信はアシスタントとの会話に残ります。端末はこのためだけに認証情報を保存し、これはバックアップや機種変更時の移行の対象外です。",
  "<strong>分享到 Finanças：</strong>你从其他应用分享的语音、照片或文字会被发送，以便读取并转成记录。语音和照片在读取后不会保存；读取到的文字和回复会进入与助手的对话。设备仅为此保存一个凭证，该凭证不会包含在备份和设备迁移中。"),
"<strong>Family (Premium):</strong> people who join your family see and edit the family's finances and see your name (or the start of your email).": (
  "<strong>Familia (Premium):</strong> las personas que se unen a tu familia ven y editan las finanzas de la familia y ven tu nombre (o el comienzo de tu correo).",
  "<strong>Familie (Premium):</strong> Personen, die deiner Familie beitreten, sehen und bearbeiten die Finanzen der Familie und sehen deinen Namen (oder den Anfang deiner E-Mail-Adresse).",
  fr("<strong>Famille (Premium) :</strong> les personnes qui rejoignent votre famille voient et modifient les finances de la famille et voient votre nom (ou le début de votre e-mail)."),
  "<strong>Famiglia (Premium):</strong> le persone che entrano nella tua famiglia vedono e modificano le finanze della famiglia e vedono il tuo nome (o l’inizio della tua email).",
  "<strong>ファミリー（プレミアム）：</strong>あなたのファミリーに参加した人は、ファミリーの家計を見て編集でき、あなたの名前（またはメールアドレスの先頭部分）が表示されます。",
  "<strong>家庭（高级版）：</strong>加入你家庭的人可以查看和编辑家庭账目，并能看到你的名字（或你邮箱的开头部分）。"),
"<strong>Premium subscription:</strong> the subscription identifier and expiration date, provided by the App Store or Google Play. The app never receives or stores card or payment data.": (
  "<strong>Suscripción Premium:</strong> el identificador de la suscripción y la fecha de vencimiento, proporcionados por la App Store o Google Play. La app nunca recibe ni guarda datos de tarjetas ni de pago.",
  "<strong>Premium-Abo:</strong> die Kennung des Abos und das Ablaufdatum, bereitgestellt vom App Store oder von Google Play. Die App erhält oder speichert niemals Karten- oder Zahlungsdaten.",
  fr("<strong>Abonnement Premium :</strong> l’identifiant de l’abonnement et sa date d’expiration, fournis par l’App Store ou Google Play. L’app ne reçoit ni ne stocke jamais de données de carte ou de paiement."),
  "<strong>Abbonamento Premium:</strong> l’identificativo dell’abbonamento e la data di scadenza, forniti da App Store o Google Play. L’app non riceve né conserva mai dati di carte o di pagamento.",
  "<strong>プレミアムのサブスクリプション：</strong>App Store または Google Play から提供されるサブスクリプションの識別子と有効期限。アプリがカード情報や支払い情報を受け取ったり保存したりすることはありません。",
  "<strong>高级版订阅：</strong>由 App Store 或 Google Play 提供的订阅标识和到期日期。应用从不接收或保存银行卡或支付信息。"),
"<strong>AI usage:</strong> a record of each use (type, date and cost), to apply the plan limits.": (
  "<strong>Uso de la IA:</strong> un registro de cada uso (tipo, fecha y coste), para aplicar los límites del plan.",
  "<strong>KI-Nutzung:</strong> ein Protokoll jeder Nutzung (Art, Datum und Kosten), um die Grenzen des Tarifs anzuwenden.",
  fr("<strong>Utilisation de l’IA :</strong> un enregistrement de chaque utilisation (type, date et coût), pour appliquer les limites de la formule."),
  "<strong>Uso dell’IA:</strong> un registro di ogni utilizzo (tipo, data e costo), per applicare i limiti del piano.",
  "<strong>AI の利用：</strong>プランの上限を適用するための、利用ごとの記録（種類、日付、コスト）。",
  "<strong>AI 使用情况：</strong>每次使用的记录（类型、日期和费用），用于执行套餐的使用上限。"),
"The app does <strong>not</strong> use location, contacts, bank data, analytics, ads or cross-app tracking. It does not connect to banks: you type or speak the amounts.": (
  "La app <strong>no</strong> usa ubicación, contactos, datos bancarios, analíticas, anuncios ni seguimiento entre apps. No se conecta a bancos: tú escribes o dices los importes.",
  "Die App nutzt <strong>keine</strong> Standortdaten, Kontakte, Bankdaten, Analysedienste, Werbung oder App-übergreifendes Tracking. Sie verbindet sich nicht mit Banken: Du tippst oder sprichst die Beträge.",
  fr("L’app n’utilise <strong>pas</strong> votre position, vos contacts ni vos données bancaires, et n’a ni outils d’analyse, ni publicité, ni suivi entre apps. Elle ne se connecte pas aux banques : vous tapez ou dites les montants."),
  "L’app <strong>non</strong> usa posizione, contatti, dati bancari, strumenti di analisi, pubblicità né tracciamento tra app. Non si collega alle banche: sei tu a scrivere o dire gli importi.",
  "アプリは位置情報、連絡先、銀行のデータ、分析ツール、広告、アプリ間のトラッキングを<strong>使いません</strong>。銀行とも連携しません。金額は入力するか話すだけです。",
  "应用<strong>不</strong>使用位置、通讯录、银行数据、分析工具、广告或跨应用跟踪，也不连接银行：金额由你输入或说出。"),
"Who the data is shared with": (
  "Con quién se comparten los datos", "Mit wem die Daten geteilt werden", "Avec qui les données sont partagées",
  "Con chi vengono condivisi i dati", "データの共有先", "数据会与谁共享"),
"<strong>Supabase</strong>: stores the account, finances and conversations (servers in São Paulo, Brazil).": (
  "<strong>Supabase</strong>: guarda la cuenta, las finanzas y las conversaciones (servidores en São Paulo, Brasil).",
  "<strong>Supabase</strong>: speichert das Benutzerkonto, die Finanzen und die Gespräche (Server in São Paulo, Brasilien).",
  fr("<strong>Supabase</strong> : stocke le compte, les finances et les conversations (serveurs à São Paulo, au Brésil)."),
  "<strong>Supabase</strong>: conserva l’account, le finanze e le conversazioni (server a San Paolo, in Brasile).",
  "<strong>Supabase</strong>：アカウント、家計のデータ、会話を保存します（サーバーはブラジルのサンパウロ）。",
  "<strong>Supabase</strong>：存储账号、账目和对话（服务器位于巴西圣保罗）。"),
"<strong>Anthropic (Claude)</strong>: receives messages, shared photos and the financial data needed to answer, <em>only</em> when you use the assistant or Share. Anthropic does not use this data to train models.": (
  "<strong>Anthropic (Claude)</strong>: recibe los mensajes, las fotos compartidas y los datos financieros necesarios para responder, <em>solo</em> cuando usas el asistente o Compartir. Anthropic no usa estos datos para entrenar modelos.",
  "<strong>Anthropic (Claude)</strong>: erhält Nachrichten, geteilte Fotos und die Finanzdaten, die für die Antwort nötig sind, <em>nur</em> wenn du den Assistenten oder das Teilen nutzt. Anthropic verwendet diese Daten nicht zum Trainieren von Modellen.",
  fr("<strong>Anthropic (Claude)</strong> : reçoit les messages, les photos partagées et les données financières nécessaires pour répondre, <em>uniquement</em> quand vous utilisez l’assistant ou le partage. Anthropic n’utilise pas ces données pour entraîner des modèles."),
  "<strong>Anthropic (Claude)</strong>: riceve i messaggi, le foto condivise e i dati finanziari necessari per rispondere, <em>solo</em> quando usi l’assistente o la condivisione. Anthropic non usa questi dati per addestrare modelli.",
  "<strong>Anthropic（Claude）</strong>：アシスタントや共有を使ったときに<em>だけ</em>、メッセージ、共有した写真、回答に必要な家計のデータを受け取ります。Anthropic はこのデータをモデルの学習に使用しません。",
  "<strong>Anthropic（Claude）</strong>：<em>仅</em>在你使用助手或分享功能时，接收消息、分享的照片以及回答所需的财务数据。Anthropic 不会使用这些数据训练模型。"),
"<strong>Groq</strong>: receives shared audio, only to transcribe speech into text.": (
  "<strong>Groq</strong>: recibe los audios compartidos, solo para transcribir la voz a texto.",
  "<strong>Groq</strong>: erhält geteilte Sprachnachrichten, nur um das Gesprochene in Text umzuwandeln.",
  fr("<strong>Groq</strong> : reçoit les audios partagés, uniquement pour transcrire la voix en texte."),
  "<strong>Groq</strong>: riceve gli audio condivisi, solo per trascrivere la voce in testo.",
  "<strong>Groq</strong>：共有された音声を、話し言葉をテキストに書き起こすためだけに受け取ります。",
  "<strong>Groq</strong>：接收分享的语音，仅用于将语音转写为文字。"),
"<strong>Resend</strong>: sends the sign-in code email.": (
  "<strong>Resend</strong>: envía el correo con el código para iniciar sesión.",
  "<strong>Resend</strong>: versendet die E-Mail mit dem Anmeldecode.",
  fr("<strong>Resend</strong> : envoie l’e-mail contenant le code de connexion."),
  "<strong>Resend</strong>: invia l’email con il codice di accesso.",
  "<strong>Resend</strong>：ログインコードのメールを送信します。",
  "<strong>Resend</strong>：发送登录验证码邮件。"),
"<strong>Apple and Google</strong>: process the subscription purchase, confirm to the app whether it is active, and run the phone's speech recognition.": (
  "<strong>Apple y Google</strong>: procesan la compra de la suscripción, confirman a la app si está activa y realizan el reconocimiento de voz del teléfono.",
  "<strong>Apple und Google</strong>: wickeln den Kauf des Abos ab, bestätigen der App, ob es aktiv ist, und betreiben die Spracherkennung des Handys.",
  fr("<strong>Apple et Google</strong> : traitent l’achat de l’abonnement, confirment à l’app s’il est actif et assurent la reconnaissance vocale du téléphone."),
  "<strong>Apple e Google</strong>: gestiscono l’acquisto dell’abbonamento, confermano all’app se è attivo ed eseguono il riconoscimento vocale del telefono.",
  "<strong>Apple と Google</strong>：サブスクリプションの購入を処理し、有効かどうかをアプリに伝え、スマートフォンの音声認識を行います。",
  "<strong>Apple 和 Google</strong>：处理订阅购买，向应用确认订阅是否有效，并提供手机的语音识别。"),
"No one else receives your data, and it is never sold.": (
  "Nadie más recibe tus datos, y nunca se venden.",
  "Niemand sonst erhält deine Daten, und sie werden nie verkauft.",
  "Personne d’autre ne reçoit vos données, et elles ne sont jamais vendues.",
  "Nessun altro riceve i tuoi dati, che non vengono mai venduti.",
  "これ以外の第三者がデータを受け取ることはなく、データが販売されることもありません。",
  "除此之外，没有其他人会收到你的数据，数据也绝不会被出售。"),
"Data is kept while your account exists.": (
  "Los datos se guardan mientras exista tu cuenta.",
  "Die Daten werden gespeichert, solange dein Benutzerkonto besteht.",
  "Les données sont conservées tant que votre compte existe.",
  "I dati sono conservati finché esiste il tuo account.",
  "データはアカウントがある間だけ保存されます。",
  "数据在你的账号存在期间保留。"),
"To delete everything, open the app and tap <strong>Settings → Your account → Delete account</strong>. The account, finances, conversations, linked subscription and usage record are deleted from the server immediately, and this cannot be undone.": (
  "Para borrar todo, abre la app y toca <strong>Ajustes → Tu cuenta → Eliminar cuenta</strong>. La cuenta, las finanzas, las conversaciones, la suscripción vinculada y el registro de uso se eliminan del servidor al momento, y no se puede deshacer.",
  "Um alles zu löschen, öffne die App und tippe auf <strong>Einstellungen → Dein Benutzerkonto → Konto löschen</strong>. Das Benutzerkonto, die Finanzen, die Gespräche, das verknüpfte Abo und das Nutzungsprotokoll werden sofort vom Server gelöscht; das kann nicht rückgängig gemacht werden.",
  "Pour tout supprimer, ouvrez l’app et touchez <strong>Réglages → Votre compte → Supprimer le compte</strong>. Le compte, les finances, les conversations, l’abonnement associé et l’historique d’utilisation sont supprimés du serveur immédiatement, et c’est irréversible.",
  "Per eliminare tutto, apri l’app e tocca <strong>Impostazioni → Il tuo account → Elimina account</strong>. L’account, le finanze, le conversazioni, l’abbonamento collegato e il registro di utilizzo vengono eliminati subito dal server, e non si può annullare.",
  "すべてを削除するには、アプリを開いて<strong>設定 → あなたのアカウント → アカウントを削除</strong>をタップします。アカウント、家計のデータ、会話、ひも付いたサブスクリプション、利用記録はすぐにサーバーから削除され、元に戻すことはできません。",
  "要删除全部内容，请打开应用，点按<strong>设置 → 你的账号 → 注销账号</strong>。账号、账目、对话、关联的订阅和使用记录会立即从服务器删除，且无法撤销。"),
"If you own a family, the family finances are deleted too, and each member goes back to their own finances. If you are a member, the entries you made stay with the family.": (
  "Si eres el titular de una familia, las finanzas de la familia también se eliminan y cada miembro vuelve a sus propias finanzas. Si eres miembro, los movimientos que hiciste se quedan en la familia.",
  "Wenn dir eine Familie gehört, werden auch die Finanzen der Familie gelöscht, und jedes Mitglied kehrt zu seinen eigenen Finanzen zurück. Wenn du Mitglied bist, bleiben deine Buchungen bei der Familie.",
  "Si vous êtes propriétaire d’une famille, les finances de la famille sont aussi supprimées et chaque membre retrouve ses propres finances. Si vous êtes membre, les opérations que vous avez saisies restent dans la famille.",
  "Se sei il titolare di una famiglia, anche le finanze della famiglia vengono eliminate e ogni membro torna alle proprie finanze. Se sei un membro, i movimenti che hai registrato restano alla famiglia.",
  "ファミリーのオーナーの場合は、ファミリーの家計のデータも削除され、各メンバーは自分の家計に戻ります。メンバーの場合は、あなたが記録したものはファミリーに残ります。",
  "如果你是家庭的创建者，家庭账目也会被删除，每位成员会回到自己的账目。如果你是成员，你记录的内容会保留在家庭中。"),
"Deleting the account <strong>does not cancel</strong> the subscription: cancel it in the App Store or Google Play settings.": (
  "Eliminar la cuenta <strong>no cancela</strong> la suscripción: cancélala en los ajustes de la App Store o de Google Play.",
  "Das Löschen des Benutzerkontos <strong>kündigt</strong> das Abo <strong>nicht</strong>: Kündige es in den Einstellungen des App Store oder von Google Play.",
  fr("Supprimer le compte <strong>ne résilie pas</strong> l’abonnement : résiliez-le dans les réglages de l’App Store ou de Google Play."),
  "Eliminare l’account <strong>non annulla</strong> l’abbonamento: disdicilo nelle impostazioni di App Store o Google Play.",
  "アカウントを削除してもサブスクリプションは<strong>解約されません</strong>。App Store または Google Play の設定で解約してください。",
  "注销账号<strong>不会取消</strong>订阅：请在 App Store 或 Google Play 的设置中取消。"),
"You can also request deletion, a copy or correction of your data by email, even without the app installed.": (
  "También puedes pedir por correo la eliminación, una copia o la corrección de tus datos, incluso sin tener la app instalada.",
  "Du kannst die Löschung, eine Kopie oder die Berichtigung deiner Daten auch per E-Mail anfordern, selbst ohne installierte App.",
  "Vous pouvez aussi demander par e-mail la suppression, une copie ou la correction de vos données, même sans l’app installée.",
  "Puoi anche chiedere via email l’eliminazione, una copia o la correzione dei tuoi dati, anche senza l’app installata.",
  "アプリをインストールしていなくても、メールでデータの削除、コピーの提供、訂正を依頼できます。",
  "即使没有安装应用，你也可以通过邮件申请删除、获取副本或更正你的数据。"),
"Your rights": ("Tus derechos", "Deine Rechte", "Vos droits", "I tuoi diritti", "あなたの権利", "你的权利"),
"You can confirm whether we process your data, access, correct, delete or port it, and withdraw consent, under article 18 of the LGPD and the GDPR. The app is meant for people 18 and over.": (
  "Puedes confirmar si tratamos tus datos, acceder a ellos, corregirlos, eliminarlos o llevarlos a otro servicio, y retirar tu consentimiento, según el artículo 18 de la LGPD y el RGPD. La app está pensada para mayores de 18 años.",
  "Du kannst bestätigen lassen, ob wir deine Daten verarbeiten, sie einsehen, berichtigen, löschen oder übertragen lassen und deine Einwilligung widerrufen, gemäß Artikel 18 des LGPD und der DSGVO. Die App richtet sich an Personen ab 18 Jahren.",
  "Vous pouvez confirmer si nous traitons vos données, y accéder, les corriger, les supprimer ou les transférer, et retirer votre consentement, conformément à l’article 18 de la LGPD et au RGPD. L’app est destinée aux personnes de 18 ans et plus.",
  "Puoi confermare se trattiamo i tuoi dati, accedervi, correggerli, eliminarli o trasferirli, e revocare il consenso, ai sensi dell’articolo 18 della LGPD e del GDPR. L’app è destinata a persone dai 18 anni in su.",
  "LGPD 第18条および GDPR に基づき、データを処理しているかどうかの確認、データへのアクセス、訂正、削除、ポータビリティ、同意の撤回を求めることができます。本アプリは18歳以上の方を対象としています。",
  "根据 LGPD 第 18 条和 GDPR，你可以确认我们是否处理你的数据，访问、更正、删除或转移这些数据，并撤回同意。本应用面向 18 岁及以上的用户。"),
f"Arial Gamer<br>Email: {Q}": (
  f"Arial Gamer<br>Correo: {Q}",
  f"Arial Gamer<br>E-Mail: {Q}",
  f"Arial Gamer<br>E-mail{N}: {Q}",
  f"Arial Gamer<br>Email: {Q}",
  f"Arial Gamer<br>メール：{Q}",
  f"Arial Gamer<br>邮箱：{Q}"),
}
