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
            ('选一张缺少位置的 JPG', '在 Mac 打开影像轨迹，把首页「来源」设为「自动」。点「从存储卡或文件导入」→「选择文件」，选一张 JPG。默认保存到「照片」，初次使用时可能会请求图库权限。'),
            ('指定本地输出文件夹', '在「更多操作」里选「另存到文件夹…」。若已拒绝图库权限，直接点权限提示下方的「另存到文件夹…」。选择未同步的本地空文件夹，用带时间戳的 GPX 匹配或在地图上选点，核对后再保存。'),
            ('只检查刚生成的副本', '用上方的免费工具检查新文件夹里的 JPEG，再用 Mac「预览」查看地图，确认地点正确。检查在浏览器本地完成。把副本交给别人时，地点也会一起分享。'),
        ],
        'decision': '位置从哪里来？',
        'cases': [
            ('有 GPX 轨迹', '先导入带时间的 GPX。用练习包时解压 ZIP，导入 pinshot-demo.gpx，相机偏移设为零，选包里的 JPG。建议位置应接近北纬 35.6590°、东经 139.74615°。练完移除示例轨迹并恢复原偏移。'),
            ('只有手机定位照', '需要允许访问对应的图库照片。PinShot 可用拍摄前后 30 分钟内、时间最近的带定位照片估算。若不授权，保持「自动」，用「地图选点」手动指定已知地点。'),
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
            ('Pick a JPEG with no GPS', 'In PinShot on Mac, set “Source” to “Automatic”. Choose “Import from a card or files” → “Choose files” and pick one JPEG. Photos is the default destination, so macOS may ask for library access the first time.'),
            ('Choose a local destination', 'Choose “More actions” → “Save copies to folder…”. If you denied Photos access, choose “Save copies to folder…” directly below the permission message. Pick an empty local folder outside iCloud Drive and other synced folders. Use a timestamped GPX track or pick a point on the map. Check the location before saving.'),
            ('Verify the new file', 'Check the new JPEG with the free tool above. It runs locally in your browser. Open the copy in Preview on Mac to check the map. Share it only if you want the recipient to know the location.'),
        ],
        'decision': 'Where does the location come from?',
        'cases': [
            ('You recorded a GPX track', 'Import a track with timestamps first. To practise, unzip the sample, import pinshot-demo.gpx, set the camera offset to zero and select the sample JPEG. Look for 35.6590° N, 139.74615° E. Remove the sample track and restore your offset afterward.'),
            ('You took a phone photo at the same stop', 'PinShot needs access to the reference photo in Photos. It looks for the nearest geotagged photo within 30 minutes of the shot. Without library access, keep “Automatic” and use “Pick on map” for a known location.'),
            ('You shot JPEG + RAW', 'For example, if you shoot JPEG + CR3 on a Canon EOS R6, work with just the JPEG. PinShot leaves the CR3 alone. The video below shows Mac folder output with simulated tracks and sample images. We did not test R6 originals.'),
        ],
        'tip': 'The web check is free. PinShot includes 20 free geotags a month when saving to Apple Photos. Those copies may sync if iCloud Photos is on. Direct Mac folder output requires Pro even for one file. Choose a one-time lifetime purchase or a subscription.',
        'sources': [
            ('https://www.youtube.com/shorts/iHJK4Sg083U', 'Watch the Mac folder test · 6 and 30 copies with simulated Pro access'),
            ('../geotag-photos-free-limit/', 'Check whether this batch needs Pro'),
        ],
    },
}
