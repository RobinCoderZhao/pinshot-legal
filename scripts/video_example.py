"""A reproducible check with the same synthetic H.264 stream in two MP4s."""
import json
from html import escape

ROUTE = 'check-video-gps/'
COPY = {
 'zh-Hans': {
  'topic': '视频定位实测 · iPhone / Mac',
  'title': '发视频前，怎么知道 MP4 或 MOV 里有没有 GPS？',
  'description': '检查准备发出去的那份文件。两段画面完全一样的 MP4，可能只有一份带坐标。用 PinShot 的免费网页工具在浏览器里检查，无需上传或登录。',
  'action': '检查我的文件', 'practice': ('../apple-photos-export-gps/', '相册有地点，文件里为什么没有？'),
  'heading':'用两段样片自己试一次',
  'steps':[
   ('先看画面，再读文件','A 和 B 都是 4 秒的无人湖景，视频流完全相同。两份文件的元数据不同，A 写入了模拟坐标。点「复查两段样片」，或下载后分别在检查工具打开。'),
   ('核对你准备分享的副本','在 iPhone 上，尽量先把准备发给对方的版本存到「文件」，再选这份文件。比较导出前后两个版本，别只看「照片」里的地图。'),
   ('根据用途决定下一步','想保留拍摄地，先对照地图检查位置是否正确。想避免泄露位置，检查分享时是否包含位置信息，再复查实际发出的文件。')
  ],
  'decision':'这次检查能说明什么？',
  'cases':[
   ('检出坐标','在受支持的字段中读到了 GPS 坐标。网页不展示经纬度，坐标准确性仍需核对。'),
   ('未检出常见坐标','只代表没在已检查的字段中找到。其他元数据、地标和声音仍可能暴露地点。'),
   ('无法确认','部分编码、封装或损坏的文件无法解析。保留原件，换一份可读取的导出版本核对。')
  ],
  'tip':'只想检查文件，这个网页就够了。要补地点时，在影像轨迹里选一段视频，按带时间的轨迹或同一地点的手机照片匹配，也可以在地图上选点。想让其他软件读取位置，先保存一份带 GPS 的副本再核验。',
  'sources':[]
 },
 'en': {
  'topic': 'Video location test · iPhone / Mac',
  'title': 'Does my MP4 or MOV still contain GPS data?',
  'description': 'Check the exact file you plan to share. Two MP4s can look identical and only one can have a GPS tag. The free PinShot checker reads files in your browser without an upload or sign-in.',
  'action': 'Check my file', 'practice': ('../apple-photos-export-gps/','Why Photos and the file can disagree'),
  'heading':'Try it with two real files',
  'steps':[
   ('Compare the files','Both clips contain the same four seconds of synthetic lake footage. Their metadata differs. A contains sample coordinates. Run the check here or download the files and check each one separately.'),
   ('Check the copy you will send','On iPhone, save the exported version to Files if possible. Inspect that file and compare it with the original. A pin in Apple Photos can be stored separately.'),
   ('Decide what to share','To keep the location, check the pin against a known landmark. If you prefer to leave it out, review the location options when sharing and check the resulting file again.')
  ],
  'decision':'How to read the results',
  'cases':[
   ('Coordinates found','The checker found coordinates in a supported field. It does not display the exact location or verify that the coordinates are accurate.'),
   ('No common GPS tag found','The checker found no coordinates in the fields it reads. Other metadata, landmarks and audio may still reveal a place.'),
   ('Could not confirm','Some containers or damaged files cannot be read. Keep the original and try another export before drawing a conclusion.')
  ],
  'tip':'Checking files is free on the web. To add a place, start with one video in PinShot. Match a timed track, use a phone photo from the same stop or pick a point on the map. If another app needs GPS, save a copy and verify the exported file.',
  'sources':[]
 }
}


def panel(lang,root):
    zh = lang == 'zh-Hans'
    labels = dict(present='检出坐标' if zh else 'GPS found',
                  absent='未检出常见坐标' if zh else 'No common GPS tag',
                  unknown='无法确认' if zh else 'Unknown',
                  error='未能完成复查，请检查网络或下载后单独检查。' if zh else 'Check incomplete. Try again or download each clip to check it separately.',
                  busy='正在读取两段公开样片…' if zh else 'Checking the two public samples…')
    tags = escape(json.dumps(labels,ensure_ascii=False),quote=True)
    rows = ''.join(f'<div><a href="{root}samples/lake-{k}.mp4" download="lake-{k}.mp4" aria-label="{"下载样片" if zh else "Download sample"} {k}">↓ lake-{k}.mp4</a><strong>{labels[v]}</strong></div>' for k,v in [('A','present'),('B','absent')])
    return f'''<figure class="file-pair" data-pair="{tags}">
<img src="{root}assets/images/travel-lake.jpg" alt="{'AI 生成的无人湖景示意图' if zh else 'Illustration of an AI-generated lake scene'}" width="1536" height="1024">
<figcaption>{'iPhone 15 Pro Max · 实测结果' if zh else 'iPhone 15 Pro Max · Test results'}</figcaption>
{rows}
<button class="button dark" hidden type="button">{'复查两段样片' if zh else 'Check both samples'} · 6.5 MB</button>
<p role="status" aria-live="polite"></p>
<small>{'2026 年 12 月 28 日在真机 WebKit 中测试。使用 AI 生成的无人风景和模拟坐标，点复查只下载本站样片。' if zh else 'Tested on device in WebKit on Dec 28, 2026. AI-generated scenery and simulated GPS. The button downloads only these two samples.'}</small></figure>'''
