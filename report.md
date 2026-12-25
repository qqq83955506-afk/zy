# IPTV 直播源自动测活报告

- 生成时间：2026-12-26 05:49:58
- 源列表：`https://iptv-org.github.io/iptv/countries/cn.m3u`（iptv-org 公开合法频道）
- 原始频道：**165**
- HTTP/HLS 通过：**64**
- 视频流复核通过（最终可用）：**53**（32.1%）
- 剔除假活（列表通但无画面）：**11**
- HTTP 层失效：**101**
- 检测配置：并发 30，单条超时 8s，ffprobe 复核视频编码与分辨率

## 产出文件

| 文件 | 说明 |
|---|---|
| `iptv_cn_working.m3u8` | 严格版，53 条，经 ffprobe 确认可解码，**推荐导入** |
| `iptv_cn_http_only.m3u8` | 宽松版，64 条，仅 HTTP/HLS 通过 |
| `iptv_check.py` | 可重复运行的自动测活脚本 |

## 合格清单分组

| 分组 | 频道数 |
|---|---:|
| Undefined | 11 |
| General | 9 |
| News | 8 |
| Lifestyle | 4 |
| Movies | 4 |
| Sports | 3 |
| Kids | 2 |
| Religious | 2 |
| Classic | 1 |
| Culture | 1 |
| Documentary | 1 |
| Documentary;Education | 1 |
| Education | 1 |
| Education;Lifestyle;Science | 1 |
| Entertainment | 1 |
| Legislative | 1 |
| Music | 1 |
| Travel | 1 |

## 失效原因分布

| 原因 | 数量 |
|---|---:|
| 超时 | 49 |
| HTTP 502 | 21 |
| HTTP 403 | 16 |
| HTTP 404 | 3 |
| ClientConnectorDNSError:Cannot connect to host stream2.xiancity.cn:80 ssl:default [N | 2 |
| HTTP 500 | 1 |
| ClientConnectorDNSError:Cannot connect to host stream.hrbtv.net:443 ssl:default [Nam | 1 |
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
| CCTV-Nostalgia Theater (1080p) | Classic | h264 1280x720 | 0.47s | `http://38.75.136.137:98/gslb/dsdqpub/hjjc.m3u8?auth=testpub` |
| Lanzhou Culture & Tourism Channel | Culture | h264 1920x1080 | 0.25s | `https://liveplus.lzr.com.cn/wlpd/HD/live.m3u8` |
| CCTV-Weapon & Technology (1080p) | Documentary | h264 1280x720 | 0.82s | `http://38.75.136.137:98/gslb/dsdqpub/gfjs.m3u8?auth=testpub` |
| CETV-3 | Documentary;Education | h264 1280x720 | 0.61s | `http://38.75.136.137:98/gslb/dsdqpub/cetv3.m3u8?auth=testpub` |
| CCTV-World Geography SD (1080p) | Education | h264 1280x720 | 0.82s | `http://38.75.136.137:98/gslb/dsdqpub/sjdl.m3u8?auth=testpub` |
| Jilin Rural Channel | Education;Lifestyle;Science | h264 1920x1080 | 0.28s | `https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/3ffc4824dce54b92be185555923ce382/index.m3u8` |
| Hunan Entertainment Channel | Entertainment | h264 1280x720 | 0.77s | `http://192.151.150.154/live/hnyl.m3u8` |
| Baicheng TV | General | h264 720x576 | 0.15s | `https://stream2.jlntv.cn/baicheng1/sd/live.m3u8` |
| Guangzhou TV | General | h264 1280x720 | 0.18s | `https://tencentplaybusiness.gztv.com/live/zonghes.m3u8` |
| Guizhou TV (2160p) | General | hevc 3840x2160 | 0.11s | `https://gc6b9g2jvpee.gzstv.com/live/20261203zbtest_4K.m3u8` |
| Hebei TV (540p) | General | h264 960x540 | 2.38s | `https://restream.pdtvhd.com/memfs/1db8c005-9365-4b32-94a4-3736987b5646.m3u8` |
| Kangba TV | General | h264 1920x1080 | 0.07s | `http://110.185.237.164:8888/hls/30/index.m3u8` |
| Siping TV | General | h264 720x576 | 0.17s | `http://stream2.jlntv.cn/sptv/sd/live.m3u8?_upt=f27750421743154598` |
| TV BRICS Chinese (1080p) | General | h264 1920x1080 | 1.22s | `https://chibrics.mediacdn.ru/cdn/brics/chinese/playlist.m3u8` |
| Yanbian Cinese Comprehensive Channel | General | h264 1920x1080 | 0.29s | `https://srs.iybtv.cn/video/YBTV11/index.m3u8` |
| Yichang Sanxia General Channel | General | h264 1920x1080 | 0.13s | `https://liveplay.ycrmt.cn/sxgd/zhpd.m3u8` |
| BRTV Kaku Childrens Channel (1080p) | Kids | mpeg2video 720x576 | 0.75s | `http://221.120.140.115:8000/play/a01f` |
| Fujian Children's Channel | Kids | hevc 1920x1080 | 0.12s | `http://ip1.xiaomidadi.cn:8004/pull/gxKimx73f16rgA4w/hls.m3u8` |
| Hunan Politics & Law Channel | Legislative | h264 1280x720 | 0.36s | `https://35848-live.hlsplay.aodianyun.com/guangdianyun_35848/tv_channel_348.m3u8?auth_key=1827562234-0-0-3a3362dd1bca568e5559d54214246b2d&extra_key=L5knV2eac1t9qWpBm7xrAnivXAkS6PPtFET3cVPD1uJ9CNJVagjyqkbvFCi261BeJL1hcFhLqBQSMyYb6-cXhEUTjcnI21o0QsWJpQeCib2FBvBy8ArTooN5Pn5uwsYRXNN8MmQtxmjGfTQI24x69QMi3zE3YhoxAOaz5nWy8GA` |
| CCTV-Health (1080p) | Lifestyle | h264 1280x720 | 0.63s | `http://38.75.136.137:98/gslb/dsdqpub/wsjk.m3u8?auth=testpub` |
| CCTV-Women's Fashion SD (1080p) | Lifestyle | h264 1920x1080 | 0.81s | `http://38.75.136.137:98/gslb/dsdqpub/nxss.m3u8?auth=testpub` |
| Jilin City Channel | Lifestyle | h264 1920x1080 | 0.18s | `https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/7e8474e6daea44ccaa5aa2300191439e/index.m3u8` |
| Jilin Lifestyle Channel | Lifestyle | h264 1920x1080 | 0.15s | `https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/0a76740c72b74fabae611845aa21e06a/index.m3u8` |
| CCTV-Storm Theater (1080p) | Movies | h264 1280x720 | 0.83s | `http://38.75.136.137:98/gslb/dsdqpub/fyjc.m3u8?auth=testpub` |
| CCTV-The First Theater (1080p) | Movies | h264 1920x1080 | 0.84s | `http://38.75.136.137:98/gslb/dsdqpub/dyjc.m3u8?auth=testpub` |
| Harbin Movie Channel | Movies | h264 640x480 | 0.18s | `http://livenew.bingchengxinwen.cn/yspd_sd/sd/live.m3u8` |
| Jilin Movie Channel | Movies | h264 1920x1080 | 0.08s | `https://lsfb.avap.jilintv.cn/zqvk7vpj/channel/906341e6f19b4c4bacdc89941eb85d12/index.m3u8` |
| CCTV-Storm Music (1080p) | Music | h264 1280x720 | 0.47s | `http://38.75.136.137:98/gslb/dsdqpub/fyyy.m3u8?auth=testpub` |
| CCTV+ 2 (600p) | News | h264 426x240 | 0.28s | `https://cd-live-stream.news.cctvplus.com/live/smil:CHANNEL2.smil/playlist.m3u8` |
| Changsha News Channel | News | h264 1280x720 | 0.13s | `https://35848-live.hlsplay.aodianyun.com/guangdianyun_35848/tv_channel_346.m3u8?auth_key=1827562249-0-0-3d20ddee1ec840d7460ac6e3a9cb32e2&extra_key=fOKBT4wd6Ly9yyWc2DnUZK9Ki3jOG8lMk2JyW3IB3Vw2Qz0n2GmuEDSAwOXwT1MQep7g8bjXc48HDDQRGQYbrCBTwhc3JvN3RvVVvNll6R0V0XR8XapWcdErfz_T8Oen711krdRrOjqh-TsA5tzmoGXmgSo1mGkqM6UUtZsAilo` |
| Chifeng Comprehensive News Chanel | News | h264 1920x1080 | 0.2s | `http://play1-qk.nmtv.cn/live/1735546697341033.m3u8` |
| Chuxiong News Channel | News | h264 1280x720 | 0.22s | `http://hwapi.yntv.net/ew265l/848y54.m3u8` |
| Dongguan Comprehensive News Channel | News | h264 1280x720 | 0.11s | `http://stream.sun0769.com/dgrtv1/mp4tv1_1500.flv` |
| Jingmen Comprehensive News Channel | News | h264 1920x1080 | 0.16s | `https://stream.jmtv.com.cn/xwzh/sd/live.m3u8?_upt=341f4b8e1791883036` |
| Lanzhou Comprehensive News Channel | News | h264 1920x1080 | 0.25s | `https://liveplus.lzr.com.cn/xwzh/HD/live.m3u8` |
| Tonghua TV (1080p) | News | h264 1920x1080 | 0.11s | `http://lsfb.avap.jilintv.cn/zqvk7vpj/channel/43ea5771aa44421591f9dfd2b71f1b9b/index.m3u8` |
| ABN China (720p) | Religious | h264 640x360 | 0.8s | `https://mediaserver.abnvideos.com/streams/abnchina.m3u8` |
| Ando TV (1080p) | Religious | h264 720x576 | 0.03s | `http://play.kankanlive.com/live/1711956137852982.m3u8` |
| CCTV-Billiards (1080p) | Sports | h264 1280x720 | 0.71s | `http://38.75.136.137:98/gslb/dsdqpub/ystq.m3u8?auth=testpub` |
| CCTV-Golf & Tennis (1080p) | Sports | h264 1280x720 | 0.86s | `http://38.75.136.137:98/gslb/dsdqpub/gefwq.m3u8?auth=testpub` |
| CCTV-Storm Football (1080p) | Sports | h264 1280x720 | 0.68s | `http://38.75.136.137:98/gslb/dsdqpub/fyzq.m3u8?auth=testpub` |
| Yichang Sanxia Travel & Life Channel | Travel | h264 1920x1080 | 0.06s | `https://liveplay.ycrmt.cn/sxgd/lysh.m3u8` |
| Anhui TV (1080p) | Undefined | h264 1920x1080 | 0.9s | `https://restream.pdtvhd.com/memfs/c1cd2ed0-3b2b-4c25-af98-a7fb0b1eb130.m3u8` |
| CCTV-8K HD (1080p) | Undefined | h264 1920x1080 | 0.79s | `http://192.151.150.154/live/cctv8k.m3u8` |
| CCTV-Culture of Quality SD (1080p) | Undefined | h264 1280x720 | 0.73s | `http://38.75.136.137:98/gslb/dsdqpub/ysjp.m3u8?auth=testpub` |
| Fujian Straits TV | Undefined | hevc 1920x1080 | 0.02s | `http://ip1.xiaomidadi.cn:8004/pull/Jz1noGIw0vdIts18/hls.m3u8` |
| Hunan TV (2160p) | Undefined | hevc 1920x1080 | 0.05s | `http://hlsal-ldvt.qing.mgtv.com/nn_live/nn_x64/dWlwPTEyNy4wLjAuMSZ1aWQ9cWluZy1jbXMmbm5fdGltZXpvbmU9OCZjZG5leF9pZD1hbF9obHNfbGR2dCZ1dWlkPTliODY4NmU5ZTM2YzYwMmMmZT02OTE0NjA0JnY9MSZpZD1ITldTWkdTVCZzPTcwN2RiYTc2YzJjNmJmMTQ4MmUyZGYzOWU2NWM3YWFi/HNWSZGST.m3u8` |
| Xiamen Star TV China | Undefined | hevc 1920x1080 | 0.06s | `http://ip1.xiaomidadi.cn:8004/pull/7PXtTuHrH6KsOblC/hls.m3u8` |
| Xinjiang TV 5 | Undefined | h264 1920x1080 | 0.18s | `http://120.70.60.179:9901/tsfile/live/1002_1.m3u8?key=txiptv&playlive=1&authid=0` |
| Xinjiang TV 8 | Undefined | h264 1920x1080 | 0.09s | `http://120.70.60.179:9901/tsfile/live/1002_1.m3u8?authid=0&key=txiptv&playlive=1` |
| Xizang TV Chinese | Undefined | h264 1920x1080 | 0.26s | `https://pili-live-hls-zdzz-tv.zzxwcm.cn/zdzz-tv/nqzh.m3u8` |
| Xizang TV Tibetan | Undefined | h264 1920x1080 | 0.16s | `https://live.vtibet.cn/live/ZYWS20261016.stream.m3u8` |
| Zhejiang International Channel | Undefined | h264 1920x1080 | 0.1s | `https://ali-m-l.cztv.com/channels/lantian/channel10/1080p.m3u8` |

## 使用说明

1. 将 `iptv_cn_working.m3u8` 导入 VLC / PotPlayer / IPTV Smarters Pro / TiviMate 等支持 M3U 的播放器。
2. 文件为 UTF-8 无 BOM，可直接读取；配套 EPG：`https://iptv-org.github.io/iptv/epg.xml`
3. 公开源每日变动，重跑 `python3.11 iptv_check.py` 即可刷新清单；也可换源：`python3.11 iptv_check.py <源M3U地址或文件> <输出前缀>`
4. 仅包含公开发布的频道，请遵守当地法律法规，勿用于观看未经授权的付费内容。
