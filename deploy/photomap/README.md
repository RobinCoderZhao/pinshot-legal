# 足迹明信片上线清单

原官网及法律页仍由 GitHub Pages 托管。可独立预览 [简中模板](../../zh/photomap/index.html) 和 [英文模板](../../photomap/index.html)。项目站根目录是 `/pinshot-legal/`，无法控制 github.io 主机根目录的关联文件。此处另备一个无数据库的 Cloudflare Worker，仅部署在专用的受控域名上。

## 默认行为

- 未配置时不生成部署配置。网页提供模板样例、复制名称、复制公开网页链接、App Store，不显示未经验证的打开按钮。App 的未配置二维码应使用通用商店页。
- 英文、简中、繁中、日文、西班牙文、法文模板均支持 `?scope=t&style=paper`。两种范围 `t`、`y` 及四种风格 `road`、`paper`、`relief`、`night` 是唯一可分享字段。预览只用虚构点位、示意图和已有风景素材，页面不读相册，不上传素材，不接收私人作品。
- 官网公开模板和设备实际成品可以有差异。模板中新增的风景图来自项目既有 [湖畔](https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1) 和 [森林](https://images.unsplash.com/photo-1473448912268-2022ce9509d8) 素材。第三张沿用官网 AI 生成示意图 travel-lake.jpg。
- 链接固定为 `https://<主域>/m/1/{t|y}/{road|paper|relief|night}`，不携带查询、片段或标识符。iPhone、iPad 和 Mac 优先由系统关联处理。普通 Apple 浏览器向 Worker 发出请求时回退 App Store。内置浏览器、安卓、其他设备和预览抓取器默认进入公开模板。浏览器判断只是提示，无法判断是否已安装。平台可能在发起请求前拦截。
- 受控的第二个关联域名用于用户主动点击“打开”。可选但推荐。只设置主域时，在内置浏览器隐藏可能循环的打开按钮。桌面和非 Apple 设备可复制模板链接。安装后可再次点击原链接，不承诺自动恢复指定模板。
- Worker 不写日志、不存用户数据、不请求外部 URL。部署前审查托管方的访问日志、分析、保留策略和访问权限。公开请求会将地址、IP 和浏览器信息交给托管方。不得将平台密钥或私有签名材料写入本仓库。

## 本地校验

从仓库根目录执行。

```sh
python3 scripts/build_site.py
python3 scripts/validate_site.py
node --test scripts/test_*.mjs
python3 scripts/preview.py
```

访问 [本地年度星夜模板](http://127.0.0.1:4173/pinshot-legal/zh/photomap/?scope=y&style=night)。脚本测试使用内存 Request，不访问域名或部署。复制需主动点击，浏览器拒绝剪贴板时显示可手动复制的内容。

## 启用顺序

1. 准备自有域名和有权管理的 Cloudflare zone。核对独立主机没有既有服务、TLS 证书有效、能持续续期，并实测中国大陆和主要市场访问。已有网站域名不接入此 Worker。参见 [Cloudflare 自定义域名](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/)。
2. 按 [Apple Associated Domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains) 开通 iOS、macOS 对应能力并更新描述文件，两个目标均配置选用主机对应的 `applinks:`。检查最终签名产物中的 App ID 前缀和 Bundle ID。仅当两个目标的完整应用标识一致且验证通过时使用当前配置。测试、示例主机和未核实的 Team ID 不可用来印码。
3. 向构建环境传入下表变量。先设 `PINSHOT_MAP_LIVE=0`，运行 `python3 scripts/configure_photomap.py`，核对成功生成的 `deploy/photomap/wrangler.live.toml` 两个路由和标识。脚本只生成本地文件，不会发布。失败时不得沿用之前生成的文件。

| 变量 | 约束 |
| --- | --- |
| PINSHOT_MAP_DOMAIN | 已确认控制权的主机名，仅小写 ASCII，不带协议、端口或路径 |
| PINSHOT_MAP_OPEN_DOMAIN | 可选的另一主机名，同样需配置和验证 |
| PINSHOT_MAP_APP_ID | 签名中的完整应用标识，格式为十位前缀加 `.com.robin.gpsimage` |
| PINSHOT_MAP_LIVE | 默认 0，仅准备 AASA，短链 HTTP 请求退到商店。值为 1 时启用同款分流 |
| PINSHOT_MAP_CAMPAIGN | 可留空。仅当 App Store Connect 已核实当前提供商的活动链接时设为 `photomap` |
| PINSHOT_MAP_PPID | 可留空。仅填已审核并可用的自定产品页 UUID，否则用默认商品页 |

4. 获授权后用已安装并登录的 Wrangler 运行 `wrangler deploy --config deploy/photomap/wrangler.live.toml`。先逐域检查 `curl -i "https://$PINSHOT_MAP_DOMAIN/.well-known/apple-app-site-association"`，确认返回 200、application/json、无重定向、正确应用标识及 8 个允许路径。WAF、验证码或重定向均不可阻断 Apple。按 [Apple TN3155](https://developer.apple.com/documentation/technotes/tn3155-debugging-universal-links) 复核 CDN、缓存、重新安装与实际交接。
5. 在测试域联调，确认已安装或未安装、冷启动或已打开、禁用通用链接、微信内置浏览器、Android、二维码裁切及未知模板均可安全处理。确认 iOS 和 macOS 对指定模板仅导航到待创建状态，不覆盖作品、不启动写入。无效路径或额外查询不能改变目的地。商店活动链接和自定产品页需验证实际商品页。
6. 在支持的版本、官网模板和法律说明就绪后，再设 `PINSHOT_MAP_LIVE=1`。用同一套公开变量重新生成 Worker 配置与官网，执行全部测试并核对差异，再独立发布官网和 Worker。以后每次重建官网均须带上有效配置。先测双域跳转和系统真机扫码，再启用正式同款码。统计使用 App Store Connect 的聚合数据，不以系统分享完成代替实际发布或下载。
7. 回退时将 LIVE 恢复为 0，重建和发布两端，保留域名、AASA 和商店兜底。已分发的短链和已缓存的系统关联可能仍直接打开已安装应用，需保留 App 内旧模板处理。
