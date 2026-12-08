"""Two short, independently linkable tutorials for first-time photographers."""
from html import escape
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

# Apple-approved product pages. Keep the existing App Store campaign parameters.
PAGES = {"travel": "8a1988fb-b4d2-4b23-b2ba-2c5cfdddaa44",
         "camera": "22241b54-3fb5-4261-9c2a-c059a7d6eb53"}

def campaign_page(link, audience):
    url = urlsplit(link)
    params = dict(parse_qsl(url.query))
    params["ppid"] = PAGES[audience]
    return urlunsplit(url._replace(query=urlencode(params)))

# Each tutorial has a descriptive title, three steps and a specific store link.
LESSONS = {
    "en": [
        ("Back from a trip with camera photos missing their locations?",
         "Find a phone photo you took at the same stop, with a known location and a capture time within 30 minutes of the camera photo. Make sure PinShot can access both in Photos.",
         "Select just the camera photo in Add locations. Use photos with locations as the source. Check the reference photo and time difference, especially if you were walking or driving.",
         "If both pictures were taken in the same place, save one copy. Open its info in Photos to check the map. Your original is kept.",
         "Try this with a travel photo"),
        ("Add places to camera photos with a watch or GPS recorder",
         "Export the recorded trip as a GPX file that includes times. In PinShot Settings, import the file and check that the route covers the time you were shooting.",
         "Choose one camera photo in Add locations and select recorded routes as the source. If the suggested place is wrong, check the camera clock and time zone before trying again.",
         "Save the copy after checking its place. Open it in Photos and check the map before selecting a larger batch. You can also practice using the sample GPX and photo below.",
         "Try matching a camera photo")],
    "zh-Hans": [
        ("旅行回来，相机照片没有地点怎么办？","找一张在同一站用手机拍的照片。它要有地点，拍摄时间与相机照片相差不超过 30 分钟。允许 PinShot 在系统“照片”中读取这两张照片。","在“添加位置”里只选要补地点的相机照片，来源选“只用已有位置的照片”。打开参考照片，看看是否同一个地点，并核对时间差。路上移动过时尤其要留意。","地点相符就先保存一份副本。在系统“照片”打开副本，查看信息里的地图。原片仍在，确认效果后再处理其他照片。","用一张旅行照片试试"),
        ("如何用手表或记录器的 GPX 给相机照片补地点？","从手表或记录器导出带拍摄当天记录时间的 GPX 文件。在 PinShot 的“设置”中导入，确认路线覆盖实际拍摄时段。","在“添加位置”里选一张相机照片，来源选“只用行程记录”。如果地点偏了，先核对相机的时间和时区，再重新查找。","核对地点后保存副本，在系统“照片”里查看地图，再决定是否批量处理。手头没有合适素材，可以先用下方配套的示例照片和 GPX。","用一张相机照片试试")],
    "zh-Hant": [
        ("旅行回來，相機照片沒有地點怎麼辦？","找一張在同一站用手機拍的照片。它要有地點，拍攝時間與相機照片相差不超過 30 分鐘。允許 PinShot 在「照片」中讀取這兩張照片。","在「加入位置」中只選要補地點的相機照片，來源選擇只用已有位置的照片。打開參考照片，確認兩張照片的拍攝地點和時間差。途中曾移動時尤其要留意。","地點相符就先儲存一份副本。在「照片」打開副本，查看資訊裡的地圖。原檔會保留，確認效果後再處理其他照片。","用一張旅行照片試試"),
        ("如何用手錶或記錄器的 GPX 為相機照片加入地點？","從手錶或記錄器匯出附有記錄時間的 GPX 檔案。在 PinShot 的「設定」匯入，確認路線涵蓋實際拍攝時段。","在「加入位置」中選一張相機照片，來源選擇只用行程記錄。如果地點有偏差，先核對相機時間和時區，再重新搜尋。","確認地點後儲存副本，在「照片」查看地圖，再決定是否批次處理。也可以先用下方配對的範例照片與 GPX 練習。","用一張相機照片試試")],
    "ja": [
        ("旅行から戻ったら、カメラの写真に位置が入っていなかった","同じ場所で前後30分以内にスマートフォンで撮った、位置情報付きの写真を探します。「写真」で両方の写真へのアクセスをPinShotに許可してください。","位置を追加する画面でカメラの写真を1枚選び、位置情報付きの写真だけを使う設定にします。参考写真を開き、場所と時刻の差を確認します。移動中の撮影には特に注意してください。","同じ場所ならコピーを保存します。「写真」でコピーの情報を開き、地図を確認してください。元の写真は残ります。","旅行の写真で試す"),
        ("時計やGPS記録器のGPXをカメラの写真に使う","記録時刻を含むGPXを時計や記録器から書き出します。PinShotの設定から読み込み、撮影時刻がルートに含まれることを確認します。","カメラの写真を1枚選び、移動記録だけを使う設定にします。場所がずれたときはカメラの時計とタイムゾーンを確認して再検索してください。","場所を確認してコピーを保存し、「写真」の地図を見てからほかの写真も選びます。下のサンプルGPXと写真でも試せます。","カメラの写真で試す")],
    "es": [
        ("¿Volviste de viaje con fotos de cámara sin ubicación?","Busca una foto del móvil tomada en la misma parada, con ubicación y a no más de 30 minutos de la foto de la cámara. Permite que PinShot acceda a ambas en Fotos.","Elige solo la foto de la cámara y usa como fuente las fotos con ubicación. Abre la referencia y comprueba el lugar y la diferencia de hora, especialmente si te estabas desplazando.","Si coinciden, guarda una copia. Abre su información en Fotos y revisa el mapa antes de continuar con otras fotos. El original se conserva.","Probar con una foto de viaje"),
        ("Usa el GPX de un reloj o un grabador para ubicar tus fotos","Exporta el viaje como un GPX con horas de registro. Impórtalo en los ajustes de PinShot y comprueba que cubre la hora de la toma.","Elige una foto y usa solo rutas grabadas. Si el lugar sugerido no coincide, comprueba el reloj de la cámara y el huso horario y vuelve a buscar.","Revisa el lugar, guarda la copia y comprueba su mapa en Fotos antes de procesar más imágenes. También puedes practicar con la foto y el GPX de ejemplo de abajo.","Probar con una foto de cámara")],
    "fr": [
        ("De retour de voyage avec des photos sans lieu ?","Trouvez une photo du téléphone prise au même endroit, dans les 30 minutes avant ou après, avec un lieu enregistré. Autorisez PinShot à lire les deux images dans Photos.","Sélectionnez seulement la photo de l’appareil et choisissez les photos avec un lieu comme source. Ouvrez la référence et vérifiez le lieu et l’écart de temps, surtout si vous étiez en déplacement.","Si le lieu correspond, enregistrez une copie. Dans Photos, ouvrez ses informations pour vérifier la carte avant de passer aux autres images. L’original est conservé.","Essayer avec une photo de voyage"),
        ("Utiliser le GPX d’une montre pour situer les photos d’un appareil","Exportez le trajet de votre montre ou enregistreur au format GPX avec les heures. Importez-le dans les réglages de PinShot et vérifiez qu’il couvre la prise de vue.","Sélectionnez une photo et choisissez les trajets enregistrés comme seule source. Si le lieu proposé semble décalé, vérifiez l’heure et le fuseau de l’appareil photo, puis relancez la recherche.","Vérifiez le lieu, enregistrez la copie et ouvrez sa carte dans Photos avant de traiter d’autres images. Vous pouvez aussi essayer avec le GPX et la photo d’exemple ci-dessous.","Essayer avec une photo d’appareil")]
}

def tutorial_sections(locale, campaign):
    for (anchor, audience), lesson in zip(
        [("travel-photo-location","travel"), ("gpx-camera-photo","camera")], LESSONS[locale]
    ):
        title, *steps, action = lesson
        body = "<ol>" + "".join(f"<li>{escape(step)}</li>" for step in steps) + "</ol>"
        href = escape(campaign_page(campaign, audience), quote=True)
        body += f'<a class="button light" href="{href}">{escape(action)}</a>'
        yield anchor, title, body
