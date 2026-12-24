"""Standalone practice pages with the same App Store destinations as the in-app guides."""
from html import escape
from gps_guides import VIDEO, CLOCK, ARTICLES
from first_location import campaign_page

ROUTES = {'photo-to-video/': 'travel', 'camera-gpx/': 'camera'}
LANGUAGES = ('en', 'zh-Hans')
LESSONS = {
    ('travel', 'zh-Hans'): {
        'title': '没录轨迹，怎么给相机照片和视频补定位？',
        'description': '用同一地点拍的手机照片，给相机 JPG 和 MP4 补上拍摄地点。在 iPhone、iPad 或 Mac 上预览地点，再把带定位的副本存回「照片」。',
        'alt': '示例中的湖面、山峰和松树',
        'caption': 'AI 生成的无人湖景 · 拍摄时间与坐标为演示数据',
        'download': '下载练习包 · 2 张 JPG 和 1 段 MP4',
        'prep': '在 iPhone 的「文件」里轻点 ZIP 解压，选中三个文件，分享并存到「照片」。如果系统没有同时保存照片和视频的选项，请分两次存。Mac 可将三个文件拖入「照片」。确保 PinShot 可以读取这三项。',
        'steps': [
            ('留一张有地点的照片', '确保相机时间偏移为零，再确认 Phone-00.jpg 的信息页有地图。它是参考图，留在图库就好。打开 PinShot 的「标记」，选择 Peak-02.jpg 和 Lake-04.mp4。'),
            ('对照两处时间差', '在「确认位置」检查参考照片。两项应分别相差 2 分钟和 4 分钟。若图库里另有同一时段的轨迹，可改选「只用已有位置的照片」。'),
            ('保存后检查地图', '核对演示坐标 46.6945° N、12.0854° E。确认后另存副本，在「照片」中打开视频副本，向上轻扫查看地图，再播放一遍。原件会保留。')],
        'help': '找不到参考照片？',
        'answer': '检查相册权限、相机时钟和时区。PinShot 会在拍摄时间前后各 30 分钟内查找有位置的照片，取时间最近的一张。中途换了地点，请取消勾选。视频只会得到一个位置。练习完可在「照片」中移除演示文件和副本，避免它们参与其他匹配。',
        'return': '下次到新机位，用允许相机定位的手机先拍一张。回家后先试一段视频，再按拍摄地点分批处理。',
        'other': '手表里有 GPX？用轨迹匹配相机照片'},
    ('travel', 'en'): {
        'title': 'Add GPS to camera photos and videos without a track',
        'description': 'One phone photo from the same spot can help you locate a JPEG and an MP4. Try it in Apple Photos on iPhone, iPad or Mac, then save new copies with PinShot.',
        'alt': 'A mountain reflected in a lake behind a row of pines',
        'caption': 'AI-generated sample landscape with illustrative dates and coordinates',
        'download': 'Get the practice files · 2 JPEGs and 1 MP4',
        'prep': 'Tap the ZIP in Files to unzip it. Share all three files to Photos. Save the photos and video separately if needed. On Mac, drag the files into Photos. Allow PinShot to read all three.',
        'steps': [
            ('Leave the phone shot in Photos', 'Use a zero camera clock offset. Check that Phone-00.jpg shows a map in its info panel. In PinShot, go to Tag and select only Peak-02.jpg and Lake-04.mp4. PinShot looks for the reference automatically.'),
            ('Check the time gaps', 'Open the suggested reference. Expect gaps of 2 and 4 minutes. If you have a GPS track from the same time, choose the option to use only photos with locations.'),
            ('Check the saved video', 'Look for the sample coordinates 46.6945° N, 12.0854° E. Confirm, then open the new video in Photos, check its map in Info and play it back. The originals stay in your library.')],
        'help': 'No reference found?',
        'answer': 'Check photo access, camera time and time zone. PinShot looks for the nearest geotagged photo within 30 minutes on either side. Skip the suggestion if you moved. The clip gets a single location. Remove the sample files and copies after practice to keep them out of future matches.',
        'return': 'Next trip, take a phone photo with location enabled at each new stop. Check one clip first, then work through the rest by location.',
        'other': 'Have a GPX file? Match camera photos to a route'},
    ('camera', 'zh-Hans'): {
        'title': '怎么用手表的 GPX 轨迹给相机照片批量补定位？',
        'description': '把带时间的 GPX 导入 PinShot，先用一张 JPG 核对位置，再处理同一趟徒步的照片。可以用 iPhone、iPad 或 Mac 跟做。',
        'alt': 'PinShot 的 GPX 导入预览示例',
        'caption': '虚构的 GPX 和配套 JPG · 仅用于练习',
        'download': '下载练习包 · JPG 和 GPX',
        'prep': '在「文件」中解压 ZIP，把 pinshot-demo.jpg 存到「照片」。保留 pinshot-demo.gpx 供导入。如果此前设置过相机时间偏移，记下原值，练习时暂设为零，结束后恢复。',
        'steps': [
            ('导入带时间的路线', '从 PinShot 的「设置」或「标记」导入 pinshot-demo.gpx。确认轨迹时间覆盖 2026 年 11 月 1 日 02:01 UTC，设备可能显示本地时间。'),
            ('先用一张照片核对', '切到「标记」，选择示例 JPG，来源选「只用行程记录」。建议地点应在 35.6590° N、139.74615° E 附近。'),
            ('确认副本，再处理整批', '核对后保存，在「照片」中查看副本的地图。练习结束后，从存储管理中移除示例轨迹。处理真实行程时，导入自己的 GPX，抽查起点、中途和终点，再勾选位置准确的项目。')],
        'help': '有轨迹，为什么照片还匹配不上？',
        'answer': '检查 GPX 的轨迹点是否带时间、拍摄时段是否存在长缺口、相机时钟与时区是否正确。先用确定地点的一张照片检查偏移，路线上缺少记录的区间请单独复核。',
        'return': '下次出发前给相机对时，途中在每个停留点用手机留一张定位照，轨迹中断时还能用来核对。',
        'other': '没录轨迹？用手机照片给 JPG 和视频补定位'},
    ('camera', 'en'): {
        'title': 'Batch geotag camera photos with a GPX track',
        'description': 'Use a timed GPX file from a watch or GPS recorder. Check one JPEG in PinShot on iPhone, iPad or Mac before tagging the rest of the hike.',
        'alt': 'An example GPX import preview in PinShot',
        'caption': 'Fictional route and matching JPEG for practice',
        'download': 'Get the practice files · JPEG and GPX',
        'prep': 'Unzip the sample in Files. Save pinshot-demo.jpg to Photos and keep pinshot-demo.gpx handy. Note any existing camera time offset, set it to zero for practice and restore it afterwards.',
        'steps': [
            ('Import the timed route', 'Import pinshot-demo.gpx in Settings or Tag. The route should cover November 1, 2026 at 02:01 UTC. Your device may show the local time.'),
            ('Check one photo', 'In Tag, choose the sample JPEG and use recorded routes only. Expect a point near 35.6590° N, 139.74615° E.'),
            ('Verify the copy before a batch', 'Save the copy and open its map in Photos. Remove the sample route in Storage Management. For a real hike, import your own GPX and check shots near the start, middle and end before saving the matches.')],
        'help': 'Why did my GPX skip a photo?',
        'answer': 'Check that the track points have timestamps, look for gaps around the shot and verify the camera clock and time zone. Use a known landmark to check the offset first.',
        'return': 'Before your next trip, sync the camera clock and take a geotagged phone photo at each stop. You can use it to check gaps in the route.',
        'other': 'No GPX? Use one phone photo to locate a JPEG and a video'}
}


def lesson_links(locale):
    if locale not in LANGUAGES:
        return ''
    titles = ('照片和视频补定位练习', 'GPX 批量定位练习') if locale == 'zh-Hans' else ('Practice with a photo and video', 'Practice with a GPX track')
    return ' · '.join(f'<a class="text-link" href="{route}">{title}</a>' for route, title in zip(ROUTES, titles))


def content(locale, route, root, campaign):
    audience = ROUTES[route]
    zh = locale == 'zh-Hans'
    travel = audience == 'travel'
    help_route = VIDEO if travel else CLOCK
    c = LESSONS[audience, locale]
    store = escape(campaign_page(campaign, audience), quote=True)
    sample = 'pinshot-lake.zip' if travel else 'pinshot-demo.zip'
    image = 'travel-lake.jpg' if travel else 'gpx-import-demo.jpg'
    action = '在 App Store 下载' if zh else 'Download on the App Store'
    allowance = '每月免费 20 项，保存练习副本会使用额度。' if zh else '20 free items per month. Sample saves count toward the limit.'
    prep = '准备好练习文件' if zh else 'Set up the sample'
    again = '带上自己的素材' if zh else 'Try your own files'
    quota = ('每月可免费为 20 项影像添加位置。成功保存练习副本也会使用额度。需要处理更多时，可在 App 内选择 Pro 月卡、年卡或永久买断。' if zh else
             'You can tag 20 items free each month. Successfully saved practice copies count toward this limit. For larger batches, PinShot Pro offers monthly, yearly and lifetime options.')
    other = next(item for item in ROUTES if item != route)
    steps = ''.join(f'<li><h3>{title}</h3><p>{copy}</p></li>' for title, copy in c['steps'])
    return f'''<main id="main" class="lesson wrap">
      <section class="lesson-intro">
        <div><h1>{c['title']}</h1><p>{c['description']}</p>
        <a class="button" href="{store}">{action}</a>
        <a class="text-link lesson-download" href="{root}samples/{sample}" download>{c['download']}</a><small>{allowance}</small></div>
        <figure><img src="{root}assets/images/{image}" alt="{c['alt']}"><figcaption>{c['caption']}</figcaption></figure>
      </section>
      <article><h2>{prep}</h2><p>{c['prep']}</p><ol>{steps}</ol>
        <details><summary>{c['help']}</summary><p>{c['answer']}</p></details>
        <h2>{again}</h2><p>{c['return']}</p><p>{quota}</p>
        <p><a class="text-link" href="../{help_route}">{escape(ARTICLES[help_route][locale]['title'])} →</a></p>
        <a class="button dark" href="{store}">{action}</a>
        <a class="text-link lesson-download" href="../{other}">{c['other']} →</a>
      </article></main>'''
