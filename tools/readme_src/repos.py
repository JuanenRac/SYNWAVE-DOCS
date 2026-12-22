# =============================================================================
# SYNWAVE - tools/readme_src/repos.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The words of every repository, in the eight languages: what it is, how it fits, and what its skeleton holds today.

Order of the languages in every tuple: en, es, de, fr, it, ja, zh, pt (European Portuguese). Edit here and run tools/make_readmes.py.
"""

LANGUAGES = ("en", "es", "de", "fr", "it", "ja", "zh", "pt")


def L(*texts):
    return dict(zip(LANGUAGES, texts, strict=True))


# Repositories whose "Features" row in the status table is started rather than only planned.
FEATURES_STARTED = {"SYNWAVE-ENCODER", "SYNWAVE-HMI", "SYNWAVE-MEDIA", "SYNWAVE-MUX", "SYNWAVE-SERVER", "SYNWAVE-STUDIO"}


REPOS = {
    "SYNWAVE-CORE": {
        "what": L(
            "The shared model of SYNWAVE: the contracts and definitions the other repositories build on.",
            "El modelo común de SYNWAVE: los contratos y definiciones sobre los que se construyen los demás repositorios.",
            "Das gemeinsame Modell von SYNWAVE: die Verträge und Definitionen, auf denen die anderen Repositorys aufbauen.",
            "Le modèle commun de SYNWAVE : les contrats et définitions sur lesquels reposent les autres dépôts.",
            "Il modello comune di SYNWAVE: i contratti e le definizioni su cui si basano gli altri repository.",
            "SYNWAVE の共通モデル。他のリポジトリが土台にする契約と定義です。",
            "SYNWAVE 的共享模型：其他仓库所依赖的契约和定义。",
            "O modelo comum do SYNWAVE: os contratos e definições em que os outros repositórios assentam."),
        "fit": L(
            "It depends on no other repository. The server, the services and the clients take their message shapes and state names from here, so they agree on one model.",
            "No depende de ningún otro repositorio. El servidor, los servicios y los clientes toman de aquí la forma de los mensajes y los nombres de estado, para compartir un único modelo.",
            "Es hängt von keinem anderen Repository ab. Server, Dienste und Clients übernehmen Nachrichtenformen und Zustandsnamen von hier und teilen so ein Modell.",
            "Il ne dépend d'aucun autre dépôt. Le serveur, les services et les clients y prennent la forme des messages et les noms d'état, pour partager un seul modèle.",
            "Non dipende da altri repository. Server, servizi e client prendono da qui la forma dei messaggi e i nomi di stato, per condividere un solo modello.",
            "他のリポジトリに依存しません。サーバー、サービス、クライアントはメッセージの形と状態名をここから取り、同じモデルを共有します。",
            "它不依赖任何其他仓库。服务器、服务和客户端从这里获取消息结构和状态名称，从而共用同一个模型。",
            "Não depende de nenhum outro repositório. O servidor, os serviços e os clientes vão buscar aqui o formato das mensagens e os nomes de estado, partilhando um único modelo."),
        "today": L(
            "A Python package without dependencies with the shared model: telemetry quality, error codes, message envelope, configuration transaction, transmitter states and transmit permission, profile validation, alarms and events. It comes with JSON schemas, conformance documents for any language, the OpenAPI contract of every route of the server and the AsyncAPI contract of its WebSocket and MQTT messages, and tests that read both contracts. The contracts are a draft, described in `docs/CONTRACTS.md`.",
            "Un paquete Python sin dependencias con el modelo común: calidad de la telemetría, códigos de error, sobre de los mensajes, transacción de configuración, estados del transmisor y permiso de emisión, validación de perfiles, alarmas y eventos. Incluye esquemas JSON, documentos de conformidad para cualquier lenguaje, el contrato OpenAPI de cada ruta del servidor y el contrato AsyncAPI de sus mensajes WebSocket y MQTT, y pruebas que leen ambos contratos. Los contratos son un borrador, descrito en `docs/CONTRACTS.md`.",
            "Ein Python-Paket ohne Abhängigkeiten mit dem gemeinsamen Modell: Telemetriequalität, Fehlercodes, Nachrichtenumschlag, Konfigurationstransaktion, Senderzustände und Sendeerlaubnis, Profilprüfung, Alarme und Ereignisse. Dazu gehören JSON-Schemas, Konformitätsdokumente für jede Sprache, der OpenAPI-Vertrag jeder Route des Servers und der AsyncAPI-Vertrag seiner WebSocket- und MQTT-Nachrichten sowie Tests, die beide Verträge lesen. Die Verträge sind ein Entwurf, beschrieben in `docs/CONTRACTS.md`.",
            "Un paquet Python sans dépendances avec le modèle commun : qualité de la télémétrie, codes d'erreur, enveloppe des messages, transaction de configuration, états de l'émetteur et autorisation d'émettre, validation des profils, alarmes et événements. Il est accompagné de schémas JSON, de documents de conformité pour tout langage, du contrat OpenAPI de chaque route du serveur et du contrat AsyncAPI de ses messages WebSocket et MQTT, et de tests qui lisent les deux contrats. Les contrats sont une ébauche, décrite dans `docs/CONTRACTS.md`.",
            "Un pacchetto Python senza dipendenze con il modello comune: qualità della telemetria, codici di errore, busta dei messaggi, transazione di configurazione, stati del trasmettitore e permesso di trasmissione, validazione dei profili, allarmi ed eventi. Comprende schemi JSON, documenti di conformità per qualsiasi linguaggio, il contratto OpenAPI di ogni percorso del server e il contratto AsyncAPI dei suoi messaggi WebSocket e MQTT, e test che leggono entrambi i contratti. I contratti sono una bozza, descritta in `docs/CONTRACTS.md`.",
            "依存関係のない Python パッケージで、共通モデルを含みます。テレメトリ品質、エラーコード、メッセージエンベロープ、設定トランザクション、送信機の状態と送信許可、プロファイル検証、アラームとイベントです。JSON スキーマ、言語を問わない適合性確認用ドキュメント、サーバーの全ルートの OpenAPI 契約、WebSocket と MQTT メッセージの AsyncAPI 契約、両方の契約を読み込むテストが付属します。契約は草案で、`docs/CONTRACTS.md` に記述しています。",
            "一个无依赖的 Python 包，包含共享模型：遥测质量、错误码、消息信封、配置事务、发射机状态与发射许可、配置档校验、告警和事件。附带 JSON Schema、适用于任何语言的一致性文档、覆盖服务器每条路由的 OpenAPI 契约、其 WebSocket 和 MQTT 消息的 AsyncAPI 契约，以及读取这两份契约的测试。这些契约仍是草案，见 `docs/CONTRACTS.md`。",
            "Um pacote Python sem dependências com o modelo comum: qualidade da telemetria, códigos de erro, envelope das mensagens, transação de configuração, estados do transmissor e permissão de emissão, validação de perfis, alarmes e eventos. Inclui esquemas JSON, documentos de conformidade para qualquer linguagem, o contrato OpenAPI de cada rota do servidor e o contrato AsyncAPI das suas mensagens WebSocket e MQTT, e testes que leem os dois contratos. Os contratos são um rascunho, descrito em `docs/CONTRACTS.md`."),
    },
    "SYNWAVE-DOCS": {
        "what": L(
            "The public documentation of SYNWAVE and the tools that draw the brand and write the README files of every repository.",
            "La documentación pública de SYNWAVE y las herramientas que dibujan la marca y escriben los README de todos los repositorios.",
            "Die öffentliche Dokumentation von SYNWAVE und die Werkzeuge, die die Marke zeichnen und die README-Dateien aller Repositorys schreiben.",
            "La documentation publique de SYNWAVE et les outils qui dessinent la marque et écrivent les README de tous les dépôts.",
            "La documentazione pubblica di SYNWAVE e gli strumenti che disegnano il marchio e scrivono i README di tutti i repository.",
            "SYNWAVE の公開ドキュメントと、ブランド画像と全リポジトリの README を生成するツールです。",
            "SYNWAVE 的公开文档，以及绘制品牌图形并生成所有仓库 README 的工具。",
            "A documentação pública do SYNWAVE e as ferramentas que desenham a marca e escrevem os README de todos os repositórios."),
        "fit": L(
            "The generators keep one source for the eight languages, the banners and the figures. The documentation grows with the design and is regenerated from these sources.",
            "Los generadores mantienen una única fuente para los ocho idiomas, los banners y las figuras. La documentación crece con el diseño y se regenera desde esas fuentes.",
            "Die Generatoren halten eine Quelle für die acht Sprachen, die Banner und die Grafiken. Die Dokumentation wächst mit dem Entwurf und wird daraus neu erzeugt.",
            "Les générateurs gardent une seule source pour les huit langues, les bannières et les figures. La documentation évolue avec la conception et est régénérée à partir de ces sources.",
            "I generatori mantengono un'unica fonte per le otto lingue, i banner e le figure. La documentazione cresce con il progetto e viene rigenerata da queste fonti.",
            "生成ツールは 8 言語、バナー、図の元データを 1 か所にまとめます。ドキュメントは設計とともに増え、この元データから再生成されます。",
            "生成器为八种语言、横幅和插图维护单一来源。文档随设计一起演进，并从这些来源重新生成。",
            "Os geradores mantêm uma única fonte para os oito idiomas, os banners e as figuras. A documentação cresce com o desenho e é regenerada a partir dessas fontes."),
        "today": L(
            "The README, banner, figure and shared-file generators, the ecosystem banner and the family map, an architecture overview and tests of the generators.",
            "Los generadores de README, banners, figuras y ficheros comunes, el banner del ecosistema y el mapa de la familia, una vista de la arquitectura y pruebas de los generadores.",
            "Die Generatoren für README, Banner, Grafiken und gemeinsame Dateien, das Banner des Ökosystems und die Familienübersicht, ein Architekturüberblick und Tests der Generatoren.",
            "Les générateurs de README, de bannières, de figures et de fichiers communs, la bannière de l'écosystème et la carte de la famille, un aperçu de l'architecture et des tests des générateurs.",
            "I generatori di README, banner, figure e file comuni, il banner dell'ecosistema e la mappa della famiglia, una panoramica dell'architettura e i test dei generatori.",
            "README、バナー、図、共通ファイルの生成ツール、エコシステムのバナーと一覧図、アーキテクチャ概要、生成ツールのテストがあります。",
            "包含 README、横幅、插图和公共文件的生成器，生态系统横幅和家族图，架构概览以及生成器测试。",
            "Os geradores de README, banners, figuras e ficheiros comuns, o banner do ecossistema e o mapa da família, uma vista da arquitetura e testes dos geradores."),
    },
    "SYNWAVE-SERVER": {
        "what": L(
            "The server of SYNWAVE: the single point that clients talk to for API, state and orchestration.",
            "El servidor de SYNWAVE: el punto único con el que hablan los clientes para la API, el estado y la orquestación.",
            "Der Server von SYNWAVE: der einzige Ansprechpunkt der Clients für API, Zustand und Orchestrierung.",
            "Le serveur de SYNWAVE : le point unique auquel les clients s'adressent pour l'API, l'état et l'orchestration.",
            "Il server di SYNWAVE: il punto unico con cui parlano i client per API, stato e orchestrazione.",
            "SYNWAVE のサーバー。API、状態、オーケストレーションについてクライアントが接続する唯一の窓口です。",
            "SYNWAVE 的服务器：客户端获取 API、状态和编排功能的唯一入口。",
            "O servidor do SYNWAVE: o ponto único com que os clientes falam para a API, o estado e a orquestração."),
        "fit": L(
            "It offers HTTP, WebSocket and MQTT, takes its contracts from SYNWAVE-CORE and never touches the hardware directly. Studio, the apps and the SDK depend on it, not the other way round.",
            "Ofrece HTTP, WebSocket y MQTT, toma sus contratos de SYNWAVE-CORE y nunca toca el hardware directamente. Studio, las apps y el SDK dependen de él, no al revés.",
            "Er bietet HTTP, WebSocket und MQTT, übernimmt seine Verträge aus SYNWAVE-CORE und greift nie direkt auf Hardware zu. Studio, Apps und SDK hängen von ihm ab, nicht umgekehrt.",
            "Il propose HTTP, WebSocket et MQTT, prend ses contrats dans SYNWAVE-CORE et ne touche jamais directement le matériel. Studio, les applications et le SDK dépendent de lui, et non l'inverse.",
            "Offre HTTP, WebSocket e MQTT, prende i contratti da SYNWAVE-CORE e non accede mai direttamente all'hardware. Studio, le app e l'SDK dipendono da lui, non il contrario.",
            "HTTP、WebSocket、MQTT を提供し、契約は SYNWAVE-CORE から取り、ハードウェアに直接触れることはありません。Studio、アプリ、SDK がサーバーに依存し、その逆はありません。",
            "它提供 HTTP、WebSocket 和 MQTT，契约来自 SYNWAVE-CORE，从不直接访问硬件。Studio、应用和 SDK 依赖它，而不是相反。",
            "Disponibiliza HTTP, WebSocket e MQTT, vai buscar os contratos ao SYNWAVE-CORE e nunca toca diretamente no hardware. O Studio, as aplicações e o SDK dependem dele, e não o contrário."),
        "today": L(
            "A first TypeScript server over a simulated subsystem: state, telemetry with quality and freshness, alarms, events, configuration transactions and five user roles, with tests. It tells each caller who they are and what the role allows, and tests fail when a route, a permission, an error code or a message differs from the OpenAPI and AsyncAPI contracts of SYNWAVE-CORE. Nobody can log in until a user file is given, it listens on the local computer only and no request can make it transmit. The draft API is in docs/API.md.",
            "Un primer servidor TypeScript sobre un subsistema simulado: estado, telemetría con calidad y frescura, alarmas, eventos, transacciones de configuración y cinco roles de usuario, con pruebas. Dice a cada llamante quién es y qué permite su rol, y las pruebas fallan cuando una ruta, un permiso, un código de error o un mensaje difiere de los contratos OpenAPI y AsyncAPI de SYNWAVE-CORE. Nadie puede entrar hasta que se le da un fichero de usuarios, solo escucha en el propio equipo y ninguna petición puede hacerle transmitir. La API, en borrador, está en docs/API.md.",
            "Ein erster TypeScript-Server über einem simulierten Teilsystem: Zustand, Telemetrie mit Qualität und Aktualität, Alarme, Ereignisse, Konfigurationstransaktionen und fünf Benutzerrollen, mit Tests. Er sagt jedem Aufrufer, wer er ist und was seine Rolle erlaubt, und Tests schlagen fehl, wenn eine Route, eine Berechtigung, ein Fehlercode oder eine Nachricht von den OpenAPI- und AsyncAPI-Verträgen von SYNWAVE-CORE abweicht. Ohne Benutzerdatei kann sich niemand anmelden, er lauscht nur auf dem eigenen Rechner, und keine Anfrage kann ihn zum Senden bringen. Der API-Entwurf steht in docs/API.md.",
            "Un premier serveur TypeScript sur un sous-système simulé : état, télémétrie avec qualité et fraîcheur, alarmes, événements, transactions de configuration et cinq rôles d'utilisateur, avec des tests. Il indique à chaque appelant qui il est et ce que son rôle permet, et les tests échouent quand une route, une permission, un code d'erreur ou un message diffère des contrats OpenAPI et AsyncAPI de SYNWAVE-CORE. Personne ne peut se connecter sans fichier d'utilisateurs, il n'écoute que sur la machine locale et aucune requête ne peut le faire émettre. L'API, à l'état de brouillon, est décrite dans docs/API.md.",
            "Un primo server TypeScript su un sottosistema simulato: stato, telemetria con qualità e attualità, allarmi, eventi, transazioni di configurazione e cinque ruoli utente, con test. Dice a ogni chiamante chi è e cosa permette il suo ruolo, e i test falliscono quando un percorso, un permesso, un codice di errore o un messaggio differisce dai contratti OpenAPI e AsyncAPI di SYNWAVE-CORE. Nessuno può accedere finché non gli si dà un file degli utenti, ascolta solo sul computer locale e nessuna richiesta può farlo trasmettere. L'API, in bozza, è in docs/API.md.",
            "シミュレーションしたサブシステム上で動く最初の TypeScript サーバーです。状態、品質と鮮度を持つテレメトリ、アラーム、イベント、設定トランザクション、5 つのユーザーロール、テストがあります。呼び出し元に本人とロールで許可される操作を返し、ルート、権限、エラーコード、メッセージが SYNWAVE-CORE の OpenAPI・AsyncAPI 契約と食い違うとテストが失敗します。ユーザーファイルを与えるまで誰もログインできず、待ち受けは自機のみで、どの要求でも送信させることはできません。API の草案は docs/API.md にあります。",
            "基于模拟子系统的首个 TypeScript 服务器：状态、带质量和时效的遥测、告警、事件、配置事务以及五种用户角色，并附测试。它会告诉每个调用方其身份及角色所允许的操作；当路由、权限、错误码或消息与 SYNWAVE-CORE 的 OpenAPI 和 AsyncAPI 契约不一致时，测试会失败。在提供用户文件之前任何人都无法登录，它只在本机监听，任何请求都无法让它发射。API 草案见 docs/API.md。",
            "Um primeiro servidor TypeScript sobre um subsistema simulado: estado, telemetria com qualidade e frescura, alarmes, eventos, transações de configuração e cinco funções de utilizador, com testes. Diz a cada chamador quem é e o que a sua função permite, e os testes falham quando uma rota, uma permissão, um código de erro ou uma mensagem difere dos contratos OpenAPI e AsyncAPI do SYNWAVE-CORE. Ninguém consegue entrar sem um ficheiro de utilizadores, só escuta no próprio computador e nenhum pedido o faz emitir. A API, em rascunho, está em docs/API.md."),
    },
    "SYNWAVE-STUDIO": {
        "what": L(
            "The web application to configure and operate SYNWAVE from a computer.",
            "La aplicación web para configurar y operar SYNWAVE desde un ordenador.",
            "Die Webanwendung, um SYNWAVE von einem Computer aus zu konfigurieren und zu bedienen.",
            "L'application web pour configurer et exploiter SYNWAVE depuis un ordinateur.",
            "L'applicazione web per configurare e usare SYNWAVE da un computer.",
            "コンピューターから SYNWAVE を設定・操作する Web アプリケーションです。",
            "用于在电脑上配置和操作 SYNWAVE 的 Web 应用。",
            "A aplicação web para configurar e operar o SYNWAVE a partir de um computador."),
        "fit": L(
            "It talks only to SYNWAVE-SERVER. It cannot enable RF by itself: permission is decided by the server side and, last, by the hardware.",
            "Solo habla con SYNWAVE-SERVER. No puede habilitar RF por sí misma: el permiso lo decide el lado del servidor y, en último término, el hardware.",
            "Sie spricht nur mit SYNWAVE-SERVER. Sie kann HF nicht selbst freigeben: Die Erlaubnis erteilt die Serverseite und zuletzt die Hardware.",
            "Elle ne dialogue qu'avec SYNWAVE-SERVER. Elle ne peut pas activer la RF seule : l'autorisation relève du serveur et, en dernier ressort, du matériel.",
            "Parla solo con SYNWAVE-SERVER. Non può abilitare la RF da sola: il permesso è deciso dal lato server e, in ultima istanza, dall'hardware.",
            "通信相手は SYNWAVE-SERVER のみです。単独で RF を有効にすることはできません。許可はサーバー側が判断し、最終的にはハードウェアが決めます。",
            "它只与 SYNWAVE-SERVER 通信。它无法自行启用射频：许可由服务器端决定，最终由硬件决定。",
            "Só fala com o SYNWAVE-SERVER. Não consegue ativar RF sozinha: a permissão é decidida pelo servidor e, em última instância, pelo hardware."),
        "today": L(
            "A first Studio over the draft API of SYNWAVE-SERVER, tried against its simulated subsystem: sign-in with a token, offering only what the role of the user may do, dashboard with telemetry quality and freshness, alarms with acknowledgement and clearing of latched faults, a request to mute RF, events and the configuration transaction with its guards, in eight languages. A permanent header stays in view with a transmitter status panel (state, RF condition, a telemetry summary that warns when readings are old, and the active alarms), and the request to mute RF is always within reach. A contract test checks that every route, body and error code the client uses is in the SYNWAVE-CORE contract and in the TypeScript client of SYNWAVE-SDK. The other areas of the menu are still empty. No action leads to transmission. Running it is described in docs/USAGE.md.",
            "Un primer Studio sobre la API en borrador de SYNWAVE-SERVER, probado contra su subsistema simulado: acceso con token, ofreciendo solo lo que el rol del usuario puede hacer, panel con calidad y frescura de la telemetría, alarmas con reconocimiento y borrado de fallos enclavados, petición de silencio RF, eventos y la transacción de configuración con sus guardas, en ocho idiomas. Una cabecera permanente siempre a la vista con un panel de estado del transmisor (estado, condición de RF, resumen de la telemetría que avisa cuando las lecturas son antiguas y las alarmas activas), y la petición de silencio RF siempre al alcance. Una prueba de contrato comprueba que cada ruta, cuerpo y código de error que usa el cliente está en el contrato de SYNWAVE-CORE y en el cliente TypeScript de SYNWAVE-SDK. Las demás áreas del menú siguen vacías. Ninguna acción lleva a transmitir. Cómo ponerlo en marcha está en docs/USAGE.md.",
            "Ein erstes Studio über dem API-Entwurf von SYNWAVE-SERVER, gegen dessen simuliertes Teilsystem erprobt: Anmeldung mit Token, angeboten wird nur, was die Rolle des Benutzers darf, Übersicht mit Qualität und Aktualität der Telemetrie, Alarme mit Quittierung und Löschen gespeicherter Fehler, Anforderung der HF-Stummschaltung, Ereignisse und die Konfigurationstransaktion mit ihren Schutzbedingungen, in acht Sprachen. Eine dauerhafte Kopfzeile bleibt im Blick, mit einem Statuspanel des Senders (Zustand, HF-Bedingung, eine Telemetriezusammenfassung, die vor veralteten Messwerten warnt, und die aktiven Alarme); die Anforderung der HF-Stummschaltung ist immer erreichbar. Ein Vertragstest prüft, dass jede Route, jeder Body und jeder Fehlercode des Clients im Vertrag von SYNWAVE-CORE und im TypeScript-Client von SYNWAVE-SDK steht. Die übrigen Bereiche des Menüs sind noch leer. Keine Aktion führt zum Senden. Der Start ist in docs/USAGE.md beschrieben.",
            "Un premier Studio sur l'API à l'état de brouillon de SYNWAVE-SERVER, essayé contre son sous-système simulé : connexion par jeton, seul ce que le rôle de l'utilisateur permet est proposé, tableau de bord avec qualité et fraîcheur de la télémétrie, alarmes avec acquittement et effacement des défauts verrouillés, demande de coupure RF, événements et transaction de configuration avec ses gardes, en huit langues. Un en-tête permanent reste visible avec un panneau d'état de l'émetteur (état, condition RF, résumé de la télémétrie qui avertit quand les mesures sont anciennes, et alarmes actives), et la demande de coupure RF est toujours à portée. Un test de contrat vérifie que chaque route, corps et code d'erreur utilisé par le client figure dans le contrat de SYNWAVE-CORE et dans le client TypeScript de SYNWAVE-SDK. Les autres domaines du menu sont encore vides. Aucune action ne mène à l'émission. Le lancement est décrit dans docs/USAGE.md.",
            "Un primo Studio sull'API in bozza di SYNWAVE-SERVER, provato contro il suo sottosistema simulato: accesso con token, è offerto solo ciò che il ruolo dell'utente può fare, pannello con qualità e attualità della telemetria, allarmi con riconoscimento e cancellazione dei guasti memorizzati, richiesta di silenziamento RF, eventi e transazione di configurazione con le sue protezioni, in otto lingue. Un'intestazione permanente resta in vista con un pannello di stato del trasmettitore (stato, condizione RF, riepilogo della telemetria che avvisa quando le letture sono vecchie, e allarmi attivi), e la richiesta di silenziamento RF è sempre a portata di mano. Un test di contratto verifica che ogni percorso, corpo e codice di errore usato dal client sia nel contratto di SYNWAVE-CORE e nel client TypeScript di SYNWAVE-SDK. Le altre aree del menu sono ancora vuote. Nessuna azione porta a trasmettere. Come avviarlo è descritto in docs/USAGE.md.",
            "SYNWAVE-SERVER の草案 API を使う最初の Studio で、シミュレーションしたサブシステムで試しています。トークンによるサインイン（ユーザーのロールで実行できる操作だけを表示）、テレメトリの品質と鮮度を示すダッシュボード、アラームの確認と保持された故障の解除、RF ミュートの要求、イベント、ガード付きの設定トランザクションを 8 言語で備えます。常時表示のヘッダーに送信機のステータスパネル（状態、RF 条件、測定値が古いと警告するテレメトリの要約、有効なアラーム）があり、RF ミュートの要求はいつでも押せます。契約テストにより、クライアントが使う全ルート、ボディ、エラーコードが SYNWAVE-CORE の契約と SYNWAVE-SDK の TypeScript クライアントに存在することを確認します。メニューの他の領域はまだ空です。どの操作も送信にはつながりません。起動方法は docs/USAGE.md にあります。",
            "基于 SYNWAVE-SERVER 草案 API 的首个 Studio，已在其模拟子系统上试用：令牌登录（只提供用户角色可以执行的操作）、带遥测质量与时效的仪表板、确认告警与清除锁存故障、请求射频静音、事件，以及带防护条件的配置事务，支持八种语言。页眉始终可见，其中有发射机状态面板（状态、射频条件、在读数过旧时发出警告的遥测摘要以及活动告警），请求射频静音的操作始终触手可及。契约测试会检查客户端用到的每条路由、请求体和错误码是否都在 SYNWAVE-CORE 的契约和 SYNWAVE-SDK 的 TypeScript 客户端中。菜单中的其他功能区仍为空白。任何操作都不会导致发射。运行方法见 docs/USAGE.md。",
            "Um primeiro Studio sobre a API em rascunho do SYNWAVE-SERVER, experimentado contra o seu subsistema simulado: acesso com token, apresentando só o que a função do utilizador pode fazer, painel com qualidade e frescura da telemetria, alarmes com reconhecimento e limpeza de avarias retidas, pedido de silêncio de RF, eventos e a transação de configuração com as suas guardas, em oito idiomas. Um cabeçalho permanente fica sempre à vista, com um painel de estado do emissor (estado, condição de RF, resumo da telemetria que avisa quando as leituras são antigas, e alarmes ativos), e o pedido de silêncio de RF está sempre à mão. Um teste de contrato verifica que cada rota, corpo e código de erro usado pelo cliente consta do contrato do SYNWAVE-CORE e do cliente TypeScript do SYNWAVE-SDK. As restantes áreas do menu continuam vazias. Nenhuma ação leva a emitir. Como o pôr a funcionar está em docs/USAGE.md."),
    },
    "SYNWAVE-HMI": {
        "what": L(
            "The local console of the equipment, on an ESP32-P4 touch display.",
            "La consola local del equipo, en una pantalla táctil ESP32-P4.",
            "Die lokale Bedienkonsole des Geräts auf einem ESP32-P4-Touchdisplay.",
            "La console locale de l'équipement, sur un écran tactile ESP32-P4.",
            "La console locale dell'apparato, su un display touch ESP32-P4.",
            "ESP32-P4 タッチディスプレイ上の、装置のローカル操作卓です。",
            "设备的本地控制台，运行在 ESP32-P4 触摸屏上。",
            "A consola local do equipamento, num ecrã tátil ESP32-P4."),
        "fit": L(
            "It reaches the compute module over a dedicated USB link, without a network address. It is not a safety element: a stale value is shown as stale, never as zero or as good.",
            "Llega al módulo de cómputo por un enlace USB dedicado, sin dirección de red. No es un elemento de seguridad: un dato caducado se muestra como caducado, nunca como cero ni como correcto.",
            "Es erreicht das Rechenmodul über eine eigene USB-Verbindung ohne Netzwerkadresse. Es ist kein Sicherheitselement: Veraltete Werte erscheinen als veraltet, nie als null oder gültig.",
            "Elle atteint le module de calcul par une liaison USB dédiée, sans adresse réseau. Ce n'est pas un élément de sécurité : une valeur périmée est affichée comme telle, jamais comme zéro ou valide.",
            "Raggiunge il modulo di calcolo con un collegamento USB dedicato, senza indirizzo di rete. Non è un elemento di sicurezza: un dato scaduto è mostrato come scaduto, mai come zero o valido.",
            "ネットワークアドレスを持たない専用 USB 接続で演算モジュールとつながります。安全要素ではありません。古い値は古いと表示し、ゼロや正常としては表示しません。",
            "它通过专用 USB 链路连接计算模块，不使用网络地址。它不是安全部件：过期数据会标记为过期，绝不显示为零或正常。",
            "Chega ao módulo de computação por uma ligação USB dedicada, sem endereço de rede. Não é um elemento de segurança: um valor desatualizado aparece como tal, nunca como zero nem como bom."),
        "today": L(
            "A host-tested C++ core with the freshness rule and the front-panel LED control (state to colour and pattern, brightness and current limits read from the configuration file, an abstract strip driver with a simulator), and a minimal ESP-IDF application that only starts and logs. Only the simulator has run: no screen driver and no LED driver for the real strips yet.",
            "Un núcleo C++ probado en el ordenador con la regla de caducidad y el control de los LED del frontal (estado a color y patrón, límites de brillo y de corriente leídos del fichero de configuración, un controlador abstracto de tira con simulador), y una aplicación ESP-IDF mínima que solo arranca y escribe en el registro. Solo se ha ejecutado el simulador: todavía sin controlador de pantalla ni de las tiras reales.",
            "Ein auf dem Rechner getesteter C++-Kern mit der Aktualitätsregel und der LED-Steuerung der Frontplatte (Zustand zu Farbe und Muster, Helligkeits- und Stromgrenzen aus der Konfigurationsdatei, ein abstrakter Streifentreiber mit Simulator) und eine minimale ESP-IDF-Anwendung, die nur startet und protokolliert. Nur der Simulator wurde ausgeführt: noch kein Displaytreiber und kein Treiber für die echten Streifen.",
            "Un cœur C++ testé sur ordinateur avec la règle de fraîcheur et la commande des LED de la façade (état vers couleur et motif, limites de luminosité et de courant lues dans le fichier de configuration, un pilote de bandeau abstrait avec simulateur), et une application ESP-IDF minimale qui démarre et journalise seulement. Seul le simulateur a tourné : pas encore de pilote d'écran ni de pilote des vrais bandeaux.",
            "Un nucleo C++ testato sul computer con la regola di validità temporale e il controllo dei LED del frontale (stato verso colore e schema, limiti di luminosità e di corrente letti dal file di configurazione, un driver astratto per le strisce con simulatore) e un'applicazione ESP-IDF minima che si avvia e scrive nel log. È stato eseguito solo il simulatore: ancora senza driver del display né delle strisce reali.",
            "鮮度ルールと前面パネル LED の制御（状態から色とパターンへの変換、設定ファイルから読む明るさと電流の上限、シミュレーター付きの抽象ストリップドライバー）を持つ PC 上でテスト済みの C++ コアと、起動してログを出すだけの最小 ESP-IDF アプリがあります。実行済みなのはシミュレーターだけで、画面ドライバーも実機ストリップ用ドライバーもまだありません。",
            "一个在主机上测试过的 C++ 内核，含数据时效规则和前面板 LED 控制（状态到颜色与图案、从配置文件读取的亮度与电流上限、带模拟器的抽象灯带驱动），以及只启动并写日志的最小 ESP-IDF 应用。目前只运行过模拟器：尚无屏幕驱动，也没有真实灯带的驱动。",
            "Um núcleo C++ testado no computador com a regra de validade dos dados e o controlo dos LED da frente (estado para cor e padrão, limites de brilho e de corrente lidos do ficheiro de configuração, um controlador abstrato de fita com simulador) e uma aplicação ESP-IDF mínima que apenas arranca e regista. Só o simulador foi executado: ainda sem controlador de ecrã nem das fitas reais."),
    },
    "SYNWAVE-ANDROID": {
        "what": L(
            "The Android application to supervise and control SYNWAVE from a phone or tablet.",
            "La aplicación Android para supervisar y controlar SYNWAVE desde un móvil o una tableta.",
            "Die Android-App, um SYNWAVE vom Telefon oder Tablet aus zu überwachen und zu steuern.",
            "L'application Android pour superviser et piloter SYNWAVE depuis un téléphone ou une tablette.",
            "L'app Android per supervisionare e controllare SYNWAVE da telefono o tablet.",
            "スマートフォンやタブレットから SYNWAVE を監視・操作する Android アプリです。",
            "用手机或平板监控和控制 SYNWAVE 的 Android 应用。",
            "A aplicação Android para supervisionar e controlar o SYNWAVE a partir de um telemóvel ou tablet."),
        "fit": L(
            "It is a client of SYNWAVE-SERVER with no access to hardware buses. Critical orders are never queued while there is no connection.",
            "Es un cliente de SYNWAVE-SERVER sin acceso a los buses del hardware. Las órdenes críticas nunca se encolan cuando no hay conexión.",
            "Sie ist ein Client von SYNWAVE-SERVER ohne Zugriff auf Hardwarebusse. Kritische Befehle werden ohne Verbindung nie zwischengespeichert.",
            "C'est un client de SYNWAVE-SERVER sans accès aux bus matériels. Les ordres critiques ne sont jamais mis en file sans connexion.",
            "È un client di SYNWAVE-SERVER senza accesso ai bus hardware. I comandi critici non vengono mai messi in coda senza connessione.",
            "SYNWAVE-SERVER のクライアントで、ハードウェアのバスには触れません。接続がない間、重要な命令を溜め込むことはありません。",
            "它是 SYNWAVE-SERVER 的客户端，不访问硬件总线。无连接时绝不缓存关键指令。",
            "É um cliente do SYNWAVE-SERVER sem acesso aos barramentos do hardware. As ordens críticas nunca são postas em fila sem ligação."),
        "today": L(
            "Server address settings over the equipment network (Ethernet) and over the Wi-Fi of the wall screen, and the connection state with the age of the last answer, over HTTPS only and with no token or order sent. Eight languages and unit tests. It builds in GitHub Actions only.",
            "Ajustes de la dirección del servidor por la red del equipo (Ethernet) y por la Wi-Fi de la pantalla, y el estado de la conexión con la antigüedad de la última respuesta, solo por HTTPS y sin enviar token ni órdenes. Ocho idiomas y pruebas unitarias. Se compila solo en GitHub Actions.",
            "Einstellungen der Serveradresse im Gerätenetz (Ethernet) und über das WLAN des Wandbildschirms sowie der Verbindungszustand mit dem Alter der letzten Antwort, nur über HTTPS und ohne Token oder Befehle zu senden. Acht Sprachen und Unit-Tests. Gebaut wird nur in GitHub Actions.",
            "Réglages de l'adresse du serveur sur le réseau de l'équipement (Ethernet) et par le Wi-Fi de l'écran mural, et état de la connexion avec l'âge de la dernière réponse, uniquement en HTTPS et sans envoyer de jeton ni d'ordre. Huit langues et tests unitaires. La compilation se fait uniquement sur GitHub Actions.",
            "Impostazioni dell'indirizzo del server sulla rete dell'apparato (Ethernet) e tramite il Wi-Fi dello schermo a parete, e lo stato della connessione con l'età dell'ultima risposta, solo su HTTPS e senza inviare token né comandi. Otto lingue e test unitari. Si compila solo su GitHub Actions.",
            "機器ネットワーク（イーサネット）と壁面画面の Wi-Fi それぞれのサーバーアドレス設定と、最後の応答からの経過時間を含む接続状態を表示します。HTTPS のみを使い、トークンや命令は送りません。8 言語対応で単体テストがあります。ビルドは GitHub Actions のみです。",
            "可设置经设备网络（以太网）和壁挂屏幕 Wi-Fi 访问的服务器地址，并显示连接状态和最后一次应答的时间；仅使用 HTTPS，不发送令牌或指令。支持八种语言并附单元测试。仅在 GitHub Actions 中构建。",
            "Definições do endereço do servidor na rede do equipamento (Ethernet) e pelo Wi-Fi do ecrã de parede, e o estado da ligação com a antiguidade da última resposta, apenas por HTTPS e sem enviar token nem ordens. Oito idiomas e testes unitários. Compila apenas no GitHub Actions."),
    },
    "SYNWAVE-WATCH-ANDROID": {
        "what": L(
            "The Wear OS application for alerts and a short status summary on the wrist.",
            "La aplicación Wear OS para alertas y un resumen breve del estado en la muñeca.",
            "Die Wear-OS-App für Warnungen und eine kurze Statusübersicht am Handgelenk.",
            "L'application Wear OS pour les alertes et un bref résumé de l'état au poignet.",
            "L'app Wear OS per avvisi e un breve riepilogo dello stato al polso.",
            "手首でアラートと簡単な状態を確認する Wear OS アプリです。",
            "在手腕上查看警报和简要状态的 Wear OS 应用。",
            "A aplicação Wear OS para alertas e um resumo breve do estado no pulso."),
        "fit": L(
            "It only shows alerts, summaries and acknowledgements. Frequency, power, users and firmware are never changed from the watch.",
            "Solo muestra alertas, resúmenes y acuses de recibo. Desde el reloj nunca se cambian frecuencia, potencia, usuarios ni firmware.",
            "Sie zeigt nur Warnungen, Übersichten und Quittierungen. Frequenz, Leistung, Benutzer und Firmware werden nie von der Uhr aus geändert.",
            "Elle n'affiche que des alertes, des résumés et des acquittements. La fréquence, la puissance, les utilisateurs et le micrologiciel ne se modifient jamais depuis la montre.",
            "Mostra solo avvisi, riepiloghi e conferme di lettura. Frequenza, potenza, utenti e firmware non si cambiano mai dall'orologio.",
            "アラート、要約、確認操作だけを扱います。周波数、出力、ユーザー、ファームウェアを時計から変更することはありません。",
            "它只显示警报、摘要和确认操作。频率、功率、用户和固件绝不从手表上更改。",
            "Só mostra alertas, resumos e confirmações. A frequência, a potência, os utilizadores e o firmware nunca são alterados a partir do relógio."),
        "today": L(
            "A Kotlin core with the alert inbox and its tests, and a Wear OS screen that only says there is no link. No phone or server link yet.",
            "Un núcleo Kotlin con la bandeja de alertas y sus pruebas, y una pantalla Wear OS que solo indica que no hay enlace. Todavía sin enlace con el móvil ni el servidor.",
            "Ein Kotlin-Kern mit dem Warnungseingang und Tests sowie ein Wear-OS-Bildschirm, der nur anzeigt, dass keine Verbindung besteht. Noch keine Verbindung zu Telefon oder Server.",
            "Un cœur Kotlin avec la boîte des alertes et ses tests, et un écran Wear OS qui indique seulement qu'il n'y a pas de liaison. Aucune liaison avec le téléphone ou le serveur pour l'instant.",
            "Un nucleo Kotlin con la casella degli avvisi e i relativi test, e una schermata Wear OS che dice solo che non c'è collegamento. Ancora nessun collegamento con telefono o server.",
            "アラート受信箱とそのテストを持つ Kotlin コアと、接続がないことだけを表示する Wear OS 画面があります。電話やサーバーとの接続はまだありません。",
            "一个带警报收件箱及测试的 Kotlin 内核，以及只提示未连接的 Wear OS 界面。尚未与手机或服务器建立连接。",
            "Um núcleo Kotlin com a caixa de alertas e os seus testes, e um ecrã Wear OS que apenas indica que não há ligação. Ainda sem ligação ao telemóvel ou ao servidor."),
    },
    "SYNWAVE-MEDIA": {
        "what": L(
            "Media ingest: sources, buffers, resampling and metadata before encoding.",
            "Ingesta de medios: fuentes, búferes, remuestreo y metadatos antes de codificar.",
            "Medieneingang: Quellen, Puffer, Resampling und Metadaten vor der Codierung.",
            "Acquisition des médias : sources, tampons, rééchantillonnage et métadonnées avant l'encodage.",
            "Acquisizione dei contenuti: sorgenti, buffer, ricampionamento e metadati prima della codifica.",
            "メディアの取り込み。符号化の前段となる入力、バッファ、リサンプリング、メタデータを担当します。",
            "媒体接入：编码之前的信号源、缓冲、重采样和元数据。",
            "Ingestão de média: fontes, buffers, reamostragem e metadados antes da codificação."),
        "fit": L(
            "It feeds SYNWAVE-ENCODER and follows the contracts of SYNWAVE-CORE. The inputs of the first version are RTP, AES67, SRT and Icecast/HTTP, plus DAB streams already coded (ETI and EDI); AES3, analogue audio and MPX come through optional modules.",
            "Alimenta a SYNWAVE-ENCODER y sigue los contratos de SYNWAVE-CORE. Las entradas de la primera versión son RTP, AES67, SRT e Icecast/HTTP, además de flujos DAB ya codificados (ETI y EDI); AES3, audio analógico y MPX entran por módulos opcionales.",
            "Es speist SYNWAVE-ENCODER und folgt den Verträgen von SYNWAVE-CORE. Die Eingänge der ersten Version sind RTP, AES67, SRT und Icecast/HTTP sowie bereits kodierte DAB-Ströme (ETI und EDI); AES3, analoges Audio und MPX kommen über optionale Module.",
            "Il alimente SYNWAVE-ENCODER et suit les contrats de SYNWAVE-CORE. Les entrées de la première version sont RTP, AES67, SRT et Icecast/HTTP, ainsi que des flux DAB déjà codés (ETI et EDI) ; AES3, l'audio analogique et le MPX passent par des modules optionnels.",
            "Alimenta SYNWAVE-ENCODER e segue i contratti di SYNWAVE-CORE. Gli ingressi della prima versione sono RTP, AES67, SRT e Icecast/HTTP, oltre a flussi DAB già codificati (ETI ed EDI); AES3, audio analogico e MPX entrano tramite moduli opzionali.",
            "SYNWAVE-ENCODER に音声を供給し、SYNWAVE-CORE の契約に従います。最初の版の入力は RTP、AES67、SRT、Icecast/HTTP と、符号化済みの DAB ストリーム（ETI と EDI）です。AES3、アナログ音声、MPX はオプションモジュールから入ります。",
            "它向 SYNWAVE-ENCODER 供给数据，并遵循 SYNWAVE-CORE 的契约。首个版本的输入为 RTP、AES67、SRT、Icecast/HTTP，以及已编码的 DAB 流（ETI 和 EDI）；AES3、模拟音频和 MPX 通过可选模块接入。",
            "Alimenta o SYNWAVE-ENCODER e segue os contratos do SYNWAVE-CORE. As entradas da primeira versão são RTP, AES67, SRT e Icecast/HTTP, além de fluxos DAB já codificados (ETI e EDI); AES3, áudio analógico e MPX entram por módulos opcionais."),
        "today": L(
            "- A bounded sample buffer in C++ that counts what it has to drop, with tests.\n"
            "- A high-quality resampler (polyphase, Kaiser window) from the usual input rates (32, 44.1, 48, 88.2 and 96 kHz) to 192 kHz or the rate the encoder asks for, with a declared latency, settings from a configuration text and host tests on synthetic signals. See `docs/RESAMPLER.md`, which also fixes the format of the frames handed to SYNWAVE-ENCODER.\n\n"
            "Nothing has run on SYNWAVE hardware.",
            "- Un búfer de muestras acotado en C++ que cuenta lo que tiene que descartar, con pruebas.\n"
            "- Un remuestreador de alta calidad (polifásico, ventana Kaiser) desde las frecuencias de entrada habituales (32, 44,1, 48, 88,2 y 96 kHz) hasta 192 kHz o la frecuencia que pida el codificador, con latencia declarada, ajustes desde un texto de configuración y pruebas en el equipo anfitrión con señales sintéticas. Véase `docs/RESAMPLER.md`, que también fija el formato de las tramas que se entregan a SYNWAVE-ENCODER.\n\n"
            "Nada se ha ejecutado en hardware SYNWAVE.",
            "- Ein begrenzter Sample-Puffer in C++, der Verworfenes zählt, mit Tests.\n"
            "- Ein hochwertiger Resampler (polyphasig, Kaiser-Fenster) von den üblichen Eingangsraten (32, 44,1, 48, 88,2 und 96 kHz) auf 192 kHz oder die vom Encoder verlangte Rate, mit angegebener Latenz, Einstellungen aus einem Konfigurationstext und Host-Tests mit synthetischen Signalen. Siehe `docs/RESAMPLER.md`; dort ist auch das Format der Frames festgelegt, die an SYNWAVE-ENCODER übergeben werden.\n\n"
            "Auf SYNWAVE-Hardware ist noch nichts gelaufen.",
            "- Un tampon d'échantillons borné en C++ qui compte ce qu'il doit rejeter, avec des tests.\n"
            "- Un rééchantillonneur de haute qualité (polyphasé, fenêtre de Kaiser) des fréquences d'entrée usuelles (32, 44,1, 48, 88,2 et 96 kHz) vers 192 kHz ou la fréquence demandée par l'encodeur, avec une latence déclarée, des réglages lus dans un texte de configuration et des tests sur machine hôte avec des signaux synthétiques. Voir `docs/RESAMPLER.md`, qui fixe aussi le format des trames remises à SYNWAVE-ENCODER.\n\n"
            "Rien n'a encore tourné sur du matériel SYNWAVE.",
            "- Un buffer di campioni limitato in C++ che conta ciò che deve scartare, con test.\n"
            "- Un ricampionatore di alta qualità (polifase, finestra di Kaiser) dalle frequenze di ingresso usuali (32, 44,1, 48, 88,2 e 96 kHz) a 192 kHz o alla frequenza richiesta dall'encoder, con latenza dichiarata, impostazioni da un testo di configurazione e test sull'host con segnali sintetici. Vedi `docs/RESAMPLER.md`, che fissa anche il formato delle trame consegnate a SYNWAVE-ENCODER.\n\n"
            "Nulla è ancora stato eseguito su hardware SYNWAVE.",
            "- 破棄した数を数える、上限付きの C++ サンプルバッファとそのテストがあります。\n"
            "- 一般的な入力レート（32、44.1、48、88.2、96 kHz）から 192 kHz、またはエンコーダーが求めるレートへ変換する高品質リサンプラー（ポリフェーズ、カイザー窓）があります。遅延を明示し、設定はテキストから読み込み、ホスト上の合成信号でテストしています。詳細と SYNWAVE-ENCODER に渡すフレームの形式は `docs/RESAMPLER.md` にあります。\n\n"
            "SYNWAVE のハードウェア上ではまだ何も動かしていません。",
            "- 一个有界的 C++ 采样缓冲区，会统计被丢弃的数量，并附带测试。\n"
            "- 一个高质量重采样器（多相、凯泽窗），可将常见输入采样率（32、44.1、48、88.2 和 96 kHz）转换为 192 kHz 或编码器要求的采样率，声明了延迟，设置来自配置文本，并在主机上用合成信号测试。详见 `docs/RESAMPLER.md`，其中也规定了交给 SYNWAVE-ENCODER 的帧格式。\n\n"
            "尚未在 SYNWAVE 硬件上运行过任何内容。",
            "- Um buffer de amostras limitado em C++ que conta o que tem de descartar, com testes.\n"
            "- Um reamostrador de alta qualidade (polifásico, janela de Kaiser) das taxas de entrada habituais (32, 44,1, 48, 88,2 e 96 kHz) para 192 kHz ou a taxa que o codificador pedir, com latência declarada, definições lidas de um texto de configuração e testes no computador com sinais sintéticos. Veja `docs/RESAMPLER.md`, que também fixa o formato das tramas entregues ao SYNWAVE-ENCODER.\n\n"
            "Ainda nada correu em hardware SYNWAVE."),
    },
    "SYNWAVE-ENCODER": {
        "what": L(
            "The encoding engines of SYNWAVE, developed by the project.",
            "Los motores de codificación de SYNWAVE, desarrollados por el proyecto.",
            "Die projekteigenen Codierungs-Engines von SYNWAVE.",
            "Les moteurs d'encodage de SYNWAVE, développés par le projet.",
            "I motori di codifica di SYNWAVE, sviluppati dal progetto.",
            "プロジェクトで独自開発する SYNWAVE の符号化エンジンです。",
            "SYNWAVE 项目自主开发的编码引擎。",
            "Os motores de codificação do SYNWAVE, desenvolvidos pelo projeto."),
        "fit": L(
            "It takes samples from SYNWAVE-MEDIA and hands frames to SYNWAVE-MUX. The equipment includes no DAB+ codec: a DAB multiplex arrives already coded (ETI or EDI) and each user can add a DAB+ encoder. The first version is to have a full multiband audio processor for FM, not written yet.",
            "Toma las muestras de SYNWAVE-MEDIA y entrega las tramas a SYNWAVE-MUX. El equipo no incluye códec DAB+: el múltiplex DAB llega ya codificado (ETI o EDI) y cada usuario puede añadir un codificador DAB+. La primera versión debe llevar un procesador de audio multibanda completo para FM, todavía sin escribir.",
            "Es übernimmt Samples von SYNWAVE-MEDIA und übergibt Frames an SYNWAVE-MUX. Das Gerät enthält keinen DAB+-Codec: ein DAB-Multiplex kommt bereits kodiert an (ETI oder EDI), und jeder Nutzer kann einen DAB+-Encoder ergänzen. Die erste Version soll einen vollständigen Multiband-Audioprozessor für FM haben, der noch nicht geschrieben ist.",
            "Il reçoit les échantillons de SYNWAVE-MEDIA et remet les trames à SYNWAVE-MUX. L'équipement n'inclut aucun codec DAB+ : le multiplex DAB arrive déjà codé (ETI ou EDI) et chaque utilisateur peut ajouter un encodeur DAB+. La première version doit avoir un processeur audio multibande complet pour la FM, pas encore écrit.",
            "Riceve i campioni da SYNWAVE-MEDIA e consegna le trame a SYNWAVE-MUX. L'apparato non include alcun codec DAB+: il multiplex DAB arriva già codificato (ETI o EDI) e ogni utente può aggiungere un codificatore DAB+. La prima versione deve avere un processore audio multibanda completo per la FM, non ancora scritto.",
            "SYNWAVE-MEDIA からサンプルを受け取り、SYNWAVE-MUX にフレームを渡します。装置は DAB+ コーデックを含みません。DAB 多重は符号化済み（ETI または EDI）で届き、利用者は各自 DAB+ エンコーダーを追加できます。最初の版には FM 用の本格的なマルチバンド音声プロセッサを載せる予定ですが、まだ書かれていません。",
            "它从 SYNWAVE-MEDIA 取得采样，并把帧交给 SYNWAVE-MUX。设备不包含 DAB+ 编解码器：DAB 复用以已编码形式（ETI 或 EDI）到达，用户可自行添加 DAB+ 编码器。首个版本应为 FM 提供完整的多段音频处理器，目前尚未编写。",
            "Recebe as amostras do SYNWAVE-MEDIA e entrega as tramas ao SYNWAVE-MUX. O equipamento não inclui codec DAB+: o multiplex DAB chega já codificado (ETI ou EDI) e cada utilizador pode acrescentar um codificador DAB+. A primeira versão deve ter um processador de áudio multibanda completo para FM, ainda por escrever."),
        "sections": (
            (L("Scope of the first laboratory step",
               "Alcance del primer paso de laboratorio",
               "Umfang des ersten Laborschritts",
               "Périmètre de la première étape de laboratoire",
               "Ambito del primo passo di laboratorio",
               "最初の実験段階の範囲",
               "第一个实验室阶段的范围",
               "Âmbito do primeiro passo de laboratório"),
             L("FM only, one carrier, no power amplifier. The work starts on the FM path (stereo audio prepared for the composite) and on a DAB+ data model at the same time. SYNWAVE-MUX makes the FM composite and the RDS data; this repository only codes and prepares audio and service signalling.",
               "Solo FM, una portadora, sin amplificador de potencia. El trabajo empieza a la vez por el camino FM (audio estéreo preparado para el compuesto) y por un modelo de datos DAB+. SYNWAVE-MUX hace el compuesto FM y los datos RDS; este repositorio solo codifica y prepara el audio y la señalización de servicios.",
               "Nur FM, ein Träger, kein Leistungsverstärker. Die Arbeit beginnt gleichzeitig beim FM-Pfad (für das Composite aufbereitetes Stereo-Audio) und bei einem DAB+-Datenmodell. SYNWAVE-MUX erzeugt das FM-Composite und die RDS-Daten; dieses Repository codiert und bereitet nur Audio und Dienstsignalisierung auf.",
               "FM seulement, une porteuse, pas d'amplificateur de puissance. Le travail commence en même temps par le chemin FM (audio stéréo préparé pour le composite) et par un modèle de données DAB+. SYNWAVE-MUX fabrique le composite FM et les données RDS ; ce dépôt ne fait que coder et préparer l'audio et la signalisation des services.",
               "Solo FM, una portante, nessun amplificatore di potenza. Il lavoro parte contemporaneamente dal percorso FM (audio stereo preparato per il composito) e da un modello di dati DAB+. SYNWAVE-MUX produce il composito FM e i dati RDS; questo repository si limita a codificare e preparare l'audio e la segnalazione dei servizi.",
               "FM のみ、搬送波は 1 つ、電力増幅器なし。作業は FM 経路（コンポジット用に整えたステレオ音声）と DAB+ のデータモデルから同時に始めます。FM コンポジットと RDS データは SYNWAVE-MUX が作り、このリポジトリは音声とサービス信号の符号化と準備だけを行います。",
               "仅 FM、单载波、无功率放大器。工作同时从 FM 路径（为复合信号准备的立体声音频）和 DAB+ 数据模型开始。FM 复合信号和 RDS 数据由 SYNWAVE-MUX 生成；本仓库只负责音频编码以及业务信令的准备。",
               "Apenas FM, uma portadora, sem amplificador de potência. O trabalho começa ao mesmo tempo pelo caminho FM (áudio estéreo preparado para o composto) e por um modelo de dados DAB+. O SYNWAVE-MUX faz o composto FM e os dados RDS; este repositório apenas codifica e prepara o áudio e a sinalização de serviços.")),
            (L(
                  'Pluggable codec interface',
                  'Interfaz de códec enchufable',
                  'Einsteckbare Codec-Schnittstelle',
                  'Interface de codec enfichable',
                  'Interfaccia codec collegabile',
                  '差し替え可能なコーデックインターフェース',
                  '可插拔的编解码器接口',
                  'Interface de codec encaixável'),
              L(
                  '`include/synwave/codec.hpp` defines how an audio codec is attached. SYNWAVE does not ship, link or distribute any real audio codec: DAB+ audio needs HE-AAC, and every open encoder for it carries licence or patent conditions that are not compatible with the GPL of this project. The interface lets the DAB+ frame assembly (SYNWAVE-MUX builds the FIC, the MSC and the ensemble) be written and tested without one, and lets a user plug in a codec of their own choice, supplied separately and never added to this repository.\n\n- `CodecConfig`: PCM sample rate, channels (1 or 2), target bit rate (8 to 384 kbps) and samples per channel in one frame (960 is the DAB+ frame length). `validate()` checks the ranges.\n- `PcmFrame`: one frame of interleaved floats between -1 and +1, exactly `frame_samples * channels` values.\n- `AccessUnit`: the bytes a codec produced for one frame.\n- `Codec` (abstract): `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. Methods that can fail return an empty string on success and the problem otherwise. The state is `Unconfigured`, `Ready` or `Failed`; a failed encode leaves the codec `Failed` and appends nothing, and only `reset()` brings it back.\n- `NullTestCodec` (`null-test`): does not compress. Each access unit is the frame as 16-bit little-endian PCM. It exists only for host tests, reports `test_only()` and is refused by the catalog unless `allow_test_codecs` is on. Never use it to transmit.\n- `CodecCatalog`: creates a configured codec by name from the factories registered in it. The name `none` (the default) creates nothing.\n- `parse_codec_selection()`: reads the codec name, `allow_test_codecs` and the `CodecConfig` values from a configuration text; see `docs/examples/codec.conf`. All values are in the file, none in the code.\n\nA plug-in implements `Codec`, registers a factory in the catalog and is chosen with `codec = <name>`. Nothing of this has run with a real codec or on SYNWAVE hardware.',
                  '`include/synwave/codec.hpp` define cómo se conecta un códec de audio. SYNWAVE no incluye, enlaza ni distribuye ningún códec de audio real: el audio DAB+ necesita HE-AAC, y todo codificador abierto para él tiene condiciones de licencia o patentes incompatibles con la GPL de este proyecto. La interfaz permite escribir y probar sin él el montaje de tramas DAB+ (SYNWAVE-MUX construye el FIC, el MSC y el múltiplex) y permite que cada usuario enchufe el códec que elija, suministrado aparte y nunca añadido a este repositorio.\n\n- `CodecConfig`: frecuencia de muestreo PCM, canales (1 o 2), tasa de bits objetivo (de 8 a 384 kbps) y muestras por canal en una trama (960 es la longitud de trama DAB+). `validate()` comprueba los rangos.\n- `PcmFrame`: una trama de flotantes entrelazados entre -1 y +1, exactamente `frame_samples * channels` valores.\n- `AccessUnit`: los bytes que un códec produjo para una trama.\n- `Codec` (abstracto): `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. Los métodos que pueden fallar devuelven una cadena vacía si todo va bien y el problema en otro caso. El estado es `Unconfigured`, `Ready` o `Failed`; una codificación fallida deja el códec en `Failed` sin añadir nada, y solo `reset()` lo recupera.\n- `NullTestCodec` (`null-test`): no comprime. Cada unidad de acceso es la trama como PCM de 16 bits little-endian. Existe solo para pruebas en el equipo anfitrión, declara `test_only()` y el catálogo lo rechaza salvo que `allow_test_codecs` esté activo. No debe usarse nunca para transmitir.\n- `CodecCatalog`: crea un códec configurado por nombre a partir de las fábricas registradas en él. El nombre `none` (el predeterminado) no crea nada.\n- `parse_codec_selection()`: lee el nombre del códec, `allow_test_codecs` y los valores de `CodecConfig` de un texto de configuración; véase `docs/examples/codec.conf`. Todos los valores están en el fichero, ninguno en el código.\n\nUn complemento implementa `Codec`, registra una fábrica en el catálogo y se elige con `codec = <nombre>`. Nada de esto se ha ejecutado con un códec real ni en hardware SYNWAVE.',
                  '`include/synwave/codec.hpp` legt fest, wie ein Audio-Codec angebunden wird. SYNWAVE liefert, linkt oder verteilt keinen echten Audio-Codec: DAB+-Audio braucht HE-AAC, und jeder offene Encoder dafür hat Lizenz- oder Patentbedingungen, die mit der GPL dieses Projekts nicht vereinbar sind. Die Schnittstelle erlaubt es, den DAB+-Frameaufbau (SYNWAVE-MUX baut FIC, MSC und Ensemble) ohne Codec zu schreiben und zu testen, und lässt Nutzer einen Codec ihrer Wahl einstecken, der getrennt bereitgestellt und nie diesem Repository hinzugefügt wird.\n\n- `CodecConfig`: PCM-Abtastrate, Kanäle (1 oder 2), Zielbitrate (8 bis 384 kbps) und Samples pro Kanal in einem Frame (960 ist die DAB+-Framelänge). `validate()` prüft die Bereiche.\n- `PcmFrame`: ein Frame verschachtelter Gleitkommawerte zwischen -1 und +1, genau `frame_samples * channels` Werte.\n- `AccessUnit`: die Bytes, die ein Codec für einen Frame erzeugt hat.\n- `Codec` (abstrakt): `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. Methoden, die scheitern können, liefern bei Erfolg eine leere Zeichenkette, sonst das Problem. Der Zustand ist `Unconfigured`, `Ready` oder `Failed`; eine fehlgeschlagene Codierung lässt den Codec auf `Failed` und hängt nichts an, nur `reset()` bringt ihn zurück.\n- `NullTestCodec` (`null-test`): komprimiert nicht. Jede Access Unit ist der Frame als 16-Bit-Little-Endian-PCM. Er existiert nur für Host-Tests, meldet `test_only()` und wird vom Katalog abgelehnt, solange `allow_test_codecs` nicht eingeschaltet ist. Niemals zum Senden verwenden.\n- `CodecCatalog`: erzeugt einen konfigurierten Codec per Name aus den darin registrierten Fabriken. Der Name `none` (Standard) erzeugt nichts.\n- `parse_codec_selection()`: liest Codec-Namen, `allow_test_codecs` und die `CodecConfig`-Werte aus einem Konfigurationstext; siehe `docs/examples/codec.conf`. Alle Werte stehen in der Datei, keiner im Code.\n\nEin Plug-in implementiert `Codec`, registriert eine Fabrik im Katalog und wird mit `codec = <Name>` gewählt. Nichts davon ist mit einem echten Codec oder auf SYNWAVE-Hardware gelaufen.',
                  "`include/synwave/codec.hpp` définit comment un codec audio se branche. SYNWAVE ne fournit, ne lie ni ne distribue aucun codec audio réel : l'audio DAB+ exige du HE-AAC, et tout encodeur ouvert pour lui a des conditions de licence ou de brevet incompatibles avec la GPL de ce projet. L'interface permet d'écrire et de tester sans lui l'assemblage des trames DAB+ (SYNWAVE-MUX construit le FIC, le MSC et l'ensemble) et laisse l'utilisateur brancher le codec de son choix, fourni à part et jamais ajouté à ce dépôt.\n\n- `CodecConfig` : fréquence d'échantillonnage PCM, canaux (1 ou 2), débit cible (de 8 à 384 kbps) et échantillons par canal dans une trame (960 est la longueur de trame DAB+). `validate()` vérifie les plages.\n- `PcmFrame` : une trame de flottants entrelacés entre -1 et +1, exactement `frame_samples * channels` valeurs.\n- `AccessUnit` : les octets produits par un codec pour une trame.\n- `Codec` (abstrait) : `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. Les méthodes qui peuvent échouer renvoient une chaîne vide en cas de succès et le problème sinon. L'état est `Unconfigured`, `Ready` ou `Failed` ; un encodage raté laisse le codec en `Failed` sans rien ajouter, et seul `reset()` le remet en état.\n- `NullTestCodec` (`null-test`) : ne compresse pas. Chaque unité d'accès est la trame en PCM 16 bits petit-boutiste. Il n'existe que pour les tests sur machine hôte, déclare `test_only()` et le catalogue le refuse sauf si `allow_test_codecs` est activé. Ne jamais l'utiliser pour émettre.\n- `CodecCatalog` : crée un codec configuré par son nom à partir des fabriques qui y sont enregistrées. Le nom `none` (par défaut) ne crée rien.\n- `parse_codec_selection()` : lit le nom du codec, `allow_test_codecs` et les valeurs de `CodecConfig` dans un texte de configuration ; voir `docs/examples/codec.conf`. Toutes les valeurs sont dans le fichier, aucune dans le code.\n\nUn greffon implémente `Codec`, enregistre une fabrique dans le catalogue et se choisit avec `codec = <nom>`. Rien de tout cela n'a tourné avec un codec réel ni sur du matériel SYNWAVE.",
                  "`include/synwave/codec.hpp` definisce come si collega un codec audio. SYNWAVE non include, collega né distribuisce alcun codec audio reale: l'audio DAB+ richiede HE-AAC, e ogni encoder aperto per esso ha condizioni di licenza o brevetto incompatibili con la GPL di questo progetto. L'interfaccia permette di scrivere e collaudare senza di esso l'assemblaggio delle trame DAB+ (SYNWAVE-MUX costruisce FIC, MSC ed ensemble) e consente all'utente di collegare un codec a sua scelta, fornito a parte e mai aggiunto a questo repository.\n\n- `CodecConfig`: frequenza di campionamento PCM, canali (1 o 2), bit rate obiettivo (da 8 a 384 kbps) e campioni per canale in una trama (960 è la lunghezza della trama DAB+). `validate()` controlla gli intervalli.\n- `PcmFrame`: una trama di valori in virgola mobile interleaved tra -1 e +1, esattamente `frame_samples * channels` valori.\n- `AccessUnit`: i byte prodotti da un codec per una trama.\n- `Codec` (astratto): `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. I metodi che possono fallire restituiscono una stringa vuota se tutto va bene, altrimenti il problema. Lo stato è `Unconfigured`, `Ready` o `Failed`; una codifica fallita lascia il codec in `Failed` senza aggiungere nulla, e solo `reset()` lo ripristina.\n- `NullTestCodec` (`null-test`): non comprime. Ogni unità di accesso è la trama come PCM a 16 bit little-endian. Esiste solo per i test sull'host, dichiara `test_only()` e il catalogo lo rifiuta se `allow_test_codecs` non è attivo. Mai usarlo per trasmettere.\n- `CodecCatalog`: crea un codec configurato per nome dalle fabbriche registrate al suo interno. Il nome `none` (predefinito) non crea nulla.\n- `parse_codec_selection()`: legge il nome del codec, `allow_test_codecs` e i valori di `CodecConfig` da un testo di configurazione; vedi `docs/examples/codec.conf`. Tutti i valori sono nel file, nessuno nel codice.\n\nUn plug-in implementa `Codec`, registra una fabbrica nel catalogo e si sceglie con `codec = <nome>`. Nulla di tutto ciò è stato eseguito con un codec reale né su hardware SYNWAVE.",
                  '`include/synwave/codec.hpp` は音声コーデックの取り付け方を定義します。SYNWAVE は実際の音声コーデックを同梱、リンク、配布しません。DAB+ の音声には HE-AAC が必要で、それを扱うオープンな符号化器はどれも、このプロジェクトの GPL と両立しないライセンスまたは特許の条件を持つためです。このインターフェースにより、コーデックなしで DAB+ フレームの組み立て（SYNWAVE-MUX が FIC、MSC、アンサンブルを作ります）を書いてテストでき、利用者は自分で選んだコーデックを別途入手して差し込めます。そのコーデックがこのリポジトリに追加されることはありません。\n\n- `CodecConfig`：PCM のサンプルレート、チャンネル数（1 または 2）、目標ビットレート（8～384 kbps）、1 フレームのチャンネルあたりサンプル数（DAB+ のフレーム長は 960）。`validate()` が範囲を検査します。\n- `PcmFrame`：-1 から +1 の間のインターリーブ浮動小数点 1 フレーム分で、値の数はちょうど `frame_samples * channels` です。\n- `AccessUnit`：コーデックが 1 フレームについて出力したバイト列です。\n- `Codec`（抽象）：`name()`、`test_only()`、`state()`、`configure()`、`encode()`、`flush()`、`reset()`。失敗しうるメソッドは、成功なら空文字列、そうでなければ問題の内容を返します。状態は `Unconfigured`、`Ready`、`Failed` のいずれかで、符号化に失敗するとコーデックは `Failed` のまま何も追加せず、`reset()` だけが元に戻します。\n- `NullTestCodec`（`null-test`）：圧縮しません。各アクセスユニットは 16 ビットのリトルエンディアン PCM のフレームそのものです。ホストのテスト専用で、`test_only()` を報告し、`allow_test_codecs` がオンでない限りカタログに拒否されます。送信には絶対に使わないでください。\n- `CodecCatalog`：登録されたファクトリから、名前を指定して設定済みのコーデックを作ります。名前 `none`（既定）は何も作りません。\n- `parse_codec_selection()`：コーデック名、`allow_test_codecs`、`CodecConfig` の値を設定テキストから読み込みます（`docs/examples/codec.conf` を参照）。値はすべてファイルにあり、コードには含まれません。\n\nプラグインは `Codec` を実装し、カタログにファクトリを登録して、`codec = <名前>` で選びます。これらは実際のコーデックでも SYNWAVE のハードウェア上でも、まだ動かしていません。',
                  '`include/synwave/codec.hpp` 定义了如何接入音频编解码器。SYNWAVE 不随附、不链接也不分发任何真实的音频编解码器：DAB+ 音频需要 HE-AAC，而针对它的开源编码器都带有与本项目 GPL 不兼容的许可或专利条件。该接口让 DAB+ 帧组装（SYNWAVE-MUX 构建 FIC、MSC 和复用集）可以在没有编解码器的情况下编写和测试，也让用户可以接入自己选择的编解码器，该编解码器单独提供，绝不会加入本仓库。\n\n- `CodecConfig`：PCM 采样率、声道数（1 或 2）、目标比特率（8 至 384 kbps）以及一帧中每声道的采样数（DAB+ 帧长为 960）。`validate()` 检查范围。\n- `PcmFrame`：一帧介于 -1 与 +1 之间的交错浮点数，数量恰好为 `frame_samples * channels`。\n- `AccessUnit`：编解码器为一帧生成的字节。\n- `Codec`（抽象）：`name()`、`test_only()`、`state()`、`configure()`、`encode()`、`flush()`、`reset()`。可能失败的方法成功时返回空字符串，否则返回问题描述。状态为 `Unconfigured`、`Ready` 或 `Failed`；编码失败会使编解码器停留在 `Failed` 且不追加任何内容，只有 `reset()` 能恢复。\n- `NullTestCodec`（`null-test`）：不压缩。每个访问单元就是 16 位小端 PCM 的帧。它仅用于主机测试，会报告 `test_only()`，除非开启 `allow_test_codecs`，否则目录会拒绝它。切勿用它发射。\n- `CodecCatalog`：按名称，从其中注册的工厂创建已配置的编解码器。名称 `none`（默认）不创建任何东西。\n- `parse_codec_selection()`：从配置文本读取编解码器名称、`allow_test_codecs` 和 `CodecConfig` 的值，见 `docs/examples/codec.conf`。所有值都在文件中，代码里没有。\n\n插件实现 `Codec`，在目录中注册一个工厂，并通过 `codec = <名称>` 选择。以上内容尚未在真实编解码器或 SYNWAVE 硬件上运行过。',
                  '`include/synwave/codec.hpp` define como se liga um codec de áudio. O SYNWAVE não inclui, não liga nem distribui nenhum codec de áudio real: o áudio DAB+ precisa de HE-AAC, e todo o codificador aberto para ele tem condições de licença ou de patentes incompatíveis com a GPL deste projeto. A interface permite escrever e testar sem ele a montagem das tramas DAB+ (o SYNWAVE-MUX constrói o FIC, o MSC e o multiplex) e deixa o utilizador encaixar o codec que escolher, fornecido à parte e nunca adicionado a este repositório.\n\n- `CodecConfig`: taxa de amostragem PCM, canais (1 ou 2), débito binário alvo (de 8 a 384 kbps) e amostras por canal numa trama (960 é o comprimento da trama DAB+). `validate()` verifica os intervalos.\n- `PcmFrame`: uma trama de valores de vírgula flutuante entrelaçados entre -1 e +1, exatamente `frame_samples * channels` valores.\n- `AccessUnit`: os bytes que um codec produziu para uma trama.\n- `Codec` (abstrato): `name()`, `test_only()`, `state()`, `configure()`, `encode()`, `flush()`, `reset()`. Os métodos que podem falhar devolvem uma cadeia vazia em caso de sucesso e o problema no caso contrário. O estado é `Unconfigured`, `Ready` ou `Failed`; uma codificação falhada deixa o codec em `Failed` sem acrescentar nada, e só `reset()` o recupera.\n- `NullTestCodec` (`null-test`): não comprime. Cada unidade de acesso é a trama em PCM de 16 bits little-endian. Existe só para testes no computador anfitrião, declara `test_only()` e o catálogo recusa-o a menos que `allow_test_codecs` esteja ativo. Nunca o use para transmitir.\n- `CodecCatalog`: cria um codec configurado pelo nome a partir das fábricas nele registadas. O nome `none` (por omissão) não cria nada.\n- `parse_codec_selection()`: lê o nome do codec, `allow_test_codecs` e os valores de `CodecConfig` de um texto de configuração; veja `docs/examples/codec.conf`. Todos os valores estão no ficheiro, nenhum no código.\n\nUm módulo implementa `Codec`, regista uma fábrica no catálogo e escolhe-se com `codec = <nome>`. Nada disto correu com um codec real nem em hardware SYNWAVE.')),
        ),
        "today": L(
            "- Audio input: interleaved PCM (16-bit, 24-bit, 32-bit float; mono or stereo) converted to floats, with the allowed sample rates taken from a configuration text.\n"
            "- FM path: pre-emphasis of 50 us (default) or 75 us, or none, working at 96 kHz or more; audio at another rate has to be resampled first.\n"
            "- DAB+: a data model of ensemble, services, components and dynamic label text, with validation and a text reader. No DAB+ coding.\n"
            "- A codec registry in C++ that reports that no codec is available yet, and the pluggable codec interface described above. There is no real audio codec.\n\n"
            "All settings come from configuration texts, see `docs/examples/`. Everything runs on a host with synthetic data; nothing has run on SYNWAVE hardware.",
            "- Entrada de audio: PCM entrelazado (16 bits, 24 bits, 32 bits en coma flotante; mono o estéreo) convertido a flotantes, con las frecuencias de muestreo admitidas tomadas de un texto de configuración.\n"
            "- Camino FM: preénfasis de 50 us (por defecto) o 75 us, o ninguno, que trabaja a 96 kHz o más; el audio con otra frecuencia debe remuestrearse antes.\n"
            "- DAB+: un modelo de datos de múltiplex, servicios, componentes y texto de etiqueta dinámica, con validación y lector de texto. Sin codificación DAB+.\n"
            "- Un registro de códecs en C++ que informa de que todavía no hay ninguno, y la interfaz de códec enchufable descrita arriba. No hay ningún códec de audio real.\n\n"
            "Todos los ajustes salen de textos de configuración, véase `docs/examples/`. Todo se ejecuta en un equipo anfitrión con datos sintéticos; nada se ha ejecutado en hardware SYNWAVE.",
            "- Audioeingang: verschachteltes PCM (16 Bit, 24 Bit, 32 Bit Gleitkomma; Mono oder Stereo), in Gleitkommawerte umgewandelt; die zulässigen Abtastraten stammen aus einem Konfigurationstext.\n"
            "- FM-Pfad: Preemphasis von 50 us (Standard) oder 75 us oder keine, arbeitet bei 96 kHz oder mehr; Audio mit anderer Rate muss vorher neu abgetastet werden.\n"
            "- DAB+: ein Datenmodell aus Ensemble, Diensten, Komponenten und dynamischem Labeltext, mit Validierung und Textleser. Keine DAB+-Codierung.\n"
            "- Ein Codec-Verzeichnis in C++, das meldet, dass noch kein Codec vorhanden ist, und die oben beschriebene einsteckbare Codec-Schnittstelle. Es gibt keinen echten Audio-Codec.\n\n"
            "Alle Einstellungen kommen aus Konfigurationstexten, siehe `docs/examples/`. Alles läuft auf einem Host mit synthetischen Daten; auf SYNWAVE-Hardware ist noch nichts gelaufen.",
            "- Entrée audio : PCM entrelacé (16 bits, 24 bits, flottant 32 bits ; mono ou stéréo) converti en flottants, les fréquences d'échantillonnage admises venant d'un texte de configuration.\n"
            "- Chemin FM : préaccentuation de 50 us (par défaut) ou 75 us, ou aucune, à 96 kHz ou plus ; un audio à une autre fréquence doit d'abord être rééchantillonné.\n"
            "- DAB+ : un modèle de données d'ensemble, de services, de composants et de texte d'étiquette dynamique, avec validation et lecteur de texte. Pas de codage DAB+.\n"
            "- Un registre de codecs en C++ qui indique qu'aucun codec n'est encore disponible, et l'interface de codec enfichable décrite plus haut. Il n'y a pas de codec audio réel.\n\n"
            "Tous les réglages viennent de textes de configuration, voir `docs/examples/`. Tout tourne sur une machine hôte avec des données synthétiques ; rien n'a encore tourné sur du matériel SYNWAVE.",
            "- Ingresso audio: PCM interleaved (16 bit, 24 bit, virgola mobile a 32 bit; mono o stereo) convertito in valori in virgola mobile, con le frequenze di campionamento ammesse lette da un testo di configurazione.\n"
            "- Percorso FM: pre-enfasi di 50 us (predefinita) o 75 us, o nessuna, che lavora a 96 kHz o più; l'audio a un'altra frequenza va prima ricampionato.\n"
            "- DAB+: un modello di dati di ensemble, servizi, componenti e testo dell'etichetta dinamica, con validazione e lettore di testo. Nessuna codifica DAB+.\n"
            "- Un registro dei codec in C++ che segnala che non ce n'è ancora nessuno, e l'interfaccia codec collegabile descritta sopra. Non esiste alcun codec audio reale.\n\n"
            "Tutte le impostazioni vengono da testi di configurazione, vedi `docs/examples/`. Tutto gira su un host con dati sintetici; nulla è ancora stato eseguito su hardware SYNWAVE.",
            "- 音声入力：インターリーブ PCM（16 ビット、24 ビット、32 ビット浮動小数点、モノラルまたはステレオ）を浮動小数点に変換します。受け付けるサンプルレートは設定テキストから読み込みます。\n"
            "- FM 経路：50 us（既定）または 75 us のプリエンファシス、またはなし。96 kHz 以上で動作し、それ以外のレートの音声は先にリサンプリングが必要です。\n"
            "- DAB+：アンサンブル、サービス、コンポーネント、ダイナミックラベルのデータモデルと、検証およびテキスト読み込み。DAB+ の符号化はありません。\n"
            "- まだコーデックがないことを報告する C++ のコーデック登録表と、上で説明した差し替え可能なコーデックインターフェース。実際の音声コーデックはありません。\n\n"
            "設定はすべて設定テキストから読み込みます（`docs/examples/` を参照）。すべてホスト上の合成データで動作し、SYNWAVE のハードウェア上ではまだ何も動かしていません。",
            "- 音频输入：交错的 PCM（16 位、24 位、32 位浮点；单声道或立体声）转换为浮点数，允许的采样率来自配置文本。\n"
            "- FM 路径：50 us（默认）或 75 us 预加重，或不加重，工作在 96 kHz 及以上；其他采样率的音频需先重采样。\n"
            "- DAB+：由复用集、业务、组件和动态标签文本构成的数据模型，带校验和文本读取器。没有 DAB+ 编码。\n"
            "- 一个会报告尚无可用编解码器的 C++ 编解码器注册表，以及上文所述的可插拔编解码器接口。目前没有真实的音频编解码器。\n\n"
            "所有设置都来自配置文本，见 `docs/examples/`。一切都在主机上用合成数据运行；尚未在 SYNWAVE 硬件上运行过任何内容。",
            "- Entrada de áudio: PCM entrelaçado (16 bits, 24 bits, vírgula flutuante de 32 bits; mono ou estéreo) convertido em valores de vírgula flutuante, com as taxas de amostragem permitidas lidas de um texto de configuração.\n"
            "- Caminho FM: pré-ênfase de 50 us (por omissão) ou 75 us, ou nenhuma, a funcionar a 96 kHz ou mais; o áudio com outra taxa tem de ser reamostrado antes.\n"
            "- DAB+: um modelo de dados de multiplex, serviços, componentes e texto de etiqueta dinâmica, com validação e leitor de texto. Sem codificação DAB+.\n"
            "- Um registo de codecs em C++ que informa que ainda não há nenhum, e a interface de codec encaixável descrita acima. Não existe nenhum codec de áudio real.\n\n"
            "Todas as definições vêm de textos de configuração, veja `docs/examples/`. Tudo corre num computador anfitrião com dados sintéticos; ainda nada correu em hardware SYNWAVE."),
    },
    "SYNWAVE-MUX": {
        "what": L(
            "Multiplexing per broadcast standard, for FM and DAB.",
            "Multiplexación según cada estándar de difusión, para FM y DAB.",
            "Multiplexing je nach Rundfunkstandard, für FM und DAB.",
            "Multiplexage selon la norme de diffusion, pour la FM et le DAB.",
            "Multiplazione secondo lo standard di diffusione, per FM e DAB.",
            "放送方式ごとの多重化を担当します。対象は FM と DAB です。",
            "按广播标准进行复用，面向 FM 和 DAB。",
            "Multiplexagem conforme a norma de difusão, para FM e DAB."),
        "fit": L(
            "It takes frames from SYNWAVE-ENCODER. SYNWAVE-MUX makes the FM composite and the RDS data; the OFDM of DAB is to be generated in the FPGA, not on the compute module.",
            "Toma las tramas de SYNWAVE-ENCODER. SYNWAVE-MUX genera el compuesto FM y los datos RDS; el OFDM del DAB se generará en la FPGA, no en el módulo de cómputo.",
            "Es übernimmt Frames von SYNWAVE-ENCODER. SYNWAVE-MUX erzeugt das FM-Composite und die RDS-Daten; das OFDM von DAB soll im FPGA erzeugt werden, nicht auf dem Rechenmodul.",
            "Il reçoit les trames de SYNWAVE-ENCODER. SYNWAVE-MUX produit le composite FM et les données RDS ; l'OFDM du DAB doit être généré dans le FPGA, pas sur le module de calcul.",
            "Riceve le trame da SYNWAVE-ENCODER. SYNWAVE-MUX genera il composito FM e i dati RDS; l'OFDM del DAB sarà generato nella FPGA, non sul modulo di calcolo.",
            "SYNWAVE-ENCODER からフレームを受け取ります。FM コンポジットと RDS データは SYNWAVE-MUX が作り、DAB の OFDM は演算モジュールではなく FPGA で生成する予定です。",
            "它接收来自 SYNWAVE-ENCODER 的帧。FM 复合信号和 RDS 数据由 SYNWAVE-MUX 生成；DAB 的 OFDM 将在 FPGA 中生成，而不在计算模块上。",
            "Recebe as tramas do SYNWAVE-ENCODER. O SYNWAVE-MUX gera o composto FM e os dados RDS; o OFDM do DAB será gerado na FPGA, não no módulo de computação."),
        "sections": (
            (L("Scope of the first laboratory step",
               "Alcance del primer paso de laboratorio",
               "Umfang des ersten Laborschritts",
               "Périmètre de la première étape de laboratoire",
               "Ambito del primo passo di laboratorio",
               "最初の実験段階の範囲",
               "第一个实验室阶段的范围",
               "Âmbito do primeiro passo de laboratório"),
             L("FM only, one carrier, no power amplifier. SYNWAVE-MUX builds the FM composite (MPX) and the RDS data; SYNWAVE-ENCODER only prepares audio and service signalling. Everything runs on a host with synthetic signals; nothing has run on SYNWAVE hardware.",
               "Solo FM, una portadora, sin amplificador de potencia. SYNWAVE-MUX construye el compuesto FM (MPX) y los datos RDS; SYNWAVE-ENCODER solo prepara el audio y la señalización de servicios. Todo se ejecuta en un equipo anfitrión con señales sintéticas; nada se ha ejecutado en hardware SYNWAVE.",
               "Nur FM, ein Träger, kein Leistungsverstärker. SYNWAVE-MUX erzeugt das FM-Composite (MPX) und die RDS-Daten; SYNWAVE-ENCODER bereitet nur Audio und Dienstsignalisierung auf. Alles läuft auf einem Host mit synthetischen Signalen; auf SYNWAVE-Hardware ist noch nichts gelaufen.",
               "FM seulement, une porteuse, pas d'amplificateur de puissance. SYNWAVE-MUX construit le composite FM (MPX) et les données RDS ; SYNWAVE-ENCODER ne fait que préparer l'audio et la signalisation des services. Tout tourne sur une machine hôte avec des signaux synthétiques ; rien n'a encore tourné sur du matériel SYNWAVE.",
               "Solo FM, una portante, nessun amplificatore di potenza. SYNWAVE-MUX costruisce il composito FM (MPX) e i dati RDS; SYNWAVE-ENCODER si limita a preparare l'audio e la segnalazione dei servizi. Tutto gira su un host con segnali sintetici; nulla è ancora stato eseguito su hardware SYNWAVE.",
               "FM のみ、搬送波は 1 つ、電力増幅器なし。FM コンポジット（MPX）と RDS データは SYNWAVE-MUX が作り、SYNWAVE-ENCODER は音声とサービス信号の準備だけを行います。すべてホスト上の合成信号で動作し、SYNWAVE のハードウェア上ではまだ何も動かしていません。",
               "仅 FM、单载波、无功率放大器。SYNWAVE-MUX 构建 FM 复合信号（MPX）和 RDS 数据；SYNWAVE-ENCODER 只负责准备音频和业务信令。一切都在主机上用合成信号运行；尚未在 SYNWAVE 硬件上运行过任何内容。",
               "Apenas FM, uma portadora, sem amplificador de potência. O SYNWAVE-MUX constrói o composto FM (MPX) e os dados RDS; o SYNWAVE-ENCODER apenas prepara o áudio e a sinalização de serviços. Tudo corre num computador anfitrião com sinais sintéticos; ainda nada correu em hardware SYNWAVE.")),
            (L("Composite model",
               "Modelo del compuesto",
               "Composite-Modell",
               "Modèle du composite",
               "Modello del composito",
               "コンポジットのモデル",
               "复合信号模型",
               "Modelo do composto"),
             L("`MpxEncoder` makes one composite sample per left/right sample pair: the mono sum, the 38 kHz difference signal, the 19 kHz pilot (about 9 %) and RDS on 57 kHz (three times the pilot, so locked to it). A composite sample of 1.0 stands for the reference deviation (75 kHz at most). `rds.hpp` holds the RDS block coding, the group scheduler and a decoder used by the tests. All settings come from a configuration text, see `docs/examples/mux.conf`.",
               "`MpxEncoder` produce una muestra del compuesto por cada par de muestras izquierda/derecha: la suma mono, la señal de diferencia de 38 kHz, el piloto de 19 kHz (cerca del 9 %) y el RDS en 57 kHz (tres veces el piloto, por lo que va enganchado a él). Una muestra del compuesto de 1,0 representa la desviación de referencia (75 kHz como máximo). `rds.hpp` contiene la codificación de bloques RDS, el planificador de grupos y un decodificador que usan las pruebas. Todos los ajustes salen de un texto de configuración, véase `docs/examples/mux.conf`.",
               "`MpxEncoder` erzeugt pro Paar aus linkem und rechtem Sample ein Composite-Sample: die Mono-Summe, das 38-kHz-Differenzsignal, den 19-kHz-Pilotton (etwa 9 %) und RDS auf 57 kHz (das Dreifache des Pilottons, also an ihn gekoppelt). Ein Composite-Sample von 1,0 steht für den Referenzhub (höchstens 75 kHz). `rds.hpp` enthält die RDS-Blockcodierung, den Gruppenplaner und einen Decoder, den die Tests benutzen. Alle Einstellungen kommen aus einem Konfigurationstext, siehe `docs/examples/mux.conf`.",
               "`MpxEncoder` produit un échantillon de composite par paire d'échantillons gauche/droite : la somme mono, le signal différence à 38 kHz, la pilote à 19 kHz (environ 9 %) et le RDS à 57 kHz (trois fois la pilote, donc verrouillé sur elle). Un échantillon de composite de 1,0 correspond à l'excursion de référence (75 kHz au plus). `rds.hpp` contient le codage des blocs RDS, le planificateur de groupes et un décodeur utilisé par les tests. Tous les réglages viennent d'un texte de configuration, voir `docs/examples/mux.conf`.",
               "`MpxEncoder` produce un campione di composito per ogni coppia di campioni sinistro/destro: la somma mono, il segnale differenza a 38 kHz, il pilota a 19 kHz (circa il 9 %) e l'RDS a 57 kHz (tre volte il pilota, quindi agganciato a esso). Un campione di composito pari a 1,0 rappresenta la deviazione di riferimento (75 kHz al massimo). `rds.hpp` contiene la codifica dei blocchi RDS, il pianificatore dei gruppi e un decodificatore usato dai test. Tutte le impostazioni vengono da un testo di configurazione, vedi `docs/examples/mux.conf`.",
               "`MpxEncoder` は左右のサンプル 1 組につきコンポジットのサンプルを 1 つ作ります。内訳は、モノラル和、38 kHz の差信号、19 kHz のパイロット（約 9 %）、57 kHz の RDS（パイロットの 3 倍で、パイロットに同期）です。コンポジットのサンプル値 1.0 は基準偏移（最大 75 kHz）を表します。`rds.hpp` には RDS のブロック符号化、グループのスケジューラ、テストで使うデコーダーがあります。設定はすべて設定テキストから読み込みます（`docs/examples/mux.conf` を参照）。",
               "`MpxEncoder` 每处理一对左/右采样就生成一个复合信号采样：单声道和信号、38 kHz 差信号、19 kHz 导频（约 9 %）以及 57 kHz 的 RDS（导频的三倍，因此与导频锁定）。复合信号采样值 1.0 代表基准频偏（最大 75 kHz）。`rds.hpp` 包含 RDS 分组编码、组调度器和测试所用的解码器。所有设置都来自配置文本，见 `docs/examples/mux.conf`。",
               "O `MpxEncoder` produz uma amostra do composto por cada par de amostras esquerda/direita: a soma mono, o sinal de diferença de 38 kHz, o piloto de 19 kHz (cerca de 9 %) e o RDS a 57 kHz (três vezes o piloto, pelo que fica preso a ele). Uma amostra do composto de 1,0 corresponde ao desvio de referência (75 kHz no máximo). O `rds.hpp` contém a codificação dos blocos RDS, o planeador de grupos e um descodificador usado pelos testes. Todas as definições vêm de um texto de configuração, veja `docs/examples/mux.conf`.")),
            (L(
                  'EDI input',
                  'Entrada EDI',
                  'EDI-Eingang',
                  'Entrée EDI',
                  'Ingresso EDI',
                  'EDI 入力',
                  'EDI 输入',
                  'Entrada EDI'),
              L(
                  "`include/synwave/edi.hpp` is the model of a DAB+ multiplex arriving as EDI from an external encoder or multiplexer, so that SYNWAVE can transmit and monitor a multiplex whose audio was coded elsewhere. The reader is strict: a frame that is not exactly what the settings allow is rejected with a named reason (`Error`), and nothing is repaired.\n\n- AF layer: the `AF` sync, payload length, sequence number, version byte (CRC flag, major, minor) and payload type `T` (TAG packet), followed by a CRC-16 (polynomial 0x1021, initial value 0xFFFF, inverted result) over everything before it. The length must match the bytes received exactly; a missing CRC is rejected while `require_crc` is on.\n- TAG items: a four-character name, a length in bits (a whole number of bytes) and the value. The first item must be the protocol item `*ptr` (`DETI`), at most one `deti` item is allowed, sub-channel items `est<n>` (n from 1 to `max_sub_channels`) must not repeat, `*dmy` padding is allowed and any other name is rejected unless `allow_unknown_tags` is on. Limits on the payload size and the number of items keep a frame from growing without bound.\n- `StreamReader` also checks that sequence numbers follow each other modulo 65536 (`strict_sequence`); one gap costs one rejection.\n- `include/synwave/edi_synth.hpp` generates synthetic frames (valid ones from a few parameters, and the building blocks to break them in a chosen way) and a seeded random generator for the fuzz-style tests.\n- All limits come from a configuration text, see `docs/examples/edi.conf`.\n\nThe layout of the DETI and sub-channel items is the project's model and has to be checked against the published standard before it is used with a real stream. Nothing here has seen a real EDI source or run on SYNWAVE hardware. No audio codec is involved: the audio arrives already coded.",
                  '`include/synwave/edi.hpp` es el modelo de un múltiplex DAB+ que llega como EDI desde un codificador o multiplexor externo, de modo que SYNWAVE pueda transmitir y vigilar un múltiplex cuyo audio se codificó en otro sitio. El lector es estricto: una trama que no sea exactamente lo que permiten los ajustes se rechaza con un motivo con nombre (`Error`), y nada se repara.\n\n- Capa AF: la sincronía `AF`, la longitud de la carga, el número de secuencia, el byte de versión (indicador de CRC, mayor, menor) y el tipo de carga `T` (paquete TAG), seguidos de un CRC-16 (polinomio 0x1021, valor inicial 0xFFFF, resultado invertido) de todo lo anterior. La longitud debe coincidir exactamente con los bytes recibidos; un CRC ausente se rechaza mientras `require_crc` esté activo.\n- Elementos TAG: un nombre de cuatro caracteres, una longitud en bits (un número entero de bytes) y el valor. El primero debe ser el elemento de protocolo `*ptr` (`DETI`), se admite como mucho un elemento `deti`, los elementos de subcanal `est<n>` (n de 1 a `max_sub_channels`) no pueden repetirse, el relleno `*dmy` se admite y cualquier otro nombre se rechaza salvo que `allow_unknown_tags` esté activo. Los límites del tamaño de la carga y del número de elementos impiden que una trama crezca sin freno.\n- `StreamReader` comprueba además que los números de secuencia se suceden módulo 65536 (`strict_sequence`); un salto cuesta un rechazo.\n- `include/synwave/edi_synth.hpp` genera tramas sintéticas (válidas a partir de pocos parámetros, y las piezas para romperlas de una forma elegida) y un generador aleatorio con semilla para las pruebas de tipo fuzz.\n- Todos los límites salen de un texto de configuración, véase `docs/examples/edi.conf`.\n\nLa disposición de los elementos DETI y de subcanal es el modelo del proyecto y debe contrastarse con el estándar publicado antes de usarla con un flujo real. Nada de esto ha visto una fuente EDI real ni se ha ejecutado en hardware SYNWAVE. No interviene ningún códec de audio: el audio llega ya codificado.',
                  '`include/synwave/edi.hpp` ist das Modell eines DAB+-Multiplex, das als EDI von einem externen Encoder oder Multiplexer eintrifft, damit SYNWAVE ein Multiplex senden und überwachen kann, dessen Audio anderswo codiert wurde. Der Leser ist streng: Ein Frame, der nicht genau dem entspricht, was die Einstellungen erlauben, wird mit einem benannten Grund (`Error`) abgelehnt, und nichts wird repariert.\n\n- AF-Schicht: die `AF`-Synchronisation, Nutzdatenlänge, Sequenznummer, Versionsbyte (CRC-Flag, Haupt-, Nebenversion) und Nutzdatentyp `T` (TAG-Paket), gefolgt von einer CRC-16 (Polynom 0x1021, Startwert 0xFFFF, invertiertes Ergebnis) über alles Vorangehende. Die Länge muss genau zu den empfangenen Bytes passen; eine fehlende CRC wird abgelehnt, solange `require_crc` eingeschaltet ist.\n- TAG-Elemente: ein vierstelliger Name, eine Länge in Bit (eine ganze Zahl von Bytes) und der Wert. Das erste Element muss das Protokollelement `*ptr` (`DETI`) sein, höchstens ein `deti`-Element ist erlaubt, Subkanal-Elemente `est<n>` (n von 1 bis `max_sub_channels`) dürfen sich nicht wiederholen, `*dmy`-Füllung ist erlaubt und jeder andere Name wird abgelehnt, außer `allow_unknown_tags` ist eingeschaltet. Grenzen für Nutzdatengröße und Elementanzahl verhindern, dass ein Frame unbegrenzt wächst.\n- `StreamReader` prüft außerdem, dass Sequenznummern modulo 65536 aufeinander folgen (`strict_sequence`); eine Lücke kostet eine Ablehnung.\n- `include/synwave/edi_synth.hpp` erzeugt synthetische Frames (gültige aus wenigen Parametern und die Bausteine, um sie gezielt zu zerstören) und einen Zufallsgenerator mit Startwert für die Fuzz-artigen Tests.\n- Alle Grenzen kommen aus einem Konfigurationstext, siehe `docs/examples/edi.conf`.\n\nDer Aufbau der DETI- und Subkanal-Elemente ist das Modell des Projekts und muss vor dem Einsatz mit einem echten Datenstrom gegen den veröffentlichten Standard geprüft werden. Nichts davon hat eine echte EDI-Quelle gesehen oder ist auf SYNWAVE-Hardware gelaufen. Es ist kein Audio-Codec beteiligt: Das Audio kommt bereits codiert an.',
                  "`include/synwave/edi.hpp` est le modèle d'un multiplex DAB+ arrivant en EDI depuis un encodeur ou un multiplexeur externe, afin que SYNWAVE puisse émettre et surveiller un multiplex dont l'audio a été codé ailleurs. Le lecteur est strict : une trame qui n'est pas exactement ce que permettent les réglages est rejetée avec un motif nommé (`Error`), et rien n'est réparé.\n\n- Couche AF : la synchro `AF`, la longueur de la charge, le numéro de séquence, l'octet de version (indicateur de CRC, majeure, mineure) et le type de charge `T` (paquet TAG), suivis d'un CRC-16 (polynôme 0x1021, valeur initiale 0xFFFF, résultat inversé) sur tout ce qui précède. La longueur doit correspondre exactement aux octets reçus ; un CRC absent est rejeté tant que `require_crc` est activé.\n- Éléments TAG : un nom de quatre caractères, une longueur en bits (un nombre entier d'octets) et la valeur. Le premier doit être l'élément de protocole `*ptr` (`DETI`), au plus un élément `deti` est admis, les éléments de sous-canal `est<n>` (n de 1 à `max_sub_channels`) ne doivent pas se répéter, le remplissage `*dmy` est admis et tout autre nom est rejeté sauf si `allow_unknown_tags` est activé. Des limites sur la taille de la charge et le nombre d'éléments empêchent une trame de grossir sans borne.\n- `StreamReader` vérifie aussi que les numéros de séquence se suivent modulo 65536 (`strict_sequence`) ; un trou coûte un rejet.\n- `include/synwave/edi_synth.hpp` génère des trames synthétiques (valides à partir de quelques paramètres, et les briques pour les casser d'une façon choisie) et un générateur aléatoire à graine pour les tests de type fuzz.\n- Toutes les limites viennent d'un texte de configuration, voir `docs/examples/edi.conf`.\n\nLa disposition des éléments DETI et de sous-canal est le modèle du projet et doit être vérifiée par rapport à la norme publiée avant tout usage avec un flux réel. Rien de tout cela n'a vu de source EDI réelle ni tourné sur du matériel SYNWAVE. Aucun codec audio n'intervient : l'audio arrive déjà codé.",
                  "`include/synwave/edi.hpp` è il modello di un multiplex DAB+ che arriva come EDI da un encoder o multiplexer esterno, così che SYNWAVE possa trasmettere e monitorare un multiplex il cui audio è stato codificato altrove. Il lettore è rigoroso: una trama che non è esattamente ciò che le impostazioni consentono viene rifiutata con un motivo nominato (`Error`), e nulla viene riparato.\n\n- Livello AF: la sincronizzazione `AF`, la lunghezza del payload, il numero di sequenza, il byte di versione (flag CRC, maggiore, minore) e il tipo di payload `T` (pacchetto TAG), seguiti da un CRC-16 (polinomio 0x1021, valore iniziale 0xFFFF, risultato invertito) su tutto ciò che precede. La lunghezza deve corrispondere esattamente ai byte ricevuti; un CRC mancante viene rifiutato finché `require_crc` è attivo.\n- Elementi TAG: un nome di quattro caratteri, una lunghezza in bit (un numero intero di byte) e il valore. Il primo deve essere l'elemento di protocollo `*ptr` (`DETI`), è ammesso al massimo un elemento `deti`, gli elementi di sottocanale `est<n>` (n da 1 a `max_sub_channels`) non devono ripetersi, il riempimento `*dmy` è ammesso e qualsiasi altro nome viene rifiutato a meno che `allow_unknown_tags` sia attivo. Limiti sulla dimensione del payload e sul numero di elementi impediscono a una trama di crescere senza controllo.\n- `StreamReader` verifica anche che i numeri di sequenza si susseguano modulo 65536 (`strict_sequence`); un salto costa un rifiuto.\n- `include/synwave/edi_synth.hpp` genera trame sintetiche (valide a partire da pochi parametri, e i blocchi per romperle in un modo scelto) e un generatore casuale con seme per i test di tipo fuzz.\n- Tutti i limiti vengono da un testo di configurazione, vedi `docs/examples/edi.conf`.\n\nLa struttura degli elementi DETI e di sottocanale è il modello del progetto e va verificata rispetto allo standard pubblicato prima di usarla con un flusso reale. Nulla di tutto ciò ha visto una vera sorgente EDI né è stato eseguito su hardware SYNWAVE. Non interviene alcun codec audio: l'audio arriva già codificato.",
                  '`include/synwave/edi.hpp` は、外部のエンコーダーまたはマルチプレクサーから EDI で届く DAB+ マルチプレックスのモデルです。音声が別の場所で符号化されたマルチプレックスを SYNWAVE が送信・監視できるようにします。リーダーは厳格で、設定が許す内容と完全に一致しないフレームは、理由名（`Error`）付きで拒否され、修復は一切行いません。\n\n- AF 層：`AF` の同期、ペイロード長、シーケンス番号、バージョンバイト（CRC フラグ、メジャー、マイナー）、ペイロード種別 `T`（TAG パケット）に続き、それ以前すべてに対する CRC-16（多項式 0x1021、初期値 0xFFFF、結果は反転）が付きます。長さは受信バイト数と完全に一致する必要があり、`require_crc` がオンの間は CRC がないフレームは拒否されます。\n- TAG 項目：4 文字の名前、ビット単位の長さ（バイトの整数倍）、値からなります。最初の項目はプロトコル項目 `*ptr`（`DETI`）でなければならず、`deti` 項目は多くても 1 つ、サブチャンネル項目 `est<n>`（n は 1 から `max_sub_channels`）は重複不可、`*dmy` パディングは許可され、それ以外の名前は `allow_unknown_tags` がオンでない限り拒否されます。ペイロードサイズと項目数の上限により、フレームが際限なく大きくなることを防ぎます。\n- `StreamReader` はシーケンス番号が 65536 を法として連続していることも検査します（`strict_sequence`）。欠番 1 つにつき拒否 1 回になります。\n- `include/synwave/edi_synth.hpp` は合成フレーム（少数のパラメーターから作る正常なフレームと、選んだ方法で壊すための部品）と、ファズ型テスト用のシード付き乱数生成器を提供します。\n- 上限値はすべて設定テキストから読み込みます（`docs/examples/edi.conf` を参照）。\n\nDETI 項目とサブチャンネル項目の構成はプロジェクト独自のモデルであり、実際のストリームで使う前に公開されている規格と照合する必要があります。実際の EDI ソースを見たことはなく、SYNWAVE のハードウェア上でも動かしていません。音声コーデックは関与せず、音声は符号化済みで届きます。',
                  '`include/synwave/edi.hpp` 是 DAB+ 复用集的模型，该复用集以 EDI 形式从外部编码器或复用器到达，使 SYNWAVE 能够发射和监测音频在别处编码的复用集。读取器非常严格：与设置所允许的内容不完全一致的帧会被拒绝，并给出具名原因（`Error`），不做任何修复。\n\n- AF 层：`AF` 同步字、负载长度、序列号、版本字节（CRC 标志、主版本、次版本）和负载类型 `T`（TAG 包），其后是对之前所有内容计算的 CRC-16（多项式 0x1021，初始值 0xFFFF，结果取反）。长度必须与收到的字节数完全一致；只要 `require_crc` 开启，缺少 CRC 的帧就会被拒绝。\n- TAG 项：四个字符的名称、以位为单位的长度（整数个字节）和值。第一项必须是协议项 `*ptr`（`DETI`），最多允许一个 `deti` 项，子信道项 `est<n>`（n 从 1 到 `max_sub_channels`）不得重复，允许 `*dmy` 填充，其他任何名称都会被拒绝，除非开启 `allow_unknown_tags`。对负载大小和项数的限制可防止帧无限增长。\n- `StreamReader` 还会检查序列号是否按模 65536 依次递增（`strict_sequence`）；每出现一次跳号就拒绝一次。\n- `include/synwave/edi_synth.hpp` 生成合成帧（由少量参数生成的有效帧，以及按所选方式破坏它们的构件），并提供带种子的随机生成器用于模糊式测试。\n- 所有限制都来自配置文本，见 `docs/examples/edi.conf`。\n\nDETI 项和子信道项的布局是项目自己的模型，在用于真实码流之前必须对照已发布的标准核对。以上内容尚未接触过真实的 EDI 源，也未在 SYNWAVE 硬件上运行过。不涉及音频编解码器：音频到达时已经编码。',
                  '`include/synwave/edi.hpp` é o modelo de um multiplex DAB+ que chega como EDI de um codificador ou multiplexador externo, para que o SYNWAVE possa transmitir e monitorizar um multiplex cujo áudio foi codificado noutro sítio. O leitor é estrito: uma trama que não seja exatamente o que as definições permitem é rejeitada com um motivo nomeado (`Error`), e nada é reparado.\n\n- Camada AF: a sincronização `AF`, o comprimento da carga, o número de sequência, o byte de versão (indicador de CRC, maior, menor) e o tipo de carga `T` (pacote TAG), seguidos de um CRC-16 (polinómio 0x1021, valor inicial 0xFFFF, resultado invertido) sobre tudo o que antecede. O comprimento tem de coincidir exatamente com os bytes recebidos; um CRC em falta é rejeitado enquanto `require_crc` estiver ativo.\n- Itens TAG: um nome de quatro caracteres, um comprimento em bits (um número inteiro de bytes) e o valor. O primeiro tem de ser o item de protocolo `*ptr` (`DETI`), admite-se no máximo um item `deti`, os itens de subcanal `est<n>` (n de 1 a `max_sub_channels`) não podem repetir-se, o preenchimento `*dmy` é admitido e qualquer outro nome é rejeitado a menos que `allow_unknown_tags` esteja ativo. Limites no tamanho da carga e no número de itens impedem que uma trama cresça sem freio.\n- O `StreamReader` verifica ainda que os números de sequência se sucedem módulo 65536 (`strict_sequence`); uma falha custa uma rejeição.\n- `include/synwave/edi_synth.hpp` gera tramas sintéticas (válidas a partir de poucos parâmetros, e as peças para as estragar de uma forma escolhida) e um gerador aleatório com semente para os testes do tipo fuzz.\n- Todos os limites vêm de um texto de configuração, veja `docs/examples/edi.conf`.\n\nA disposição dos itens DETI e de subcanal é o modelo do projeto e tem de ser confrontada com a norma publicada antes de ser usada com um fluxo real. Nada disto viu uma fonte EDI real nem correu em hardware SYNWAVE. Não intervém nenhum codec de áudio: o áudio chega já codificado.')),
        ),
        "today": L(
            "A check of the planned frequency against the FM and DAB target bands, the FM composite model and the basic RDS generator and the EDI input reader, in C++, with host tests. There is no DAB multiplexer and no connection to the other stages yet.",
            "Una comprobación en C++ de la frecuencia prevista frente a las bandas objetivo FM y DAB, el modelo del compuesto FM y el generador RDS básico y el lector de entrada EDI, con pruebas en el equipo anfitrión. No hay multiplexor DAB ni conexión con las demás etapas todavía.",
            "Eine Prüfung der geplanten Frequenz gegen die FM- und DAB-Zielbänder, das FM-Composite-Modell und der einfache RDS-Generator und der EDI-Eingangsleser in C++, mit Host-Tests. Es gibt noch keinen DAB-Multiplexer und keine Verbindung zu den anderen Stufen.",
            "Une vérification en C++ de la fréquence prévue par rapport aux bandes visées FM et DAB, le modèle du composite FM et le générateur RDS de base et le lecteur d'entrée EDI, avec des tests sur machine hôte. Il n'y a pas encore de multiplexeur DAB ni de lien avec les autres étapes.",
            "Un controllo in C++ della frequenza prevista rispetto alle bande obiettivo FM e DAB, il modello del composito FM e il generatore RDS di base e il lettore dell'ingresso EDI, con test sull'host. Non esiste ancora un multiplexer DAB né un collegamento con gli altri stadi.",
            "予定周波数が FM と DAB の目標帯域に入るかを確認する C++ コード、FM コンポジットのモデル、基本的な RDS ジェネレーターと EDI 入力リーダーと、ホスト上のテストがあります。DAB の多重化器と他の段との接続はまだありません。",
            "用 C++ 检查计划频率是否落在 FM 和 DAB 目标频段内，另有 FM 复合信号模型和基础 RDS 生成器和 EDI 输入读取器，并附带主机测试。目前还没有 DAB 复用器，也尚未与其他环节连接。",
            "Uma verificação em C++ da frequência prevista face às bandas-alvo de FM e DAB, o modelo do composto FM e o gerador RDS básico e o leitor de entrada EDI, com testes no computador anfitrião. Ainda não existe multiplexador DAB nem ligação às restantes etapas."),
    },
    "SYNWAVE-BROADCAST": {
        "what": L(
            "Scheduling and coordination of the services on air: profiles, continuity and failover.",
            "Planificación y coordinación de los servicios en emisión: perfiles, continuidad y conmutación por fallo.",
            "Planung und Koordination der ausgestrahlten Dienste: Profile, Kontinuität und Ausfallumschaltung.",
            "Planification et coordination des services diffusés : profils, continuité et bascule.",
            "Pianificazione e coordinamento dei servizi in onda: profili, continuità e failover.",
            "放送サービスの編成と調整。プロファイル、継続性、切り替えを扱います。",
            "播出业务的排期与协调：配置档、连续性和故障切换。",
            "Planeamento e coordenação dos serviços no ar: perfis, continuidade e comutação em falha."),
        "fit": L(
            "It coordinates the server and the signal chain through contracts. It does not generate signal samples.",
            "Coordina el servidor y la cadena de señal mediante contratos. No genera muestras de señal.",
            "Es koordiniert Server und Signalkette über Verträge. Es erzeugt keine Signalabtastwerte.",
            "Il coordonne le serveur et la chaîne de signal par des contrats. Il ne génère pas d'échantillons de signal.",
            "Coordina il server e la catena del segnale tramite contratti. Non genera campioni di segnale.",
            "契約を通じてサーバーと信号系を調整します。信号サンプルは生成しません。",
            "它通过契约协调服务器和信号链，不生成信号采样。",
            "Coordena o servidor e a cadeia de sinal através de contratos. Não gera amostras de sinal."),
        "today": L(
            "A Rust crate that picks the primary source, falls back to the backup and stays silent when neither is healthy, with tests.",
            "Un paquete Rust que elige la fuente principal, pasa a la de respaldo y se queda en silencio cuando ninguna está sana, con pruebas.",
            "Ein Rust-Crate, das die Hauptquelle wählt, auf die Reserve wechselt und stumm bleibt, wenn keine gesund ist, mit Tests.",
            "Une bibliothèque Rust qui choisit la source principale, bascule sur la secours et reste silencieuse quand aucune n'est saine, avec des tests.",
            "Un crate Rust che sceglie la sorgente principale, passa a quella di riserva e resta in silenzio quando nessuna è sana, con test.",
            "主系を選び、予備へ切り替え、どちらも異常なら何も出さない Rust クレートとテストがあります。",
            "一个 Rust 库：优先选择主源，故障时切换到备用源，两者都异常时保持静默，并附带测试。",
            "Um pacote Rust que escolhe a fonte principal, passa para a de reserva e fica em silêncio quando nenhuma está saudável, com testes."),
    },
    "SYNWAVE-CONTROL": {
        "what": L(
            "The boundary between the services and the hardware: abstraction, drivers and supervision.",
            "La frontera entre los servicios y el hardware: abstracción, controladores y supervisión.",
            "Die Grenze zwischen Diensten und Hardware: Abstraktion, Treiber und Überwachung.",
            "La frontière entre les services et le matériel : abstraction, pilotes et supervision.",
            "Il confine tra i servizi e l'hardware: astrazione, driver e supervisione.",
            "サービスとハードウェアの境界。抽象化、ドライバー、監視を担当します。",
            "服务与硬件之间的边界：抽象层、驱动和监督。",
            "A fronteira entre os serviços e o hardware: abstração, controladores e supervisão."),
        "fit": L(
            "Services reach devices only through it. Every driver has a simulated backend, because the hardware does not exist yet.",
            "Los servicios llegan a los dispositivos solo a través de este repositorio. Cada controlador tiene un sustituto simulado, porque el hardware todavía no existe.",
            "Dienste erreichen Geräte nur darüber. Jeder Treiber hat ein simuliertes Gegenstück, weil die Hardware noch nicht existiert.",
            "Les services n'atteignent les périphériques que par lui. Chaque pilote a un équivalent simulé, car le matériel n'existe pas encore.",
            "I servizi raggiungono i dispositivi solo attraverso di esso. Ogni driver ha un equivalente simulato, perché l'hardware non esiste ancora.",
            "サービスはこのリポジトリ経由でのみデバイスに届きます。ハードウェアがまだないため、全ドライバーに模擬版があります。",
            "服务只能通过它访问设备。由于硬件尚不存在，每个驱动都有模拟后端。",
            "Os serviços só chegam aos dispositivos através dele. Cada controlador tem um substituto simulado, porque o hardware ainda não existe."),
        "sections": (
            (L(
                  'Host twin and supervisor (simulation only)',
                  'Gemelo en el equipo anfitrión y supervisor (solo simulación)',
                  'Host-Zwilling und Supervisor (nur Simulation)',
                  'Jumeau sur machine hôte et superviseur (simulation seulement)',
                  "Gemello sull'host e supervisore (solo simulazione)",
                  'ホスト上のツインとスーパーバイザー（シミュレーションのみ）',
                  '主机孪生与监督器（仅模拟）',
                  'Gémeo no computador anfitrião e supervisor (apenas simulação)'),
              L(
                  '- `control_config.hpp` holds every tuned value (latencies, timeouts, retries, temperature limits, stage orders, the seed) and reads it from a `key = value` file; `tests/control_defaults.cfg` is the reference file. An unknown key, a bad value or inconsistent limits are refused.\n- `transmitter_twin.hpp` is a deterministic twin: three power stages (supply, exciter, power amplifier) with switching latency, the FPGA link that mutes the RF, a heartbeat, an interlock and one temperature sensor. A bench injects faults: heartbeat loss, open interlock, sensor dropout, stuck or out-of-range reading, cooling failure and stages that fail to start. The twin counts any stage switched out of order instead of hiding it.\n- `supervisor.hpp` brings the stages up and down in the configured order and keeps the RF muted whenever something it relies on is in doubt. An unavailable reading is never read as a zero.\n\nScenarios covered by the host tests: start, on-air request, RF inhibit with hysteresis, interlock (running and starting), lost and briefly interrupted telemetry, sensor dropout (short and long), stuck and out-of-range sensor, cooling failure, start retries and their limit, a stage slower than its timeout, the order of the stop, refused starts and repeatability from a seed. Nothing here has run on hardware.',
                  '- `control_config.hpp` guarda cada valor ajustable (latencias, tiempos de espera, reintentos, límites de temperatura, orden de las etapas, la semilla) y lo lee de un fichero `clave = valor`; `tests/control_defaults.cfg` es el fichero de referencia. Una clave desconocida, un valor erróneo o unos límites incoherentes se rechazan.\n- `transmitter_twin.hpp` es un gemelo determinista: tres etapas de potencia (alimentación, excitador, amplificador de potencia) con latencia de conmutación, el enlace FPGA que silencia la RF, un latido, un enclavamiento y un sensor de temperatura. Un banco inyecta fallos: pérdida del latido, enclavamiento abierto, caída del sensor, lectura bloqueada o fuera de rango, fallo de refrigeración y etapas que no arrancan. El gemelo cuenta cualquier etapa conmutada fuera de orden en vez de ocultarla.\n- `supervisor.hpp` arranca y para las etapas en el orden configurado y mantiene la RF silenciada siempre que algo de lo que depende esté en duda. Una lectura no disponible nunca se toma como un cero.\n\nEscenarios cubiertos por las pruebas en el equipo anfitrión: arranque, petición de emisión, inhibición de RF con histéresis, enclavamiento (en marcha y durante el arranque), telemetría perdida y brevemente interrumpida, caída del sensor (corta y larga), sensor bloqueado y fuera de rango, fallo de refrigeración, reintentos de arranque y su límite, una etapa más lenta que su tiempo de espera, el orden de la parada, arranques rechazados y repetibilidad a partir de una semilla. Nada de esto se ha ejecutado en hardware.',
                  '- `control_config.hpp` hält jeden abgestimmten Wert (Latenzen, Zeitlimits, Wiederholungen, Temperaturgrenzen, Stufenreihenfolgen, den Startwert) und liest ihn aus einer `Schlüssel = Wert`-Datei; `tests/control_defaults.cfg` ist die Referenzdatei. Ein unbekannter Schlüssel, ein fehlerhafter Wert oder widersprüchliche Grenzen werden abgelehnt.\n- `transmitter_twin.hpp` ist ein deterministischer Zwilling: drei Leistungsstufen (Versorgung, Erreger, Leistungsverstärker) mit Schaltlatenz, die FPGA-Verbindung, die das HF stummschaltet, ein Lebenszeichen, eine Verriegelung und ein Temperatursensor. Ein Prüfstand speist Fehler ein: Ausfall des Lebenszeichens, offene Verriegelung, Sensorausfall, hängender oder außerhalb des Bereichs liegender Messwert, Kühlungsausfall und Stufen, die nicht starten. Der Zwilling zählt jede außer der Reihe geschaltete Stufe, statt sie zu verbergen.\n- `supervisor.hpp` fährt die Stufen in der konfigurierten Reihenfolge hoch und herunter und hält das HF stumm, sobald etwas, worauf es sich stützt, in Zweifel steht. Ein nicht verfügbarer Messwert wird nie als Null gelesen.\n\nVon den Host-Tests abgedeckte Szenarien: Start, Sendeanforderung, HF-Sperre mit Hysterese, Verriegelung (laufend und beim Start), verlorene und kurz unterbrochene Telemetrie, Sensorausfall (kurz und lang), hängender und außerhalb des Bereichs liegender Sensor, Kühlungsausfall, Startwiederholungen und ihre Grenze, eine Stufe langsamer als ihr Zeitlimit, die Reihenfolge des Stopps, abgelehnte Starts und Wiederholbarkeit aus einem Startwert. Nichts davon ist auf Hardware gelaufen.',
                  "- `control_config.hpp` contient chaque valeur réglée (latences, délais, essais, limites de température, ordres des étages, la graine) et la lit dans un fichier `clé = valeur` ; `tests/control_defaults.cfg` est le fichier de référence. Une clé inconnue, une valeur erronée ou des limites incohérentes sont refusées.\n- `transmitter_twin.hpp` est un jumeau déterministe : trois étages de puissance (alimentation, exciteur, amplificateur de puissance) avec latence de commutation, la liaison FPGA qui coupe la RF, un signal de vie, un verrouillage et un capteur de température. Un banc injecte des défauts : perte du signal de vie, verrouillage ouvert, perte du capteur, lecture bloquée ou hors plage, panne de refroidissement et étages qui ne démarrent pas. Le jumeau compte tout étage commuté dans le désordre au lieu de le cacher.\n- `supervisor.hpp` monte et descend les étages dans l'ordre configuré et garde la RF coupée dès que quelque chose dont elle dépend est incertain. Une lecture indisponible n'est jamais lue comme un zéro.\n\nScénarios couverts par les tests sur machine hôte : démarrage, demande d'émission, inhibition RF avec hystérésis, verrouillage (en marche et au démarrage), télémétrie perdue et brièvement interrompue, perte du capteur (courte et longue), capteur bloqué et hors plage, panne de refroidissement, essais de démarrage et leur limite, un étage plus lent que son délai, l'ordre de l'arrêt, démarrages refusés et répétabilité à partir d'une graine. Rien de tout cela n'a tourné sur du matériel.",
                  "- `control_config.hpp` contiene ogni valore regolato (latenze, timeout, tentativi, limiti di temperatura, ordini degli stadi, il seme) e lo legge da un file `chiave = valore`; `tests/control_defaults.cfg` è il file di riferimento. Una chiave sconosciuta, un valore errato o limiti incoerenti vengono rifiutati.\n- `transmitter_twin.hpp` è un gemello deterministico: tre stadi di potenza (alimentazione, eccitatore, amplificatore di potenza) con latenza di commutazione, il collegamento FPGA che silenzia la RF, un battito, un interblocco e un sensore di temperatura. Un banco inietta guasti: perdita del battito, interblocco aperto, caduta del sensore, lettura bloccata o fuori intervallo, guasto di raffreddamento e stadi che non partono. Il gemello conta ogni stadio commutato fuori ordine invece di nasconderlo.\n- `supervisor.hpp` accende e spegne gli stadi nell'ordine configurato e tiene la RF silenziata ogni volta che qualcosa da cui dipende è in dubbio. Una lettura non disponibile non viene mai letta come zero.\n\nScenari coperti dai test sull'host: avvio, richiesta di trasmissione, inibizione RF con isteresi, interblocco (in marcia e in avvio), telemetria persa e brevemente interrotta, caduta del sensore (breve e lunga), sensore bloccato e fuori intervallo, guasto di raffreddamento, tentativi di avvio e loro limite, uno stadio più lento del suo timeout, l'ordine di arresto, avvii rifiutati e ripetibilità a partire da un seme. Nulla di tutto ciò è stato eseguito su hardware.",
                  '- `control_config.hpp` は、調整済みのすべての値（遅延、タイムアウト、再試行、温度の上限、段の順序、シード）を保持し、`キー = 値` 形式のファイルから読み込みます。`tests/control_defaults.cfg` が基準ファイルです。未知のキー、不正な値、矛盾する上限は拒否されます。\n- `transmitter_twin.hpp` は決定論的なツインです。スイッチング遅延を持つ 3 つの電力段（電源、励振器、電力増幅器）、RF を消音する FPGA リンク、ハートビート、インターロック、温度センサー 1 つを備えます。試験台は、ハートビート喪失、インターロック開放、センサー脱落、固着または範囲外の読み値、冷却故障、起動に失敗する段といった故障を注入します。ツインは、順序を外れて切り替えられた段を隠さずに数えます。\n- `supervisor.hpp` は設定された順序で各段を立ち上げ・立ち下げし、依存するものに疑いがあるときは常に RF を消音したままにします。読み取れない値がゼロとして扱われることはありません。\n\nホストのテストが扱うシナリオ：起動、送信要求、ヒステリシス付きの RF 抑止、インターロック（運転中と起動中）、テレメトリの喪失と短時間の中断、センサー脱落（短時間と長時間）、固着および範囲外のセンサー、冷却故障、起動の再試行とその上限、タイムアウトより遅い段、停止の順序、拒否された起動、シードからの再現性。これらはハードウェア上ではまだ動かしていません。',
                  '- `control_config.hpp` 保存所有调校值（延迟、超时、重试、温度限值、各级顺序、种子），并从 `键 = 值` 文件读取；`tests/control_defaults.cfg` 是参考文件。未知的键、错误的值或相互矛盾的限值都会被拒绝。\n- `transmitter_twin.hpp` 是一个确定性孪生：三个功率级（电源、激励器、功率放大器），带切换延迟，还有使射频静音的 FPGA 链路、心跳、联锁和一个温度传感器。试验台可注入故障：心跳丢失、联锁断开、传感器掉线、读数卡死或超出范围、冷却故障以及无法启动的级。孪生会统计任何不按顺序切换的级，而不是隐藏它。\n- `supervisor.hpp` 按配置的顺序启动和停止各级，只要它所依赖的任何内容存在疑问，就让射频保持静音。不可用的读数绝不会被当作零。\n\n主机测试覆盖的场景：启动、上线请求、带迟滞的射频禁止、联锁（运行中和启动中）、遥测丢失和短暂中断、传感器掉线（短和长）、传感器卡死和超出范围、冷却故障、启动重试及其上限、比超时更慢的级、停止的顺序、被拒绝的启动以及由种子复现。以上内容尚未在硬件上运行过。',
                  '- `control_config.hpp` guarda todos os valores ajustados (latências, tempos limite, repetições, limites de temperatura, ordens das etapas, a semente) e lê-os de um ficheiro `chave = valor`; `tests/control_defaults.cfg` é o ficheiro de referência. Uma chave desconhecida, um valor errado ou limites incoerentes são recusados.\n- `transmitter_twin.hpp` é um gémeo determinista: três etapas de potência (alimentação, excitador, amplificador de potência) com latência de comutação, a ligação FPGA que silencia a RF, um sinal de vida, um intertravamento e um sensor de temperatura. Uma bancada injeta falhas: perda do sinal de vida, intertravamento aberto, queda do sensor, leitura bloqueada ou fora de gama, falha de arrefecimento e etapas que não arrancam. O gémeo conta qualquer etapa comutada fora de ordem em vez de a esconder.\n- `supervisor.hpp` arranca e pára as etapas pela ordem configurada e mantém a RF silenciada sempre que algo de que depende esteja em dúvida. Uma leitura indisponível nunca é lida como zero.\n\nCenários cobertos pelos testes no computador anfitrião: arranque, pedido de emissão, inibição de RF com histerese, intertravamento (em marcha e a arrancar), telemetria perdida e brevemente interrompida, queda do sensor (curta e longa), sensor bloqueado e fora de gama, falha de arrefecimento, repetições de arranque e o seu limite, uma etapa mais lenta que o seu tempo limite, a ordem da paragem, arranques recusados e repetibilidade a partir de uma semente. Nada disto correu em hardware.')),
        ),
        "today": L(
            "A device interface and a simulated FPGA link that starts muted, can be muted on request, mutes again on reset or lost heartbeat and reports whether its heartbeat is alive. A host twin of the transmitter (three power stages with latency, heartbeat, interlock, temperature sensor and injectable faults) with a supervisor that starts, mutes and stops it in a configured order. A configuration file read strictly (unknown keys and inconsistent limits are refused) and deterministic scenarios with a fixed seed. Simulation only, with tests.",
            "Una interfaz de dispositivo y un enlace FPGA simulado que arranca silenciado, puede silenciarse a petición, vuelve a silenciarse al reiniciar o perder el latido e informa de si su latido está vivo. Un gemelo en el anfitrión del transmisor (tres etapas de potencia con latencia, latido, enclavamiento, sensor de temperatura y fallos inyectables) con un supervisor que lo arranca, lo silencia y lo detiene en un orden configurado. Un fichero de configuración de lectura estricta (rechaza claves desconocidas y límites incoherentes) y escenarios deterministas con semilla fija. Solo simulación, con pruebas.",
            "Eine Geräteschnittstelle und eine simulierte FPGA-Verbindung, die stumm startet, auf Anforderung stummgeschaltet werden kann, bei Reset oder fehlendem Lebenszeichen wieder verstummt und meldet, ob ihr Lebenszeichen aktiv ist. Ein Host-Zwilling des Senders (drei Leistungsstufen mit Latenz, Lebenszeichen, Verriegelung, Temperatursensor und einspeisbaren Fehlern) mit einem Überwacher, der ihn in konfigurierter Reihenfolge startet, stummschaltet und stoppt. Eine streng gelesene Konfigurationsdatei (unbekannte Schlüssel und widersprüchliche Grenzwerte werden abgelehnt) und deterministische Szenarien mit festem Seed. Nur Simulation, mit Tests.",
            "Une interface de périphérique et une liaison FPGA simulée qui démarre coupée, peut être coupée sur demande, se recoupe à la réinitialisation ou à la perte du signal de vie et indique si ce signal est actif. Un jumeau hôte de l'émetteur (trois étages de puissance avec latence, signal de vie, verrouillage, capteur de température et défauts injectables) avec un superviseur qui le démarre, le coupe et l'arrête dans un ordre configuré. Un fichier de configuration lu strictement (clés inconnues et limites incohérentes refusées) et des scénarios déterministes à graine fixe. Simulation seulement, avec des tests.",
            "Un'interfaccia di dispositivo e un collegamento FPGA simulato che parte muto, può essere silenziato su richiesta, torna muto al reset o alla perdita del battito e indica se il battito è attivo. Un gemello host del trasmettitore (tre stadi di potenza con latenza, battito, interblocco, sensore di temperatura e guasti iniettabili) con un supervisore che lo avvia, lo silenzia e lo ferma in un ordine configurato. Un file di configurazione letto in modo rigoroso (chiavi sconosciute e limiti incoerenti vengono rifiutati) e scenari deterministici con seme fisso. Solo simulazione, con test.",
            "デバイスインターフェースと、消音状態で起動し、要求に応じて消音でき、リセットやハートビート喪失で再び消音し、ハートビートが生きているかを報告する模擬 FPGA リンクがあります。さらに、送信機のホスト側ツイン（レイテンシ、ハートビート、インターロック、温度センサー、注入可能な故障を備えた3段の電力ステージ）と、設定された順序で起動・消音・停止を行う監視機能を備えます。設定ファイルは厳格に読み込まれ（未知のキーや矛盾する上限値は拒否）、固定シードの決定的なシナリオがあります。シミュレーションのみで、テスト付きです。",
            "包含设备接口和模拟 FPGA 链路：启动时静音，可按请求静音，复位或心跳丢失时再次静音，并报告其心跳是否正常。还有发射机的主机端孪生模型（三个功率级，带延迟、心跳、联锁、温度传感器和可注入故障），以及按配置顺序启动、静音和停止它的监督器。配置文件采用严格读取（拒绝未知键和不一致的限值），并提供固定种子的确定性场景。仅为模拟，附带测试。",
            "Uma interface de dispositivo e uma ligação FPGA simulada que arranca silenciada, pode ser silenciada a pedido, volta a silenciar ao reiniciar ou perder o sinal de vida e indica se esse sinal está ativo. Um gémeo no anfitrião do emissor (três andares de potência com latência, sinal de vida, interbloqueio, sensor de temperatura e falhas injetáveis) com um supervisor que o arranca, silencia e para por uma ordem configurada. Um ficheiro de configuração lido de forma estrita (chaves desconhecidas e limites incoerentes são recusados) e cenários deterministas com semente fixa. Apenas simulação, com testes."),
    },
    "SYNWAVE-FPGA": {
        "what": L(
            "The FPGA design: the real-time part of the signal path and its hardware guards.",
            "El diseño de la FPGA: la parte de tiempo real del camino de la señal y sus protecciones en hardware.",
            "Das FPGA-Design: der Echtzeitteil des Signalwegs und seine Schutzlogik.",
            "La conception FPGA : la partie temps réel du trajet du signal et ses protections matérielles.",
            "Il progetto FPGA: la parte in tempo reale del percorso del segnale e le sue protezioni hardware.",
            "FPGA 設計。信号経路のリアルタイム部分とハードウェア保護を担当します。",
            "FPGA 设计：信号通路的实时部分及其硬件保护。",
            "O desenho da FPGA: a parte de tempo real do caminho do sinal e as suas proteções em hardware."),
        "fit": L(
            "It receives registers from SYNWAVE-CONTROL. There are no pin constraints or bitstreams, and the feasibility of the chosen links has not been shown.",
            "Recibe registros de SYNWAVE-CONTROL. No hay restricciones de pines ni bitstreams, y la viabilidad de los enlaces elegidos no está demostrada.",
            "Es erhält Register von SYNWAVE-CONTROL. Es gibt weder Pin-Constraints noch Bitstreams, und die Machbarkeit der gewählten Verbindungen ist nicht belegt.",
            "Elle reçoit des registres de SYNWAVE-CONTROL. Il n'y a ni contraintes de broches ni bitstreams, et la faisabilité des liaisons choisies n'est pas démontrée.",
            "Riceve registri da SYNWAVE-CONTROL. Non ci sono vincoli sui pin né bitstream, e la fattibilità dei collegamenti scelti non è dimostrata.",
            "SYNWAVE-CONTROL からレジスタを受け取ります。ピン制約もビットストリームもなく、選定したリンクの実現性は未実証です。",
            "它从 SYNWAVE-CONTROL 接收寄存器配置。目前没有引脚约束和比特流，所选链路的可行性尚未得到证明。",
            "Recebe registos do SYNWAVE-CONTROL. Não há restrições de pinos nem bitstreams, e a viabilidade das ligações escolhidas não foi demonstrada."),
        "today": L(
            "A transmit guard in SystemVerilog that is off after reset, with a testbench that runs in simulation.",
            "Una protección de transmisión en SystemVerilog apagada tras el reinicio, con un banco de pruebas que se ejecuta en simulación.",
            "Eine Sendesperre in SystemVerilog, die nach dem Reset aus ist, mit einer Testbench in der Simulation.",
            "Un garde d'émission en SystemVerilog désactivé après réinitialisation, avec un banc d'essai exécuté en simulation.",
            "Una protezione di trasmissione in SystemVerilog spenta dopo il reset, con un testbench eseguito in simulazione.",
            "リセット後はオフになる SystemVerilog の送信ガードと、シミュレーションで動くテストベンチがあります。",
            "一个复位后处于关闭状态的 SystemVerilog 发射保护模块，附带在仿真中运行的测试平台。",
            "Uma proteção de emissão em SystemVerilog desligada após o reinício, com um testbench executado em simulação."),
    },
    "SYNWAVE-RF": {
        "what": L(
            "RF control: profiles, permission to transmit, calibration data and telemetry.",
            "Control de RF: perfiles, permiso para transmitir, datos de calibración y telemetría.",
            "HF-Steuerung: Profile, Sendefreigabe, Kalibrierdaten und Telemetrie.",
            "Contrôle RF : profils, autorisation d'émettre, données d'étalonnage et télémétrie.",
            "Controllo RF: profili, permesso di trasmissione, dati di calibrazione e telemetria.",
            "RF 制御。プロファイル、送信許可、校正データ、テレメトリを扱います。",
            "射频控制：配置档、发射许可、校准数据和遥测。",
            "Controlo de RF: perfis, permissão para emitir, dados de calibração e telemetria."),
        "fit": L(
            "Arming is separate from applying a configuration, and software never overrides the hardware interlock. Amplifier design belongs to SYNWAVE-PA.",
            "Armar es distinto de aplicar una configuración, y el software nunca anula el enclavamiento por hardware. El diseño de amplificadores es de SYNWAVE-PA.",
            "Scharfschalten ist vom Übernehmen einer Konfiguration getrennt, und Software hebt die Hardwareverriegelung nie auf. Die Verstärkerentwicklung liegt in SYNWAVE-PA.",
            "L'armement est distinct de l'application d'une configuration, et le logiciel ne contourne jamais le verrouillage matériel. La conception des amplificateurs relève de SYNWAVE-PA.",
            "L'armamento è separato dall'applicazione di una configurazione e il software non scavalca mai l'interblocco hardware. Il progetto degli amplificatori è in SYNWAVE-PA.",
            "アーム操作は設定の適用とは別で、ソフトウェアがハードウェアインターロックを上書きすることはありません。増幅器の設計は SYNWAVE-PA が担当します。",
            "解除发射保险与应用配置相互独立，软件绝不越过硬件联锁。功放设计属于 SYNWAVE-PA。",
            "Armar é distinto de aplicar uma configuração, e o software nunca anula o encravamento por hardware. O desenho dos amplificadores pertence ao SYNWAVE-PA."),
        "today": L(
            "The permission rule in C++: transmit is allowed only when armed and every input is known and good. Unknown counts as no. Also a host model of the level and gain along an RF chain, with worst-case windows. With tests.",
            "La regla de permiso en C++: solo se permite transmitir armado y con todas las entradas conocidas y correctas. Desconocido cuenta como no. Además, un modelo en el ordenador del nivel y la ganancia a lo largo de una cadena de RF, con ventanas de peor caso. Con pruebas.",
            "Die Freigaberegel in C++: Senden nur, wenn scharfgeschaltet und alle Eingänge bekannt und in Ordnung sind. Unbekannt zählt als Nein. Dazu ein Rechnermodell von Pegel und Verstärkung entlang einer HF-Kette mit Worst-Case-Fenstern. Mit Tests.",
            "La règle d'autorisation en C++ : émettre n'est permis qu'armé et avec toutes les entrées connues et bonnes. Inconnu vaut non. Ainsi qu'un modèle sur ordinateur du niveau et du gain le long d'une chaîne RF, avec fenêtres de pire cas. Avec des tests.",
            "La regola di permesso in C++: si trasmette solo se armati e con tutti gli ingressi noti e corretti. Sconosciuto vale no. In più un modello su computer di livello e guadagno lungo una catena RF, con finestre del caso peggiore. Con test.",
            "アーム済みで、すべての入力が判明し正常な場合のみ送信を許可する C++ の規則です。不明は不許可と扱います。加えて、RF チェーン全体のレベルとゲインを最悪条件の範囲で扱うホスト上のモデルがあります。テスト付きです。",
            "用 C++ 实现的许可规则：仅当已解除保险且所有输入已知且正常时才允许发射，未知视为否。另有在主机上运行的射频链电平与增益模型，含最坏情况范围。附带测试。",
            "A regra de permissão em C++: só se pode emitir armado e com todas as entradas conhecidas e boas. Desconhecido conta como não. Além disso, um modelo no computador do nível e do ganho ao longo de uma cadeia RF, com janelas de pior caso. Com testes."),
    },
    "SYNWAVE-RF-ANALYZER": {
        "what": L(
            "Acquisition and measurement on a coupled sample of the output signal.",
            "Adquisición y medida sobre una muestra acoplada de la señal de salida.",
            "Erfassung und Messung an einer ausgekoppelten Probe des Ausgangssignals.",
            "Acquisition et mesure sur un échantillon couplé du signal de sortie.",
            "Acquisizione e misura su un campione accoppiato del segnale in uscita.",
            "出力信号から結合して取り出したサンプルの取得と測定を担当します。",
            "对从输出信号耦合出的采样进行采集和测量。",
            "Aquisição e medição sobre uma amostra acoplada do sinal de saída."),
        "fit": L(
            "Results travel to the server with their quality. Measuring never grants permission to transmit, and no receiver or converter has been chosen.",
            "Los resultados llegan al servidor con su calidad. Medir nunca concede permiso para transmitir, y no se ha elegido receptor ni conversor.",
            "Ergebnisse gehen mit ihrer Güte an den Server. Messen erteilt nie eine Sendefreigabe, und weder Empfänger noch Wandler sind gewählt.",
            "Les résultats parviennent au serveur avec leur qualité. Mesurer n'autorise jamais à émettre, et aucun récepteur ni convertisseur n'est choisi.",
            "I risultati arrivano al server con la loro qualità. La misura non concede mai il permesso di trasmettere e non è stato scelto alcun ricevitore o convertitore.",
            "結果は品質情報とともにサーバーへ送られます。測定が送信許可を与えることはなく、受信機も変換器も未選定です。",
            "结果连同质量标记一起送往服务器。测量绝不授予发射许可，接收机和转换器尚未选定。",
            "Os resultados chegam ao servidor com a respetiva qualidade. Medir nunca dá permissão para emitir, e não foi escolhido recetor nem conversor."),
        "today": L(
            "A measurement model on synthetic samples, in Python and in C++ with the same steps: spectrum with a Hann window, level, frequency, harmonics with total distortion and noise density, each figure with its declared uncertainty. A seeded synthetic generator and a portable noise source make one seed give the same block in both languages, and a parity test checks that they agree. Parameters live in a configuration file. Tests included.",
            "Un modelo de medida sobre muestras sintéticas, en Python y en C++ con los mismos pasos: espectro con ventana de Hann, nivel, frecuencia, armónicos con distorsión total y densidad de ruido, cada cifra con su incertidumbre declarada. Un generador sintético con semilla y una fuente de ruido portable hacen que una semilla dé el mismo bloque en los dos lenguajes, y una prueba de paridad comprueba que coinciden. Los parámetros están en un fichero de configuración. Con pruebas.",
            "Ein Messmodell für synthetische Abtastwerte, in Python und C++ mit denselben Schritten: Spektrum mit Hann-Fenster, Pegel, Frequenz, Oberwellen mit Gesamtverzerrung und Rauschdichte, jeder Wert mit seiner angegebenen Unsicherheit. Ein Seed-basierter synthetischer Generator und eine portable Rauschquelle sorgen dafür, dass ein Seed in beiden Sprachen denselben Block liefert; ein Paritätstest prüft die Übereinstimmung. Die Parameter stehen in einer Konfigurationsdatei. Mit Tests.",
            "Un modèle de mesure sur des échantillons synthétiques, en Python et en C++ avec les mêmes étapes : spectre avec fenêtre de Hann, niveau, fréquence, harmoniques avec distorsion totale et densité de bruit, chaque valeur avec son incertitude déclarée. Un générateur synthétique à graine et une source de bruit portable font qu'une graine donne le même bloc dans les deux langages, et un test de parité vérifie qu'ils concordent. Les paramètres sont dans un fichier de configuration. Avec des tests.",
            "Un modello di misura su campioni sintetici, in Python e in C++ con gli stessi passi: spettro con finestra di Hann, livello, frequenza, armoniche con distorsione totale e densità di rumore, ogni valore con la sua incertezza dichiarata. Un generatore sintetico con seme e una sorgente di rumore portabile fanno sì che un seme dia lo stesso blocco nei due linguaggi, e un test di parità verifica che coincidano. I parametri sono in un file di configurazione. Con test.",
            "合成サンプルに対する測定モデルを、同じ手順で Python と C++ の両方に実装しています。ハン窓付きスペクトル、レベル、周波数、全高調波歪みを含む高調波、ノイズ密度を求め、各値に宣言済みの不確かさを付けます。シード付きの合成信号生成器と移植可能なノイズ源により、同じシードなら両言語で同じブロックになり、パリティテストで一致を確認します。パラメーターは設定ファイルにあります。テスト付きです。",
            "针对合成采样的测量模型，用相同步骤分别以 Python 和 C++ 实现：汉宁窗频谱、电平、频率、含总失真的谐波和噪声密度，每个数值都附带声明的不确定度。带随机种子的合成信号发生器和可移植噪声源保证同一种子在两种语言中得到相同的数据块，并由一致性测试验证两者吻合。参数保存在配置文件中。附带测试。",
            "Um modelo de medição sobre amostras sintéticas, em Python e em C++ com os mesmos passos: espectro com janela de Hann, nível, frequência, harmónicos com distorção total e densidade de ruído, cada valor com a sua incerteza declarada. Um gerador sintético com semente e uma fonte de ruído portátil fazem com que uma semente dê o mesmo bloco nas duas linguagens, e um teste de paridade verifica que coincidem. Os parâmetros estão num ficheiro de configuração. Com testes."),
    },
    "SYNWAVE-HARDWARE": {
        "what": L(
            "The design files of the carrier board: converters, clocks, low-level RF and interlock.",
            "Los ficheros de diseño de la placa portadora: conversores, relojes, RF de bajo nivel y enclavamiento.",
            "Die Entwurfsdateien der Trägerplatine: Wandler, Takte, HF-Kleinsignal und Verriegelung.",
            "Les fichiers de conception de la carte porteuse : convertisseurs, horloges, RF bas niveau et verrouillage.",
            "I file di progetto della scheda carrier: convertitori, clock, RF a basso livello e interblocco.",
            "キャリア基板の設計ファイル。変換器、クロック、小信号 RF、インターロックを含みます。",
            "载板设计文件：转换器、时钟、低电平射频和联锁。",
            "Os ficheiros de desenho da placa de suporte: conversores, relógios, RF de baixo nível e encravamento."),
        "fit": L(
            "It holds design work only. Fabrication stays blocked until the design gates are closed with evidence.",
            "Contiene solo trabajo de diseño. La fabricación sigue bloqueada hasta cerrar con evidencia las puertas de diseño.",
            "Es enthält nur Entwurfsarbeit. Die Fertigung bleibt gesperrt, bis die Entwurfsstufen nachweislich abgeschlossen sind.",
            "Il ne contient que de la conception. La fabrication reste bloquée tant que les jalons de conception ne sont pas validés avec preuves.",
            "Contiene solo lavoro di progettazione. La produzione resta bloccata finché le fasi di progetto non sono chiuse con prove.",
            "設計作業のみを収めます。設計ゲートが根拠とともに完了するまで製造は行いません。",
            "仅包含设计工作。在设计关口凭证据关闭之前，不进行生产。",
            "Contém apenas trabalho de desenho. O fabrico fica bloqueado até as fases de desenho serem fechadas com provas."),
        "today": L(
            "Empty design folders, a gate list with every gate open and a test that keeps fabrication blocked. No schematics or boards.",
            "Carpetas de diseño vacías, una lista de puertas con todas abiertas y una prueba que mantiene bloqueada la fabricación. No hay esquemas ni placas.",
            "Leere Entwurfsordner, eine Stufenliste mit ausschließlich offenen Stufen und ein Test, der die Fertigung gesperrt hält. Keine Schaltpläne oder Platinen.",
            "Des dossiers de conception vides, une liste de jalons tous ouverts et un test qui maintient la fabrication bloquée. Ni schémas ni cartes.",
            "Cartelle di progetto vuote, un elenco di fasi tutte aperte e un test che mantiene bloccata la produzione. Nessuno schema né scheda.",
            "空の設計フォルダー、すべて未完了のゲート一覧、製造禁止を保つテストがあります。回路図も基板もありません。",
            "空的设计文件夹、全部未关闭的关口清单，以及确保生产保持锁定的测试。没有原理图和电路板。",
            "Pastas de desenho vazias, uma lista de fases todas em aberto e um teste que mantém o fabrico bloqueado. Sem esquemas nem placas."),
    },
    "SYNWAVE-PA": {
        "what": L(
            "The design of separate FM and DAB power amplifier stages with their filters and cooling.",
            "El diseño de las etapas de potencia FM y DAB por separado, con sus filtros y refrigeración.",
            "Der Entwurf getrennter FM- und DAB-Endstufen mit Filtern und Kühlung.",
            "La conception d'étages de puissance FM et DAB séparés, avec filtres et refroidissement.",
            "Il progetto di stadi di potenza FM e DAB separati, con filtri e raffreddamento.",
            "FM と DAB を分けた電力増幅段と、そのフィルター・冷却の設計です。",
            "FM 与 DAB 独立功放级及其滤波和散热的设计。",
            "O desenho de andares de potência FM e DAB separados, com filtros e arrefecimento."),
        "fit": L(
            "It is fed by the low-level RF output of the carrier. Transistors are candidates, not approved parts, and no power rating is claimed.",
            "Se alimenta de la salida RF de bajo nivel de la portadora. Los transistores son candidatos, no piezas aprobadas, y no se declara ninguna potencia.",
            "Gespeist wird sie vom HF-Kleinsignalausgang der Trägerplatine. Die Transistoren sind Kandidaten, keine freigegebenen Teile, und es wird keine Leistung zugesagt.",
            "Il est alimenté par la sortie RF bas niveau de la carte porteuse. Les transistors sont des candidats, non des composants approuvés, et aucune puissance n'est annoncée.",
            "È alimentato dall'uscita RF a basso livello della scheda carrier. I transistor sono candidati, non componenti approvati, e non si dichiara alcuna potenza.",
            "キャリア基板の小信号 RF 出力を入力とします。トランジスタは候補であって承認済み部品ではなく、出力値は公表しません。",
            "它由载板的低电平射频输出驱动。晶体管仅为候选、尚未批准，不宣称任何功率指标。",
            "É alimentado pela saída RF de baixo nível da placa de suporte. Os transístores são candidatos, não peças aprovadas, e não se anuncia qualquer potência."),
        "today": L(
            "Empty design folders, a decibel and watt calculation with tests, a host model of the standing-wave-ratio and temperature protection (foldback, latched trips, unknown readings allow no power) with tests, and a gate list with every gate open.",
            "Carpetas de diseño vacías, un cálculo de decibelios y vatios con pruebas, un modelo en el ordenador de la protección por relación de onda estacionaria y temperatura (reducción de potencia, disparos enclavados, una lectura desconocida no permite potencia) con pruebas y una lista de puertas con todas abiertas.",
            "Leere Entwurfsordner, eine Dezibel-Watt-Berechnung mit Tests, ein Rechnermodell des Schutzes bei Stehwellenverhältnis und Temperatur (Leistungsrücknahme, verriegelte Abschaltungen, unbekannte Messwerte erlauben keine Leistung) mit Tests und eine Stufenliste mit ausschließlich offenen Stufen.",
            "Des dossiers de conception vides, un calcul décibels et watts avec des tests, un modèle sur ordinateur de la protection contre le rapport d'ondes stationnaires et la température (réduction de puissance, déclenchements verrouillés, une mesure inconnue n'autorise aucune puissance) avec des tests et une liste de jalons tous ouverts.",
            "Cartelle di progetto vuote, un calcolo decibel e watt con test, un modello su computer della protezione da rapporto d'onde stazionarie e temperatura (riduzione di potenza, interventi con blocco, una lettura sconosciuta non consente potenza) con test e un elenco di fasi tutte aperte.",
            "空の設計フォルダー、テスト付きのデシベル・ワット換算、定在波比と温度に対する保護(出力の低減、保持されるトリップ、不明な測定値では出力を許可しない)のホスト上のモデルとそのテスト、すべて未完了のゲート一覧があります。",
            "空的设计文件夹、带测试的分贝与瓦特换算、在主机上运行的驻波比与温度保护模型(功率回退、锁定的跳闸、读数未知时不允许输出功率)及其测试，以及全部未关闭的关口清单。",
            "Pastas de desenho vazias, um cálculo de decibéis e watts com testes, um modelo no computador da proteção por relação de ondas estacionárias e temperatura (redução de potência, disparos retidos, uma leitura desconhecida não permite potência) com testes e uma lista de fases todas em aberto."),
    },
    "SYNWAVE-POWER": {
        "what": L(
            "The design of the power supplies, DC distribution, protections and power-up order.",
            "El diseño de las fuentes, la distribución en continua, las protecciones y el orden de encendido.",
            "Der Entwurf von Stromversorgung, Gleichstromverteilung, Schutz und Einschaltreihenfolge.",
            "La conception des alimentations, de la distribution continue, des protections et de l'ordre de mise sous tension.",
            "Il progetto di alimentatori, distribuzione in continua, protezioni e sequenza di accensione.",
            "電源、直流配電、保護、電源投入順序の設計です。",
            "电源、直流配电、保护和上电时序的设计。",
            "O desenho das fontes, da distribuição em corrente contínua, das proteções e da ordem de arranque."),
        "fit": L(
            "It serves the carrier and the amplifiers. The rail map is not fixed; the software that manages power lives in SYNWAVE-CONTROL.",
            "Da servicio a la portadora y a los amplificadores. El mapa de raíles no está fijado; el software que gestiona la alimentación está en SYNWAVE-CONTROL.",
            "Er versorgt Trägerplatine und Verstärker. Der Schienenplan steht noch nicht fest; die Software zur Stromverwaltung liegt in SYNWAVE-CONTROL.",
            "Elle dessert la carte porteuse et les amplificateurs. Le plan des rails n'est pas arrêté ; le logiciel de gestion d'alimentation est dans SYNWAVE-CONTROL.",
            "Serve la scheda carrier e gli amplificatori. La mappa delle linee non è fissata; il software di gestione dell'alimentazione è in SYNWAVE-CONTROL.",
            "キャリア基板と増幅器に電力を供給します。電源系統図は未確定で、電源管理ソフトウェアは SYNWAVE-CONTROL にあります。",
            "为载板和功放供电。电源轨规划尚未确定；电源管理软件位于 SYNWAVE-CONTROL。",
            "Serve a placa de suporte e os amplificadores. O mapa de linhas de alimentação não está fixado; o software de gestão de energia está no SYNWAVE-CONTROL."),
        "today": L(
            "Empty design folders, a rail map with every value to be decided and a test that keeps it honest, plus a host model of the power-up order and rail limits with placeholder values and tests.",
            "Carpetas de diseño vacías, un mapa de raíles con todos los valores por decidir y una prueba que lo mantiene así, más un modelo en el ordenador del orden de encendido y los límites de los raíles con valores provisionales y pruebas.",
            "Leere Entwurfsordner, ein Schienenplan mit ausschließlich offenen Werten und ein Test, der das sicherstellt, dazu ein Rechnermodell von Einschaltreihenfolge und Schienengrenzen mit Platzhalterwerten und Tests.",
            "Des dossiers de conception vides, un plan des rails dont toutes les valeurs restent à décider et un test qui le garantit, ainsi qu'un modèle sur ordinateur de l'ordre de mise sous tension et des limites des rails, avec des valeurs provisoires et des tests.",
            "Cartelle di progetto vuote, una mappa delle linee con tutti i valori da decidere e un test che lo verifica, più un modello su computer della sequenza di accensione e dei limiti delle linee con valori provvisori e test.",
            "空の設計フォルダー、すべての値が未定の電源系統表、それを確認するテストに加え、電源投入順序と電源ラインの制限値を仮の値で扱うホスト上のモデルとそのテストがあります。",
            "空的设计文件夹、所有数值待定的电源轨表，以及保证其属实的测试；另有上电顺序与电源轨限值的主机模型，数值为占位值，并附测试。",
            "Pastas de desenho vazias, um mapa de linhas com todos os valores por decidir e um teste que o garante, mais um modelo no computador da ordem de arranque e dos limites das linhas, com valores provisórios e testes."),
    },
    "SYNWAVE-FIRMWARE": {
        "what": L(
            "The firmware of the controllers inside the modules: amplifier pallets, supplies and auxiliary supervisor.",
            "El firmware de los controladores de los módulos: etapas de potencia, fuentes y supervisor auxiliar.",
            "Die Firmware der Controller in den Modulen: Endstufenpaletten, Netzteile und Hilfsüberwachung.",
            "Le micrologiciel des contrôleurs des modules : étages de puissance, alimentations et superviseur auxiliaire.",
            "Il firmware dei controllori nei moduli: stadi di potenza, alimentatori e supervisore ausiliario.",
            "モジュール内のコントローラー用ファームウェアです。増幅段、電源、補助監視を対象とします。",
            "模块内控制器的固件：功放模块、电源和辅助监督器。",
            "O firmware dos controladores dos módulos: andares de potência, fontes e supervisor auxiliar."),
        "fit": L(
            "Each microcontroller is chosen by the requirements of its place. The controllers talk to the compute module over CAN. Physical protection must not depend on them.",
            "Cada microcontrolador se elige por los requisitos de su sitio. Los controladores hablan con el módulo de cómputo por CAN. La protección física no debe depender de ellos.",
            "Jeder Mikrocontroller wird nach den Anforderungen seines Einbauorts gewählt. Die Controller sprechen über CAN mit dem Rechenmodul. Der physische Schutz darf nicht von ihnen abhängen.",
            "Chaque microcontrôleur est choisi selon les exigences de son emplacement. Les contrôleurs communiquent avec le module de calcul par CAN. La protection physique ne doit pas dépendre d'eux.",
            "Ogni microcontrollore è scelto in base ai requisiti della sua posizione. I controllori parlano con il modulo di calcolo tramite CAN. La protezione fisica non deve dipendere da essi.",
            "各マイコンは設置場所の要件に応じて選定します。コントローラーは CAN で演算モジュールと通信します。物理的な保護はコントローラーに依存させません。",
            "每个微控制器按其所在位置的需求选定。控制器通过 CAN 与计算模块通信。物理保护不得依赖于它们。",
            "Cada microcontrolador é escolhido pelos requisitos do seu lugar. Os controladores comunicam com o módulo de computação por CAN. A proteção física não pode depender deles."),
        "today": L(
            "A host-tested C++ core with a protection state that latches faults and treats old telemetry as unknown.",
            "Un núcleo C++ probado en el ordenador con un estado de protección que retiene los fallos y trata la telemetría antigua como desconocida.",
            "Ein auf dem Rechner getesteter C++-Kern mit einem Schutzzustand, der Fehler festhält und alte Telemetrie als unbekannt wertet.",
            "Un cœur C++ testé sur ordinateur avec un état de protection qui mémorise les défauts et considère la télémétrie ancienne comme inconnue.",
            "Un nucleo C++ testato sul computer con uno stato di protezione che memorizza i guasti e considera sconosciuta la telemetria vecchia.",
            "故障を保持し、古いテレメトリを不明とみなす保護状態を持つ、PC 上でテスト済みの C++ コアです。",
            "一个在主机上测试过的 C++ 内核，其保护状态会锁存故障，并将过期遥测视为未知。",
            "Um núcleo C++ testado no computador com um estado de proteção que retém falhas e trata a telemetria antiga como desconhecida."),
    },
    "SYNWAVE-OS": {
        "what": L(
            "The Linux image of the compute module, with its services, updates and recovery.",
            "La imagen Linux del módulo de cómputo, con sus servicios, actualización y recuperación.",
            "Das Linux-Abbild des Rechenmoduls mit Diensten, Aktualisierung und Wiederherstellung.",
            "L'image Linux du module de calcul, avec ses services, ses mises à jour et sa récupération.",
            "L'immagine Linux del modulo di calcolo, con servizi, aggiornamenti e ripristino.",
            "演算モジュール用の Linux イメージ。サービス、更新、復旧を含みます。",
            "计算模块的 Linux 镜像，包含服务、更新和恢复功能。",
            "A imagem Linux do módulo de computação, com serviços, atualização e recuperação."),
        "fit": L(
            "It installs the services of the other repositories. The base distribution is Debian.",
            "Instala los servicios de los demás repositorios. La distribución base es Debian.",
            "Es installiert die Dienste der anderen Repositorys. Die Basisdistribution ist Debian.",
            "Elle installe les services des autres dépôts. La distribution de base est Debian.",
            "Installa i servizi degli altri repository. La distribuzione di base è Debian.",
            "他のリポジトリのサービスを組み込みます。ベースとなるディストリビューションは Debian です。",
            "它安装其他仓库的服务。基础发行版为 Debian。",
            "Instala os serviços dos outros repositórios. A distribuição de base é o Debian."),
        "today": L(
            "A service unit for the server, a configuration file with safe defaults and a test of both.",
            "Una unidad de servicio para el servidor, un fichero de configuración con valores seguros y una prueba de ambos.",
            "Eine Service-Unit für den Server, eine Konfigurationsdatei mit sicheren Standardwerten und ein Test für beide.",
            "Une unité de service pour le serveur, un fichier de configuration aux valeurs sûres et un test des deux.",
            "Un'unità di servizio per il server, un file di configurazione con valori sicuri e un test di entrambi.",
            "サーバー用のサービス定義、安全な初期値の設定ファイル、両方のテストがあります。",
            "包含服务器的服务单元、带安全默认值的配置文件以及二者的测试。",
            "Uma unidade de serviço para o servidor, um ficheiro de configuração com valores seguros e um teste de ambos."),
    },
    "SYNWAVE-INFRA": {
        "what": L(
            "Delivery: packaging, signing, component lists, deployment and rollback.",
            "Entrega: empaquetado, firma, listas de componentes, despliegue y vuelta atrás.",
            "Auslieferung: Paketierung, Signierung, Komponentenlisten, Bereitstellung und Rücknahme.",
            "Livraison : empaquetage, signature, listes de composants, déploiement et retour arrière.",
            "Distribuzione: pacchetti, firma, elenchi dei componenti, installazione e ripristino.",
            "配布まわり。パッケージ化、署名、構成部品一覧、展開、切り戻しを担当します。",
            "交付：打包、签名、组件清单、部署和回滚。",
            "Entrega: empacotamento, assinatura, listas de componentes, instalação e reversão."),
        "fit": L(
            "It serves every repository and is never needed at run time. Signing keys are never stored in a repository.",
            "Sirve a todos los repositorios y nunca hace falta en ejecución. Las claves de firma nunca se guardan en un repositorio.",
            "Es dient allen Repositorys und wird zur Laufzeit nie benötigt. Signaturschlüssel liegen nie in einem Repository.",
            "Il sert tous les dépôts et n'est jamais nécessaire à l'exécution. Les clés de signature ne sont jamais stockées dans un dépôt.",
            "Serve tutti i repository e non è mai necessario in esecuzione. Le chiavi di firma non si conservano mai in un repository.",
            "全リポジトリを支え、実行時には不要です。署名鍵をリポジトリに置くことはありません。",
            "它服务于所有仓库，运行时不需要。签名密钥绝不存放在仓库中。",
            "Serve todos os repositórios e nunca é necessário em execução. As chaves de assinatura nunca são guardadas num repositório."),
        "today": L(
            "A tool that writes and verifies a SHA-256 list of the files of a package, with tests. Nothing is signed yet.",
            "Una herramienta que escribe y verifica la lista SHA-256 de los ficheros de un paquete, con pruebas. Todavía no se firma nada.",
            "Ein Werkzeug, das die SHA-256-Liste der Dateien eines Pakets schreibt und prüft, mit Tests. Signiert wird noch nichts.",
            "Un outil qui écrit et vérifie la liste SHA-256 des fichiers d'un paquet, avec des tests. Rien n'est encore signé.",
            "Uno strumento che scrive e verifica l'elenco SHA-256 dei file di un pacchetto, con test. Non si firma ancora nulla.",
            "パッケージ内ファイルの SHA-256 一覧を作成・検証するツールとテストがあります。署名はまだ行いません。",
            "一个生成并校验软件包内文件 SHA-256 清单的工具，附带测试。目前尚未签名任何内容。",
            "Uma ferramenta que escreve e verifica a lista SHA-256 dos ficheiros de um pacote, com testes. Ainda não se assina nada."),
    },
    "SYNWAVE-TOOLS": {
        "what": L(
            "Developer tools: validators, diagnostics, log analysis and laboratory helpers.",
            "Herramientas de desarrollo: validadores, diagnóstico, análisis de registros y ayudas de laboratorio.",
            "Entwicklerwerkzeuge: Prüfer, Diagnose, Protokollanalyse und Laborhilfen.",
            "Outils de développement : validateurs, diagnostic, analyse de journaux et aides de laboratoire.",
            "Strumenti di sviluppo: validatori, diagnostica, analisi dei log e ausili da laboratorio.",
            "開発ツール。検証、診断、ログ解析、実験室向けの補助を提供します。",
            "开发工具：校验器、诊断、日志分析和实验室辅助工具。",
            "Ferramentas de desenvolvimento: validadores, diagnóstico, análise de registos e apoios de laboratório."),
        "fit": L(
            "No product component depends on them at run time.",
            "Ningún componente del producto depende de ellas en ejecución.",
            "Keine Produktkomponente hängt zur Laufzeit von ihnen ab.",
            "Aucun composant du produit n'en dépend à l'exécution.",
            "Nessun componente del prodotto dipende da essi in esecuzione.",
            "製品の構成要素が実行時にこれらへ依存することはありません。",
            "任何产品组件在运行时都不依赖它们。",
            "Nenhum componente do produto depende delas em execução."),
        "today": L(
            "A command that reads the manifest of every SYNWAVE checkout next to it and reports versions and problems, with tests.",
            "Un comando que lee el manifiesto de cada copia de SYNWAVE junto a él e informa de versiones y problemas, con pruebas.",
            "Ein Befehl, der das Manifest jedes benachbarten SYNWAVE-Checkouts liest und Versionen und Probleme meldet, mit Tests.",
            "Une commande qui lit le manifeste de chaque copie SYNWAVE voisine et signale versions et problèmes, avec des tests.",
            "Un comando che legge il manifesto di ogni copia SYNWAVE accanto e segnala versioni e problemi, con test.",
            "隣にある各 SYNWAVE チェックアウトのマニフェストを読み、バージョンと問題を報告するコマンドとテストがあります。",
            "一个读取相邻各 SYNWAVE 检出目录清单并报告版本与问题的命令，附带测试。",
            "Um comando que lê o manifesto de cada cópia SYNWAVE ao lado e indica versões e problemas, com testes."),
    },
    "SYNWAVE-UPDATER": {
        "what": L(
            'Finds, installs and updates the SYNWAVE repositories on a computer, one project at a time, from the command line or a window in eight languages.',
            'Busca, instala y actualiza los repositorios de SYNWAVE en un ordenador, un proyecto cada vez, desde la línea de comandos o una ventana en ocho idiomas.',
            'Findet, installiert und aktualisiert die SYNWAVE-Repositorys auf einem Rechner, Projekt für Projekt, per Kommandozeile oder in einem Fenster in acht Sprachen.',
            'Trouve, installe et met à jour les dépôts SYNWAVE sur un ordinateur, un projet à la fois, en ligne de commande ou dans une fenêtre en huit langues.',
            'Trova, installa e aggiorna i repository SYNWAVE su un computer, un progetto alla volta, da riga di comando o da una finestra in otto lingue.',
            'コンピューター上の SYNWAVE リポジトリを、コマンドラインまたは 8 言語のウィンドウから、1 プロジェクトずつ検出・インストール・更新します。',
            '在计算机上逐个查找、安装和更新 SYNWAVE 仓库，可使用命令行或支持八种语言的窗口。',
            'Encontra, instala e atualiza os repositórios SYNWAVE num computador, um projeto de cada vez, na linha de comandos ou numa janela em oito idiomas.'),
        "fit": L(
            'It reads the manifest each repository publishes, builds a candidate in a staging folder and only then puts it in place, keeping backups to go back to.',
            'Lee el manifiesto que publica cada repositorio, compila la versión candidata en una carpeta aparte y solo entonces la pone en su sitio, guardando copias para volver atrás.',
            'Es liest das Manifest jedes Repositorys, baut den Kandidaten in einem separaten Ordner und setzt ihn erst dann ein; Sicherungen erlauben den Rückweg.',
            "Il lit le manifeste publié par chaque dépôt, compile la version candidate dans un dossier séparé et ne la met en place qu'ensuite, avec des copies pour revenir en arrière.",
            'Legge il manifesto pubblicato da ogni repository, compila la versione candidata in una cartella separata e solo dopo la mette al suo posto, con copie per tornare indietro.',
            '各リポジトリが公開するマニフェストを読み、候補版を別フォルダーでビルドしてから配置します。戻すためのバックアップも残します。',
            '它读取每个仓库发布的清单，在单独的暂存文件夹中构建候选版本，通过后才替换到位，并保留可回退的备份。',
            'Lê o manifesto que cada repositório publica, compila a versão candidata numa pasta separada e só depois a coloca no lugar, guardando cópias para voltar atrás.'),
        "today": L(
            'The engine, the command line and the windows are written and tried only with automated tests. The public key of the SYNWAVE releases is shipped and pinned, and the default release channel installs only version tags signed with it: a repository without such a tag gets nothing installed from that channel. The development channel, chosen by hand, follows the main branch and warns about unsigned commits.',
            'El motor, la línea de comandos y las ventanas están escritos y solo se han probado con pruebas automáticas. La clave pública de las releases de SYNWAVE viene incluida y fijada, y el canal por defecto (releases) solo instala etiquetas de versión firmadas con ella: de un repositorio sin una etiqueta así ese canal no instala nada. El canal de desarrollo, que se elige a mano, sigue la rama principal y avisa de los commits sin firmar.',
            'Engine, Kommandozeile und Fenster sind geschrieben und nur mit automatischen Tests erprobt. Der öffentliche Schlüssel der SYNWAVE-Releases wird mitgeliefert und ist fest hinterlegt, und der voreingestellte Release-Kanal installiert nur damit signierte Versions-Tags: Aus einem Repository ohne ein solches Tag installiert dieser Kanal nichts. Der von Hand gewählte Entwicklungskanal folgt dem Hauptzweig und warnt vor unsignierten Commits.',
            "Le moteur, la ligne de commande et les fenêtres sont écrits et n'ont été essayés qu'avec des tests automatiques. La clé publique des releases SYNWAVE est fournie et épinglée, et le canal par défaut (releases) n'installe que des étiquettes de version signées avec elle : d'un dépôt sans une telle étiquette, ce canal n'installe rien. Le canal de développement, choisi à la main, suit la branche principale et signale les commits non signés.",
            'Il motore, la riga di comando e le finestre sono scritti e provati solo con test automatici. La chiave pubblica delle release SYNWAVE è inclusa e fissata, e il canale predefinito (release) installa solo tag di versione firmati con essa: da un repository senza un tag del genere quel canale non installa nulla. Il canale di sviluppo, scelto a mano, segue il ramo principale e avvisa dei commit non firmati.',
            'エンジン、コマンドライン、ウィンドウは実装済みですが、自動テストでしか試していません。SYNWAVE のリリース用公開鍵は同梱され固定されています。既定のリリースチャネルはこの鍵で署名されたバージョンタグだけをインストールするため、そのようなタグがないリポジトリからは何もインストールされません。手動で選ぶ開発チャネルはメインブランチを追い、署名のないコミットを警告します。',
            '引擎、命令行和窗口已经编写完成，但仅通过自动化测试验证。SYNWAVE 发布版本的公钥随程序提供并已固定，默认的发布通道只安装用该密钥签名的版本标签：没有此类标签的仓库，该通道不会安装任何内容。手动选择的开发通道跟随主分支，并对未签名的提交发出警告。',
            'O motor, a linha de comandos e as janelas estão escritos e só foram experimentados com testes automáticos. A chave pública das releases SYNWAVE vem incluída e fixada, e o canal predefinido (releases) só instala etiquetas de versão assinadas com ela: de um repositório sem uma etiqueta assim esse canal não instala nada. O canal de desenvolvimento, escolhido à mão, segue o ramo principal e avisa dos commits sem assinatura.'),
    },
    "SYNWAVE-TEST": {
        "what": L(
            "Simulators, conformance vectors and test benches for the whole ecosystem.",
            "Simuladores, vectores de conformidad y bancos de prueba para todo el ecosistema.",
            "Simulatoren, Konformitätsvektoren und Prüfstände für das gesamte Ökosystem.",
            "Simulateurs, vecteurs de conformité et bancs d'essai pour tout l'écosystème.",
            "Simulatori, vettori di conformità e banchi di prova per tutto l'ecosistema.",
            "エコシステム全体向けのシミュレーター、適合性テストベクトル、試験ベンチです。",
            "面向整个生态系统的模拟器、一致性向量和测试台。",
            "Simuladores, vetores de conformidade e bancadas de ensaio para todo o ecossistema."),
        "fit": L(
            "It stands in for hardware that does not exist yet. A simulation never counts as proof of RF behaviour.",
            "Sustituye al hardware que todavía no existe. Una simulación nunca cuenta como prueba del comportamiento en RF.",
            "Es ersetzt noch nicht vorhandene Hardware. Eine Simulation gilt nie als Nachweis des HF-Verhaltens.",
            "Il remplace le matériel qui n'existe pas encore. Une simulation ne constitue jamais une preuve du comportement RF.",
            "Sostituisce l'hardware che non esiste ancora. Una simulazione non vale mai come prova del comportamento RF.",
            "まだ存在しないハードウェアの代わりを務めます。シミュレーションは RF 性能の証明にはなりません。",
            "它代替尚不存在的硬件。仿真结果绝不能作为射频性能的证明。",
            "Substitui o hardware que ainda não existe. Uma simulação nunca conta como prova do comportamento em RF."),
        "today": L(
            "A seeded simulator of amplifier module telemetry with faults, and a model of a transmitter with three power stages, a muting link, heartbeat, interlock and temperature sensor, with latencies and faults injected on a schedule. A contract (version 1) that states observations and commands as plain data, validated on both sides, and a reference controller that follows it, so the integration scenarios need no other repository (in process or through a pipe). A test bench with a simulated transmitter: a state machine with a supervisor stepped by eight scenarios, among them the hardware RF inhibit that wins over any command, loss of telemetry, high VSWR with power fold-back and an open load that trips a fault. A safety checker runs every scenario over many seeds, and a command line lists and runs them. Parameters live in strictly read configuration files. Nothing transmits and the numbers are illustrative. Tests included.",
            "Un simulador con semilla de la telemetría de un módulo de potencia, con fallos, y un modelo de transmisor con tres etapas de potencia, enlace de silenciado, latido, enclavamiento y sensor de temperatura, con latencias y fallos inyectados según un calendario. Un contrato (versión 1) que expresa observaciones y órdenes como datos simples, validados en ambos lados, y un controlador de referencia que lo cumple, de modo que los escenarios de integración no necesitan ningún otro repositorio (en proceso o por una tubería). Un banco de pruebas con un transmisor simulado: una máquina de estados con supervisor recorrida por ocho escenarios, entre ellos la inhibición de RF por hardware que gana a cualquier orden, la pérdida de telemetría, la ROE alta con reducción de potencia y una carga abierta que provoca un fallo. Un comprobador de seguridad pasa cada escenario con muchas semillas y una línea de comandos los lista y ejecuta. Los parámetros están en ficheros de configuración de lectura estricta. Nada transmite y las cifras son ilustrativas. Con pruebas.",
            "Ein Seed-basierter Simulator der Telemetrie eines Endstufenmoduls mit Fehlern und ein Sendermodell mit drei Leistungsstufen, Stummschalt-Verbindung, Lebenszeichen, Verriegelung und Temperatursensor, mit Latenzen und nach Zeitplan eingespeisten Fehlern. Ein Vertrag (Version 1), der Beobachtungen und Befehle als einfache Daten beschreibt und auf beiden Seiten prüft, und ein Referenzregler, der ihn einhält, sodass die Integrationsszenarien kein weiteres Repository brauchen (im Prozess oder über eine Pipe). Ein Prüfstand mit simuliertem Sender: eine Zustandsmaschine mit Überwacher, durchlaufen von acht Szenarien, darunter die Hardware-HF-Sperre, die jedem Befehl vorgeht, Telemetrieverlust, hohes VSWR mit Leistungsrücknahme und eine offene Last, die einen Fehler auslöst. Ein Sicherheitsprüfer lässt jedes Szenario über viele Seeds laufen, und eine Kommandozeile listet und startet sie. Die Parameter stehen in streng gelesenen Konfigurationsdateien. Nichts sendet, die Zahlen sind beispielhaft. Mit Tests.",
            "Un simulateur à graine de la télémétrie d'un module de puissance, avec défauts, et un modèle d'émetteur à trois étages de puissance, liaison de coupure, signal de vie, verrouillage et capteur de température, avec des latences et des défauts injectés selon un calendrier. Un contrat (version 1) qui exprime observations et commandes comme des données simples, validées des deux côtés, et un contrôleur de référence qui le respecte, de sorte que les scénarios d'intégration n'ont besoin d'aucun autre dépôt (dans le processus ou par un tube). Un banc d'essai avec un émetteur simulé : une machine à états avec superviseur parcourue par huit scénarios, dont l'inhibition RF matérielle qui l'emporte sur toute commande, la perte de télémétrie, un ROS élevé avec réduction de puissance et une charge ouverte qui déclenche un défaut. Un vérificateur de sécurité fait passer chaque scénario sur de nombreuses graines, et une ligne de commande les liste et les exécute. Les paramètres sont dans des fichiers de configuration lus strictement. Rien n'émet et les chiffres sont illustratifs. Avec des tests.",
            "Un simulatore con seme della telemetria di un modulo di potenza, con guasti, e un modello di trasmettitore con tre stadi di potenza, collegamento di silenziamento, battito, interblocco e sensore di temperatura, con latenze e guasti iniettati secondo un calendario. Un contratto (versione 1) che esprime osservazioni e comandi come dati semplici, validati su entrambi i lati, e un controllore di riferimento che lo rispetta, così gli scenari di integrazione non richiedono nessun altro repository (nel processo o tramite una pipe). Un banco di prova con un trasmettitore simulato: una macchina a stati con supervisore percorsa da otto scenari, tra cui l'inibizione RF hardware che prevale su qualsiasi comando, la perdita di telemetria, un ROS alto con riduzione di potenza e un carico aperto che provoca un guasto. Un verificatore di sicurezza fa passare ogni scenario su molti semi, e una riga di comando li elenca ed esegue. I parametri sono in file di configurazione letti in modo rigoroso. Nulla trasmette e i numeri sono illustrativi. Con test.",
            "故障を含む増幅モジュールのテレメトリを再現するシード付きシミュレーターに加え、3段の電力ステージ、消音リンク、ハートビート、インターロック、温度センサーを備え、レイテンシと予定に沿って注入される故障を扱う送信機モデルがあります。観測値とコマンドを単純なデータとして定め双方で検証するコントラクト（バージョン1）と、それに従うリファレンスコントローラーにより、統合シナリオは他のリポジトリなしで（プロセス内またはパイプ経由で）動きます。模擬送信機の試験ベンチでは、監視付きの状態機械を8つのシナリオで動かし、あらゆる命令に優先するハードウェアの RF インヒビット、テレメトリ喪失、高 VSWR による出力絞り込み、開放負荷による故障トリップなどを含みます。安全チェッカーが各シナリオを多数のシードで検証し、コマンドラインから一覧表示と実行ができます。パラメーターは厳格に読み込まれる設定ファイルにあります。何も送信せず、数値は例示です。テスト付きです。",
            "除了带随机种子、可注入故障的功放模块遥测模拟器，还有一个发射机模型：三个功率级、静音链路、心跳、联锁和温度传感器，延迟和故障按计划注入。契约（版本 1）把观测值和命令表示为简单数据并在两端校验，参考控制器遵循该契约，因此集成场景无需任何其他仓库（进程内或通过管道运行）。测试台带模拟发射机：带监督器的状态机由八个场景驱动，包括优先于任何命令的硬件射频抑制、遥测丢失、高驻波比下的功率回退，以及触发故障的开路负载。安全检查器用大量种子验证每个场景，命令行可列出并运行这些场景。参数保存在严格读取的配置文件中。不会发射任何信号，数值仅作示意。附带测试。",
            "Um simulador com semente da telemetria de um módulo de potência, com falhas, e um modelo de emissor com três andares de potência, ligação de silenciamento, sinal de vida, interbloqueio e sensor de temperatura, com latências e falhas injetadas segundo um calendário. Um contrato (versão 1) que exprime observações e comandos como dados simples, validados nos dois lados, e um controlador de referência que o cumpre, de modo que os cenários de integração não precisam de nenhum outro repositório (no processo ou por um encadeamento). Uma bancada de ensaio com um emissor simulado: uma máquina de estados com supervisor percorrida por oito cenários, entre eles a inibição de RF por hardware que prevalece sobre qualquer comando, a perda de telemetria, a ROE alta com redução de potência e uma carga aberta que provoca uma falha. Um verificador de segurança passa cada cenário por muitas sementes, e uma linha de comandos lista-os e executa-os. Os parâmetros estão em ficheiros de configuração lidos de forma estrita. Nada emite e os números são ilustrativos. Com testes."),
    },
    "SYNWAVE-SDK": {
        "what": L(
            "Client libraries for programs that use the public API of SYNWAVE.",
            "Librerías cliente para programas que usan la API pública de SYNWAVE.",
            "Client-Bibliotheken für Programme, die die öffentliche API von SYNWAVE nutzen.",
            "Bibliothèques clientes pour les programmes qui utilisent l'API publique de SYNWAVE.",
            "Librerie client per i programmi che usano l'API pubblica di SYNWAVE.",
            "SYNWAVE の公開 API を使うプログラム向けのクライアントライブラリです。",
            "供调用 SYNWAVE 公共 API 的程序使用的客户端库。",
            "Bibliotecas cliente para programas que usam a API pública do SYNWAVE."),
        "fit": L(
            "They only use what SYNWAVE-SERVER publishes, with the contracts of SYNWAVE-CORE. Python and TypeScript come first.",
            "Solo usan lo que publica SYNWAVE-SERVER, con los contratos de SYNWAVE-CORE. Primero Python y TypeScript.",
            "Sie nutzen nur, was SYNWAVE-SERVER veröffentlicht, mit den Verträgen aus SYNWAVE-CORE. Zuerst Python und TypeScript.",
            "Elles n'utilisent que ce que publie SYNWAVE-SERVER, avec les contrats de SYNWAVE-CORE. Python et TypeScript d'abord.",
            "Usano solo ciò che pubblica SYNWAVE-SERVER, con i contratti di SYNWAVE-CORE. Prima Python e TypeScript.",
            "SYNWAVE-SERVER が公開するものだけを、SYNWAVE-CORE の契約に沿って利用します。まずは Python と TypeScript です。",
            "它们只使用 SYNWAVE-SERVER 发布的接口，并遵循 SYNWAVE-CORE 的契约。首先支持 Python 和 TypeScript。",
            "Só usam o que o SYNWAVE-SERVER publica, com os contratos do SYNWAVE-CORE. Primeiro Python e TypeScript."),
        "today": L(
            "A Python client and a TypeScript client with a token: health, information, who you are, readings, alarms and events, configuration transactions, a follower of the WebSocket of events that reconnects without losing events, and the orders to mute the RF output, acknowledge an alarm and clear a fault. Server refusals arrive as errors with their code. No call arms or transmits. Tests included.",
            "Un cliente Python y otro TypeScript con token: salud, información, quién eres, lecturas, alarmas y eventos, transacciones de configuración, un seguidor del WebSocket de eventos que se reconecta sin perder eventos, y las órdenes de silenciar la RF, reconocer una alarma y borrar un fallo. Los rechazos del servidor llegan como errores con su código. Ninguna llamada arma ni transmite. Con pruebas.",
            "Ein Python- und ein TypeScript-Client mit Token: Zustand, Information, wer man ist, Messwerte, Alarme und Ereignisse, Konfigurationstransaktionen, ein Verfolger des WebSocket der Ereignisse, der sich ohne Ereignisverlust neu verbindet, sowie die Befehle zum Stummschalten der HF, zum Quittieren eines Alarms und zum Löschen einer Störung. Ablehnungen des Servers kommen als Fehler mit ihrem Code an. Kein Aufruf scharfschaltet oder sendet. Mit Tests.",
            "Un client Python et un client TypeScript avec jeton : santé, informations, qui vous êtes, mesures, alarmes et événements, les transactions de configuration, un suiveur du WebSocket des événements qui se reconnecte sans perdre d'événements, et les ordres pour couper la RF, acquitter une alarme et effacer un défaut. Les refus du serveur arrivent comme des erreurs avec leur code. Aucun appel n'arme ni n'émet. Avec des tests.",
            "Un client Python e uno TypeScript con token: stato, informazioni, chi sei, letture, allarmi ed eventi, transazioni di configurazione, un seguitore del WebSocket degli eventi che si riconnette senza perdere eventi, e i comandi per silenziare la RF, riconoscere un allarme e cancellare un guasto. I rifiuti del server arrivano come errori con il loro codice. Nessuna chiamata arma o trasmette. Con test.",
            "トークン付きの Python と TypeScript のクライアントです。ヘルス、情報、自分の身元、測定値、アラームとイベントの取得に加え、設定トランザクション、イベントを失わずに再接続するイベント WebSocket のフォロワー、RF の消音、アラームの確認応答、故障の解除の命令を送れます。サーバーの拒否はコード付きのエラーとして届きます。送信を有効化・開始する呼び出しはありません。テスト付きです。",
            "带令牌的 Python 与 TypeScript 客户端：健康、信息、当前身份、读数、告警和事件、配置事务、断线重连且不丢失事件的事件 WebSocket 跟随器，以及静音射频、确认告警和清除故障的命令。服务器的拒绝会以带错误码的错误返回。没有任何调用会使能或发射。附带测试。",
            "Um cliente Python e um TypeScript com token: saúde, informação, quem és, leituras, alarmes e eventos, transações de configuração, um seguidor do WebSocket de eventos que se religa sem perder eventos, e as ordens para silenciar a RF, reconhecer um alarme e apagar uma falha. As recusas do servidor chegam como erros com o seu código. Nenhuma chamada arma ou transmite. Com testes."),
    },
}
