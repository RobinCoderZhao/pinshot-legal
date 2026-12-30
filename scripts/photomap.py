"""Public, illustrative postcard templates. Never build from a user's media."""
from html import escape
from configure_photomap import settings
from site_copy import LOCALES

ROUTE = 'photomap/'
texts = {lang:{} for lang in LOCALES}
def line(key, *values):
    assert len(values) == len(texts)
    for lang, value in zip(('en','zh-Hans','zh-Hant','ja','es','fr'), values):
        texts[lang][key] = value

line('nav', 'Photo postcards', '足迹明信片', '足跡明信片', '旅のポストカード', 'Postales de viaje', 'Cartes postales')
line('title','A trip or a year in photos','把一趟旅行，变成一张明信片','把一趟旅行，變成一張明信片','旅の写真を、一枚の便りに','Tu viaje en una postal','Votre voyage en une carte')
line('desc','Choose a trip or a year and preview a PinShot postcard. The sample uses no photos from your library.',
     '选一趟旅行或一整年，试试影像轨迹的足迹明信片。这里只展示样例，不读取你的照片。',
     '選一趟旅行或一整年，試試影像轨迹的足跡明信片。這裡只展示範例，不會讀取你的照片。',
     '一度の旅や一年分の写真で作る PinShot のポストカードをプレビュー。サンプルだけを使い、あなたの写真は読み込みません。',
     'Elige un viaje o un año para ver una postal de PinShot. Usamos imágenes de muestra sin acceder a tu fototeca.',
     'Choisissez un voyage ou une année pour découvrir une carte PinShot. Cet aperçu utilise des exemples sans accéder à vos photos.')
line('scope','Period','范围','範圍','期間','Periodo','Période')
line('style','Style','风格','風格','スタイル','Estilo','Style')
line('t', 'This trip', '这趟旅行', '這趟旅程', 'この旅', 'Este viaje', 'Ce voyage')
line('y', 'My year', '这一年', '這一年', 'この年', 'Mi año', 'Mon année')
line('road', 'Road map', '真实地图', '真實地圖', '道路地図', 'Mapa de carreteras', 'Carte routière')
line('paper', 'Illustrated', '山野绘本', '山野繪本', '絵本の旅', 'Ilustrado', 'Illustration')
line('relief', 'Relief', '地形浮雕', '地形浮雕', '地形図', 'Relieve', 'En relief')
line('night', 'Starlight', '星夜图鉴', '星夜圖鑑', '星空', 'Noche estrellada', 'Nuit étoilée')
line('sample','Illustration only · Simulated stops, no real route','风格示意 · 虚构拍摄点，非实际路线','風格示意 · 虛構拍攝點，非實際路線','作例 · 架空の撮影地点です','Ejemplo ilustrado · Lugares ficticios','Illustration · Lieux fictifs')
line('coverage','Actual map styles depend on region and coverage.', '实景底图是否可用取决于地区和地图覆盖范围。',
     '實景底圖是否可用取決於地區和地圖涵蓋範圍。', '利用できる地図は地域や収録範囲によって異なります。',
     'Los mapas disponibles dependen de la región y la cobertura.', 'Les cartes disponibles dépendent de la région et de la couverture.')
line('diagram','Relative diagram','相对位置示意图','相對位置示意圖','相対位置の図','Esquema de posiciones relativas','Schéma des positions relatives')
line('open','Open in PinShot','打开影像轨迹','開啟影像轨迹','PinShot で開く','Abrir en PinShot','Ouvrir dans PinShot')
line('store','View on the App Store','前往 App Store','前往 App Store','App Store で見る','Ver en el App Store','Voir sur l’App Store')
line('hint','If the app doesn’t open, try Safari or search the App Store for PinShot. After installation, reopen the original invitation.',
     '若无法打开，请用 Safari 打开链接或在 App Store 搜索“影像轨迹”。安装后可再点一次原邀请链接。',
     '若無法開啟，請用 Safari 開啟連結或在 App Store 搜尋「PinShot」。安裝後可再點一次原邀請連結。',
     '開けないときは Safari でリンクを開くか、App Store で PinShot を検索してください。インストール後、招待リンクをもう一度開けます。',
     'Si no se abre, prueba Safari o busca PinShot en el App Store. Vuelve a abrir la invitación después de instalar la app.',
     'En cas de problème, ouvrez le lien dans Safari ou recherchez PinShot dans l’App Store. Rouvrez l’invitation après installation.')
line('preview','Template preview. Postcard creation requires a compatible version of PinShot. The current store version may not include this feature yet.',
     '这是模板预览。制作同款需要支持此功能的影像轨迹版本，当前商店版本可能尚未提供。',
     '這是範本預覽。製作同款需要支援此功能的 PinShot 版本，目前商店版本可能尚未提供。',
     'テンプレートのプレビューです。作成には対応版の PinShot が必要です。現在の配信版には未搭載の場合があります。',
     'Vista previa de la plantilla. Para crear una postal necesitas una versión compatible de PinShot, que podría no estar disponible aún.',
     'Aperçu du modèle. Une version compatible de PinShot est nécessaire pour créer une carte et peut ne pas encore être disponible.')
line('copy','Copy template link','复制模板链接','複製範本連結','テンプレートのリンクをコピー','Copiar enlace del modelo','Copier le lien du modèle')
line('name','Copy app name','复制应用名','複製應用名稱','アプリ名をコピー','Copiar nombre de la app','Copier le nom de l’app')
line('done','Copied','已复制','已複製','コピーしました','Copiado','Copié')
line('info','The link only identifies a template. The sender’s photos and itinerary are not included.',
     '链接只标识模板，不含朋友的照片和行程。','連結只標示範本，不含朋友的照片和行程。','リンクに含まれるのはテンプレートの情報のみです。送り主の写真や旅程は含まれません。',
     'El enlace solo identifica la plantilla. No contiene las fotos ni la ruta de quien te lo envió.',
     'Le lien indique seulement le modèle. Il ne contient ni les photos ni le trajet de la personne qui vous l’a envoyé.')
line('other','Available for iPhone, iPad and Mac. Copy the template link to open it on an Apple device.',
     '支持 iPhone、iPad 和 Mac。可复制模板链接，在 Apple 设备上打开。',
     '支援 iPhone、iPad 和 Mac。可複製範本連結，在 Apple 裝置上開啟。',
     'iPhone、iPad、Mac に対応しています。リンクをコピーして Apple デバイスで開いてください。',
     'Disponible en iPhone, iPad y Mac. Copia el enlace y ábrelo en un dispositivo Apple.',
     'Disponible sur iPhone, iPad et Mac. Copiez le lien pour l’ouvrir sur un appareil Apple.')

def page(locale, head, header, footer, root, store, website, app_name):
    conf = settings()
    live = conf.get('PINSHOT_MAP_LIVE') == '1'
    domain = conf.get('PINSHOT_MAP_DOMAIN','') if live else ''
    alternate = conf.get('PINSHOT_MAP_OPEN_DOMAIN') or domain
    if live and conf.get('PINSHOT_MAP_CAMPAIGN'):
        store = website.replace('ct=website', 'ct=photomap')
    if live and conf.get('PINSHOT_MAP_PPID'):
        store += ('&' if '?' in store else '?') + 'ppid=' + conf['PINSHOT_MAP_PPID']
    header = header.replace(escape(website), escape(store))
    c = texts[locale]
    def group(name,keys,first):
        controls=''.join(f'<button type="button" data-{name}="{key}" aria-pressed="{str(key==first).lower()}">{escape(c[key])}</button>' for key in keys)
        return f'<div class="map-group" role="group" aria-label="{escape(c[name])}">{controls}</div>'
    body=f'''<main id="main" class="wrap map-page" data-template data-host="{domain}" data-open="{alternate if live else ''}" data-done="{escape(c['done'])}">
<section class="map-intro">
<p class="map-overline">{escape(c['nav'])}</p>
<h1>{escape(c['title'])}</h1>
<p>{escape(c['desc'])}</p>
</section>
<figure class="map-sample" data-theme="paper" data-period="t">
<div class="map-print">
<div class="map-label" aria-live="polite"><span data-period-label>{escape(c['t'])}</span> · <span data-style-label>{escape(c['paper'])}</span></div>
<svg viewBox="0 0 360 368" role="img" aria-label="{escape(c['sample'])}">
<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1.2" fill="currentColor" opacity=".12"/></pattern></defs>
<rect width="360" height="368" fill="url(#grid)"/>
<g class="map-range" fill="currentColor" opacity=".20"><path d="M0 142L71 47l46 50 41-37 154 137zM16 368l101-94 55 58 53-64 102 100z"/></g>
<g class="map-road" fill="none" stroke="#c28a3d" stroke-width="3"><path d="M-3 132L80 156l51-33 58 40 63-30 119 45M-2 292l79-25 95 30 57-3 117-94M43 28l21 86 22 100-27 143M155 -7l18 110 16 60-17 134 11 72M252 0l-4 70 36 78-15 93 78 147"/></g>
<g class="map-hills" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".36">{''.join(f'<ellipse cx="165" cy="170" rx="{i*13}" ry="{i*8}" transform="rotate(-36 165 170)"/>' for i in range(1,20))}</g>
<g class="map-stars" fill="#ffd983"><path d="M74 21l5 15 15 5-15 5-5 15-5-15-15-5 15-5zM262 303l4 12 12 4-12 4-4 12-4-12-12-4 12-4z"/><circle cx="248" cy="53" r="21"/><circle cx="254" cy="47" r="19" fill="#173b53"/></g>
<path class="map-order" d="M76 261Q65 157 174 186T287 97" fill="none" stroke="var(--trail)" stroke-width="4" stroke-dasharray="5 9" stroke-linecap="round"/>
<g fill="var(--trail)" stroke="#fff9ea" stroke-width="4"><circle cx="76" cy="261" r="10"/><circle cx="174" cy="186" r="10"/><circle cx="287" cy="97" r="10"/></g>
</svg>
<img class="map-pic a" src="{root}assets/images/travel-lake.jpg" alt="" width="210" height="156">
<img class="map-pic b" src="{root}assets/images/atlas-forest.jpg" alt="" width="210" height="156">
<img class="map-pic c" src="{root}assets/images/atlas-boat.jpg" alt="" width="210" height="156">
<div class="map-print-foot">PinShot <span data-map-dates>08:10 · 12:45 · 17:20</span></div>
</div>
<figcaption>{escape(c['sample'])}</figcaption>
</figure>
<section class="map-actions">
{group('scope',['t','y'],'t')}{group('style',['road','paper','relief','night'],'paper')}
<p class="map-hint" data-platform data-other="{escape(c['other'])}">{escape(c['hint'] if live else c['preview'])}</p>
<div class="map-links"><a data-launch hidden class="button" rel="noreferrer">{escape(c['open'])}</a><a class="button dark" data-store href="{escape(store,quote=True)}" rel="noreferrer">{escape(c['store'])}</a></div>
<div class="map-copy"><button type="button" class="text-link" data-copy>{escape(c['copy'])}</button>
<button type="button" class="text-link" data-name="{escape(app_name)}">{escape(c['name'])}</button><span role="status"></span>
<input aria-label="{escape(c['copy'])}" hidden readonly></div>
<p class="map-hint">{escape(c['info'])} {escape(c['coverage'])}</p>
</section>
</main>'''
    return head + header + body + footer
