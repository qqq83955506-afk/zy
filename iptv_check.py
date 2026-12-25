#!/usr/bin/env python3.11
"""IPTV 直播源自动测活与整理工具

流程：抓取公开 M3U 列表 -> 并发 HTTP/HLS 测活 -> ffprobe 视频流解码复核
      -> 去重清洗 -> 输出可直接导入的 .m3u8、测活报告与明细 JSON

用法：
    python3.11 iptv_check.py [源M3U地址或本地文件] [输出前缀]
默认源：https://iptv-org.github.io/iptv/countries/cn.m3u
依赖：aiohttp、ffmpeg/ffprobe（系统 PATH 中）
"""
import re
import os
import sys
import json
import time
import asyncio
import subprocess
import aiohttp
import concurrent.futures
from collections import OrderedDict, Counter
from datetime import datetime

DEFAULT_SRC = "https://iptv-org.github.io/iptv/countries/cn.m3u"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
TIMEOUT = aiohttp.ClientTimeout(total=8, connect=4)
CONCURRENCY = 30
PROBE_WORKERS = 12


def parse_m3u(path_or_text, is_text=False):
    items = []
    info = None
    if is_text:
        lines = path_or_text.splitlines()
    else:
        with open(path_or_text, "r", encoding="utf-8-sig", errors="replace") as f:
            lines = f.readlines()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            info = line
        elif not line.startswith("#") and info:
            attrs = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', info))
            name = info.split(",", 1)[1].strip() if "," in info else ""
            items.append({"info": info, "name": name, "url": line, "attrs": attrs})
            info = None
    return items


async def probe_http(session, sem, item):
    url = item["url"]
    async with sem:
        t0 = time.monotonic()
        try:
            headers = {"User-Agent": UA, "Accept": "*/*"}
            async with session.get(url, headers=headers, timeout=TIMEOUT, allow_redirects=True) as r:
                status = r.status
                ct = r.headers.get("Content-Type", "")
                raw = await r.content.read(65536)
                elapsed = round(time.monotonic() - t0, 2)
                if status != 200:
                    return {**item, "ok": False, "reason": f"HTTP {status}", "ms": elapsed}
                text = raw.decode("utf-8", "replace")
                lines = [l.strip() for l in text.splitlines() if l.strip()]
                has_header = any(l.startswith("#EXTM3U") for l in lines)
                segs = [l for l in lines if not l.startswith("#") and
                        (".ts" in l or ".m4s" in l or ".m3u8" in l or "http" in l)]
                if has_header and segs:
                    return {**item, "ok": True, "reason": "HLS OK", "ms": elapsed, "ct": ct}
                if not has_header and ("video" in ct or "octet-stream" in ct or "mpeg" in ct or len(raw) > 1024):
                    return {**item, "ok": True, "reason": f"STREAM ({ct[:30]})", "ms": elapsed, "ct": ct}
                return {**item, "ok": False, "reason": "非有效播放列表", "ms": elapsed, "ct": ct}
        except asyncio.TimeoutError:
            return {**item, "ok": False, "reason": "超时", "ms": round(time.monotonic() - t0, 2)}
        except Exception as e:
            return {**item, "ok": False, "reason": type(e).__name__ + ":" + str(e)[:60],
                    "ms": round(time.monotonic() - t0, 2)}


def ffprobe_check(item):
    """复核能否真正解出视频流，并带回编码/分辨率"""
    url = item["url"]
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=codec_name,width,height",
           "-of", "csv=p=0", "-rw_timeout", "8000000", url]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        out = p.stdout.strip().splitlines()
        if out and "," in out[0]:
            parts = out[0].split(",")
            codec, w, h = parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""
            return {**item, "video_ok": True, "codec": codec, "res": f"{w}x{h}" if w and h else ""}
        return {**item, "video_ok": False, "reason": "无有效视频流", "codec": "", "res": ""}
    except Exception as e:
        return {**item, "video_ok": False, "reason": "ffprobe:" + type(e).__name__, "codec": "", "res": ""}


def clean_name(n):
    n = re.sub(r'\s*\[(?:Not 24/7|Geo-blocked)\]\s*', '', n, flags=re.I)
    return re.sub(r'\s+', ' ', n).strip()


def clean_info(info):
    info = re.sub(r'\s*\[(?:Not 24/7|Geo-blocked)\]\s*', '', info, flags=re.I)
    return info.strip()


async def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SRC
    prefix = sys.argv[2] if len(sys.argv) > 2 else "iptv_cn"
    out_dir = sys.argv[3] if len(sys.argv) > 3 else os.getcwd()
    out_m3u = os.path.join(out_dir, f"{prefix}_working.m3u8")
    out_m3u_loose = os.path.join(out_dir, f"{prefix}_http_only.m3u8")
    out_report = os.path.join(out_dir, f"{prefix}_report.md")
    out_json = os.path.join(out_dir, f"{prefix}_result.json")

    if src.startswith("http"):
        print(f"拉取源：{src}", flush=True)
        async with aiohttp.ClientSession() as s:
            async with s.get(src, timeout=aiohttp.ClientTimeout(total=30)) as r:
                r.raise_for_status()
                text = await r.text()
        items = parse_m3u(text, is_text=True)
    else:
        items = parse_m3u(src)
    print(f"解析到 {len(items)} 个频道", flush=True)

    sem = asyncio.Semaphore(CONCURRENCY)
    conn = aiohttp.TCPConnector(limit=CONCURRENCY, ssl=False, ttl_dns_cache=300)
    async with aiohttp.ClientSession(connector=conn) as session:
        tasks = [probe_http(session, sem, it) for it in items]
        http_res = []
        for i, coro in enumerate(asyncio.as_completed(tasks), 1):
            http_res.append(await coro)
            if i % 40 == 0 or i == len(items):
                print(f"  HTTP 测活 {i}/{len(items)}", flush=True)
    order = {it["url"]: idx for idx, it in enumerate(items)}
    http_res.sort(key=lambda x: order.get(x["url"], 99999))
    http_ok = [r for r in http_res if r["ok"]]
    http_bad = [r for r in http_res if not r["ok"]]
    print(f"HTTP 通过 {len(http_ok)}，开始 ffprobe 视频流复核…", flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=PROBE_WORKERS) as ex:
        verified = list(ex.map(ffprobe_check, http_ok))
    final_ok = [r for r in verified if r["video_ok"]]
    fake = [r for r in verified if not r["video_ok"]]
    print(f"ffprobe 通过 {len(final_ok)}，剔除假活 {len(fake)}", flush=True)

    def dedup(rows):
        seen_url, by_name = set(), OrderedDict()
        for r in sorted(rows, key=lambda x: (x["ms"], x["name"])):
            if r["url"] in seen_url:
                continue
            seen_url.add(r["url"])
            key = clean_name(r["name"]).lower()
            if key not in by_name:
                by_name[key] = r
        return sorted(by_name.values(), key=lambda x: (x["attrs"].get("group-title", "Undefined"), x["name"].lower()))

    good = dedup(final_ok)
    loose = dedup(http_ok)

    def write_m3u(path, rows):
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write("#EXTM3U\n")
            for r in rows:
                f.write(clean_info(r["info"]) + "\n" + r["url"] + "\n")

    write_m3u(out_m3u, good)
    write_m3u(out_m3u_loose, loose)

    reasons = Counter(r["reason"] for r in http_bad)
    groups = Counter(r["attrs"].get("group-title", "Undefined") for r in good)
    lines = [
        "# IPTV 直播源自动测活报告", "",
        f"- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- 源列表：`{src}`（iptv-org 公开合法频道）",
        f"- 原始频道：**{len(items)}**",
        f"- HTTP/HLS 通过：**{len(http_ok)}**",
        f"- 视频流复核通过（最终可用）：**{len(good)}**（{len(good)/len(items)*100:.1f}%）",
        f"- 剔除假活（列表通但无画面）：**{len(fake)}**",
        f"- HTTP 层失效：**{len(http_bad)}**",
        f"- 检测配置：并发 {CONCURRENCY}，单条超时 8s，ffprobe 复核视频编码与分辨率",
        "", "## 产出文件", "",
        "| 文件 | 说明 |", "|---|---|",
        f"| `{os.path.basename(out_m3u)}` | 严格版，{len(good)} 条，经 ffprobe 确认可解码，**推荐导入** |",
        f"| `{os.path.basename(out_m3u_loose)}` | 宽松版，{len(loose)} 条，仅 HTTP/HLS 通过 |",
        f"| `iptv_check.py` | 可重复运行的自动测活脚本 |",
        "", "## 合格清单分组", "", "| 分组 | 频道数 |", "|---|---:|",
    ]
    for g, c in groups.most_common():
        lines.append(f"| {g} | {c} |")
    lines += ["", "## 失效原因分布", "", "| 原因 | 数量 |", "|---|---:|"]
    for reason, c in reasons.most_common():
        lines.append(f"| {reason} | {c} |")
    lines += ["", "## 最终可用频道", "", "| 频道 | 分组 | 编码/分辨率 | 耗时 | 地址 |", "|---|---|---|---:|---|"]
    for r in good:
        res = f"{r['codec']} {r['res']}".strip() or "-"
        lines.append(f"| {clean_name(r['name'])} | {r['attrs'].get('group-title','')} | {res} | {r['ms']}s | `{r['url']}` |")
    lines += ["", "## 使用说明", "",
              "1. 将 `iptv_cn_working.m3u8` 导入 VLC / PotPlayer / IPTV Smarters Pro / TiviMate 等支持 M3U 的播放器。",
              "2. 文件为 UTF-8 无 BOM，可直接读取；配套 EPG：`https://iptv-org.github.io/iptv/epg.xml`",
              "3. 公开源每日变动，重跑 `python3.11 iptv_check.py` 即可刷新清单；也可换源：`python3.11 iptv_check.py <源M3U地址或文件> <输出前缀>`",
              "4. 仅包含公开发布的频道，请遵守当地法律法规，勿用于观看未经授权的付费内容。", ""]
    with open(out_report, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({"source": src, "total": len(items), "http_ok": len(http_ok),
                   "final": len(good), "fake": len(fake), "http_bad": len(http_bad),
                   "good": [{"name": clean_name(r["name"]), "group": r["attrs"].get("group-title", ""),
                             "codec": r["codec"], "res": r["res"], "url": r["url"], "ms": r["ms"]} for r in good],
                   "bad": [{"name": r["name"], "url": r["url"], "reason": r["reason"]} for r in http_bad + fake]},
                  f, ensure_ascii=False, indent=2)

    print(f"\n完成：{len(items)} → HTTP {len(http_ok)} → 最终 {len(good)}")
    print("输出：", out_m3u, out_m3u_loose, out_report)

asyncio.run(main())
