# PinShot · Geotag photos and videos on iPhone, iPad and Mac

**Does your exported file still have GPS?** [Check a photo or video for free](https://robincoderzhao.github.io/pinshot-legal/gps-check/). Inspect JPEG, HEIC, MOV, MP4 or M4V files locally in your browser. No upload or sign-in is needed.

**从相册导出后，位置还在吗？** [免费检查照片或视频里的 GPS](https://robincoderzhao.github.io/pinshot-legal/zh/gps-check/)。文件留在浏览器中，无需上传或登录。

| English | 简体中文 |
| --- | --- |
| [PinShot for iPhone, iPad and Mac](https://robincoderzhao.github.io/pinshot-legal/) | [影像轨迹官网](https://robincoderzhao.github.io/pinshot-legal/zh/) |
| [Do these MP4s carry GPS? Run a side-by-side check](https://robincoderzhao.github.io/pinshot-legal/check-video-gps/) | [视频画面完全相同，哪份带坐标？](https://robincoderzhao.github.io/pinshot-legal/zh/check-video-gps/) |
| [How many photos can I geotag for free?](https://robincoderzhao.github.io/pinshot-legal/geotag-photos-free-limit/) | [只给几张照片补位置，需要买 Pro 吗？](https://robincoderzhao.github.io/pinshot-legal/zh/geotag-photos-free-limit/) |
| [Geotag JPEG copies on Mac without importing a card into Photos](https://robincoderzhao.github.io/pinshot-legal/mac-camera-gps/) | [在 Mac 上另存带定位的 JPEG，不必整卡导入图库](https://robincoderzhao.github.io/pinshot-legal/zh/mac-camera-gps/) |
| [Why GPS can disappear after export from Photos](https://robincoderzhao.github.io/pinshot-legal/apple-photos-export-gps/) | [相册有位置，导出后为什么没 GPS？](https://robincoderzhao.github.io/pinshot-legal/zh/apple-photos-export-gps/) |
| [Add a place to a video without a duplicate](https://robincoderzhao.github.io/pinshot-legal/video-gps-iphone/) | [给相机视频补位置，怎么避免多存一份？](https://robincoderzhao.github.io/pinshot-legal/zh/video-gps-iphone/) |
| [Fix a camera clock offset when matching a GPX track](https://robincoderzhao.github.io/pinshot-legal/gpx-time-offset/) | [GPX 轨迹对不上照片，怎么校准相机时间？](https://robincoderzhao.github.io/pinshot-legal/zh/gpx-time-offset/) |
| [Geotag camera shots without a GPS log](https://robincoderzhao.github.io/pinshot-legal/photo-to-video/) | [没录轨迹，怎么用手机照片给相机素材定位？](https://robincoderzhao.github.io/pinshot-legal/zh/photo-to-video/) |

[繁體中文](https://robincoderzhao.github.io/pinshot-legal/zh-hant/) · [日本語](https://robincoderzhao.github.io/pinshot-legal/ja/) · [Español](https://robincoderzhao.github.io/pinshot-legal/es/) · [Français](https://robincoderzhao.github.io/pinshot-legal/fr/)

## Website and legal pages

Static product pages and guides in English, Simplified Chinese, Traditional Chinese, Japanese, Spanish and French for GitHub Pages. No npm packages, database, external fonts, analytics SDK, or hosted backend are required.

## Pages

| Location | Content |
| --- | --- |
| `/` | English product homepage |
| `/zh/` | Simplified Chinese product homepage |
| `/guide/` | English getting-started guide |
| `/zh/guide/` | Simplified Chinese getting-started guide |
| `/zh-hant/`, `/ja/`, `/es/`, `/fr/` | Additional localized homepages |
| Each language path + `guide/` | Localized usage guide |
| Each language path + `photomap/` | Public postcard templates with simulated stops. See the [Universal Links deployment guide](deploy/photomap/README.md). |
| `/gpx-migration/`, `/zh/gpx-migration/` | Preserved English/Chinese GPX demos, videos and samples |
| `/gps-check/` + all five translated paths | Free file GPS check in the browser |
| `/apple-photos-export-gps/` and `/zh/apple-photos-export-gps/` | Why location in Photos can differ from exported GPS |
| `/video-gps-iphone/` and `/zh/video-gps-iphone/` | Add a place to a camera video on iPhone without a duplicate |
| `/gpx-time-offset/` and `/zh/gpx-time-offset/` | Diagnose a GPX clock or time zone mismatch |
| `/privacy/` | Six-language app privacy policy |
| `/privacy/terms.html` | Six-language terms |

Public URLs use the existing `https://robincoderzhao.github.io/pinshot-legal/` prefix. All navigation and asset paths work under that prefix. Legal URLs retain `?lang=` routing for all six locales. Home/guide navigation and `hreflang` links cover all six. The detailed GPX videos remain English/Chinese; other languages link to those editions explicitly from translated GPX instructions.

## Local preview

From this repository:

```sh
python3 scripts/preview.py
```

- English: <http://127.0.0.1:4173/pinshot-legal/>
- 中文: <http://127.0.0.1:4173/pinshot-legal/zh/>

The preview binds only to `127.0.0.1`, reproduces the GitHub Pages path prefix, and disables caching. Use `--port 4174` if the default port is occupied. Stop it with Control-C.

## Editing

- Six-language product copy: `scripts/site_copy.py`.
- HTML templates and rendering: `scripts/build_site.py`.
- Versioned app instruction snapshot: `scripts/app_guide_copy.json`. Refresh deliberately with `python3 scripts/sync_app_guide_copy.py --app-root /path/to/GPSImage`.
- Canonical legal HTML: the GPSImage repository’s `docs/privacy/`. Review those files and sync them byte-for-byte to `privacy/`; do not overwrite them with an older branch.
- Shared presentation: `assets/site.css`.
- Mobile navigation, accessible screenshot tabs and language switching: `assets/site.js`.
- Assets: `assets/images/`.

Regenerate the product pages, guides, tutorials and sitemap after changing copy.

```sh
python3 scripts/build_site.py
python3 scripts/validate_site.py
node --test scripts/test_*.mjs
python3 scripts/sync_app_guide_copy.py --app-root ../GPSImage --check
python3 ../GPSImage/scripts/render_legal_markdown.py --check --site-root .
```

The generated HTML is checked in and served directly. CSS and JavaScript URLs include content hashes so updated controls do not load stale cached assets. GitHub does not need to run Python or a build step. `.nojekyll` keeps the site as ordinary static files. The renderer never writes into `privacy/`; legal content continues to use the established product legal-document workflow.

Feature copy was checked against the app's current help, subscription feature gates, existing legal documents and App Store listing. The site describes recorded routes or reference-photo locations, preview and confirmation, version 1.3 GPX import, and the distinct save behavior of the normal Photos flow, existing-location tools and external-file tools. Regional prices are deferred to the App Store.

## GPS checker and troubleshooting pages

Run the reader tests with recent Node.js (22.7+). The site generator uses the Python standard library. Visitors need no packages.

- Edit checker text in `scripts/gps_copy.py` and articles in `scripts/gps_guides.py`. The shared HTML and links come from `scripts/gps_pages.py`. Other languages link to the localized checker or clock instructions when an article has no matching translation.
- `assets/gps-reader.js` checks EXIF GPS pairs in JPEG and common single-extent HEIC files, plus a subset of QuickTime metadata in MOV, MP4 and M4V. It seeks past media payloads in container files. Reads are bounded. Complex metadata, invalid input and budget limits can return an inconclusive result. It cannot certify that a file is safe to share.
- `assets/gps-check.js` reads up to 12 files. Only ordinal numbers, format labels and status appear. The example is labelled separately. No file content, names, coordinates or per-use telemetry are posted, saved by the page or appended to links. Scripts and styles are self-hosted and the checker has a restrictive CSP.
- Store links default to each page’s existing campaign, including gpscheck on the local checker and gpsguide on the troubleshooting pages. With JavaScript, explicit from=bilibili and from=youtube tags take precedence. A single utm_source=chatgpt.com without a from parameter sets the Apple campaign to chatgptweb. Anyone can share a tagged URL, so it cannot prove origin. It cannot measure direct taps from the ChatGPT app to the store. Only allowlisted labels pass between product pages. Links never include file data or arbitrary user parameters. No cookies, referrer inspection or tracking beacons are used.
- The allowance estimator covers new items selected in Smart Import. It has no account access. The video comparison page is separate from the file picker. An explicit click downloads two public fixtures to run the same reader locally. The local file checker still blocks all network connections using its connect-src policy.
- Both four-second MP4 files use the same H.264 video stream of our own AI-generated, unoccupied lake scene. A has example coordinates. B has no detected common GPS field. Other metadata, including creation time, differs. Both results were verified in an isolated iPhone 15 Pro Max WebKit test on 2026-12-28.
- The camera-video guides reuse the two localized PinShot 1.6.0 simulator films with nine captions each, reduced to 720p for the web. They use artificial capture data and unoccupied scenery including the previously disclosed AI lake. No third-party players or autoplay.
- The sitemap is generated under the existing site prefix. Each article links to the two real language versions in its alternate tags.

## Search visibility

Keep the Google site verification HTML file and the public IndexNow text file at the project root. Both are public proof of control for the PinShot directory. Neither belongs in the sitemap. Do not put private provider credentials here.

The stable [sitemap](https://robincoderzhao.github.io/pinshot-legal/sitemap.xml) contains canonical page URLs and local videos. Update the relevant content dates in scripts/build_site.py only after substantive edits. Video paths, original release dates, lengths and captions are maintained in scripts/search_assets.py and the local WebVTT files. The same build emits [a plain text sitemap](https://robincoderzhao.github.io/pinshot-legal/sitemap.txt) with one absolute URL per line. The validator checks both against the rendered pages. Keep the XML version for video metadata.

After a deployment, use the last published revision to preview changed public URLs. Send the batch once when ready.

    python3 scripts/submit_indexnow.py --since PREVIOUS_COMMIT
    python3 scripts/submit_indexnow.py --since PREVIOUS_COMMIT --send

The command checks the live ownership marker, sitemap and every selected HTML file against this checkout before contacting the shared IndexNow endpoint used by Bing and other participants. It accepts only URLs from this project's sitemap. Use --all only for first registration. A 202 response means key verification is pending. Confirm actual indexing and search traffic separately in the provider dashboards.

## Assets and provenance

- The app icon and existing localized recording/map screenshots come from the GPSImage project. The old route-only tagging screenshots remain as historical assets but are no longer used. The location panel now uses a six-language HTML flow illustration explicitly labelled as an illustration, not a screenshot. Other locales identify the English or Simplified Chinese screenshot edition.
- The existing screenshots come from the GPSImage project. Screenshots are reduced and JPEG-encoded for delivery without changing their depicted interfaces. Original screenshot files remain in the app repository.
- `assets/images/travel-lake.jpg` is an illustrative travel image created using the built-in image-generation tool on 2026-11-11. It is labeled as AI-generated on the product pages and is not presented as a customer photo or a geotagging result.
- The small route motif and interface icons are original inline SVG artwork, not an actual map or an app screenshot.

Image-generation prompt:

> Use case: photorealistic-natural. Asset type: landscape photograph for the hero of PinShot, a photography/travel GPS geotagging product website. Create a premium editorial travel photograph of a quiet alpine lake at dawn, pale jagged limestone mountain peaks in the distance, a winding lakeshore footpath with a few dark evergreen trees in the foreground, clear muted turquoise water, subtle warm sunlight on the rock faces. No people, no buildings, no device, no UI, no text, no logos, no watermark. Natural believable photographic detail, soft atmospheric depth, muted sage/teal and warm stone palette. Wide landscape framing about 3:2, visually strong mountain silhouette in upper center and open calm water in lower half. Refined travel magazine photography, not oversaturated HDR. This is an illustrative travel image, not a real user photo or an actual geotagging result. Save the generated image for inclusion in the local website project.

## PinShot 1.6.0 (build 65)

The six locales use instructions from GPSImage commit `631ef584c1a2ce756bab5e73b8a6cf0058e515a5`. Each guide covers map selection, pairing two photos for clock correction, diagnosing failed matches, choosing a save mode, verifying a result and undoing a change in Photos. The tutorials on saving copies still apply. The 1.6.0+ labels distinguish these options from the 1.5.x workflow during regional rollout.

The December 23, 2026 supplements cover map queries, local location checks and undo history, iCloud Photos, copy estimates and allowance use. The base effective date and the December 17 supplements are unchanged. For the published copy, compare both legal pages in each language against the canonical HTML, including the routes with the `?lang=` parameter.

## PinShot 1.5.0 (build 59)

The six homepages link to the import and journey sections of each guide. The instruction snapshot is from GPSImage commit `660687ebcb8427f7e2e97c3fa855eda2db732647`. It covers card and folder imports, model-specific time correction, map review, unfinished imports, journey sharing and local deletion controls. The separate Mac editing tools retain their backup warnings.

The privacy policy and terms include a supplement dated December 17, 2026 for people using the new features. The base policy date remains aligned with the installed app. Check both canonical files using the commands above. All existing policy addresses, campaign destinations and sample downloads are retained.

## Previous update (2026-12-04)

Canonical app legal source for this update: GPSImage commit `fdb7cb238d2a19b3af9deac55130b116eb08c8cf`.

The update branch starts at `origin/main` / `7b9ec07`, retaining GPX migration pages, videos, sample files and App Store campaign links. The unpublished background-location corrections from `4416566` are integrated into the newer legal clauses rather than copying the older legal files over them.

The US and China public App Store listings were checked: version 1.4.1 describes track-first/reference-photo matching and keeping originals on both platforms. The website avoids presenting the new in-development workspace layout as a released screenshot. Legal and app disclosures now distinguish original retention, Mac replacement, direct file writes, authorized reference-photo access, Apple map/iCloud services, barometer use and local record retention.

Validation for this update: 16 generated/retained pages and 728 local links/assets passed the site checker. All six homepage/guide locales were checked at 390 CSS pixels; all six homepages at 1280 CSS pixels. Privacy and terms language switching passed in all six languages, with no mobile horizontal overflow. The mobile menu, Escape behavior, feature tabs, GPX player and caption/transcript links were checked. Existing videos and samples are byte-identical to the baseline. Canonical legal HTML matches the app repository, its generated Markdown and the shared native-app clauses; iOS/macOS Release builds passed. GitHub Pages settings were rechecked on 2026-12-04: source is `main` / `(root)`. The previous publication records below describe earlier releases.

## Earlier publication records

The owner approved publication on 2026-11-11. GitHub Pages is verified to publish main / (root). This release branch is based on origin/main at 6059a24 and preserves that live branch’s newer legal pages, rather than replacing them with the older local preview copies. App-version-dependent guide content is explicitly labeled 1.3 or later. Deployment verification is recorded after publication.

Local verification on 2026-11-11: all four product/guide pages, internal anchors and 18 linked local page/asset URLs passed checks. English and Chinese language navigation, mobile menu, screenshot tabs (including keyboard navigation), FAQ expansion and the existing Chinese privacy URL were checked in a browser. Responsive layouts were inspected at 390 px and 1280 px CSS viewport widths, with an additional narrow-screen check. Both existing legal-file hashes remain identical to the starting versions.

SHA-256 hashes of the preserved live legal files from origin/main (6059a24):

```text
8f7153f224db6abac9a00104e5383e57e2044ac4b3c0bfb7bb8cfe30ed62f65d  privacy/index.html
177c904d215b3d68925c66658f91541250113c9c121d513eec1eae839a45cf22  privacy/terms.html
```

The samples/ package is synthetic demonstration data. It contains a generated labeled JPEG with an explicit original EXIF capture time and a fictional GPX track. It is provided for a controlled first-use/review example, not as a real customer trip.

Download buttons use the website campaign URL generated by App Store Connect. The site adds no analytics SDK or visitor identifier. App Store campaign reporting is subject to Apple’s minimum attribution thresholds. Campaign links are in scripts/campaign_links.json.

Publication verified 2026-11-11: all four public product/guide pages, the sample ZIP and the two preserved legal documents returned HTTP 200 with expected content.

Post-release check 2026-11-12: iOS and macOS 1.3 (50) are Ready for Distribution. Updated English/Chinese hero text, workflow and FAQ to consistently include timestamped GPX import; existing legal paths and campaign links remain unchanged.

## GPX migration guides

`/gpx-migration/` and `/zh/gpx-migration/` explain migration from existing timestamped GPX recordings, including Geotag Photos Pro. Its service status is attributed to the developer's announcement and rechecked on 2026-12-04. The guides distinguish supported tracks/media from planned routes, proprietary RAW files and account/subscription transfers.

The hero is a cropped capture of the real PinShot GPX import screen on an isolated test simulator. The phone screen, prerequisites, Apple Maps attribution and import control are preserved. It shows only the clearly labeled synthetic sample track. `assets/images/gpx-sample-photo.jpg` is the existing owned synthetic example, with its original EXIF capture time and no GPS.

The pages work as standalone illustrated guides. Verified demonstration video is embedded only when the matching MP4, poster and WebVTT assets all exist under `assets/videos/`. Otherwise they present the sample image and downloadable GPX/photo package, without a broken or placeholder video player. Video post-production sources are maintained in the PinShot app repository under `marketing/migration/`.

Downloaded third-party Panasonic camera samples are used only for local compatibility diagnosis. They are not included in this website or promotional videos.

### Completed walkthrough videos

Both migration pages include a 56-second, 1080×1920 H.264 walkthrough with real captured interface steps, a persistent synthetic-data label, downloadable MP4/VTT/SRT assets and an expandable text transcript. There is no audio. The two editions use Chinese and English captions over the same real Simplified Chinese interface; the English edition states this explicitly.

The sequence includes the actual successful geotagging result and the tagged copy's location in Apple Photos. The sample photo's original capture time and both its Photos/embedded GPS coordinates were verified separately. The UTC+8 example time is explicitly explained as 10:01 local = 02:01 UTC.

Validation: both files were fully decoded and all six keyframes reviewed; H.264, yuv420p, 30 fps, 56-second duration and faststart atom order were checked. Browser playback completed to the end, captions/transcripts loaded, and both locales were inspected at a 390-pixel mobile width. The mobile navigation and Escape behavior were checked. The watch link targets the player directly, and the Chinese mobile headline avoids an orphaned final word. Desktop layout and horizontal overflow were also checked.
