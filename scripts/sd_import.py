"""A localized workflow for repeat imports. Video is served by our Pages site."""
from html import escape
from search_assets import transcript, video_path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROUTE = "sd-card-import/"
COPY = {
    "en": {
        "title": "How do I import only new SD card photos on iPhone?",
        "description": "Pick the same card or folder in PinShot. Review which files are already saved, confirm the new shots and keep the originals on your card.",
        "label": "Smart Import on iPhone",
        "intro": "Three photos were already saved. We added a fourth to the folder. On the next import, PinShot checked just that new shot.",
        "caption": "16 seconds · iOS Simulator · A folder stood in for the card. The example uses a simulated GPS track and an AI-generated lake scene.",
        "start": "Try one new photo",
        "steps": [
            ("Open the same source", "Connect a compatible card reader or use a folder in Files. Choose “Import from a card or files” in PinShot. Allow access to Photos if you want to save copies there."),
            ("Check the import history", "Use the same device and destination, with your previous PinShot import history intact. In our test the review screen showed four files, three saved, one matched. A possible duplicate in Photos is left unchecked for review. A similar name alone does not prove it is the same file."),
            ("Save a copy and check the map", "Check the time and suggested place on the new shot. Leave only that shot selected. Confirm the import, then open the new copy in Photos and swipe up. You can also open the journey map from your results.")
        ],
        "faq": [
            ("No GPS log?", "A geotagged photo taken at the same stop can help. In automatic mode a matching track takes priority. Without one, PinShot can check accessible photos within 30 minutes on either side. Review the estimate, especially if you were moving."),
            ("What if I paused halfway?", "Use Resume import and reopen the same source. Confirm any changed files. A draft expires 30 days after its last update. Clearing completed import history may let old files be imported again."),
            ("Why did the demo show three unfinished items?", "Version 1.5.0 counted three earlier saves as unfinished. All four copies were in Photos. Version 1.5.1 lists earlier saves separately, so you can see what you just added and whether anything still needs attention."),
            ("Which files can I use?", "JPEG, HEIC/HEIF, PNG, TIFF, DNG and common MP4, MOV or M4V videos with H.264 or HEVC. Live Photos are supported in the Photos library. Convert proprietary camera RAW files to DNG first.")
        ],
        "plan": "You can add locations to 20 items per month for free. On Mac, Pro can save copies to a separate folder. Back up before using the separate tool that modifies files in place.",
        "store": "Get PinShot on the App Store",
        "more": "Use a phone photo as your location reference",
        "gpx": "Check a timestamped GPX track"
    },
    "zh-Hans": {
        "title": "iPhone 再次导入同一张相机卡，怎么只选新照片？",
        "description": "在影像轨迹 PinShot 里再次选择存储卡或文件夹，核对已保存的项目，只勾选新照片。确认后将副本存入「照片」，卡上原件保留。",
        "label": "用 iPhone 智能导入",
        "intro": "第一次导入 3 张，后来又拍了 1 张。再次选择同一个文件夹时，PinShot 认出了上次保存的 3 张，只勾选了新照片。",
        "caption": "16 秒 · iOS 模拟器实测 · 用同一文件夹模拟存储卡，位置来自模拟轨迹，含 AI 生成的无人湖景。",
        "start": "先用一张新照片试试",
        "steps": [
            ("选择同一来源", "连接兼容的读卡器，或在「文件」里准备一个文件夹。打开影像轨迹，点「从存储卡或文件导入」。如果要存入「照片」，请允许相应的图库访问。"),
            ("看清已保存和已匹配的数量", "沿用同一设备、保存目标，保留上次的导入历史。这次预览显示「全部 4、已保存 3、已匹配 1」。如果图库里有疑似重复项，默认不勾选。遇到同名文件，仍要核对拍摄时间和内容。"),
            ("保存一份副本，再核对地点", "检查新照片的拍摄时间与建议位置，只勾选这一张，确认导入。到「照片」打开新副本，向上轻扫查看地图。也可以从完成页打开旅程地图。")
        ],
        "faq": [
            ("没有录 GPS 轨迹怎么办？", "自动模式优先使用合适的轨迹。没有轨迹覆盖时，可以从已授权图库里找拍摄时间前后 30 分钟内带位置的照片作参考。时间相近也可能已经换了地方，保存前请看地图。"),
            ("导入中断了，要从头开始吗？", "点「继续上次导入」，重新打开同一来源，核对发生变化的文件。草稿自上次更新起保留 30 天。清除已完成的导入历史后，旧文件可能再次导入。"),
            ("演示里为什么有 3 张显示「未完成」？", "视频用的是 1.5.0，当时把上次存好的 3 张也算进了「未完成」。我们在相册核对过，4 份副本都在。1.5.1 已把之前保存和本次保存的数量分开显示，方便你看清还有哪些需要处理。"),
            ("照片和视频支持哪些格式？", "支持 JPG、HEIC/HEIF、PNG、TIFF、DNG 及常见 H.264 或 HEVC 编码的 MP4、MOV、M4V 视频。实况照片从系统图库选择。相机专有 RAW 请先转成 DNG。")
        ],
        "plan": "每月可免费为 20 项影像补定位。Mac 上的 Pro 用户还可另选文件夹存放副本。若使用单独的原地修改工具，请先备份。",
        "store": "在 App Store 下载影像轨迹",
        "more": "用同地点的手机照片补定位",
        "gpx": "用带时间的 GPX 匹配照片"
    }
}


def destination(store_url, locale):
    url = urlsplit(store_url)
    params = dict(parse_qsl(url.query))
    params['ct'] = 'card21-web-zh' if locale == 'zh-Hans' else 'card21-web-en'
    return urlunsplit(url._replace(query=urlencode(params)))


def render(locale, root, url):
    c = COPY[locale]
    zh = locale == 'zh-Hans'
    prefix = root + video_path(ROUTE, locale)
    steps = ''.join(f'<li><h3>{escape(k)}</h3><p>{escape(v)}</p></li>' for k,v in c['steps'])
    questions = ''.join(f'<details><summary>{escape(k)}</summary><p>{escape(v)}</p></details>' for k,v in c['faq'])
    target = escape(url, quote=True)
    store = f'<a class="button dark" href="{target}">{escape(c["store"])}</a>'
    return f'''<main id="main" class="wrap lesson">
    <section class="lesson-intro">
      <div><p class="eyebrow">PinShot 1.5.0</p><h1>{escape(c["title"])}</h1>
      <p>{escape(c["intro"])}</p>{store}</div>
      <figure><video controls playsinline preload="none" width="{1920 if zh else 1080}" height="{1080 if zh else 1920}"
        style="display:block;width:100%;height:auto;max-height:560px;border-radius:18px;background:#0b1724" poster="{prefix}.jpg" aria-label="{escape(c["label"])}">
        <source type="video/mp4" src="{prefix}.mp4">
        <track kind="captions" label="{'简体中文' if zh else 'English'}" srclang="{locale}" src="{prefix}.vtt">
      </video><figcaption>{escape(c["caption"])}</figcaption>{transcript(ROUTE, locale)}</figure>
    </section>
    <article><h2>{escape(c["start"])}</h2><ol>{steps}</ol>{questions}
    <p>{escape(c["plan"])}</p>{store}
    <p><a class="text-link" href="../photo-to-video/">{escape(c["more"])} →</a></p>
    <p><a class="text-link" href="../camera-gpx/">{escape(c["gpx"])} →</a></p>
    </article></main>'''
