# IPTV 直播源自动测活报告

- 生成时间：2026-12-25 21:36:30
- 源列表：`https://iptv-org.github.io/iptv/countries/cn.m3u`（iptv-org 公开合法频道）
- 原始频道：**165**
- HTTP/HLS 通过：**72**
- 视频流复核通过（最终可用）：**0**（0.0%）
- 剔除假活（列表通但无画面）：**72**
- HTTP 层失效：**93**
- 检测配置：并发 30，单条超时 8s，ffprobe 复核视频编码与分辨率

## 产出文件

| 文件 | 说明 |
|---|---|
| `iptv_cn_working.m3u8` | 严格版，0 条，经 ffprobe 确认可解码，**推荐导入** |
| `iptv_cn_http_only.m3u8` | 宽松版，72 条，仅 HTTP/HLS 通过 |
| `iptv_check.py` | 可重复运行的自动测活脚本 |

## 合格清单分组

| 分组 | 频道数 |
|---|---:|

## 失效原因分布

| 原因 | 数量 |
|---|---:|
| 超时 | 50 |
| HTTP 403 | 18 |
| HTTP 404 | 4 |
| HTTP 567 | 4 |
| 非有效播放列表 | 3 |
| ClientConnectorDNSError:Cannot connect to host stream2.xiancity.cn:80 ssl:default [N | 2 |
| HTTP 500 | 1 |
| ClientConnectorError:Cannot connect to host 120.39.52.202:5140 ssl:default [Conne | 1 |
| ClientConnectorDNSError:Cannot connect to host stream.hrbtv.net:443 ssl:default [No  | 1 |
| ClientOSError:[Errno 104] Connection reset by peer | 1 |
| NonHttpUrlClientError:rtmp://splay-qukan.cztv.com/live/1792059352668052?auth_key=1 | 1 |
| NonHttpUrlClientError:rtmp://124.167.237.85:9935/live/xwzh2_sb | 1 |
| ClientConnectorDNSError:Cannot connect to host scgctvshow.sctv.com:80 ssl:default [N | 1 |
| ClientConnectorDNSError:Cannot connect to host klmysjtzb.rcsxzx.com:443 ssl:default  | 1 |
| NonHttpUrlClientError:rtmp://splay-qukan.cztv.com/live/1792055184232041?auth_key=1 | 1 |
| NonHttpUrlClientError:rtmp://splay-qukan.cztv.com/live/1792060094123056?auth_key=1 | 1 |
| NonHttpUrlClientError:rtmp://splay-qukan.cztv.com/live/1792059848292249?auth_key=1 | 1 |
| NonHttpUrlClientError:rtmp://splay-qukan.cztv.com/live/1792059771757250?auth_key=1 | 1 |

## 最终可用频道

| 频道 | 分组 | 编码/分辨率 | 耗时 | 地址 |
|---|---|---|---:|---|

## 使用说明

1. 将 `iptv_cn_working.m3u8` 导入 VLC / PotPlayer / IPTV Smarters Pro / TiviMate 等支持 M3U 的播放器。
2. 文件为 UTF-8 无 BOM，可直接读取；配套 EPG：`https://iptv-org.github.io/iptv/epg.xml`
3. 公开源每日变动，重跑 `python3.11 iptv_check.py` 即可刷新清单；也可换源：`python3.11 iptv_check.py <源M3U地址或文件> <输出前缀>`
4. 仅包含公开发布的频道，请遵守当地法律法规，勿用于观看未经授权的付费内容。
