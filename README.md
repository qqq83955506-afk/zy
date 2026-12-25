# IPTV 直播源（自动测活 · 每日更新）

基于 [iptv-org/iptv](https://github.com/iptv-org/iptv) 公开合法频道，经 HTTP/HLS + ffprobe 双重测活后自动清洗生成。

## 订阅地址

把 `<用户名>` 和 `<仓库名>` 换成你自己的：

| 方式 | 地址 | 说明 |
|---|---|---|
| **GitHub Pages（推荐）** | `https://<用户名>.github.io/<仓库名>/index.m3u8` | 稳定、可配 EPG，需在 Settings → Pages 开启 |
| **Raw 直链** | `https://raw.githubusercontent.com/<用户名>/<仓库名>/main/index.m3u8` | 无需开 Pages，立即可用 |
| 节目单 EPG | `https://iptv-org.github.io/iptv/epg.xml` | 播放器里配套填入 |

## 导入播放器

- **VLC**：媒体 → 打开网络串流 → 粘贴订阅地址
- **PotPlayer**：右键 → 打开 → 粘贴地址
- **IPTV Smarters Pro / GSE Smart IPTV**：Add Playlist → From URL → 粘贴
- **TiviMate**（Android TV）：Add playlist → M3U URL → 粘贴
- **不装软件**：浏览器打开 `https://m3u8-player.net/` 粘贴测试

## 自动更新机制

`.github/workflows/auto-update.yml` 每天北京时间 04:00 自动运行 `iptv_check.py`：
1. 拉取最新公开列表
2. 并发测活 + ffprobe 视频流复核
3. 去重清洗，覆盖 `index.m3u8` 与 `report.md`
4. 有变化则自动 commit & push

也可在仓库 **Actions → Auto Update IPTV Playlist → Run workflow** 手动立即刷新。

## 本地手动刷新

```bash
pip install aiohttp
python3 iptv_check.py https://iptv-org.github.io/iptv/countries/cn.m3u iptv_cn .
cp iptv_cn_working.m3u8 index.m3u8
```

换地区/换源，替换第一个参数即可，例如 `languages/zho.m3u`（全部中文频道）或 `categories/sports.m3u`。

## 合规说明

仅索引广播方公开发布的频道，不存储视频、不提供破解付费频道。请遵守当地法律法规。
