"""Independent search guides. Keep the first answer useful without the app."""
import json
from html import escape
import video_example
import mac_camera_gps
from search_assets import transcript, video_path
from site_copy import COPY as SITE

EXPORT = 'apple-photos-export-gps/'
VIDEO = 'video-gps-iphone/'
CLOCK = 'gpx-time-offset/'
LIMIT = 'geotag-photos-free-limit/'
PAIR = video_example.ROUTE
MAC = mac_camera_gps.ROUTE
ROUTES = (PAIR, EXPORT, VIDEO, CLOCK, LIMIT, MAC)
LANGUAGES = ('en', 'zh-Hans')
ARTICLES = {
    PAIR: video_example.COPY,
    MAC: mac_camera_gps.COPY,
    EXPORT: {
        'zh-Hans': {
            'topic': '照片导出',
            'title': 'iPhone 相册有位置，导出后为什么没 GPS？',
            'description': '相册里的地点可以单独保存在图库里。比较原文件、导出副本和收到的那份文件，分清位置是没有写进文件、分享时被移除，还是接收软件没有显示。',
            'heading': '先用同一张照片做对照',
            'steps': [
                ('在「照片」里看地图', '打开一张有地点的照片或视频，向上轻扫查看信息。记住地图上的位置，保留原件。这里显示的是图库记录，单看这一步还不能确认文件里的 EXIF 或视频元数据。'),
                ('检查你实际要交付的文件', '把要交给电脑或 NAS 的那一份存到「文件」，点上方的检查入口选中它。若有存储卡原片，也检查一下原片。用「文件」选取更容易确认查的是哪一份。'),
                ('在接收端再看一次', '如果通过聊天软件、剪辑工具或网盘转了一次，下载实际收到的文件再查。两端结果不同，先排查中间的转换或分享设置，再决定是否需要重新定位。')
            ],
            'decision': '从结果判断下一步',
            'cases': [
                ('图库有位置，原文件没检出', '只在苹果相册里找照片，看到正确地点就够了。Mac 导出「未修改的原件」会保留原始版本，后来添加的图库位置不一定写在其中。'),
                ('原片有，传完没有', '在 iPhone 共享面板的“选项”里检查是否关闭了“位置”。如果你本来就不想分享拍摄地，请保持关闭。若需保留，先用一份文件验证传输方式。'),
                ('文件有坐标，软件没显示', '先用另一款能读该格式的查看器交叉检查。接收软件可能不读取这个字段。视频能正常播放，也不代表每款软件都会显示地图。')
            ],
            'tip': '如果原片本来就没有位置，用 PinShot 补定位时，选「保存副本」可以给其他软件准备一份带坐标的文件。已选择「更新相册位置」的原项目不要为重试而删除或反复撤销，先试系统导出。',
            'action': '检查导出的照片或视频',
            'practice': ('../guide/#save', '比较两种保存方式'),
            'sources': [('https://support.apple.com/zh-cn/guide/iphone/iphf28f17237/ios','Apple · 共享照片和视频'), ('https://support.apple.com/zh-cn/guide/photos/pht6e157c5f/mac','Apple · Mac 导出选项')],
            'visual': ['同一张照片，检查两个地方', '苹果相册', '地图能看到地点', '导出的文件', '检查 EXIF 坐标', '两者可以不同'],
        },
        'en': {
            'topic': 'Exporting from Photos',
            'title': 'Why is GPS missing from a photo exported from Apple Photos?',
            'description': 'A place on the Photos map may be stored in the library. Compare the original, the export and the received file to find out where the location went missing.',
            'heading': 'Test one photo before repeating the whole export',
            'steps': [
                ('Look at the map in Photos', 'Open a photo or video on iPhone and swipe up to see its info. Keep the original. A map here tells you what the library knows. The file may have different EXIF or video metadata.'),
                ('Check the file you intend to deliver', 'Save the copy you plan to send to a computer or a NAS in Files. Select that exact file in the GPS checker. Compare it with the camera original if you still have the card.'),
                ('Check what arrived', 'If the file went through messaging, a video editor or cloud storage, download the received copy and test it again. A difference between copies helps identify which step to investigate.')
            ],
            'decision': 'What each result suggests',
            'cases': [
                ('A pin in Photos, no GPS detected in the original', 'If you only need to find the item in Photos, the pin may be enough. On Mac, Export Unmodified Original gives you the original file. A place added in the library later may not be embedded.'),
                ('The original has GPS but the shared copy does not', 'On iPhone, check Location under Options in the share sheet. Leave it off when you want to withhold the location. For a transfer that needs coordinates, test a single file first.'),
                ('GPS is detected but there is no map', 'Check the received file in another viewer that supports its format. Some apps ignore particular metadata fields. A video can play correctly even if its location is not shown.')
            ],
            'tip': 'If the source lacks a location and another app needs GPS, choose Save copies when tagging it with PinShot. Already used Update in Photos? Try a system export first. Keep your original and avoid undoing edits just to run another scan.',
            'action': 'Check an exported file',
            'practice': ('../guide/#save','Compare the two save options'),
            'sources': [('https://support.apple.com/guide/iphone/iphf28f17237/ios', 'Apple · Sharing on iPhone'), ('https://support.apple.com/guide/photos/pht6e157c5f/mac','Apple · Exporting on Mac')],
            'visual': ['One photo, two places to check', 'Apple Photos', 'A pin on the map', 'Exported file', 'Check EXIF for GPS', 'They can differ'],
        }
    },
    VIDEO: {
        'zh-Hans': {
            'topic': '相机视频',
            'title': '相机视频导入 iPhone 后，怎么补地点又不存副本？',
            'description': '先检查原来那段 MOV 或 MP4。只想在相册地图上看到它，可以直接改图库位置。要交给其他软件用，再考虑保存带 GPS 的副本。',
            'heading': '用一段短片试一次',
            'steps': [
                ('先查相机里的原片', '如果 DJI Pocket、运动相机或微单的短片导入后没显示地点，先从存储卡或备份选一段原视频检查。若原片有坐标而剪辑版没有，先检查转存流程。'),
                ('按手边的线索选位置', '只拍了一个地点？可在系统「照片」里选中这些项目，使用「调整位置」。沿途有多站，可在 PinShot 选缺位置的项目，用带时间的 GPX 或相近时间的定位照片匹配。两者都没有时，用「地图选点」选择记得的拍摄地。'),
                ('确认保存方式', '在 PinShot 1.6.0 或更高版本确认页，把默认的「保存副本」切换到「更新相册位置」。核对勾选项和新增副本数量，再确认保存。打开原项目向上轻扫，查看地图。')
            ],
            'decision': '什么时候仍需保存副本？',
            'cases': [
                ('想让原项目留在原相簿', '可修改且缺位置的普通照片与视频可以只更新图库位置。原始文件不会新增 GPS。若点错，可在本机撤销仍可核验且未再修改的位置。'),
                ('准备交给剪辑软件或备份', '补位置时选择「保存副本」。检查保存结果中的文件坐标及播放状态，先别删原件。实况照片仍另存副本，已编辑视频和只读项目请选择副本。'),
                ('视频从码头拍到船上', '一个项目只补一个代表地点，不会生成整段运动轨迹。拍摄途中移动过，尤其要检查参考照是不是在起拍地点拍的。')
            ],
            'tip': '支持常见 H.264、HEVC 编码的 MP4、MOV、M4V，能否处理取决于具体文件。演示使用测试 JPG 和 MOV，未对每一种相机机型作兼容承诺。撤销不会返还已用额度。',
            'action': '先检查视频里的 GPS',
            'practice': ('../photo-to-video/', '用无人样片跟做'),
            'sources': [('https://support.apple.com/zh-cn/guide/iphone/iph0edb9c18f/ios','Apple · 调整拍摄地点')],
            'caption': '30 秒演示 · iOS 模拟器。时间和位置为示例，含 AI 生成的无人风景。',
            'videoTitle': '用地图选点给 JPG 和 MOV 补位置，再撤销本次更新',
        },
        'en': {
            'topic': 'Camera videos',
            'title': 'Add a location to a camera video on iPhone without a duplicate',
            'description': 'After importing a camera video to iPhone, check the original MOV or MP4. Update the location in Photos for a map pin, or save a copy when another app needs GPS.',
            'heading': 'Try it with one short clip',
            'steps': [
                ('Check the camera original', 'If a DJI Pocket, action camera or mirrorless clip is missing from your map, pick one original from the card or a backup. If only the edited video lost its coordinates, check the export first.'),
                ('Use the clues you have', 'One known stop? Select the items in Apple Photos and use Adjust Location. For multiple stops, choose the untagged items in PinShot and match a timed GPX or geotagged photos taken nearby in time. If you have neither, choose Pick on map for a place you remember.'),
                ('Choose how to save', 'On the review screen in PinShot 1.6.0 or later, switch from Save copies to Update in Photos. Check your selection and copy count, confirm, then swipe up on the same item in Photos to check its map.')
            ],
            'decision': 'When do you still need a copy?',
            'cases': [
                ('Keep an item in its original albums', 'For eligible, editable photos and videos missing a location, update the library only. The original file gets no new GPS. Undo is available on this device for verified locations that have not changed.'),
                ('Send a file to an editor or backup', 'Choose Save copies when tagging. Verify the file coordinates and playback before considering cleanup. Live Photos are copied. For edited videos and read-only items, choose copies too.'),
                ('The clip starts on a pier and ends on a boat', 'One location represents the clip. It does not create a GPS track. If you moved while filming, check that your reference photo shows the starting point.')
            ],
            'tip': 'Common H.264 and HEVC footage in MP4, MOV and M4V is supported, depending on the file. The example uses a test JPG and MOV. Check your camera’s files individually. Undo does not restore used allowance.',
            'action': 'Check a video for GPS',
            'practice': ('../photo-to-video/', 'Practice with the sample files'),
            'sources': [('https://support.apple.com/guide/iphone/iph0edb9c18f/ios','Apple · Adjust Location')],
            'caption': '30 seconds · iOS Simulator. Sample times and locations, with AI-generated scenery.',
            'videoTitle': 'Pick a place for a JPG and MOV, then undo the update',
        },
    },
    CLOCK: {
        'zh-Hans': {
            'topic':'GPX 校时',
            'title':'GPX 轨迹没错，为什么照片定位偏了？',
            'description':'匹配成功只说明在这个时刻找到了点。先检查拍摄时区、相机时钟和轨迹中断，再决定是否要对整批照片应用同一时差。',
            'heading':'用一个已知地点检查时间',
            'steps': [
                ('确认 GPX 有时间点','使用实际记录的行程，打开导入预览，确认日期、起止时间和行程方向。只有规划路线、没有点位时间戳的 GPX 无法按拍摄时刻定位。'),
                ('先排查时区，再校相机','如果刚好偏了几小时，先查拍摄地当天的时区和夏令时。不要在照片已有时区时再补一次。若相机快了两分钟，照片记作 12:02，实际按 12:00 找点。'),
                ('选一张确定地点的照片做对照','找起点、转弯处或地标附近的照片。若相机和手机同一瞬间各拍了一张，在「更多操作」选「双图校时」，检查修正前后的匹配数和地点。两张照片只在同一地点拍还不够。')
            ],
            'decision':'校时之后仍然偏，接着查什么？',
            'cases': [
                ('只有一段路偏了','先看这一段有没有暂停、断点或明显漂移。不要为了修中间几张，把整趟行程统一平移。记得确切地点时，可以单独选点。'),
                ('一台相机对，另一台不对','把不同机身的素材分开处理。同一型号的两台机器也可能走时不同。先按来源选一批，再抽查首尾。'),
                ('轨迹来回经过同一处','在往返两段各找一个时间明确的地标。若只看一个重合的点，很难确认到底是去程还是回程。')
            ],
            'tip':'双图校时只校正匹配时使用的时间，不改原始拍摄时间。没有同时拍摄的两张照片时，可以用相机拍过的准确钟表画面核对时差，或改用手动选点。',
            'action':'用 GPX 和样片练习',
            'practice':('../guide/#pair','双图校时操作说明'),
            'sources':[],
            'visual':['相机快了两分钟','相机记录','12:02','实际拍摄','12:00','按 12:00 查轨迹'],
        },
        'en': {
            'topic':'GPX time offset',
            'title':'Why are my geotagged photos in the wrong place on a GPX track?',
            'description':'A match only means there was a point for that time. Check the capture time zone, camera clock and gaps in the track before adjusting a whole batch.',
            'heading':'Use one known spot to check the clock',
            'steps': [
                ('Check that the GPX has timestamps','Choose the recorded outing. In the import preview check the date, start and end times and direction. A planned route with no point timestamps cannot locate a photo by capture time.'),
                ('Check the time zone before correcting the clock','If the error is in whole hours, check the local time zone and daylight saving on the day of the trip. Avoid applying a time zone twice. If the camera was two minutes fast and recorded 12:02, look up the point at 12:00.'),
                ('Check a photo taken at a known place','Use a landmark or bend in the trail. If your camera and phone each took a photo at the same instant, open More actions and choose Pair photos. Compare the match count and locations. The same place alone is not enough.')
            ],
            'decision':'What if the location still looks wrong?',
            'cases': [
                ('Only part of the trip is wrong','Look for pauses, gaps or drift in that part of the track. Avoid shifting a whole day to fix a few frames. Pick a point manually if you know it.'),
                ('Only one camera is off','Separate the two cameras, even if they are the same model. Check a photo at each end of the batch after applying an offset.'),
                ('The track crosses itself','Check one landmark on the outward leg and a different one on the return. A single point where the route overlaps cannot tell you which pass it was.')
            ],
            'tip':'Pair photos changes the time used for matching and leaves the original capture time intact. No pair? A camera photo of an accurate clock can also help you check the offset. Otherwise, pick the spot manually.',
            'action':'Practice with a GPX and photo',
            'practice':('../guide/#pair','How to pair photos'),
            'sources':[],
            'visual':['Camera two minutes fast','Camera clock','12:02','Capture time','12:00','Match at 12:00'],
        }
    },
    LIMIT: {
        'zh-Hans': {
            'topic': 'iPhone 智能导入',
            'title': '相机里有 30 张照片，只给 6 张补 GPS，需要买 Pro 吗？',
            'description': '如果本月还剩至少 6 项免费额度，保存到 iPhone「照片」就不用买 Pro。影像轨迹 PinShot 每月可免费补定位 20 项。预览整张卡不扣额度，成功保存几项就用几项。',
            'heading': '怎样只导入想要的 6 张？',
            'steps': [
                ('先看拍摄时间和地点', '在 PinShot 点「从存储卡或文件导入」，选择存储卡或文件夹。自动匹配优先用带时间戳的轨迹。没录轨迹时，可参考已授权图库里拍摄时间前后 30 分钟内带位置的照片。记得确切地点也可以用「地图选点」。'),
                ('按拍摄日分组，核对勾选项', '假设当天勾了 7 张。打开地图，发现拍最后一张时已换了地方，就取消勾选。回到确认页，检查组内只勾了想要的 6 张。切换列表筛选条件可能会隐藏已勾选的项目。'),
                ('确认副本数量再保存', '核对保存位置是「照片」，按钮显示「导入 6 份副本」。如有空间预估，先确认容量够用。保存后打开一份新副本，上滑核对时间和地图。卡上原片会保留。')
            ],
            'decision': '什么时候需要 Pro？',
            'cases': [
                ('本月只剩 4 项', '可以先处理 4 张，在地图上打开「仅看本次」核对是哪几张。另 2 张可等下月再处理。需要现在全部补完，Pro 可不限量添加位置。'),
                ('同一张卡再导一次', '沿用同一设备和保存目标，保留导入记录。已核验并标为「此前已保存」的项目会跳过，不会再次扣额度。遇到疑似重复的文件，先看画面和拍摄时间。'),
                ('要在 Mac 另存文件夹', '保存到苹果「照片」可以用免费额度。若想把带 GPS 的副本直接存到 Mac 上指定的文件夹，即使只处理 1 张，也需要 Pro。')
            ],
            'tip': '第一次可以只勾 1 张，核对无误再继续。确实需要 Pro 时，可按使用频率选月卡或年卡，两者都会自动续订。也可一次买断，无需续订。价格以当地 App Store 为准。',
            'action': '先查一张原片有没有 GPS',
            'practice': ('../sd-card-import/', '看同一张卡再次导入的演示'),
            'sources': [],
            'visual': ['示例 · 本月 20 项都还没用', '存储卡上', '30 张照片', '成功补定位', '6 张照片', '本月还可免费补定位 14 项'],
        },
        'en': {
            'topic': 'Smart Import on iPhone',
            'title': 'Can I geotag 6 of 30 camera photos for free on iPhone?',
            'description': 'Yes, if you have 6 free geotags left and save to Apple Photos. Preview the whole SD card for free. Only successful saves count toward PinShot’s 20 free geotags a month.',
            'heading': 'How to import just the 6 shots you want',
            'steps': [
                ('Check the camera clock and the map', 'In PinShot, choose “Import from a card or files” and select your card or folder. Automatic matching uses a timestamped track first. No track? PinShot can check accessible photos taken up to 30 minutes before or after each shot for a location. If you know the spot, try “Pick on map”.'),
                ('Group by capture date and check the selection', 'Say you checked 7 shots from one day. On the map, you notice you’d already moved when you took the last one. Deselect it, then confirm only the 6 you want are checked in that group. A list filter can hide checked items without deselecting them.'),
                ('Confirm the copy count before saving', 'Check that the destination is Photos and the button says “Import copies (6)”. Check the storage estimate if shown. The originals stay on the card. After saving, open one new copy in Photos and swipe up to check the time and map.')
            ],
            'decision': 'When do I need PinShot Pro?',
            'cases': [
                ('Only 4 free geotags left', 'Use “This batch only” on the map to review which 4 will be saved. You can finish the other 2 next month. If you need all 6 today, Pro includes unlimited geotagging.'),
                ('Importing from the same card again', 'Keep your import history and use the same device and destination. Verified items marked “Previously saved” are skipped and use no further allowance. Check the image and capture time if you see a possible duplicate.'),
                ('Saving to a folder on Mac', 'You can use your free allowance when saving to Apple Photos. Saving geotagged copies directly to a folder you choose on Mac requires Pro, even for a single photo.')
            ],
            'tip': 'Try one photo first and check its location. If you need Pro, monthly and yearly subscriptions renew automatically. The lifetime option is a one-time purchase. Check your local App Store for prices.',
            'action': 'Check one original for GPS',
            'practice': ('../sd-card-import/', 'Watch a second import from the same card'),
            'sources': [],
            'visual': ['Example with all 20 free geotags available', 'On the card', '30 photos', 'Geotagged', '6 photos', '14 free geotags left this month'],
        }
    }
}


def visual(route, lang, root, icon, store):
    a = ARTICLES[route][lang]
    if route == PAIR:
        return video_example.panel(lang, root)
    if route == VIDEO:
        file = root + video_path(route, lang)
        return f'''<figure class="gps-film">
<video controls playsinline preload="none" aria-label="{escape(a['videoTitle'])}" poster="{file}.jpg" src="{file}.mp4">
<track default kind="captions" srclang="{lang}" label="{'简体中文' if lang=='zh-Hans' else 'English'}" src="{file}.vtt">
</video><figcaption>{escape(a['caption'])} <a href="{file}.mp4">{'打开视频' if lang=='zh-Hans' else 'Open video'}</a></figcaption>{transcript(route, lang)}</figure>'''
    title, left, one, right, two, note = map(escape, a['visual'])
    tool = allowance_box(lang, store) if route == LIMIT else ''
    return f'''{tool}<figure class="gps-comparison">
<figcaption>{title}</figcaption>
<div class="gps-compare-parts">
<div>{icon('image',26)}<span>{left}</span><strong>{one}</strong></div>
<div>{icon('pin',26)}<span>{right}</span><strong>{two}</strong></div>
</div><p>{note}</p></figure>'''


def allowance_box(lang, store):
    zh = lang == 'zh-Hans'
    messages = {
      'invalid': '请输入正整数，剩余额度为 0 至 20 的整数。' if zh else 'Enter a positive whole number of items and a balance from 0 to 20.',
      'folder': '直接保存到 Mac 文件夹需要 Pro。切换到「照片」可查看免费额度够不够。' if zh else 'Saving to a Mac folder requires Pro. Select Apple Photos to check your free allowance.',
      'enough': '免费额度够用。全部保存成功后，本月还剩 {remain} 项。' if zh else 'This batch fits. You’ll have {remain} free geotags left this month.',
      'limited': '本月还能免费保存 {free} 项。其余 {remain} 项可从下月起分批处理，或用 Pro 一次完成。' if zh else 'You can save {free} for free now. Spread the other {remain} over future months or finish the batch with Pro.',
      'empty': '本月免费额度已用完。可等下月恢复 20 项，或用 Pro 现在处理。' if zh else 'You have no free saves left this month. Wait for 20 more next month or use Pro now.'
    }
    data = escape(json.dumps(messages, ensure_ascii=False), quote=True)
    return f'''<section class="allowance-box" data-allowance="{data}" aria-labelledby="check-balance" hidden>
<h2 id="check-balance">{'算算这次够不够用' if zh else 'Will this batch fit?'}</h2>
<div class="allowance-numbers">
<label>{'需要补定位的项目' if zh else 'Items to geotag'}<input data-selected type="number" inputmode="numeric" min="1" step="1" value="6" required></label>
<label>{'本月剩余额度' if zh else 'Free saves left'}<input data-left type="number" inputmode="numeric" min="0" max="20" step="1" value="20" required></label>
</div>
<fieldset><legend>{'保存到' if zh else 'Save to'}</legend>
<label><input type="radio" name="destination" value="photos" checked>{'苹果「照片」' if zh else 'Apple Photos'}</label>
<label><input type="radio" name="destination" value="folder">{'Mac 文件夹' if zh else 'Mac folder'}</label>
</fieldset>
<div class="allowance-result"><output aria-live="polite"></output><progress aria-hidden="true" max="20" value="6"></progress></div>
<small>{'只算本次选中的新项目。默认值是示例，不读取账号或相册。' if zh else 'Count only the new items selected. These example values are editable. No account or photo access.'}</small>
<div class="gps-links" data-next hidden>
<a class="button" href="{escape(store)}" rel="noopener noreferrer" target="_blank">{escape(SITE[lang]['store'])} ↗</a>
<a data-enough href="../guide/#files">{'看文件导入步骤' if zh else 'See how to import'} →</a>
<a data-limited href="../#pro">{'比较免费版和 Pro' if zh else 'Compare free and Pro'} →</a>
<a data-folder href="../mac-camera-gps/">{'看 Mac 文件夹实测' if zh else 'See a Mac folder example'} →</a>
</div>
</section>'''
