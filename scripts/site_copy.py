"""Human-authored copy for all six product-site languages."""
LOCALES = {
 'en': {'path':'','label':'English'},
 'zh-Hans': {'path':'zh/','label':'简体中文'},
 'zh-Hant': {'path':'zh-hant/','label':'繁體中文'},
 'ja': {'path':'ja/','label':'日本語'},
 'es': {'path':'es/','label':'Español'},
 'fr': {'path':'fr/','label':'Français'},
}
COPY = {language: {} for language in LOCALES}
def add(key,*values):
 assert len(values)==6,key
 for language,value in zip(LOCALES,values): COPY[language][key]=value

add('title',
 'PinShot — Geotag photos and videos on iPhone, iPad and Mac',
 '影像轨迹 PinShot — 在 iPhone 和 Mac 上给照片和视频批量补 GPS 定位',
 '影像軌跡 PinShot — 在 iPhone 和 Mac 為照片與影片批次加入 GPS 位置',
 'PinShot — iPhone・Mac で写真や動画に GPS 位置情報を追加',
 'PinShot — Geoetiqueta fotos y vídeos en iPhone y Mac',
 'PinShot — Géolocalisez vos photos et vidéos sur iPhone et Mac')
add('guide_title',
 'How to geotag photos and videos with PinShot',
 '照片和视频补定位教程 · GPX、双图校时与地图选点 — PinShot',
 '照片與影片定位教學 · GPX、雙圖校時與地圖選點 — PinShot',
 'PinShot の使い方 · 写真や動画に位置情報を追加する',
 'Cómo añadir ubicaciones a fotos y vídeos con PinShot',
 'Comment géolocaliser des photos et vidéos avec PinShot')
add('description',
 'No GPS track? Use a phone photo taken at the same stop to place camera photos and videos on the map. Review each suggestion before saving.',
 '没录轨迹？用同一地点、相近时间拍的手机定位照，给相机照片和视频补上地点。先在地图上核对，再保存。',
 '沒記錄軌跡？用在同一地點、相近時間拍攝的手機定位照，替相機照片與影片補上位置。先在地圖上核對，再儲存。',
 'GPSの記録がなくても、同じ場所で近い時刻にスマホで撮った位置情報付きの写真を使えます。カメラの写真や動画の撮影場所を地図で確認してから保存できます。',
 '¿No grabaste la ruta? Usa una foto del móvil con ubicación tomada en el mismo lugar y a una hora cercana. Revisa en el mapa las ubicaciones sugeridas para tus fotos y vídeos antes de guardar.',
 'Pas de trace GPS ? Utilisez une photo géolocalisée prise au même endroit et à une heure proche avec votre téléphone. Vérifiez les lieux proposés pour vos photos et vidéos avant de les enregistrer.')
add('allowance_note',
 '20 free geotags each month in Photos. When do I need Pro?',
 '存到「照片」每月免费 20 项，什么时候需要 Pro？',
 '儲存到「照片」每月免費 20 項，何時需要 Pro？',
 '「写真」への位置情報追加は月20件まで無料。Pro でできること',
 '20 ubicaciones gratis al mes en Fotos. ¿Cuándo hace falta Pro?',
 '20 ajouts gratuits par mois dans Photos. Quand faut-il Pro ?')
add('skip','Skip to content','跳到正文','跳至正文','本文へ移動','Ir al contenido','Aller au contenu')
add('nav',['How it works','The app','Free & Pro','Questions'],['怎么使用','功能展示','免费与 Pro','常见问题'],['如何使用','功能展示','免費與 Pro','常見問題'],['使い方','機能','無料版とPro','よくある質問'],['Cómo funciona','La app','Gratis y Pro','Preguntas'],['Comment ça marche','L’app','Gratuit et Pro','Questions'])
add('nav_label','Main navigation','主导航','主要導覽','メインナビゲーション','Navegación principal','Navigation principale')
add('language_label','Language','语言','語言','言語','Idioma','Langue')
add('menu','Open navigation','打开导航','開啟導覽','メニューを開く','Abrir navegación','Ouvrir la navigation')
add('download','Get PinShot','下载 PinShot','下載 PinShot','PinShotを入手','Descargar PinShot','Télécharger PinShot')
add('store','Download on the App Store','在 App Store 下载','在 App Store 下載','App Storeでダウンロード','Descargar en el App Store','Télécharger sur l’App Store')
add('home','Home','首页','首頁','ホーム','Inicio','Accueil')
add('guide','How to use PinShot','使用说明','使用說明','PinShotの使い方','Cómo usar PinShot','Utiliser PinShot')
add('brand_small','PHOTO · PLACE · MEMORY','照片 · 地点 · 回忆','照片 · 地點 · 回憶','写真・場所・思い出','FOTO · LUGAR · RECUERDO','PHOTO · LIEU · SOUVENIR')
add('hero_eyebrow','REMEMBER WHERE IT HAPPENED','让回忆有迹可寻','讓回憶有跡可循','思い出の場所を残す','RECUERDA DÓNDE PASÓ','RETROUVEZ LE LIEU DU SOUVENIR')
add('hero_title','Give your photos<br><em>a place.</em>','给照片补上<br><em>拍摄地点。</em>','為照片加入<br><em>拍攝地點。</em>','写真に、<br><em>撮影した場所を。</em>','Dales a tus fotos<br><em>un lugar.</em>','Rendez à vos photos<br><em>leur lieu.</em>')
add('devices','For iPhone, iPad & Mac · Free with in-app purchases','支持 iPhone、iPad 和 Mac · 可免费使用，提供 App 内购买','支援 iPhone、iPad 和 Mac · 可免費使用，提供 App 內購買','iPhone・iPad・Mac対応 · 無料、アプリ内課金あり','Para iPhone, iPad y Mac · Gratis con compras en la app','Sur iPhone, iPad et Mac · Gratuit avec achats intégrés')
add('prerequisite',
 'Check your local App Store for the available version. PinShot 1.5.x saves copies when adding missing locations.',
 '可用版本以当地 App Store 为准。1.5.x 补定位时会保存副本。',
 '可用版本以當地 App Store 為準。1.5.x 補上位置時會儲存副本。',
 'ご利用の地域の App Store で対応バージョンをご確認ください。1.5.x では位置情報を補うとコピーが保存されます。',
 'Consulta la versión disponible en el App Store de tu región. La versión 1.5.x guarda copias al añadir ubicaciones.',
 'Consultez la version disponible sur l’App Store de votre région. En version 1.5.x, l’ajout de lieux crée des copies.')
add('photo_alt','Illustrative mountain lake and lakeside path','山间湖泊与湖畔小路示意图','山間湖泊與湖畔小路示意圖','山の湖と湖畔の道のイメージ','Ilustración de un lago de montaña y un sendero','Illustration d’un lac de montagne et d’un sentier')
add('photo_note','AI-generated travel illustration','AI 生成的旅行示意图','AI 生成的旅行示意圖','AIで作成した旅行のイメージ','Ilustración de viaje generada con IA','Illustration de voyage générée par IA')
add('workflow_title','Choose. Check. Save.','先选择，再确认，最后保存。','先選擇，再確認，最後儲存。','選んで、確認して、保存。','Elige, revisa y guarda.','Choisissez, vérifiez, enregistrez.')
add('workflow_lead',
 'PinShot tries a track first in Auto mode. If it finds no match, check the suggested photo was taken in the same place.',
 '自动模式优先匹配轨迹。改用参考照片时，先确认两张照片确实拍于同一地点。',
 '自動模式優先比對軌跡。改用參考照片時，請先確認兩張照片確實在同一地點拍攝。',
 '自動モードでは軌跡を優先します。参照写真が候補になったら、同じ場所で撮影したか確認しましょう。',
 'El modo automático da prioridad a la ruta. Si sugiere una foto de referencia, comprueba que se tomó en el mismo lugar.',
 'Le mode automatique privilégie la trace. Si une photo de référence est proposée, vérifiez qu’elle a été prise au même endroit.')
add('choose_detail','Pick photos, Live Photos or videos. You can also search your library for items without locations.','选择照片、实况照片或视频，也可以在相册中查找没有位置的项目。','選擇照片、原況照片或影片，也可以在相簿中搜尋沒有位置的項目。','写真、Live Photos、動画を選びます。ライブラリから位置のない項目を探すこともできます。','Elige fotos, Live Photos o vídeos. También puedes buscar elementos sin ubicación en tu fototeca.','Choisissez des photos, Live Photos ou vidéos. Vous pouvez aussi chercher les éléments sans lieu dans la photothèque.')
add('sources_title',
 'How automatic matching works',
 '自动匹配有哪些选择？',
 '自動比對有哪些選項？',
 '自動照合の方法',
 'Opciones de búsqueda automática',
 'Options de recherche automatique')
add('app_title','One place for your photos and routes.','照片和行程，在这里一起整理。','照片與行程，在這裡一起整理。','写真と移動記録を、ひとつに。','Tus fotos y rutas, juntas.','Vos photos et trajets, réunis.')
add('tab_names',['Record','Add locations','View routes'],['记录行程','添加位置','查看路线'],['記錄行程','加入位置','查看路線'],['記録する','位置を追加','ルートを見る'],['Grabar','Añadir lugares','Ver rutas'],['Enregistrer','Ajouter des lieux','Voir les trajets'])
add('record_title','Record the route as you go.','出发时，记录走过的路。','出發時，記錄走過的路。','出かけた道を記録。','Graba la ruta mientras avanzas.','Enregistrez le trajet en chemin.')
add('record_body','Start recording on iPhone before shooting. With Always Location access, recording can continue in the background. Check the status and permissions before relying on it.','拍摄前在 iPhone 上开始记录。授予“始终”定位权限后，可在后台继续记录。出发前请检查状态与权限。','拍攝前在 iPhone 上開始記錄。授予「永遠」定位權限後，可在背景繼續記錄。出發前請檢查狀態與權限。','撮影前にiPhoneで記録を開始します。位置情報を「常に」許可すると、バックグラウンドでも記録できます。出発前に状態と権限を確認してください。','Empieza a grabar en el iPhone antes de hacer fotos. Con acceso Siempre a la ubicación, puede continuar en segundo plano. Comprueba el estado y los permisos antes de salir.','Lancez l’enregistrement sur iPhone avant les prises de vue. Avec l’accès Toujours à la localisation, il peut continuer en arrière-plan. Vérifiez l’état et les autorisations avant de partir.')
add('track_title','See where the day took you.','回到地图，看看走过的路。','回到地圖，看看走過的路。','一日の移動を地図で確認。','Vuelve a ver dónde estuviste.','Retrouvez le parcours de votre journée.')
add('track_body','View recorded routes, distance and duration. Pro can export routes or sync them through your own iCloud. Mac imports and organizes routes; it does not record them on the go.','查看记录的路线、距离和时长。Pro 支持导出行程，或通过个人 iCloud 同步。Mac 用于导入和整理，不承担随身轨迹记录。','查看記錄的路線、距離與時間。Pro 支援匯出行程，或透過個人 iCloud 同步。Mac 用於匯入與整理，不負責隨身軌跡記錄。','記録したルート、距離、所要時間を確認できます。Proなら書き出しや個人のiCloudで同期できます。Macは記録の読み込みと整理に使い、移動中のGPS記録は行いません。','Consulta rutas, distancia y duración. Pro permite exportar o sincronizar con tu iCloud. Mac importa y organiza rutas; no graba tus desplazamientos.','Consultez les trajets, les distances et les durées. Pro permet l’export ou la synchronisation avec votre iCloud. Le Mac importe et organise les trajets ; il ne les enregistre pas en déplacement.')
add('screen_note','Actual recording/map screens shown in English; appearance varies by version.','记录与地图功能的实际界面，外观可能随版本变化。','記錄與地圖功能的實際介面，以簡體中文展示；外觀可能隨版本變化。','記録・地図機能の実際の画面を英語で表示しています。見た目はバージョンにより異なります。','Pantallas reales de grabación y mapa en inglés; el aspecto puede variar según la versión.','Écrans réels d’enregistrement et de carte en anglais ; l’apparence peut varier selon la version.')
add('flow_note','Adding locations: a flow illustration, not an app screenshot.','添加位置的流程示意，并非 App 截图。','加入位置的流程示意，並非 App 截圖。','位置追加の流れを示す図です。アプリのスクリーンショットではありません。','Esquema del proceso de añadir ubicaciones; no es una captura de la app.','Schéma du parcours d’ajout de lieux, et non capture d’écran de l’app.')
add('privacy_title','Your photos stay yours.','你的照片，由你掌握。','你的照片，由你掌握。','写真はあなたの手元に。','Tus fotos siguen siendo tuyas.','Vos photos restent les vôtres.')
add('privacy_body','Matching happens on your device. PinShot has no photo or route server, no ad SDKs and no account to create. It can use other photos you have allowed it to access as location references.','位置匹配在设备上完成。影像轨迹没有照片或轨迹服务器、不接入广告 SDK，也无需注册账号。它可以使用你允许访问的其他照片作为位置参考。','位置比對在裝置上完成。影像軌跡沒有照片或軌跡伺服器、不使用廣告 SDK，也無須註冊帳號。它可以使用你允許存取的其他照片作為位置參考。','位置の照合は端末内で行います。PinShotには写真や移動記録のサーバー、広告SDK、アカウント登録はありません。アクセスを許可したほかの写真を位置の参考にすることがあります。','La comparación se hace en tu dispositivo. PinShot no tiene servidor de fotos o rutas, SDK publicitarios ni registro de cuenta. Puede usar como referencia otras fotos a las que hayas permitido acceso.','La comparaison se fait sur votre appareil. PinShot n’a ni serveur de photos ou de trajets, ni SDK publicitaire, ni compte à créer. Il peut utiliser d’autres photos autorisées comme références de lieu.')
add('privacy_services','Optional iCloud sync, maps and purchases use Apple services. Read the privacy policy for the data and controls involved.','可选 iCloud 同步、地图和购买会使用 Apple 服务。涉及的数据和控制方式请查看隐私政策。','可選的 iCloud 同步、地圖與購買會使用 Apple 服務。涉及的資料與控制方式請查看隱私政策。','任意のiCloud同期、地図、購入にはAppleのサービスを使います。扱うデータと管理方法はプライバシーポリシーをご覧ください。','La sincronización opcional con iCloud, los mapas y las compras usan servicios de Apple. Consulta los datos y controles en la política de privacidad.','La synchronisation iCloud facultative, les cartes et les achats utilisent des services Apple. Consultez la politique de confidentialité pour les données et les contrôles concernés.')
add('privacy_link','Privacy policy','隐私政策','隱私政策','プライバシーポリシー','Política de privacidad','Confidentialité')
add('terms_link','Terms of service','服务条款','服務條款','利用規約','Términos de servicio','Conditions d’utilisation')
add('plans_title','Start free. Choose Pro when you need more.','先免费体验，需要更多时再选 Pro。','先免費體驗，需要更多時再選 Pro。','まず無料で。必要に応じてProへ。','Empieza gratis. Elige Pro si necesitas más.','Commencez gratuitement. Choisissez Pro selon vos besoins.')
add('free_name','Free','免费版','免費版','無料版','Gratis','Gratuit')
add('free_body','Add locations to up to 20 photos or videos each month. Record routes, select media and import timestamped GPX files.','每月可为最多20项照片或视频添加位置。支持记录行程、手动选片和导入带时间的 GPX。','每月可為最多20項照片或影片加入位置。支援記錄行程、手動選片及匯入帶時間的 GPX。','毎月、写真や動画20件まで位置を追加できます。移動の記録、手動選択、時刻付きGPXの読み込みも使えます。','Añade ubicaciones a hasta 20 fotos o vídeos al mes. Graba rutas, elige archivos e importa GPX con horas.','Ajoutez un lieu à 20 photos ou vidéos par mois. Enregistrez des trajets, sélectionnez vos images et importez des GPX horodatés.')
add('pro_body','Unlimited location saves, full and date-range scans, route export, optional iCloud sync and Mac file tools. Choose monthly, yearly or lifetime.','不限次数添加位置，支持全盘和指定日期扫描、行程导出、可选 iCloud 同步及 Mac 文件工具。可选月订阅、年订阅或永久买断。','不限次數加入位置，支援完整與指定日期掃描、行程匯出、可選 iCloud 同步及 Mac 檔案工具。可選月訂閱、年訂閱或永久買斷。','位置の保存件数が無制限になり、全体・期間指定の検索、移動記録の書き出し、任意のiCloud同期、Macのファイル機能を使えます。月額・年額・買い切りから選べます。','Ubicaciones sin límite, análisis completos o por fechas, exportación de rutas, iCloud opcional y archivos en Mac. Elige suscripción mensual, anual o compra de por vida.','Ajout de lieux illimité, recherches complètes ou par dates, export des trajets, iCloud facultatif et outils de fichiers Mac. Choisissez un abonnement mensuel, annuel ou un achat à vie.')
add('plan_legal','Prices and eligible offers are shown by the App Store. Subscriptions renew unless canceled. Lifetime is a separate one-time purchase. Only successful location saves use the free allowance.','价格和可用优惠以 App Store 显示为准。订阅会自动续订，除非取消；永久版是独立的一次性购买。免费次数只在位置保存成功后使用。','價格與可用優惠以 App Store 顯示為準。訂閱會自動續訂，除非取消；永久版是獨立的一次性購買。免費次數只在位置儲存成功後使用。','価格と利用できる特典はApp Storeに表示されます。サブスクリプションは解約するまで自動更新され、買い切りは別の一度限りの購入です。無料回数を使うのは位置の保存に成功した分だけです。','El App Store muestra precios y ofertas disponibles. Las suscripciones se renuevan salvo cancelación; la opción de por vida es una compra única independiente. Solo los guardados correctos usan el límite gratuito.','Les prix et offres disponibles sont affichés par l’App Store. Les abonnements se renouvellent sauf résiliation ; l’achat à vie est un achat unique distinct. Seuls les enregistrements réussis utilisent le quota gratuit.')
add('faq_title','Before you start','开始前了解一下','開始前先了解','始める前に','Antes de empezar','Avant de commencer')
add('contact','Contact the developer','联系开发者','聯絡開發者','開発者に連絡','Contactar con el desarrollador','Contacter le développeur')
add('guide_intro',
 'Start with Photos on iPhone, iPad or Mac, or import from a memory card. The sections marked 1.6.0+ cover manual placement, clock correction using two photos, and reversible updates in Photos.',
 '在 iPhone、iPad 或 Mac 上从相册选片，或从存储卡导入。标注 1.6.0+ 的章节介绍地图选点、双图校时和可撤销的相册位置更新。',
 '在 iPhone、iPad 或 Mac 上從圖庫選取，或從記憶卡匯入。標示 1.6.0+ 的章節介紹地圖選點、雙圖校時和可復原的圖庫位置更新。',
 'iPhone、iPad、Mac の「写真」から選ぶか、メモリーカードから読み込みます。1.6.0+ の項目では地図での指定、写真2枚での時刻補正、「写真」での更新と取り消しを説明します。',
 'Elige elementos de Fotos en el iPhone, iPad o Mac, o importa desde una tarjeta. Los apartados 1.6.0+ explican cómo marcar lugares, ajustar el reloj con dos fotos y deshacer cambios en Fotos.',
 'Choisissez des éléments dans Photos sur iPhone, iPad ou Mac, ou importez-les depuis une carte mémoire. Les rubriques 1.6.0+ expliquent le choix sur la carte, le réglage avec deux photos et les modifications réversibles dans Photos.')
add('gpx_title','Use a GPX recording','使用 GPX 行程记录','使用 GPX 行程記錄','GPXの移動記録を使う','Usar una ruta GPX','Utiliser un trajet GPX')
add('gpx_body','GPX import and time preview are available without Pro from version 1.3. Choose Import GPX in Settings, check the route and times, then confirm. A recorded route needs valid timestamps; a planned route without times cannot locate a photo. GPX export requires Pro.','1.3起，GPX 导入和时间预览无需 Pro。在设置中选择“导入 GPX”，检查路线和时间后确认。行程记录必须有有效时间；没有时间的规划路线不能确定照片地点。GPX 导出需要 Pro。','1.3起，GPX 匯入與時間預覽無須 Pro。在設定中選擇「匯入 GPX」，檢查路線與時間後確認。行程記錄必須有有效時間；沒有時間的規劃路線無法確定照片地點。GPX 匯出需要 Pro。','1.3以降、GPXの読み込みと時刻の確認はProなしで利用できます。設定からGPXを読み込み、ルートと時刻を確認して確定します。有効な記録時刻が必要で、時刻のない計画ルートでは写真の場所を特定できません。GPXの書き出しにはProが必要です。','Desde 1.3 puedes importar GPX y revisar horas sin Pro. Elige Importar GPX en Ajustes, comprueba ruta y horas y confirma. Hace falta un registro con horas válidas; una ruta planificada sin horas no puede ubicar una foto. Exportar GPX requiere Pro.','Depuis la version 1.3, l’import GPX et la vérification des heures sont accessibles sans Pro. Choisissez Importer GPX dans Réglages, vérifiez le trajet et les heures, puis confirmez. Il faut des heures valides ; un parcours prévu sans heures ne permet pas de situer une photo. L’export GPX nécessite Pro.')
add('gpx_limits','A file can contain up to 20 MB, 200,000 points and 10,000 segments. Missing times, conflicting segments and recording gaps can limit matching. Start with one small trip.','单个文件上限为20 MB、20万个点和1万个分段。时间缺失、分段冲突或记录中断都会影响匹配。建议先用一小段行程测试。','單個檔案上限為20 MB、20萬個點和1萬個分段。時間缺失、分段衝突或記錄中斷都會影響比對。建議先用一小段行程測試。','上限は1ファイル20 MB、20万地点、1万区間です。時刻の欠落、区間の重複、記録の空白により照合できない場合があります。まず短い移動記録で試してください。','El límite por archivo es de 20 MB, 200.000 puntos y 10.000 segmentos. Las horas ausentes, los segmentos en conflicto o las interrupciones pueden limitar las coincidencias. Prueba primero un viaje corto.','La limite par fichier est de 20 Mo, 200 000 points et 10 000 segments. Des heures manquantes, des segments en conflit ou des interruptions peuvent limiter les correspondances. Commencez par un court trajet.')
add('sample','Download the fictional GPX + photo example','下载虚构的 GPX 与照片示例','下載虛構的 GPX 與照片範例','架空のGPXと写真のサンプルをダウンロード','Descargar el ejemplo ficticio de GPX y foto','Télécharger l’exemple fictif GPX et photo')
add('demo_links','Detailed demos and sample instructions:','详细演示与示例说明：','詳細示範與範例說明：','詳しいデモとサンプルの説明：','Demostraciones e instrucciones detalladas:','Démonstrations et instructions détaillées :')
add('gpx_link','GPX guide','GPX 指南','GPX 指南','GPXガイド','Guía GPX','Guide GPX')
add('toc','In this guide','本页内容','本頁內容','このページの内容','En esta guía','Dans ce guide')
add('footer_note','The location flow is an illustration. Other app images show real screens. Product names belong to their respective owners.','添加位置流程使用示意图，其他 App 图片为实际界面。产品名称归各自所有者所有。','加入位置流程使用示意圖，其他 App 圖片為實際介面。產品名稱歸各自所有者所有。','位置追加の流れは説明図です。ほかのアプリ画像は実際の画面です。製品名は各所有者に帰属します。','El proceso de ubicaciones es un esquema; las otras imágenes son pantallas reales. Los nombres de producto pertenecen a sus titulares.','Le parcours d’ajout de lieux est un schéma ; les autres images montrent des écrans réels. Les noms de produits appartiennent à leurs titulaires.')
add('faq_questions',['Can I use photos from an earlier trip?','Will my originals be kept?','Can I choose only routes or only photos?','Can I use files or folders?','Does this recognize places from the image?','Do I need a subscription?'],['以前拍的照片可以补位置吗？','原照片和视频会保留吗？','可以只用行程或只用照片位置吗？','文件和文件夹怎么处理？','会根据画面识别拍摄地点吗？','一定要订阅吗？'],['以前拍的照片可以加入位置嗎？','原照片與影片會保留嗎？','可以只用行程或只用照片位置嗎？','檔案與資料夾如何處理？','會根據畫面辨識拍攝地點嗎？','一定要訂閱嗎？'],['以前の旅行の写真にも使えますか？','元の写真や動画は残りますか？','記録だけ、写真だけにできますか？','ファイルやフォルダは使えますか？','画像から撮影場所を認識しますか？','サブスクリプションは必要ですか？'],['¿Sirve para fotos de viajes anteriores?','¿Se conservan mis originales?','¿Puedo usar solo rutas o solo fotos?','¿Cómo se tratan archivos y carpetas?','¿Reconoce el lugar por la imagen?','¿Necesito una suscripción?'],['Puis-je utiliser des photos d’un ancien voyage ?','Mes originaux sont-ils conservés ?','Puis-je utiliser seulement les trajets ou les photos ?','Comment traiter des fichiers et dossiers ?','Le lieu est-il reconnu à partir de l’image ?','Faut-il un abonnement ?'])
add('old_photos',
 'Yes. Match a recorded track or a photo with a location taken within 30 minutes of the shot. Without either, PinShot 1.6.0 or later lets you pick a known place on the map and preview a batch.',
 '可以。用拍摄时的轨迹，或前后 30 分钟内有位置的参考照片。两者都没有但记得拍摄地点时，1.6.0 起可在地图上选点，批量预览后再保存。',
 '可以。使用當時的軌跡，或前後 30 分鐘內有位置的參考照片。兩者都沒有但記得拍攝地點時，1.6.0 起可在地圖上選點，批次預覽後再儲存。',
 'はい。当時の軌跡か、前後30分以内の位置情報付きの写真を使えます。どちらもなくても、撮影場所がわかれば 1.6.0 以降で地図上に指定し、まとめてプレビューできます。',
 'Sí. Usa la ruta de ese momento o una foto con ubicación tomada hasta 30 minutos antes o después. Si no tienes ninguna pero recuerdas el lugar, desde la versión 1.6.0 puedes marcarlo y revisar el lote en el mapa.',
 'Oui. Utilisez la trace du trajet ou une photo géolocalisée prise dans les 30 minutes avant ou après. Si vous connaissez le lieu, la version 1.6.0 ou ultérieure permet aussi de le choisir sur la carte et de prévisualiser le lot.')
add('originals',
 'By default you get copies. From 1.6.0 you can also change just the location in Photos, leaving the original file untouched. Smart import keeps source files. Back up before using the separate Mac tools to replace items with existing locations or edit files in place.',
 '默认保存副本。1.6.0 起可只更新相册位置，原文件不写入 GPS。智能导入保留源文件。Mac 的“更改已有位置”会在核验后替换原项目，原地修改工具会改写文件，使用前请备份。',
 '預設儲存副本。1.6.0 起可只更新圖庫位置，原始檔不寫入 GPS。智慧匯入保留來源檔。Mac 的「更改現有位置」會在驗證後取代原項目，原地修改工具會改寫檔案，使用前請備份。',
 '通常はコピーを保存します。1.6.0 以降では元のファイルに GPS を書き込まずに「写真」の位置だけを更新できます。スマート読み込みは元データを保持します。Mac で既存の場所を変更して元の項目を置き換える場合やファイルを直接編集する場合は、先にバックアップしてください。',
 'Se guardan copias de forma predeterminada. Desde la versión 1.6.0 puedes actualizar solo la ubicación en Fotos sin modificar el archivo original. La importación inteligente conserva el origen. Haz una copia de seguridad antes de usar las herramientas del Mac que reemplazan elementos ya ubicados o editan archivos directamente.',
 'Par défaut, vous obtenez des copies. Dès la version 1.6.0, vous pouvez modifier uniquement le lieu dans Photos sans toucher au fichier d’origine. L’importation intelligente préserve les sources. Faites une sauvegarde avant d’utiliser les outils Mac qui remplacent les éléments déjà localisés ou modifient directement les fichiers.')
add('no_image_recognition','No. It matches capture times with recorded locations or copies a suggested location from another photo. It does not identify landmarks in the image.','不会。它按拍摄时间查找已记录的位置，或参考其他照片的位置，不会识别画面里的地标。','不會。它依拍攝時間搜尋已記錄的位置，或參考其他照片的位置，不會辨識畫面中的地標。','いいえ。撮影時刻と記録された位置を照合するか、ほかの写真の位置を参考にします。画像内のランドマークを認識する機能ではありません。','No. Compara la hora de la toma con ubicaciones grabadas o usa la de otra foto. No identifica monumentos en la imagen.','Non. Il compare l’heure de prise de vue aux positions enregistrées ou utilise le lieu d’une autre photo. Il ne reconnaît pas les monuments dans l’image.')
add('sample_note','This route is fictional. Use it only with the included sample photo. Set the camera-time correction to zero for this example, then restore your previous setting. The sample photo was dated 1 November 2026, 02:01 UTC.','示例行程是虚构的，只能用于包内示例照片。体验时请将相机时间校正设为0，完成后恢复原设置。示例照片的时间为2026年11月1日02:01 UTC。','範例行程是虛構的，只能用於包內範例照片。體驗時請將相機時間校正設為0，完成後恢復原設定。範例照片的時間為2026年11月1日02:01 UTC。','サンプルの移動記録は架空のものです。同梱の写真だけに使ってください。この例ではカメラの時刻補正を0にし、終了後に元の設定へ戻してください。サンプル写真の時刻は2026年11月1日02:01 UTCです。','La ruta es ficticia. Úsala solo con la foto incluida. Pon la corrección de hora de la cámara en cero para este ejemplo y restaura tu ajuste anterior al terminar. La foto de ejemplo tiene fecha del 1 de noviembre de 2026 a las 02:01 UTC.','Ce trajet est fictif. Utilisez-le uniquement avec la photo fournie. Réglez la correction de l’heure de l’appareil photo sur zéro pour cet exemple, puis rétablissez votre réglage précédent. La photo d’exemple est datée du 1er novembre 2026 à 02:01 UTC.')
add('import_label',
 'Smart import',
 '智能导入',
 '智慧匯入',
 'スマート読み込み',
 'Importación inteligente',
 'Importation intelligente')
add('import_summary',
 'Check a card for possible duplicates, adjust camera clocks and pick up where you left off.',
 '从卡里导入时先查重、按机型校时，中断后可以继续。',
 '從記憶卡匯入時先檢查重複項目、依機型校時，中斷後可以繼續。',
 'カードからの読み込み時に重複候補を確認し、機種ごとに時刻を補正。途中からの再開もできます。',
 'Detecta posibles duplicados, corrige la hora por modelo y retoma la importación desde la tarjeta.',
 'Repérez les doublons possibles, corrigez l’heure par modèle et reprenez une importation interrompue.')
add('journeys_label',
 'Journey maps',
 '旅程地图',
 '旅程地圖',
 '旅の地図',
 'Mapas de viajes',
 'Cartes de voyage')
add('journeys_summary',
 'See each day’s photos on the map and share a diagram without including photos by default.',
 '按天看照片拍在了哪里。分享地点示意图时，默认不带照片。',
 '逐日查看照片的拍攝地點。分享地點示意圖時，預設不含照片。',
 '撮影場所を日ごとに地図で確認。旅の図を共有する際、初期設定では写真を含めません。',
 'Consulta las fotos de cada día en el mapa. El esquema compartido no incluye fotos por omisión.',
 'Retrouvez les lieux de chaque journée sur la carte. Le schéma partagé exclut les photos par défaut.')
add('journeys_intro',
 'Open the sample journey without granting Photos access. To see your own trip, start with a saved batch or allow Journeys to group accessible photos and videos by time and place on your device.',
 '可以先看示例旅程，无需授权图库。查看自己的旅程时，可以从已保存的批次开始，也可以授权整理可访问的照片和视频。应用会在本机按拍摄时间和地点分组。',
 '可以先查看範例旅程，無須開放圖庫權限。查看自己的旅程時，可以從已儲存的批次開始，也可以選擇整理允許取用的照片和影片。App 會在本機依拍攝時間與地點分組。',
 '写真へのアクセスを許可しなくても、旅のサンプルを試せます。自分の旅は保存した項目から始めるか、アクセスを許可した写真や動画を端末上で日時と場所ごとに整理できます。',
 'Prueba el viaje de ejemplo sin dar acceso a Fotos. Para ver tu viaje, empieza con un lote guardado o permite que Viajes agrupe en tu dispositivo las fotos y vídeos accesibles por fecha y lugar.',
 'Explorez le voyage d’exemple sans autoriser l’accès à Photos. Pour votre voyage, partez d’un lot enregistré ou laissez Voyages regrouper sur votre appareil les photos et vidéos accessibles par date et par lieu.')
add('resume_detail',
 'Drafts expire 30 days after the last update. Discarding a draft keeps any copies already saved.',
 '草稿自上次更新起保留 30 天。放弃草稿不会删除已保存的副本。',
 '草稿自上次更新起保留 30 天。放棄草稿不會刪除已儲存的副本。',
 '再開情報は最後の更新から30日で期限切れになります。破棄しても保存済みのコピーは残ります。',
 'Los borradores caducan 30 días después de la última actualización. Descartarlos no borra las copias guardadas.',
 'Les brouillons expirent 30 jours après leur dernière mise à jour. Les supprimer conserve les copies déjà enregistrées.')

# PinShot 1.6.0
add('place_summary',
 'Mark a spot once, select photos and videos taken there, then preview them together.',
 '还记得在哪里拍的？选一个地点，勾选同地拍摄的照片和视频，一起预览。',
 '還記得在哪裡拍的嗎？選一個地點，勾選在該處拍攝的照片和影片，一起預覽。',
 '場所を1か所指定して、そこで撮った写真と動画をまとめてプレビュー。',
 'Marca un lugar, elige las fotos y vídeos que tomaste allí y revisa el conjunto.',
 'Placez un repère, sélectionnez les photos et vidéos prises à cet endroit, puis vérifiez le lot.')
add('save_summary',
 'Add a place without duplicating eligible photos or videos. Check the result and undo on the same device.',
 '给符合条件的照片和视频补地点，无需再存一份。保存后可核验，也能在本机撤销。',
 '替符合條件的照片和影片補上地點，無須另存一份。儲存後可驗證，也能在本機復原。',
 '対応する写真や動画を複製せずに場所を追加。結果を確認し、同じ端末で取り消せます。',
 'Añade el lugar sin duplicar fotos y vídeos compatibles. Comprueba el resultado y deshaz el cambio en el mismo dispositivo.',
 'Ajoutez un lieu sans dupliquer les photos et vidéos compatibles. Vérifiez le résultat et annulez sur le même appareil.')
add('copy_detail',
 'Use the default for a new file with GPS that you can open in other apps. Before saving, check the number of copies and the estimated size, when available. Allow extra space for temporary files and iCloud downloads.',
 '要把带 GPS 的文件交给其他软件，请用默认的“保存副本”。保存前可查看新增副本数量。如果能估算大小，还会显示预计占用空间。临时文件和 iCloud 下载还需要额外空间。',
 '若要在其他軟體使用含 GPS 的檔案，請用預設的「儲存副本」。儲存前可查看新增副本數量。若能估算大小，還會顯示預計占用空間。暫存檔和 iCloud 下載另需空間。',
 '他のアプリで GPS 付きのファイルを使うには、標準の「コピーを保存」を選びます。保存前にコピー数と、表示される場合は容量の目安を確認します。一時ファイルと iCloud からのダウンロードには別途空き容量が必要です。',
 'Elige la opción predeterminada para obtener archivos con GPS que puedas usar en otras apps. Antes de guardar, revisa el número de copias y el tamaño estimado, cuando esté disponible. Reserva espacio adicional para archivos temporales y descargas de iCloud.',
 'Gardez l’option par défaut pour obtenir un fichier avec GPS utilisable dans d’autres apps. Vérifiez le nombre de copies et, si disponible, leur taille estimée. Prévoyez de l’espace supplémentaire pour les fichiers temporaires et les téléchargements iCloud.')
add('check_detail',
 'After saving, compare the location in Photos with the GPS in the file. If you only updated Photos, the file can still have no GPS. For videos, check playback as well.',
 '保存后分别查看相册位置和文件内的 GPS。只更新相册时，原文件没有新增 GPS 属于正常情况。视频还可以检查能否播放。',
 '儲存後分別查看圖庫位置及檔案內的 GPS。只更新圖庫時，原始檔沒有新增 GPS 屬於正常情況。影片還能檢查是否可播放。',
 '保存後は「写真」の位置情報とファイルの GPS を別々に確認します。「写真」だけを更新した場合、元のファイルに GPS がないのは正常です。動画は再生できるかも確認できます。',
 'Al guardar, compara la ubicación en Fotos y el GPS del archivo. Si solo actualizaste Fotos, es normal que el archivo siga sin GPS. También puedes comprobar si se reproduce el vídeo.',
 'Après l’enregistrement, comparez le lieu dans Photos et le GPS du fichier. Si vous avez seulement modifié Photos, le fichier peut toujours être dépourvu de GPS. Vérifiez aussi la lecture des vidéos.')
add('diagnose',
 'Why was there no match?',
 '为什么没有匹配到地点？',
 '為什麼找不到符合的地點？',
 '場所が見つからないとき',
 '¿Por qué no hay coincidencias?',
 'Pourquoi aucun lieu ne correspond-il ?')
add('undo_access',
 'Use the undo button in the results, or find the batch later under the menu below on this device. If iCloud Photos is enabled, edits and undo may sync to other devices.',
 '保存后可在结果页撤销，也可在这台设备上通过下方菜单找回批次。启用 iCloud 照片后，位置更新和撤销都可能同步到其他设备。',
 '儲存後可在結果頁復原，也可在這台裝置上透過下方選單找回批次。啟用「iCloud 照片」後，位置更新與復原都可能同步到其他裝置。',
 '結果画面から取り消すか、同じ端末で下記のメニューから後で対象のバッチを探せます。iCloud 写真をお使いの場合、更新と取り消しがほかのデバイスにも同期されることがあります。',
 'Deshaz el cambio en los resultados o busca el lote más tarde en el menú indicado en este dispositivo. Con Fotos en iCloud, los cambios y su reversión pueden sincronizarse con otros dispositivos.',
 'Annulez depuis les résultats ou retrouvez le lot plus tard sur cet appareil dans le menu indiqué ci-dessous. Avec Photos iCloud, les modifications et leur annulation peuvent se synchroniser sur vos autres appareils.')
