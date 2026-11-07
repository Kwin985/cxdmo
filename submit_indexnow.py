# -*- coding: utf-8 -*-
"""向 IndexNow 推送 cxdmo.com 的 URL，实现 Bing/Yandex/Naver 即时索引。

用法:
  python submit_indexnow.py            # 推送自上次以来新增/变更的 URL（首次为全量）
  python submit_indexnow.py --all      # 强制推送 sitemap 中的全部 URL
  python submit_indexnow.py --check    # 仅校验密钥文件是否已在线上可达，不推送

机制:
  - 从 dist/sitemap.xml 解析全部 <loc>；
  - 与本地状态文件 indexnow_state.json 比对，仅推送「新增」URL（IndexNow 语义：
    推送“有变化的 URL”即可，无需每轮重推全量）；
  - 单次 POST 最多 10000 条（本站点远小于此上限，通常一包搞定）；
  - 推送成功后把已推送集合写回状态文件。

前置: 需先 build.py 构建 + wrangler deploy，确保 https://cxdmo.com/<key>.txt 在线。
"""
import os
import sys
import json
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://cxdmo.com"
KEY = "9dd68b70-7253-463b-8237-663621e6c172"
KEY_LOCATION = f"{DOMAIN}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
STATE_FILE = os.path.join(ROOT, "indexnow_state.json")
SITEMAP = os.path.join(ROOT, "dist", "sitemap.xml")


def collect_urls():
    if not os.path.isfile(SITEMAP):
        raise SystemExit("找不到 dist/sitemap.xml，请先运行 python build.py")
    tree = ET.parse(SITEMAP)
    return [loc.text.strip() for loc in tree.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if loc.text]


def load_state():
    if os.path.isfile(STATE_FILE):
        try:
            return set(json.load(open(STATE_FILE, encoding="utf-8")))
        except Exception:
            return set()
    return set()


def save_state(urls):
    json.dump(sorted(urls), open(STATE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def check_key():
    try:
        with urllib.request.urlopen(KEY_LOCATION, timeout=15) as r:
            body = r.read().decode("utf-8").strip()
        ok = body == KEY
        print(f"[{'OK' if ok else 'FAIL'}] 密钥文件 {KEY_LOCATION} -> 返回 {body!r}")
        if not ok:
            print("  期望内容应为密钥本身；请确认已 build + deploy。")
        return ok
    except Exception as e:
        print(f"[FAIL] 无法访问密钥文件：{e}")
        return False


def submit(urls):
    payload = json.dumps({
        "host": "cxdmo.com",
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=payload, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.status
            print(f"[{code}] 已提交 {len(urls)} 条 URL")
            return code in (200, 202)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"[{e.code}] 提交被拒：{body}")
        return False
    except Exception as e:
        print(f"[ERR] 网络错误：{e}")
        return False


def main():
    if "--check" in sys.argv:
        check_key()
        return
    force_all = "--all" in sys.argv

    if not check_key():
        print("密钥文件未在线，终止推送（先 build + deploy）。")
        return

    current = set(collect_urls())
    previous = set() if force_all else load_state()
    new = sorted(current - previous)
    if not new:
        print("没有需要推送的新 URL。")
        return

    print(f"待推送 {len(new)} 条（sitemap 共 {len(current)} 条）…")
    if submit(new):
        save_state(current)
        print("状态已更新：indexnow_state.json")


if __name__ == "__main__":
    main()
