"""Independent search guides. Keep the first answer useful without the app."""
from html import escape
from search_assets import transcript, video_path

EXPORT = 'apple-photos-export-gps/'
VIDEO = 'video-gps-iphone/'
CLOCK = 'gpx-time-offset/'
ROUTES = (EXPORT, VIDEO, CLOCK)
LANGUAGES = ('en', 'zh-Hans')
ARTICLES = {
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
    }
}


def visual(route, lang, root, icon):
    a = ARTICLES[route][lang]
    if route == VIDEO:
        file = root + video_path(route, lang)
        return f'''<figure class="gps-film">
<video controls playsinline preload="none" aria-label="{escape(a['videoTitle'])}" poster="{file}.jpg" src="{file}.mp4">
<track default kind="captions" srclang="{lang}" label="{'简体中文' if lang=='zh-Hans' else 'English'}" src="{file}.vtt">
</video><figcaption>{escape(a['caption'])} <a href="{file}.mp4">{'打开视频' if lang=='zh-Hans' else 'Open video'}</a></figcaption>{transcript(route, lang)}</figure>'''
    title, left, one, right, two, note = map(escape, a['visual'])
    return f'''<figure class="gps-comparison">
<figcaption>{title}</figcaption>
<div class="gps-compare-parts">
<div>{icon('image',26)}<span>{left}</span><strong>{one}</strong></div>
<div>{icon('pin',26)}<span>{right}</span><strong>{two}</strong></div>
</div><p>{note}</p></figure>'''
