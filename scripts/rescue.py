"""A short recovery guide for people who lost the camera's GPS connection."""
from html import escape
from search_assets import transcript, video_path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from first_location import campaign_page
from site_copy import LOCALES

ROUTE = 'missing-location/'
COPY = {
    'zh-Hans': {
        'link': '相机断连后，怎么补地点？',
        'title': '相机没记下地点，回家还能补吗？',
        'intro': '可以用同一地点的手机照片或运动轨迹，给相机照片和视频补定位。先确认相机拍摄时间准确。',
        'question': '你手边有什么？',
        'photo': ('手机照片', '只选缺地点的照片和视频',
            '先把相机照片或视频存入「照片」。找到在同一地点拍的手机照片，向上滑查看地图。允许 PinShot 读取这些项目。',
            '手机照片留在相册就好。没有合适的轨迹时，PinShot 会自动找出前后 30 分钟内时间最接近的定位照片。确认是在同一地点拍的，再存副本。'),
        'track': ('运动轨迹', '走了一路，就按拍摄时间找地点',
            '从运动 App 导出带时间的 GPX 文件，在 PinShot 的「设置」里导入。要用当天实际走过的记录，规划路线通常没有拍摄时刻的位置。',
            '先选一张地标照核对。地点偏了，检查相机的时间和时区。再抽查行程开头、中途和结尾，只保存位置对得上的副本。'),
        'none': ('两者都没有', '先看看原片里有没有地点',
            '有些分享方式会去掉位置。找出存储卡上的原片或聊天前的原视频，查看文件信息。也可以问同行的人，有没有在同一地点、相近时间拍的定位照片。',
            '如果还记得拍摄地点，从 1.6.0 起可以用“地图选点”，只勾选在这里拍的照片和视频，先预览再保存。还在用旧版？也可以在 iPhone 的“照片”中向上滑，轻点“添加位置”。'),
        'sample': '用样片跟做', 'more': '查看操作步骤', 'free': '先预览，满意再存。原片保留，每月可免费为 20 项添加位置。',
        'video': '看视频怎么补定位', 'note': '16 秒 · iOS 模拟器演示 · AI 生成风景，时间和地点为示例。',
        'tip': '视频只会添加一个地点。中途换过地方，就跳过这条建议。'
    },
    'zh-Hant': {
        'link': '相機斷線後，怎麼補上地點？',
        'title': '相機沒記下地點，回家還能補嗎？',
        'intro': '可以用同一地點的手機照片或運動軌跡，為相機照片和影片補上位置。先確認相機的拍攝時間正確。',
        'question': '你手邊有什麼？',
        'photo': ('手機照片', '先找一張在原地拍的手機照片',
            '在「照片」裡打開那張手機照片，向上滑，看看是否有地圖。允許 PinShot 讀取這張照片和需要補上地點的檔案。',
            '只選缺少地點的照片或影片。沒有合適的軌跡時，PinShot 會在拍攝前後各 30 分鐘內找時間最接近的定位照片。看看參考照，確認當時還在原地，再儲存副本。'),
        'track': ('運動軌跡', '沿途拍的照片，可以用時間找地點',
            '從運動 App 匯出附有時間的 GPX 檔案，在 PinShot 的「設定」裡匯入。請用當天實際走過的紀錄，規劃路線通常缺少時間資訊。',
            '先選一張地標照核對。如果位置偏了，檢查相機的時間和時區。再抽查行程開頭、途中和結尾，只儲存地點正確的副本。'),
        'none': ('兩者都沒有', '先看看原始檔有沒有地點',
            '分享時可能會移除位置資訊。查看記憶卡上的原始檔或傳送前的影片，也可以問同行的人是否在同一地點、相近時間拍過有定位的照片。',
            '如果還記得拍攝地點，從 1.6.0 起可用「地圖選點」，只勾選在該處拍攝的照片和影片，先預覽再儲存。若使用舊版，也能在 iPhone 的「照片」中向上滑，點「加入位置」。'),
        'sample': '用範例跟著做', 'more': '查看操作步驟', 'free': '先預覽，確認後再儲存副本。保留原檔，每月可免費為 20 個項目加入位置。',
        'video': '看看如何為影片補上地點', 'note': '16 秒 · iOS 模擬器示範 · AI 生成風景，時間和地點為範例。',
        'tip': '每段影片只會加入一個地點。如果已經移動，就略過這個建議。'
    },
    'en': {
        'link': 'Camera lost GPS? Find the location',
        'title': 'Can I add missing locations after a trip?',
        'intro': 'Check that your camera saved the right time. PinShot can use it to match photos and videos to a phone shot or a recorded route.',
        'question': 'What do you have?',
        'photo': ('Phone photo', 'Start with one shot from the same spot',
            'Swipe up on the phone photo in Photos. Look for a map. Give PinShot access to that photo and the files missing locations.',
            'Select only the files missing a location. If no suitable track covers the shot, PinShot finds the closest geotagged photo within 30 minutes either side. Check you were still there, then save a copy.'),
        'track': ('GPS track', 'Match the shots along your route',
            'Export your recorded trip as a GPX file with timestamps. Import it in PinShot Settings. A planned route usually lacks the times you passed each spot.',
            'Check a landmark first. If the pin is off, check the camera clock and time zone. Review the start, middle and end of your trip before saving the matches you trust.'),
        'none': ('Neither', 'Check the original file first',
            'Sharing can strip location data. Check the original on the card or the clip before it was sent. A travel companion may have a geotagged shot from the same place and time.',
            'If you know the spot, use Pick on map in PinShot 1.6.0 or later. Preview only photos and videos taken there. On an older version, you can also add a location in Photos on iPhone.'),
        'sample': 'Try the sample files', 'more': 'See the steps', 'free': 'Preview first. Save a copy and keep the original. Tag 20 items free each month.',
        'video': 'Watch a clip get its location', 'note': '16 seconds · iOS Simulator · AI scenery with sample times and locations.',
        'tip': 'A video gets one location. If you moved between shots, skip the suggestion.'
    },
    'ja': {
        'link': '接続が切れた後でも撮影場所を探す',
        'title': '旅行の後でも撮影場所を追加できますか？',
        'intro': 'まずカメラの撮影日時を確認します。時刻が正しければ、PinShot がスマホの写真や移動記録から撮影場所の候補を探せます。',
        'question': '手元にあるのは？',
        'photo': ('スマホの写真', '同じ場所で撮った1枚を使う',
            '「写真」でスマホの写真を上にスワイプし、地図があるか確認します。その写真と、場所を追加したい写真や動画の両方に PinShot のアクセスを許可します。',
            '場所を追加したい項目だけを選択します。該当する軌跡がなければ、前後30分以内で撮影時刻が一番近い位置情報付きの写真を探します。同じ場所で撮ったか確認してコピーを保存します。'),
        'track': ('GPSの記録', '移動しながら撮った写真は時刻で照合',
            '運動アプリから時刻付きの走行・歩行記録を GPX で書き出し、PinShot の設定で読み込みます。予定ルートには通常、通過時刻がありません。',
            'まず目印のある1枚で確認します。場所がずれていたらカメラの時刻とタイムゾーンを見直します。出発時、途中、到着時の写真を確認し、場所が合うものをコピーとして保存します。'),
        'none': ('どちらもない', '元のファイルを確認する',
            '共有時に位置情報が消えることがあります。カードの原本や送信前の動画を確認しましょう。同行者が同じ場所で同じ頃に撮った位置情報付きの写真も使えます。',
            '撮影場所がわかれば、1.6.0 以降では「地図で指定」を使えます。そこで撮った写真と動画だけを選び、保存前に確認します。以前のバージョンをお使いの場合は、iPhone の「写真」でも場所を追加できます。'),
        'sample': 'サンプルで試す', 'more': '手順を見る', 'free': '確認後にコピーを保存。原本は残ります。月20件まで無料です。',
        'video': '同じ湖で4分差で撮った写真と動画', 'note': '16秒 · iOS シミュレータ · AI 生成の風景と架空の日時・位置情報を使用。',
        'tip': '動画に付く場所は1か所です。撮影の間に移動した場合は、その候補を外します。'
    },
    'es': {
        'link': '¿Se perdió la conexión con la cámara?',
        'title': '¿Puedo añadir la ubicación al volver del viaje?',
        'intro': 'Comprueba la hora que guardó la cámara. Si es correcta, PinShot puede buscar dónde estabas a partir de una foto del móvil o una ruta grabada.',
        'question': '¿Qué tienes a mano?',
        'photo': ('Foto del móvil', 'Busca una foto del mismo sitio',
            'Abre la foto del móvil en Fotos y desliza hacia arriba. Comprueba que aparece un mapa. Permite que PinShot lea esa foto y los archivos sin ubicación.',
            'Selecciona solo los archivos sin ubicación. Si no hay una ruta válida, PinShot busca la foto con ubicación más cercana en el tiempo, hasta 30 minutos antes o después. Comprueba que seguías en el mismo sitio y guarda una copia.'),
        'track': ('Ruta GPS', 'Usa la hora de cada toma',
            'Exporta el recorrido que grabaste con tu app de deporte en formato GPX con horas. Impórtalo en los ajustes de PinShot. Las rutas planificadas suelen carecer de horas de paso.',
            'Prueba con un lugar reconocible. Si el punto queda lejos, revisa el reloj y la zona horaria de la cámara. Comprueba el inicio, la mitad y el final del recorrido antes de guardar las copias que coincidan.'),
        'none': ('Ninguno', 'Comprueba el archivo original',
            'Al compartir archivos se puede perder la ubicación. Revisa el original de la tarjeta o el vídeo antes de enviarlo. Quizá alguien que iba contigo tenga una foto con ubicación de ese lugar y momento.',
            'Si recuerdas el lugar, usa «Elegir en el mapa» en PinShot 1.6.0 o posterior. Revisa solo las fotos y vídeos de ese lugar antes de guardar. Si usas una versión anterior, puedes añadir el lugar en Fotos en el iPhone.'),
        'sample': 'Probar con ejemplos', 'more': 'Ver los pasos', 'free': 'Revisa el resultado y guarda una copia. Conservas el original. Hasta 20 archivos gratis al mes.',
        'video': 'Un lago y dos tomas con cuatro minutos de diferencia', 'note': '16 s · Simulador de iOS · Paisajes generados por IA con horas y ubicaciones de ejemplo.',
        'tip': 'Cada vídeo recibe una ubicación. Si cambiaste de sitio, descarta la sugerencia.'
    },
    'fr': {
        'link': 'Connexion perdue pendant la prise de vue ?',
        'title': 'Peut-on ajouter le lieu après le voyage ?',
        'intro': 'Vérifiez l’heure enregistrée par votre appareil. Si elle est juste, PinShot peut retrouver le lieu à partir d’une photo du téléphone ou d’un trajet enregistré.',
        'question': 'De quoi disposez-vous ?',
        'photo': ('Photo du téléphone', 'Partez d’une photo prise au même endroit',
            'Dans Photos, balayez la photo du téléphone vers le haut. Vérifiez qu’une carte apparaît. Autorisez PinShot à lire cette photo et les fichiers sans lieu.',
            'Sélectionnez uniquement les fichiers sans lieu. À défaut de trace adaptée, PinShot cherche la photo géolocalisée la plus proche dans les 30 minutes avant ou après la prise de vue. Vérifiez que vous étiez encore sur place et enregistrez une copie.'),
        'track': ('Trace GPS', 'Retrouvez chaque arrêt grâce à l’heure',
            'Exportez le parcours enregistré dans votre app de sport au format GPX avec les heures de passage. Importez-le dans les réglages de PinShot. Un itinéraire prévu contient rarement ces heures.',
            'Vérifiez un repère connu. En cas de décalage, contrôlez l’heure et le fuseau horaire de l’appareil. Vérifiez le début, le milieu et la fin du trajet et ne gardez que les correspondances fiables.'),
        'none': ('Aucun des deux', 'Vérifiez d’abord le fichier d’origine',
            'Le lieu peut disparaître lors du partage. Consultez l’original sur la carte ou la vidéo avant son envoi. Un compagnon de voyage a peut-être une photo géolocalisée prise au même moment et au même endroit.',
            'Si vous connaissez le lieu, utilisez « Choisir sur la carte » dans PinShot 1.6.0 ou une version ultérieure. Vérifiez uniquement les photos et vidéos prises sur place avant d’enregistrer. Avec une version plus ancienne, vous pouvez ajouter le lieu dans Photos sur iPhone.'),
        'sample': 'Essayer les exemples', 'more': 'Voir les étapes', 'free': 'Vérifiez le lieu puis enregistrez une copie. L’original est conservé. 20 fichiers gratuits par mois.',
        'video': 'Un lac et deux prises de vue à quatre minutes d’écart', 'note': '16 s · Simulateur iOS · Paysages générés par IA, heures et lieux fictifs.',
        'tip': 'Chaque vidéo reçoit un seul lieu. Si vous avez changé d’endroit, ignorez la suggestion.'
    },
}

def destination(store, source):
    parts = urlsplit(store)
    params = dict(parse_qsl(parts.query))
    params['ct'] = 'rescue22-' + source
    link = urlunsplit(parts._replace(query=urlencode(params)))
    if source == 'main':
        return link
    return campaign_page(link, 'travel' if source == 'photo' else 'camera')


def content(locale, root, store, labels, app):
    c = COPY[locale]
    tabs = []
    blocks = []
    for key in ('photo', 'track', 'none'):
        name, title, first, second = c[key]
        actions = ''
        if key != 'none':
            if locale in ('en', 'zh-Hans'):
                path = '../photo-to-video/' if key == 'photo' else '../camera-gpx/'
                action = c['sample']
            else:
                path = '../guide/#' + ('travel-photo-location' if key == 'photo' else 'gpx-camera-photo')
                action = c['more']
            href = escape(destination(store, key), quote=True)
            actions = f'''<div class="rescue-actions">
              <a class="button dark" href="{href}">{escape(labels['download'])}</a>
              <a class="text-link" href="{path}">{escape(action)} →</a>
            </div><p class="allowance">{escape(c['free'])}</p>'''
        else:
            actions = f'<a class="text-link" href="../guide/#place">{escape(app["help_place_title"])} · 1.6.0+ →</a>'
        active = key == 'photo'
        tabs.append(f'''<button type="button" id="tab-{key}" role="tab" aria-controls="option-{key}"
            aria-selected="{str(active).lower()}" tabindex="{0 if active else -1}">{escape(name)}</button>''')
        hidden = '' if active else ' hidden'
        blocks.append(f'''<div id="option-{key}" role="tabpanel" tabindex="0" aria-labelledby="tab-{key}"{hidden}>
          <h3>{escape(title)}</h3>
          <p>{escape(first)}</p><p>{escape(second)}</p>{actions}
        </div>''')
    media = root + video_path(ROUTE, locale)
    return f'''<main class="wrap rescue" id="main">
      <div class="rescue-intro">
        <h1>{escape(c['title'])}</h1>
        <p>{escape(c['intro'])}</p>
        <a class="watch-link" href="#example"><img src="{root}assets/images/travel-lake.jpg" width="112" height="72" alt=""><span>▶ 16 s · {escape(c['video'])}</span></a>
      </div>
      <section class="rescue-choices">
        <h2 id="evidence">{escape(c['question'])}</h2>
        <div class="choices" role="tablist" aria-labelledby="evidence" data-tabs>{''.join(tabs)}</div>
        {''.join(blocks)}
      </section>
      <figure id="example">
        <video controls playsinline preload="none" width="540" height="960" poster="{media}-poster.jpg" aria-label="{escape(c['video'])}">
          <source src="{media}.mp4" type="video/mp4">
          <track kind="captions" label="{escape(LOCALES[locale]['label'])}" srclang="{locale}" src="{media}.vtt">
        </video>
        <figcaption><strong>{escape(c['tip'])}</strong>{escape(c['note'])}</figcaption>
        {transcript(ROUTE, locale)}
      </figure>
    </main>'''
