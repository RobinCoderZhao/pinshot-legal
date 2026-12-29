"""A self-contained Mac workflow using the shared GPS guide layout."""

ROUTE = 'mac-camera-gps/'
COPY = {
    'zh-Hans': {
        'topic': 'Mac 文件夹 · JPEG + RAW',
        'title': '不把整卡导入 iCloud，怎么在 Mac 上给相机照片补 GPS？',
        'description': '用影像轨迹 PinShot Pro 直接把带定位的 JPEG 副本存进本地文件夹。无需先导入「照片」图库。相机同时拍了 JPG 和 CR3？只选 JPG，保留两份原件。',
        'action': '免费检查一张 JPEG',
        'practice': ('../../samples/pinshot-demo.zip', '下载虚构练习包 · JPG + GPX'),
        'visual': ['同一次快门，两份原件', '存储卡', 'JPG + CR3', '本地文件夹', 'JPG + GPS',
                   '只新增一份带坐标的 JPEG，原始 CR3 不改动。'],
        'heading': '先试一张，核对后再存整批',
        'steps': [
            ('选一张缺少位置的 JPG', '先用上方的网页工具检查原片，文件留在浏览器本地。需要补定位时，在 Mac 打开影像轨迹，点「从存储卡或文件导入」→「选择文件」，选这张 JPG。'),
            ('指定本地输出文件夹', '在「更多操作」里选「另存到文件夹…」。选一个与原片分开、不在 iCloud 云盘或其他同步服务中的空文件夹。核对建议地点和时间，再确认保存副本。'),
            ('只检查刚生成的副本', '从新文件夹选中 JPEG，回到网页查 GPS，再用 Mac「预览」查看地图，确认地点正确。若要交给别人，先确认愿意共享这个位置。确认无误后再分批处理其余 JPG。'),
        ],
        'decision': '位置从哪里来？',
        'cases': [
            ('有 GPX 轨迹', '先导入带时间的 GPX。用练习包时解压 ZIP，导入 pinshot-demo.gpx，相机偏移设为零，选包里的 JPG。建议位置应接近北纬 35.6590°、东经 139.74615°。练完移除示例轨迹并恢复原偏移。'),
            ('只有手机定位照', '允许访问相应的图库照片后，可用拍摄前后 30 分钟内、时间最近的带定位照片估算。移动途中请逐张核对。也可用「地图选点」手动指定已知地点。'),
            ('拍了 JPEG 和 RAW', '例如 Canon EOS R6 的 JPG + CR3 组合，交付用的 JPEG 可以单独处理。PinShot 不直接改写 CR3。下方视频用模拟轨迹和无人样图演示 Mac 文件夹输出，未用 R6 原片测试。'),
        ],
        'tip': '网页查 GPS 免费。存入「照片」时每月可免费补定位 20 项，若已开 iCloud 照片，副本也可能同步。Mac 直接另存文件夹需要 Pro，即使只存一张。可选一次性买断或订阅。',
        'sources': [
            ('https://www.bilibili.com/video/BV1Wj1fziEFR/', '看实测 · Mac 用测试权益另存 6 张和 30 张'),
            ('../geotag-photos-free-limit/', '算算这批照片需要 Pro 吗'),
        ],
    },
    'en': {
        'topic': 'Mac folders · JPEG + RAW',
        'title': 'How can I geotag camera photos on Mac without filling up iCloud?',
        'description': 'PinShot Pro can save geotagged JPEG copies straight to a local folder on your Mac. You can skip importing the card into Apple Photos. If you shot JPEG + CR3, select only the JPEG and keep both originals.',
        'action': 'Check one JPEG for free',
        'practice': ('../samples/pinshot-demo.zip', 'Download sample JPG + GPX (simulated)'),
        'visual': ['One shutter press, two originals', 'On the card', 'JPG + CR3', 'Local folder', 'JPG + GPS',
                   'One new JPEG carries the coordinates. The original CR3 stays untouched.'],
        'heading': 'Check one copy before doing the rest',
        'steps': [
            ('Pick a JPEG with no GPS', 'Check the original with the free tool above. It reads the file locally in your browser. To add a location, open PinShot on your Mac, choose “Import from a card or files” → “Choose files” and select that JPEG.'),
            ('Choose a local destination', 'Under “More actions”, choose “Save copies to folder…”. Pick a separate empty folder outside iCloud Drive and other synced folders. Check the suggested place and time before you save a copy.'),
            ('Verify the new file', 'Select the JPEG in the output folder and check its GPS with the web tool. Open the copy in Preview on Mac to check the map. Only share the file if you want the recipient to know the location. Then work through the other JPEGs in batches.'),
        ],
        'decision': 'Where does the location come from?',
        'cases': [
            ('You recorded a GPX track', 'Import a track with timestamps first. To practise, unzip the sample, import pinshot-demo.gpx, set the camera offset to zero and select the sample JPEG. Look for 35.6590° N, 139.74615° E. Remove the sample track and restore your offset afterward.'),
            ('You took a phone photo at the same stop', 'With access to that photo in your library, PinShot can suggest the closest geotagged photo within 30 minutes before or after the shot. Check each match if you were moving. If you know the spot, use “Pick on map”.'),
            ('You shot JPEG + RAW', 'For example, if you shoot JPEG + CR3 on a Canon EOS R6, work with just the JPEG. PinShot leaves the CR3 alone. The video below shows Mac folder output with simulated tracks and sample images. We did not test R6 originals.'),
        ],
        'tip': 'The web check is free. PinShot includes 20 free geotags a month when saving to Apple Photos. Those copies may sync if iCloud Photos is on. Direct Mac folder output requires Pro even for one file. Choose a one-time lifetime purchase or a subscription.',
        'sources': [
            ('https://www.youtube.com/shorts/iHJK4Sg083U', 'Watch the Mac folder test · 6 and 30 copies with simulated Pro access'),
            ('../geotag-photos-free-limit/', 'Check whether this batch needs Pro'),
        ],
    },
}
