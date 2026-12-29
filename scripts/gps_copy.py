"""Localized copy for the standalone, browser-only file check."""
from site_copy import LOCALES

CHECK = 'gps-check/'
# Keep the navigation label short even for the smallest desktop layout.
COPY = {locale: {} for locale in LOCALES}


def add(key, en, cn, tw, ja, es, fr):
    for locale, value in zip(('en', 'zh-Hans', 'zh-Hant', 'ja', 'es', 'fr'), (en, cn, tw, ja, es, fr)):
        COPY[locale][key] = value


add('nav', 'GPS check', '查 GPS', '查 GPS', 'GPS 確認', 'Ver GPS', 'Test GPS')
add('title',
    'Free GPS metadata checker for photos and videos',
    '在线检查照片和视频的 GPS 定位信息（免费）',
    '免費線上檢查照片和影片的 GPS 位置資訊',
    '写真・動画の GPS 位置情報を無料でチェック',
    'Comprobar gratis el GPS de fotos y vídeos',
    'Vérifier gratuitement le GPS des photos et vidéos')
add('intro',
    'Check GPS coordinates in JPEG and HEIC photos or MOV, MP4 and M4V videos. Files stay in your browser. No upload or sign-in.',
    '免费检查 JPG、HEIC 照片的 EXIF 和 MOV、MP4、M4V 视频里是否有 GPS 坐标。浏览器本地读取，不上传，无需登录。',
    '檢查 JPG、HEIC 照片的 EXIF 及 MOV、MP4、M4V 影片中是否有 GPS 座標。瀏覽器在本機讀取，無須上傳或登入。',
    'JPEG・HEIC 写真の EXIF と MOV・MP4・M4V 動画に GPS 座標があるか確認。ブラウザ内で処理し、アップロードや登録は不要です。',
    'Comprueba el GPS en los datos EXIF de fotos JPEG y HEIC o en vídeos MOV, MP4 y M4V. Análisis local sin subir archivos ni iniciar sesión.',
    'Vérifiez les coordonnées GPS des photos JPEG et HEIC (EXIF) et des vidéos MOV, MP4 et M4V. Analyse locale sans envoi de fichiers ni inscription.')
add('titleH',
    'Did your file keep its GPS data?', '照片和视频里，还有 GPS 定位吗？', '照片和影片裡，還有 GPS 定位嗎？',
    '写真や動画に位置情報は残っていますか？', '¿Conserva el archivo sus datos GPS?', 'Le fichier a-t-il gardé ses coordonnées GPS ?')
add('lead',
    'A pin in Apple Photos can belong to your library. Check the actual file you plan to send, edit or back up.',
    '相册地图上的地点可能只保存在图库里。选一份准备发送、剪辑或备份的文件，看看坐标有没有一起带出来。',
    '相簿地圖上的地點可能只儲存在圖庫裡。選一份準備傳送、剪輯或備份的檔案，看看座標是否也保留了。',
    '「写真」に表示される場所はライブラリだけに保存されている場合があります。共有、編集、バックアップに使うファイルを確認しましょう。',
    'El lugar que ves en Fotos puede estar guardado solo en la fototeca. Comprueba el archivo que vas a compartir, editar o guardar.',
    'Le lieu affiché dans Photos peut être enregistré uniquement dans la photothèque. Vérifiez le fichier à partager, à monter ou à sauvegarder.')
add('label','Free browser tool','免费网页工具','免費網頁工具','無料のブラウザツール','Herramienta web gratuita','Outil en ligne gratuit')
add('privacy',
    'Checked on this device. No upload. Nothing is modified.',
    '在本机检查，不上传，不改原件。','在本機檢查，不上傳，不更改原檔。','端末内で確認。送信や書き換えはありません。',
    'Análisis local. No se suben ni se modifican archivos.','Analyse locale. Aucun fichier transmis ou modifié.')
add('privacyMore',
    'Only file numbers and results appear. No filenames, thumbnails or coordinates are displayed or saved by this page.',
    '只显示文件序号和结果。本页不展示或保存文件名、缩略图和具体坐标。',
    '只顯示檔案編號及結果。本頁不顯示或儲存檔名、縮圖和實際座標。',
    '表示するのは番号と判定だけです。ファイル名、サムネイル、座標は表示も保存もしません。',
    'Solo verás números y resultados. La página no muestra ni guarda nombres de archivo, miniaturas ni coordenadas.',
    'Seuls les numéros et les résultats apparaissent. Cette page n’affiche et ne conserve ni noms de fichiers, ni vignettes, ni coordonnées.')
add('drop','Drop photos or videos here','把照片或视频拖到这里','將照片或影片拖到這裡','写真や動画をここにドロップ','Arrastra aquí fotos o vídeos','Déposez vos photos ou vidéos ici')
add('choose','Choose files','选择文件','選擇檔案','ファイルを選択','Elegir archivos','Choisir des fichiers')
add('demo','See a sample result','先看示例结果','先看範例結果','結果の見本を見る','Ver un ejemplo','Voir un exemple')
add('cap','Up to 12 files per check','每次最多 12 个文件','每次最多 12 個檔案','一度に 12 件まで','Hasta 12 archivos por consulta','Jusqu’à 12 fichiers à la fois')
add('clear','Clear & start over','清空重选','清除並重選','クリアして再選択','Borrar y volver a elegir','Effacer et recommencer')
add('blocked','Enable JavaScript in a recent browser to check files.','请在支持 JavaScript 的新版浏览器中打开以检查文件。','請在支援 JavaScript 的新版瀏覽器中開啟以檢查檔案。','最新のブラウザで JavaScript を有効にしてください。','Activa JavaScript en un navegador reciente.','Activez JavaScript dans un navigateur récent.')
add('chooseNote',
    'On iPhone, select the exported copy in Files. A photo picker may convert a file before it reaches this page.',
    '在 iPhone 上，建议从「文件」选导出的副本。相册选择器可能先转换格式，结果只代表交给网页的这一份。',
    '在 iPhone 上，建議從「檔案」選擇匯出的副本。照片選取器可能會先轉檔，結果僅代表傳給網頁的檔案。',
    'iPhone では書き出したコピーを「ファイル」から選択してください。写真選択時に変換が入ると、変換後のファイルが対象になります。',
    'En el iPhone, elige la copia exportada en Archivos. El selector de fotos puede convertirla antes de la comprobación.',
    'Sur iPhone, choisissez la copie exportée dans Fichiers. Le sélecteur de photos peut convertir le fichier avant la vérification.')
add('explain','What the results mean','怎么读检查结果','如何看檢查結果','結果の見方','Cómo interpretar el resultado','Comprendre le résultat')
add('scope','Which files can I check?','能检查哪些文件？','可以檢查哪些檔案？','どのファイルに対応していますか？','¿Qué archivos puedo comprobar?','Quels fichiers sont compatibles ?')
add('scopeText',
    'Reads the main EXIF GPS fields in JPEG and common HEIC/HEIF photos and selected QuickTime location fields in MOV, MP4 and M4V. It skips external XMP files, GPS tracks, embedded thumbnails, HEIF variants with complex metadata and the visual content of a scene.',
    '支持 JPG/JPEG 和常见 HEIC/HEIF 照片的主 EXIF 经纬度，以及 MOV、MP4、M4V 中部分常用位置字段。不查外部 XMP、轨迹、缩略图、复杂 HEIF 封装和画面内容。',
    '支援 JPG/JPEG 和常見 HEIC/HEIF 照片的主要 EXIF 經緯度，以及 MOV、MP4、M4V 中的部分位置欄位。不查外部 XMP、軌跡、縮圖、複雜 HEIF 封裝及畫面內容。',
    'JPEG と一般的な HEIC/HEIF の主画像の EXIF 緯度・経度、MOV、MP4、M4V の一部の位置情報に対応。外部 XMP、軌跡、サムネイル、特殊な HEIF、映像の内容は対象外です。',
    'Lee latitud y longitud EXIF en JPEG y variantes habituales de HEIC/HEIF, y algunos campos de ubicación en MOV, MP4 y M4V. No analiza XMP externos, rutas GPS, miniaturas, variantes complejas de HEIF ni el contenido visual.',
    'Lecture des coordonnées EXIF principales en JPEG et HEIC/HEIF courants et de certains champs de lieu en MOV, MP4 et M4V. Les fichiers XMP externes, les traces GPS, les vignettes, les HEIF complexes et les images elles-mêmes ne sont pas analysés.')
add('safety','Is it safe to share if no GPS is found?','没检出坐标，就能放心分享吗？','沒有偵測到座標就能安心分享嗎？','未検出なら公開しても安全ですか？','¿Puedo publicar si no se detecta GPS?','Puis-je partager sans risque si le GPS est absent ?')
add('safetyText',
    'This is a check for common tags, not a privacy guarantee. A filename, sign, landmark or another metadata field can still reveal a place. Check the copy that the recipient will actually get.',
    '这里只核对常见的坐标字段，不能证明文件已脱敏。文件名、路牌、地标或其他元数据仍可能暴露位置。请再看一眼对方实际会收到的版本。',
    '本工具只檢查常見座標欄位，無法保證檔案已移除所有隱私資訊。檔名、路牌、地標或其他資料仍可能透露位置。請檢查收件者實際收到的版本。',
    '一般的な座標の有無だけを調べます。ファイル名、看板、建物や別のメタデータから場所が分かることもあります。相手に届くコピーを確認してください。',
    'Detectar etiquetas habituales no garantiza la privacidad. El nombre del archivo, un cartel, el paisaje u otros metadatos pueden revelar el lugar. Revisa la copia que recibirá la otra persona.',
    'Le contrôle des balises courantes ne garantit pas la confidentialité. Le nom, un panneau, un paysage ou d’autres données peuvent révéler le lieu. Vérifiez la copie que recevra le destinataire.')
add('faqTitle','Common questions','常见问题','常見問題','よくある質問','Preguntas frecuentes','Questions fréquentes')
add('compare','Why is there a pin in Photos but no GPS here?','相册里有地点，为什么这里没有？','圖庫有位置，為何這裡沒有？','「写真」に場所があっても未検出なのはなぜ？','¿Por qué veo el lugar en Fotos pero aquí no?','Pourquoi le lieu apparaît-il dans Photos mais pas ici ?')
add('compareText',
    'Photos can store a location separately. An export, edit or messaging service may also omit it. Compare one source file with one exported copy before you redo a whole batch.',
    '相册可以单独保存位置。导出、剪辑或转发时，地点也可能没有随文件保留。先比较一份原件和导出的副本，再决定要不要处理整批。',
    '圖庫可以單獨儲存位置。匯出、剪輯或轉傳時也可能未保留地點。先比對一份原檔與匯出的副本，再決定是否處理整批。',
    'ライブラリ内にだけ位置が保存されることがあります。書き出し、編集、転送で失われることもあるので、元ファイルとコピーをまず 1 件ずつ比較してください。',
    'Fotos puede guardar la ubicación por separado. También puede perderse al exportar, editar o enviar. Compara un original y una copia antes de repetir el lote.',
    'Photos peut conserver le lieu séparément. L’exportation, le montage ou l’envoi peut aussi l’omettre. Comparez un original et une copie avant de reprendre tout le lot.')
add('fix','Need to add a missing location?','想给照片或视频补上地点？','想替照片或影片補上地點？','撮影場所を追加するには？','¿Falta el lugar de la toma?','Besoin d’ajouter un lieu ?')
add('fixText',
    'With PinShot on iPhone, iPad or Mac, match a timed track or a nearby geotagged photo, or pick a spot. Review it first. Save a copy for other apps or update only the location in Photos for eligible items.',
    '在 iPhone、iPad 或 Mac 上，PinShot 可按轨迹或相近时间的定位照片匹配，也能手动选点。先预览，需要文件内带 GPS 就选「保存副本」。只在相册里看，可对符合条件的项目选「更新相册位置」。',
    '在 iPhone、iPad 或 Mac 上，用 PinShot 比對軌跡或拍攝時間相近的定位照片，也能手動選點。先預覽，需要檔案含 GPS 請選「儲存副本」。只在圖庫查看，可對符合條件的項目選「更新圖庫位置」。',
    'iPhone、iPad、Mac の PinShot で、軌跡や撮影時刻の近い写真を照合するか、地図上で指定します。確認後、他のアプリで使うならコピーを保存し、対応項目は「写真」の位置だけを更新することもできます。',
    'Con PinShot para iPhone, iPad y Mac, usa una ruta o una foto con ubicación tomada a una hora cercana, o elige un punto. Revisa y guarda copias con GPS o actualiza solo el lugar en Fotos para los elementos compatibles.',
    'Dans PinShot sur iPhone, iPad ou Mac, utilisez une trace ou une photo géolocalisée prise à une heure proche, ou placez un repère. Vérifiez puis créez une copie avec GPS ou modifiez uniquement le lieu dans Photos pour les éléments compatibles.')
add('more','How to save','查看保存方式','查看儲存方式','保存方法を見る','Cómo guardar','Modes d’enregistrement')
add('free','Free web check. In the app, 20 free geotags each month.','网页检查免费。App 内每月可免费补定位 20 项。','網頁檢查免費。App 每月可免費新增 20 個項目的位置。','ウェブでの確認は無料。アプリでは月 20 件まで無料で位置を追加できます。','Comprobación web gratuita. La app incluye 20 ubicaciones gratis al mes.','Vérification gratuite sur le Web. Dans l’app, 20 géolocalisations gratuites par mois.')
add('shortcut',
    'Check GPS in a photo or video','免费检查照片和视频的 GPS','免費檢查照片和影片的 GPS','写真・動画の GPS を無料で確認','Comprueba el GPS de fotos y vídeos','Vérifier le GPS des photos et vidéos')
add('linkHint',
    'Is the location in the file or just in Photos? Check a copy in your browser.',
    '位置在文件里，还是只在相册里？选一份副本，在浏览器里查一下。',
    '位置在檔案裡，還是只在圖庫裡？選一份副本，用瀏覽器確認。',
    '位置はファイルにも残っていますか？ブラウザでコピーを確認できます。',
    '¿Está el lugar en el archivo o solo en Fotos? Comprueba una copia en el navegador.',
    'Le lieu est-il dans le fichier ou seulement dans Photos ? Vérifiez une copie dans le navigateur.')
add('tips','Troubleshooting','按问题查找','依問題查找','困ったときは','Resolver problemas','Résoudre un problème')
add('video','Video','视频','影片','動画','Vídeo','Vidéo')
add('other','File','文件','檔案','ファイル','Archivo','Fichier')
add('present','Coordinates found','检出坐标','偵測到座標','座標あり','Con coordenadas','Coordonnées détectées')
add('absent','No common GPS tag found','未检出常见坐标','未偵測到常見座標','一般的な座標は未検出','GPS no detectado','GPS non détecté')
add('unknown','Inconclusive','无法判断','無法判斷','判定できません','No concluyente','Résultat indéterminé')
add('ifFound','Check the actual place in the receiving app. A GPS tag alone cannot confirm it is correct.','在接收端打开一份，核对拍摄地点。检出坐标并不能证明地点正确。','在接收端開啟一份，核對拍攝地點。偵測到座標無法證明地點正確。','受け取り側のアプリで実際の場所を確認してください。座標があっても正確とは限りません。','Abre una copia en la app de destino y comprueba el lugar. Las coordenadas pueden ser incorrectas.','Ouvrez une copie dans l’app de destination et confirmez le lieu. Les coordonnées peuvent être inexactes.')
add('ifMissing',
    'Compare the original and the export. If only the export is missing GPS, check how it was shared. Keep the original.',
    '对比原件和导出版本。如果只有导出后没检出坐标，先看分享设置。请保留原件。',
    '比對原檔與匯出版本。若只有匯出後未偵測到座標，請先檢查分享設定並保留原檔。',
    '元データと書き出したコピーを比較します。コピーだけが未検出なら共有設定も確認し、元データを残してください。',
    'Compara el original con la copia. Si solo falta el GPS en la copia, revisa las opciones al compartir. Conserva el original.',
    'Comparez l’original et l’export. Si seul l’export est sans GPS, vérifiez les options de partage. Gardez l’original.')
add('ifUnknown',
    'Some files are unreadable or outside the supported formats. No conclusion is possible for those files.',
    '有些文件无法读取，或封装格式暂不支持。不能据此判断有无定位。',
    '部分檔案無法讀取或格式暫不支援，無法據此判斷有無位置。',
    '読み取れない形式や未対応のファイルでは、位置情報の有無を判定できません。',
    'Algunos archivos no se pueden leer o no son compatibles. No se puede determinar si contienen GPS.',
    'Certains fichiers sont illisibles ou non pris en charge. La présence de GPS y reste indéterminée.')
add('sample','Example','示例','範例','見本','Ejemplo','Exemple')
add('checking','Checking','正在检查','檢查中','確認中','Comprobando','Vérification')
add('summary','GPS found in {found} of {total}','{total} 个文件中，{found} 个检出坐标','{total} 個檔案中有 {found} 個含座標','{total} 件中 {found} 件に座標あり','GPS en {found} de {total} archivos','GPS détecté dans {found} fichier(s) sur {total}')
add('limit','Please choose 12 files or fewer.','请一次选择不超过 12 个文件。','一次請選擇最多 12 個檔案。','選択できるのは一度に 12 件までです。','Selecciona un máximo de 12 archivos.','Choisissez 12 fichiers maximum.')

add('mobile','Check photos or videos','检查照片和视频','檢查照片和影片','写真・動画を確認','Comprueba tus fotos y vídeos','Vérifier des photos ou vidéos')

# Next steps are ordinary links. No part of a selected file is encoded in them.
add('addLocation',
    'Use a phone photo to add the missing location', '用手机照片匹配拍摄地点', '用手機照片比對拍攝地點',
    'スマホの写真から位置を追加する', 'Añadir el lugar con una foto del móvil', 'Ajouter le lieu avec une photo du téléphone')
add('checkExport',
    'Compare the original and the export', '核对导出前后的 GPS', '核對匯出前後的 GPS',
    '書き出す前後の位置を確認する', 'Comparar el GPS antes y después de exportar', 'Comparer le GPS avant et après exportation')
add('checkAgain',
    'How to check the original', '如何取出原件再检查', '如何取出原檔再檢查',
    '元ファイルを確認する方法', 'Cómo comprobar el original', 'Comment vérifier le fichier d’origine')
add('checkOriginal',
    'Try a JPEG straight from the camera card. On Mac, export the unmodified original from Photos and check that file. For an unsupported format, use the camera manufacturer’s viewer.',
    '可以从相机存储卡取一张 JPEG。在 Mac「照片」里，也可导出未修改的原片，再检查导出的那份文件。格式不支持时，请用相机厂商的查看工具核对。',
    '可從相機記憶卡取一張 JPEG。在 Mac「照片」中，也可選擇輸出未修改的原始檔，再檢查輸出的檔案。若格式不受支援，請用相機廠商的工具核對。',
    'カメラのカードにある JPEG をお試しください。Mac の「写真」では未編集のオリジナルを書き出して確認できます。未対応の形式はカメラメーカーのソフトで確認してください。',
    'Prueba con un JPEG de la tarjeta de la cámara. En Fotos para Mac, exporta el original sin modificar y comprueba ese archivo. Para otros formatos, usa el visor del fabricante de la cámara.',
    'Essayez un JPEG de la carte de l’appareil photo. Dans Photos sur Mac, exportez l’original non modifié et vérifiez ce fichier. Si le format est incompatible, utilisez la visionneuse du fabricant.')
