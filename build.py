# -*- coding: utf-8 -*-
"""CXDMO 资讯站构建脚本（中英双语）
用法: python build.py
输出: 英文版（根路径，默认）+ 中文版（/zh/）
  index.html / news.html / companies.html / about.html
  articles/<id>.html | zh/index.html / zh/news.html / ... / zh/articles/<id>.html
  边缘语言分流见 worker.js（仅根路径 / 按 Cookie cxdmo_lang 或 Accept-Language 分流；.html 页面直出 200 并中和 Cloudflare Clean URLs 的 .html->无扩展名 307，避免 GSC 重定向错误）
  assets/style.css / sitemap.xml / robots.txt
"""
import os
import json
import re
import shutil
import difflib
from collections import Counter
from datetime import date as _date
from content import ARTICLES, COMPANIES
from content_en import ARTICLES_EN, COMPANIES_EN
from capacity import CAPACITY

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_NAME = "CXDMO"
DOMAIN = "https://cxdmo.com"

# IndexNow 密钥（Bing / Yandex / Naver 等即时索引协议）。
# 密钥同时作为「验证文件名」与「文件内容」：构建后部署于 https://cxdmo.com/<key>.txt，
# 搜索引擎首次校验该文件即确认站点所有权；新文章上线后用 submit_indexnow.py 推送 URL。
# 切勿改动此值——改了需重新在 Bing Webmaster Tools 里更新密钥。
INDEXNOW_KEY = "9dd68b70-7253-463b-8237-663621e6c172"

# Google Analytics 4（GA）跟踪挂钩：填入 GA4 媒体资源的 Measurement ID（形如 G-XXXXXXX）后，
# 全站自动加载 gtag.js；留空则不加载任何跟踪代码。
GA_MEASUREMENT_ID = "G-G6E4LDGGKG"

# 站长联系邮箱：用于文章内容（如转载/版权）侵权等问题的沟通渠道，全站页脚展示。
CONTACT_EMAIL = "mdvrinsider@gmail.com"

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

COMPANY_COLORS = {
    "药明康德": "#0a6ea8", "药明生物": "#0d8a6e", "药明合联": "#7a4fbf",
    "康龙化成": "#c2571a", "凯莱英": "#b02a37",
    "博腾股份": "#1f6f8b", "博腾生物": "#1f6f8b", "博腾股份 / 博腾生物": "#1f6f8b",
    "三星生物": "#1746a2",
    "Lonza": "#8a6d1f", "Lonza 龙沙": "#8a6d1f",
    "东曜药业 / BioDlink": "#3a7d44",
    "英矽智能": "#6a3aa0", "Insilico Medicine": "#6a3aa0",
    "行业观察": "#5b6b7a",
    "新药动态": "#b5179e",
    "勃林格殷格翰 BioXcellence": "#0b5ea8",
    "SCHOTT Pharma / PSM": "#7a2e8e",
    "Shilpa CDMO": "#b45309",
    "FUJIFILM Toyama Chemical": "#0f766e",
    "Vetter 斐特": "#1d4ed8",
}

# 文章 company（中文）→ 英文显示名
CO_EN = {
    "药明康德": "WuXi AppTec",
    "药明生物": "WuXi Biologics",
    "药明合联": "WuXi XDC",
    "康龙化成": "Pharmaron",
    "凯莱英": "Asymchem",
    "博腾股份": "Porton Pharma",
    "博腾生物": "Porton Bio",
    "博腾股份 / 博腾生物": "Porton",
    "三星生物": "Samsung Biologics",
    "Lonza": "Lonza",
    "Lonza 龙沙": "Lonza",
    "东曜药业 / BioDlink": "BioDlink (TOT Biopharm)",
    "英矽智能": "Insilico Medicine",
    "行业观察": "Industry Insight",
    "新药动态": "New Drugs",
    "勃林格殷格翰 BioXcellence": "Boehringer Ingelheim BioXcellence",
    "SCHOTT Pharma / PSM": "SCHOTT Pharma / PSM",
    "Shilpa CDMO": "Shilpa CDMO",
    "FUJIFILM Toyama Chemical": "FUJIFILM Toyama Chemical",
    "Vetter 斐特": "Vetter Pharma",
}
GROUP_EN = {"药明系": "WuXi Group", "国内 CXDMO": "Domestic", "海外前沿": "Global", "行业观察": "Insight", "新药动态": "New Drugs"}
CAT_EN = {
    "财报": "Results", "公告": "Announcement", "产能": "Capacity", "并购": "M&A",
    "里程碑": "Milestone", "行业观察": "Insight", "深度专题": "In-depth",
}

articles = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
BUILD_DATE = _date.today().isoformat()

# 2026 Q3 六篇深度专题的叙事顺序（T1→T6），用于系列互链与相关文章加权。
SERIES_IDS = [
    "cxdmo-q3-2026-overview",
    "cxdmo-upstream-equipment-2026",
    "cxdmo-newmol-q3-2026",
    "cxdmo-global-vs-china-2026",
    "cxdmo-capex-cycle-2026",
    "cxdmo-modality-landscape-2026",
]
SERIES_LABELS = {
    "zh": ["Q3 全景", "上游设备", "新分子", "全球与中国", "资本开支", "模态盘点"],
    "en": ["Q3 overview", "Upstream", "New modalities", "Global vs China", "Capex cycle", "Modality map"],
}


def _date_num(s):
    try:
        d = _date.fromisoformat(s)
        return d.year * 372 + d.month * 31 + d.day
    except Exception:
        return 0


def _jitter(a, b):
    """稳定的伪随机扰动（不依赖 Python hash 随机种子），用于打散同分候选。"""
    return (sum(ord(c) for c in (a + b)) % 11) / 10.0


def _build_related_map():
    """按同公司/同赛道/专题相邻/时间邻近打分，并抑制过度集中，保证每篇有 3 条相关。"""
    by_id = {a["id"]: a for a in articles}
    result = {}
    inbound = Counter()
    for a in articles:
        ai = SERIES_IDS.index(a["id"]) if a["id"] in SERIES_IDS else -1

        def score(x):
            s = 0.0
            if x["company"] == a["company"]:
                s += 5
            if x["category"] == a["category"]:
                s += 6
            xi = SERIES_IDS.index(x["id"]) if x["id"] in SERIES_IDS else -1
            if ai >= 0 and xi >= 0:
                s += 5 if abs(ai - xi) == 1 else 3
            gap = abs(_date_num(a["date"]) - _date_num(x["date"]))
            if gap <= 14:
                s += 3
            elif gap <= 45:
                s += 2
            elif gap <= 120:
                s += 1
            s -= min(inbound[x["id"]], 10) * 0.7
            s += _jitter(a["id"], x["id"])
            return s

        picks = sorted((x for x in articles if x["id"] != a["id"]), key=score, reverse=True)[:3]
        result[a["id"]] = [x["id"] for x in picks]
        for x in picks:
            inbound[x["id"]] += 1

    # 兜底：若仍有文章从未被任何 related 指向，替换某篇 donor 的最后一条。
    linked = set(inbound)
    for m in articles:
        if m["id"] in linked:
            continue
        donors = sorted(
            (a for a in articles if a["id"] != m["id"]),
            key=lambda a: (0 if a["company"] == m["company"] or a["category"] == m["category"] else 1,
                           inbound[a["id"]]),
        )
        for d in donors:
            ids = result[d["id"]]
            old = ids[-1]
            if inbound[old] > 1:
                inbound[old] -= 1
                ids[-1] = m["id"]
                inbound[m["id"]] += 1
                linked.add(m["id"])
                break
    return result


RELATED_BY_ID = _build_related_map()


def _norm_title(t):
    """去除空白与常见标点、统一小写（拉丁字母），用于标题近似比对。"""
    t = (t or "").strip().lower()
    t = re.sub(r'[\s\u3000，。、：:；;！!？?“”"\'‘’（）()【】\[\]《》<>—\-·•·.。/]+', "", t)
    return t


def validate_articles():
    """新增文章时的去重防护。

    检测的重复类型：
      1) 重复 id                       —— 硬错误（构建中止）
      2) 重复来源 URL                  —— 硬错误（同一条微信/官网原文被两次收录 = 几乎确定重复）
      3) 重复标题（中/英，精确）        —— 警告（标题完全相同 = 高概率重复）
      4) 同公司 + 同日 + 标题相似 >=60% —— 警告（捕捉「同一事件换不同来源」型重复，如 BCM3 微信稿 vs 雪球转载）
    仅警告不中止，便于人工确认；硬错误直接 SystemExit(1)，避免误部署。
    """
    errors, warnings = [], []
    seen_id, seen_url, seen_title_zh, seen_title_en = {}, {}, {}, {}

    for a in articles:
        aid = a["id"]
        # 1) 重复 id
        if aid in seen_id:
            errors.append(f"重复 id: '{aid}'（与 '{seen_id[aid]}' 冲突）")
        else:
            seen_id[aid] = aid
        # 2) 重复来源 URL
        url = (a.get("source_url") or "").strip()
        if url:
            if url in seen_url:
                errors.append(f"重复来源 URL: {url}（'{aid}' 与 '{seen_url[url]}' 疑似同一原文）")
            else:
                seen_url[url] = aid
        # 3) 重复标题（中文精确）
        tzh = _norm_title(a["title"])
        if tzh in seen_title_zh:
            warnings.append(f"重复标题(中): 「{a['title']}」—— '{aid}' 与 '{seen_title_zh[tzh]}' 标题完全相同")
        else:
            seen_title_zh[tzh] = aid
        # 3) 重复标题（英文精确）
        en = ARTICLES_EN.get(aid, {})
        ten = _norm_title(en.get("title", "")) if en else ""
        if ten:
            if ten in seen_title_en:
                warnings.append(f"重复标题(英): 「{en.get('title')}」—— '{aid}' 与 '{seen_title_en[ten]}' 标题完全相同")
            else:
                seen_title_en[ten] = aid

    # 4) 同公司 + 同日 + 标题相似（捕捉换来源的同类事件重复）
    for i in range(len(articles)):
        for j in range(i + 1, len(articles)):
            a, b = articles[i], articles[j]
            if a["company"] == b["company"] and a["date"] == b["date"]:
                ra = difflib.SequenceMatcher(None, _norm_title(a["title"]),
                                             _norm_title(b["title"])).ratio()
                rb = difflib.SequenceMatcher(None,
                                             _norm_title(ARTICLES_EN.get(a["id"], {}).get("title", "")),
                                             _norm_title(ARTICLES_EN.get(b["id"], {}).get("title", ""))).ratio()
                if ra >= 0.6 or rb >= 0.6:
                    warnings.append(
                        f"疑似同一事件: '{a['id']}' 与 '{b['id']}'（同公司 {a['company']} 同日 {a['date']}，"
                        f"标题相似度 {max(ra, rb):.0%}）—— 请确认是否为重复文章")

    if errors:
        print("✖ 去重校验失败（构建中止，未生成文件）：")
        for e in errors:
            print("   - " + e)
        raise SystemExit(1)
    if warnings:
        print("⚠ 去重校验警告（请确认是否为重复文章；构建继续）：")
        for w in warnings:
            print("   - " + w)
    else:
        print("✓ 去重校验通过：无重复 id / 来源 URL / 标题。")





def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


_IMG_DIMS = {}


def _img_dims(src):
    """返回本地图片真实 width/height 属性，防止布局偏移（CLS）；读不到时返回空串。"""
    if src in _IMG_DIMS:
        return _IMG_DIMS[src]
    dims = ""
    if isinstance(src, str) and src.startswith("/assets/"):
        p = os.path.join("assets", src[len("/assets/"):])
        if os.path.exists(p):
            try:
                from PIL import Image
                with Image.open(p) as im:
                    dims = f' width="{im.width}" height="{im.height}"'
            except Exception:
                dims = ""
    _IMG_DIMS[src] = dims
    return dims


# ---------------- SEO 摘要截断 ----------------
# 仅作用于 <title>/meta description/og:title 等搜索与社交展示位，不改正文。
# 英文目标 66 字符（含品牌后缀）、中文目标 42 字符；描述英文 158、中文 100。
TITLE_SUFFIX = " — CXDMO"


def _clean_snippet(s):
    return re.sub(r"\s+", " ", (s or "")).strip()


def _clip_at_boundary(text, limit, lang):
    """按句子/短语边界截断，避免 SERP 里被硬切。"""
    text = _clean_snippet(text)
    if len(text) <= limit:
        return text
    if lang == "en":
        marks = (". ", "; ", "! ", "? ")
    else:
        marks = ("。", "！", "？", "；", "，", "、")
    pos = max((text.rfind(mark, 0, limit) for mark in marks), default=-1)
    if pos >= limit * 0.55:
        cut = text[:pos + 1].rstrip()
        if not cut.endswith((".", "!", "?", "。", "！", "？")):
            cut = cut.rstrip(" ,;:，、；：") + "…"
        return cut
    if lang == "en":
        sp = text.rfind(" ", 0, limit)
        if sp >= limit * 0.55:
            return text[:sp].rstrip(" ,;:，、；：") + "…"
    return text[:limit - 1].rstrip(" ,;:，、；：") + "…"


def _anchor_text(a, lang, variant=0):
    """内链锚文本：取自然句读边界，不用硬截省略号；按 variant 变化长度以减少锚文本重复。"""
    t = _clean_snippet(a_title(a, lang))
    limit = (28, 36, 44)[variant % 3] if lang == "zh" else (48, 62, 78)[variant % 3]
    if len(t) <= limit:
        return t
    marks = ("，", "、", "；", "：", "（", " / ", " | ") if lang == "zh" else (", ", "; ", ": ", " - ", " | ")
    pos = max((t.rfind(m, 0, limit + 1) for m in marks), default=-1)
    if pos >= max(8, limit * 0.55):
        return t[:pos].rstrip(" ,;:，、；：/|-")
    # 无自然边界时用完整标题而非硬切加省略号
    return t


def seo_title(title, lang):
    """保留品牌后缀，截断过长标题；实体词尽量留在前半段。"""
    title = _clean_snippet(title)
    has_suffix = title.endswith(TITLE_SUFFIX)
    core = title[:-len(TITLE_SUFFIX)].strip() if has_suffix else title
    limit = (34 if lang == "zh" else 58) if has_suffix else (42 if lang == "zh" else 66)
    core = _clip_at_boundary(core, limit, lang)
    return core + TITLE_SUFFIX if has_suffix else core


def seo_desc(desc, lang):
    return _clip_at_boundary(desc, 100 if lang == "zh" else 158, lang)


def _render_body(body, lang="en"):
    """渲染文章正文：字符串 -> <p>；dict 块 -> 对应结构。

    支持的块：
      "纯文本"                                   —— 正文段落 <p>
      {"img": url, "caption": "..."}            —— 图片块 <figure class="art-img">
      {"video": {"cover": url, "url": url,      —— 视频块（微信原生视频无法外站直播，
                  "caption": "..."}}                故以封面+播放按钮引导跳转原文观看）
      {"h": "小节标题"}                          —— 小节标题 <h2>（.prose h2 已有样式）
      {"lead": "导语"}                           —— 导语段 <p class="lead">
      {"quote": "引语", "by": "发言人"}          —— 引语块 <blockquote>
      {"table": {"caption":"...", "head":[...],  —— 对比表 <div class="tbl-wrap">
                 "rows":[[...],[...]], "notes":"..."}}
      {"links": [{"text":"...", "id":"<文章id>"}, —— 正文语境化内链「延伸阅读」段
                 ...]}
    """
    out = []
    for item in body:
        if isinstance(item, dict) and item.get("h"):
            out.append(f'<h2>{esc(item["h"])}</h2>')
        elif isinstance(item, dict) and item.get("lead"):
            out.append(f'<p class="lead">{esc(item["lead"])}</p>')
        elif isinstance(item, dict) and item.get("quote"):
            qtext = esc(item["quote"])
            qby = item.get("by") or ""
            by_html = f'<footer>{esc(qby)}</footer>' if qby else ""
            out.append(f"<blockquote><p>{qtext}</p>{by_html}</blockquote>")
        elif isinstance(item, dict) and item.get("faq") is not None:
            out.append("")  # FAQ blocks are rendered separately via build_article (with JSON-LD)
        elif isinstance(item, dict) and item.get("img"):
            cap = item.get("caption") or ""
            cap_html = f'<figcaption>{esc(cap)}</figcaption>' if cap else ""
            out.append(
                f'<figure class="art-img"><img src="{esc(item["img"])}" '
                f'alt="{esc(cap)}"{_img_dims(item["img"])} loading="lazy" decoding="async">{cap_html}</figure>'
            )
        elif isinstance(item, dict) and item.get("video"):
            v = item["video"]
            cover = esc(v.get("cover", ""))
            cover_dims = _img_dims(v.get("cover", ""))
            url = esc(v.get("url", ""))
            cap = v.get("caption") or ""
            cap_html = (
                f'<figcaption>{esc(cap)} '
                f'<a href="{url}" target="_blank" rel="noopener">'
                f'{("观看视频（微信原生）" if "微信" not in cap else "观看视频")} ↗</a></figcaption>'
                if cap else
                f'<figcaption><a href="{url}" target="_blank" rel="noopener">'
                f'观看视频（微信原生）↗</a></figcaption>'
            )
            out.append(
                f'<figure class="art-video">'
                f'<a class="video-link" href="{url}" target="_blank" rel="noopener" '
                f'aria-label="{esc(cap)}">'
                f'<img src="{cover}" alt="{esc(cap)}"{cover_dims} loading="lazy" decoding="async">'
                f'<span class="play-btn" aria-hidden="true">▶</span>'
                f'</a>{cap_html}</figure>'
            )
        elif isinstance(item, dict) and item.get("table") is not None:
            tb = item["table"]
            cap = tb.get("caption") or ""
            head = tb.get("head", [])
            rows = tb.get("rows", [])
            notes = tb.get("notes") or ""
            thead = "".join(f"<th>{esc(h)}</th>" for h in head)
            thead_html = f"<thead><tr>{thead}</tr></thead>" if thead else ""
            body_rows = "".join(
                "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            cap_html = f'<div class="tbl-cap">{esc(cap)}</div>' if cap else ""
            notes_html = f'<div class="tbl-note">{esc(notes)}</div>' if notes else ""
            out.append(
                f'<div class="tbl-wrap">{cap_html}'
                f'<table class="cmp">{thead_html}<tbody>{body_rows}</tbody></table>'
                f"{notes_html}</div>"
            )
        elif isinstance(item, dict) and item.get("inline_link") is not None:
            # 正文靠前的语境衔接内链，避免所有内链堆在文末
            il = item["inline_link"]
            label = "相关报道：" if lang == "zh" else "Related coverage: "
            out.append(
                f'<p class="inline-xref">{label}'
                f'<a href="{lang_path(lang, "articles/" + il["id"] + ".html")}">{esc(il["text"])}</a></p>'
            )
        elif isinstance(item, dict) and item.get("links") is not None:
            # 正文语境化内链：渲染成「延伸阅读」行内链接，指向站内文章
            label = "延伸阅读：" if lang == "zh" else "Related reading: "
            chips = " · ".join(
                f'<a href="{lang_path(lang, "articles/" + lk["id"] + ".html")}">{esc(lk["text"])}</a>'
                for lk in item["links"] if lk.get("id") and lk.get("text")
            )
            out.append(f'<p class="body-xref">{label}{chips}</p>')
        elif isinstance(item, dict) and item.get("p") is not None:
            out.append(f"<p>{esc(item['p'])}</p>")
        else:
            out.append(f"<p>{esc(item)}</p>")
    return out


def _extract_faq(body):
    """从正文块中提取所有 FAQ 条目（{"faq":[{"q":, "a":}, ...}]）。"""
    faqs = []
    for item in body:
        if isinstance(item, dict) and isinstance(item.get("faq"), list):
            faqs.extend(item["faq"])
    return faqs


def render_faq(lang, faqs):
    if not faqs:
        return ""
    head = "常见问题" if lang == "zh" else "FAQ"
    items = "".join(
        f'<div class="faq-item"><h3>{esc(f.get("q", ""))}</h3><p>{esc(f.get("a", ""))}</p></div>'
        for f in faqs)
    return f'<section class="faq"><h2>{head}</h2>{items}</section>'


def faq_jsonld(faqs):
    if not faqs:
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f.get("q", ""),
             "acceptedAnswer": {"@type": "Answer", "text": f.get("a", "")}}
            for f in faqs
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def date_cn(d):
    if len(d) == 7:
        return f"{d[:4]} 年 {int(d[5:7])} 月"
    return f"{d[:4]} 年 {int(d[5:7])} 月 {int(d[8:10])} 日"


def date_en(d):
    if len(d) == 7:
        return f"{MONTHS[int(d[5:7]) - 1]} {d[:4]}"
    return f"{MONTHS[int(d[5:7]) - 1]} {int(d[8:10])}, {d[:4]}"


def date_of(d, lang):
    return date_en(d) if lang == "en" else date_cn(d)


def date_iso(d):
    return d if len(d) == 10 else d + "-01"


# ---- 按语言取字段 ----
def a_title(a, lang):
    return ARTICLES_EN[a["id"]]["title"] if lang == "en" else a["title"]


def a_summary(a, lang):
    return ARTICLES_EN[a["id"]]["summary"] if lang == "en" else a["summary"]


def a_body(a, lang):
    return ARTICLES_EN[a["id"]]["body"] if lang == "en" else a["body"]


def a_company(a, lang):
    return CO_EN.get(a["company"], a["company"]) if lang == "en" else a["company"]


def a_cat(a, lang):
    return CAT_EN.get(a["category"], a["category"]) if lang == "en" else a["category"]


def a_source(a, lang):
    if lang == "en":
        return ARTICLES_EN.get(a["id"], {}).get("source", a["source"])
    return a["source"]


def a_source_url(a, lang):
    if lang == "en":
        return ARTICLES_EN.get(a["id"], {}).get("source_url", a["source_url"])
    return a["source_url"]


def g_of(company):
    for c in COMPANIES:
        if company in c["name"] or c["name"] in company:
            return c["group"]
    if company == "新药动态":
        return "新药动态"
    return "行业观察"


def g_of_lang(company, lang):
    g = g_of(company)
    return GROUP_EN.get(g, g) if lang == "en" else g


def co_matches(company, co_name):
    return company in co_name or co_name in company


def company_hub_id(company_raw):
    """把文章里的 company 字段映射到追踪企业档案 id（用于静态公司 hub 内链）。"""
    for c in COMPANIES:
        if co_matches(company_raw, c["name"]):
            return c["id"]
    return None


def company_hub_path(lang, company_raw):
    cid = company_hub_id(company_raw)
    return lang_path(lang, f"companies/{cid}.html") if cid else None


def _build_body_xref_map():
    """每篇挑 3 条语境化正文内链，与 related 三卡互补，并做入链均衡与零入链兜底。"""
    result = {}
    inbound = Counter()
    # 手工写了 {"links":...} 的文章使用自己的语境化内链，不参与自动 xref 的选出/兜底
    manual_ids = {a["id"] for a in articles
                  if any(isinstance(b, dict) and b.get("links") is not None for b in a_body(a, "zh"))}
    for a in articles:
        if a["id"] in manual_ids:
            result[a["id"]] = []
            continue
        used = set(RELATED_BY_ID.get(a["id"], []))
        ai = SERIES_IDS.index(a["id"]) if a["id"] in SERIES_IDS else -1
        cid = company_hub_id(a["company"])

        def score(x):
            s = 0.0
            if x["company"] == a["company"]:
                s += 8
            elif cid and company_hub_id(x["company"]) == cid:
                s += 4
            if x["category"] == a["category"]:
                s += 4
            xi = SERIES_IDS.index(x["id"]) if x["id"] in SERIES_IDS else -1
            if ai >= 0 and xi >= 0:
                s += 5 if abs(ai - xi) <= 2 else 2
            gap = abs(_date_num(a["date"]) - _date_num(x["date"]))
            if gap <= 30:
                s += 3
            elif gap <= 120:
                s += 2
            elif gap <= 365:
                s += 1
            if x["id"] in used:
                s -= 100  # 正文内链尽量与底部 related 三卡互补，扩大内链覆盖面
            s -= min(inbound[x["id"]], 15) * 0.65
            s += _jitter(a["id"] + "|xref", x["id"])
            return s

        picks = sorted((x for x in articles if x["id"] != a["id"]), key=score, reverse=True)[:3]
        result[a["id"]] = [x["id"] for x in picks]
        for x in picks:
            inbound[x["id"]] += 1

    # 兜底：多轮迭代，若仍有文章从未被任何正文内链指向，从高入链 donor 中换出一条
    # （要求被换出目标入链 >=2，避免制造新的零入链）。
    by_id = {a["id"]: a for a in articles}
    for _ in range(4):
        zeros = [m["id"] for m in articles if inbound[m["id"]] == 0]
        if not zeros:
            break
        for mid in zeros:
            m = by_id[mid]
            donors = sorted(
                (a for a in articles if a["id"] != mid and a["id"] not in manual_ids),
                key=lambda a: (0 if a["company"] == m["company"] or a["category"] == m["category"] else 1,
                               inbound[a["id"]]),
            )
            for d in donors:
                ids = result[d["id"]]
                if mid in ids:
                    break
                ci = max(range(len(ids)), key=lambda i: inbound[ids[i]])
                old = ids[ci]
                if inbound[old] >= 2 and old != mid:
                    inbound[old] -= 1
                    ids[ci] = mid
                    inbound[mid] += 1
                    break
    return result


BODY_XREF_BY_ID = _build_body_xref_map()


# ---- 语言上下文 ----
T = {
    "zh": {
        "nav": [("index.html", "首页", "Home"), ("news.html", "资讯", "News"),
                ("companies.html", "企业", "Companies"), ("capacity.html", "数据库", "Data"),
                ("topics.html", "专题", "Reports"), ("metrics.html", "指标", "Metrics"), ("about.html", "关于", "About")],
        "hero_kicker": "CXDMO INDUSTRY NEWS · 行业资讯门户",
        "hero_h1": "追踪全球 CXDMO 产业脉动",
        "hero_sub": '聚焦药明康德、药明生物、药明合联、康龙化成、凯莱英、博腾等中国 CXDMO 龙头，<br class="br">以及三星生物、Lonza 等全球前沿 CDMO 的财报、产能、并购与合作动态。',
        "stats": [("10", "追踪企业"), ("{n}", "收录资讯"), ("5", "板块 · 药明系/国内/海外/观察/新药")],
        "top": "头条要闻", "top_en": "Top Story", "latest": "最新资讯", "latest_en": "Latest",
        "insight": "行业观察", "insight_en": "Insight", "newdrug": "新药动态", "newdrug_en": "New Drugs", "all_news": "全部资讯 →",
        "news_h1": "全部资讯", "news_h1_en": "News",
        "news_sub": "共收录 {n} 篇行业资讯，按企业板块与分类筛选浏览。",
        "seg": "板块", "catlabel": "分类", "search": "搜索",
        "search_ph": "输入关键词，如：ADC、多肽、产能…",
        "empty": "没有匹配的资讯。",
        "groups": ["全部", "药明系", "国内 CXDMO", "海外前沿", "行业观察", "新药动态"],
        "cat_all": "全部",
        "co_h1": "企业名录", "co_h1_en": "Companies",
        "co_sub": "追踪 10 家全球代表性 CXDMO 企业：药明系三驾马车、国内 CXDMO 主力、海外前沿巨头与 AI 制药新势力。",
        "co_news": "资讯 {n} 篇 →", "related": "相关资讯", "related_en": "Related",
        "ticker": "股票代码", "hq": "总部", "visit": "访问官网 ↗",
        "about_h1": "关于本站", "about_h1_en": "About",
        "about_sub": "cxdmo.com — CXDMO 行业资讯门户。",
        "read": "阅读全文 →", "source": "来源：", "home": "首页", "news_crumb": "资讯",
        "art_note": "本文基于公开报道整理，原始来源：{s} · 仅供行业资讯参考，不构成投资建议。",
        "footer_about": "CXDMO（Contract X Development & Manufacturing Organization）资讯门户，追踪药明系、康龙化成、凯莱英、博腾与全球 CXDMO 前沿动态。",
        "footer_cols": "栏目", "footer_decl": "内容声明",
        "footer_decl_text": f"本站内容基于公开报道与企业公告整理，仅供行业资讯参考，不构成任何投资建议。如内容涉及版权问题，请联系 {CONTACT_EMAIL}。",
        "footer_contact": "侵权联系",
        "footer_links": "友情链接",
        "site_title": "CXDMO 资讯 — 追踪全球 CXDMO 产业脉动",
        "site_desc": "CXDMO 行业资讯门户：聚焦药明康德、药明生物、药明合联、康龙化成、凯莱英、博腾等中国 CXDMO 企业，以及三星生物、Lonza 等全球 CXDMO 前沿动态。",
        "news_title": "全部资讯 — CXDMO",
        "news_desc": "CXDMO 行业资讯列表：按企业与分类筛选浏览药明系、国内 CXDMO 与海外前沿动态。",
        "co_title": "企业名录 — CXDMO",
        "co_desc": "药明康德、药明生物、药明合联、康龙化成、凯莱英、博腾、三星生物、Lonza 企业档案与最新动态。",
        "about_title": "关于本站 — CXDMO",
        "about_desc": "CXDMO 资讯门户：站点定位、覆盖范围与内容来源说明。",
        "cap_h1": "CDMO 产能数据库", "cap_h1_en": "Capacity",
        "cap_sub": "全球主要 CXDMO 生物反应器产能对比（截至 {asof}），含基地、技术平台与近期扩产；未公开聚合产能者已标注反应器规格。",
        "cap_sub_en": "",
        "cap_total": "已知在产/规划产能合计", "cap_total_en": "Known capacity (sum)",
        "cap_asof": "数据截至", "cap_asof_en": "As of",
        "cap_source": "来源", "cap_source_en": "Source",
        "cap_related": "相关动态", "cap_related_en": "Related",
        "cap_note_title": "数据说明", "cap_note_title_en": "Notes",
        "cap_note": "产能数值来自各公司官网、财报与官方新闻稿（{asof}）。带「未公开聚合」者表示公司未披露单一总产能，仅列出反应器规格；标 * 为非生物药 CDMO（药明康德以小分子 CRDMO 为主、英矽智能为 AI 药物发现），仅供对照。",
        "metrics_h1": "CDMO 关键指标 2026", "metrics_h1_en": "Key Metrics 2026",
        "metrics_sub": "一份可被引用的行业快照：汇总 cxdmo.com 追踪的 CXDMO 企业 2026 年关键经营信号——营收与订单、产能与新模态、并购与合作，每条均链接原始报道。",
        "metrics_asof": "数据截至",
        "metrics_band_title": "关键数字",
        "metrics_section": "企业关键信号", "metrics_section_en": "Company Signals",
        "metrics_company": "企业", "metrics_ticker": "代码", "metrics_signal": "2026 关键信号", "metrics_latest": "最新", "metrics_src": "来源",
        "metrics_note_title": "数据说明",
        "metrics_note": "本页信号取自 cxdmo.com 对各公司的「最新一篇」报道摘要；数值以各公司财报、公告与主流财经/行业媒体公开报道为准，每条均附原始来源链接。产能口径见「数据库」页。",
        "metrics_cite_title": "引用与来源",
        "metrics_cite": "本页为 cxdmo.com 编辑部整理的 CXDMO 行业数据快照，数据来自公司财报、公告与公开报道（每条附来源）。如需引用，请注明：cxdmo.com · CXDMO 关键指标 2026。",
    },
    "en": {
        "nav": [("index.html", "Home", ""), ("news.html", "News", ""),
                ("companies.html", "Companies", ""), ("capacity.html", "Data", ""),
                ("topics.html", "Reports", ""), ("metrics.html", "Metrics", ""), ("about.html", "About", "")],
        "hero_kicker": "CXDMO INDUSTRY NEWS",
        "hero_h1": "Tracking the Global CXDMO Pulse",
        "hero_sub": 'Covering WuXi AppTec, WuXi Biologics, WuXi XDC, Pharmaron, Asymchem and Porton — China\u2019s CXDMO leaders —<br class="br">plus Samsung Biologics, Lonza and the global CDMO frontier: results, capacity, M&A and partnerships.',
        "stats": [("10", "Companies Tracked"), ("{n}", "Stories"), ("5", "Segments · WuXi / Domestic / Global / Insight / New Drugs")],
        "top": "Top Story", "top_en": "", "latest": "Latest", "latest_en": "",
        "insight": "Insight", "insight_en": "", "newdrug": "New Drugs", "newdrug_en": "", "all_news": "All News →",
        "news_h1": "All News", "news_h1_en": "",
        "news_sub": "{n} industry stories, filterable by segment, category and keyword.",
        "seg": "Segment", "catlabel": "Category", "search": "Search",
        "search_ph": "Keywords, e.g. ADC, peptide, capacity…",
        "empty": "No matching stories.",
        "groups": ["All", "WuXi Group", "Domestic", "Global", "Insight", "New Drugs"],
        "cat_all": "All",
        "co_h1": "Companies", "co_h1_en": "",
        "co_sub": "Tracking 10 representative global CXDMOs: the WuXi trio, China\u2019s domestic leaders, global frontier giants and an AI-native drug discoverer.",
        "co_news": "{n} stories →", "related": "Related", "related_en": "",
        "ticker": "Ticker", "hq": "HQ", "visit": "Official Website ↗",
        "about_h1": "About", "about_h1_en": "",
        "about_sub": "cxdmo.com — the CXDMO industry news portal.",
        "cap_h1": "CDMO Capacity Database", "cap_h1_en": "",
        "cap_sub": "Global CXDMO bioreactor capacity comparison (as of {asof}), covering sites, modalities and recent expansion. Companies without a published aggregate show reactor specs instead.",
        "cap_sub_en": "",
        "cap_total": "Known capacity (sum)", "cap_total_en": "",
        "cap_asof": "As of", "cap_asof_en": "",
        "cap_source": "Source", "cap_source_en": "",
        "cap_related": "Related", "cap_related_en": "",
        "cap_note_title": "Notes", "cap_note_title_en": "",
        "cap_note": "Figures are sourced from company websites, filings and official releases (as of {asof}). 'Not aggregated' means no single total capacity is disclosed — only reactor specs are listed. Entries marked * are not biologics CDMOs (WuXi AppTec is small-molecule CRDMO-led; Insilico is AI drug discovery) and are shown for reference only.",
        "read": "Read More →", "source": "Source: ",
        "home": "Home", "news_crumb": "News",
        "art_note": "This article is compiled from public reporting. Original source: {s} · For industry reference only; not investment advice.",
        "footer_about": "CXDMO (Contract X Development & Manufacturing Organization) news portal — tracking the WuXi group, Pharmaron, Asymchem, Porton and the global CXDMO frontier.",
        "footer_cols": "Sections", "footer_decl": "Disclaimer",
        "footer_decl_text": f"Content on this site is compiled from public reports and company announcements, for industry reference only, and does not constitute investment advice. For copyright concerns, contact {CONTACT_EMAIL}.",
        "footer_contact": "Contact",
        "footer_links": "Friendly Links",
        "site_title": "CXDMO News — Tracking the Global CXDMO Pulse",
        "site_desc": "The CXDMO industry news portal: WuXi AppTec, WuXi Biologics, WuXi XDC, Pharmaron, Asymchem, Porton, plus Samsung Biologics, Lonza and the global CDMO frontier.",
        "news_title": "All News — CXDMO",
        "news_desc": "All CXDMO industry stories, filterable by company segment and category.",
        "co_title": "Companies — CXDMO",
        "co_desc": "Profiles and latest updates for WuXi AppTec, WuXi Biologics, WuXi XDC, Pharmaron, Asymchem, Porton, Samsung Biologics and Lonza.",
        "about_title": "About — CXDMO",
        "about_desc": "CXDMO news portal: positioning, coverage and content sources.",
        "metrics_h1": "CDMO Key Metrics 2026", "metrics_h1_en": "",
        "metrics_sub": "A citable industry snapshot: the 2026 key operating signals of the CXDMOs tracked by cxdmo.com — revenue & orders, capacity & new modalities, M&A & partnerships — each linked to its original report.",
        "metrics_asof": "As of",
        "metrics_band_title": "Key Figures",
        "metrics_section": "Company Signals", "metrics_section_en": "",
        "metrics_company": "Company", "metrics_ticker": "Ticker", "metrics_signal": "2026 Key Signal", "metrics_latest": "Latest", "metrics_src": "Source",
        "metrics_note_title": "Notes",
        "metrics_note": "Each signal is the summary of cxdmo.com's latest story on that company. Figures follow each company's filings, announcements and mainstream financial/industry reporting; every row links to its original source. Capacity figures follow the 'Data' page.",
        "metrics_cite_title": "Citation & Sources",
        "metrics_cite": "This page is a CXDMO industry data snapshot compiled by the cxdmo.com editorial team from company filings, announcements and public reporting (each with a source link). To cite, please attribute: cxdmo.com · CDMO Key Metrics 2026.",
    },
}

ABOUT_EN = '''
<section class="page-head">
  <div class="wrap">
    <h1>About <span></span></h1>
    <p>cxdmo.com — the CXDMO industry news portal.</p>
  </div>
</section>
<main class="wrap">
  <div class="prose">
    <h2>What is a CXDMO?</h2>
    <p>CXDMO is an umbrella term for CRDMOs (Contract Research, Development and Manufacturing Organizations) and related pharmaceutical outsourcing business models. It spans the full value chain — from drug discovery and process development through preclinical and clinical research to commercial manufacturing — and is the hub connecting biotech, pharma and capacity in the innovation ecosystem.</p>
    <p>With the new-molecule wave in ADC/XDC, the boom in peptides and oligonucleotides (TIDES), and the geographic restructuring of global capacity, the CXDMO industry is being reshaped: Chinese leaders compete on cost, speed and integration, while Western giants respond with M&A and refocusing.</p>
    <h2>What We Cover</h2>
    <p>CXDMO (cxdmo.com) is an independent industry news portal tracking:</p>
    <ul>
      <li><b>The WuXi Group</b>: WuXi AppTec (small-molecule CRDMO), WuXi Biologics (large-molecule CRDMO), WuXi XDC (ADC/XDC CRDMO)</li>
      <li><b>Domestic CXDMOs</b>: Pharmaron, Asymchem, Porton Pharma / Porton Bio</li>
      <li><b>Global Frontier</b>: Samsung Biologics, Lonza</li>
    </ul>
    <p>Coverage spans financial results, capacity expansion, M&amp;A and integration, strategic partnerships, regulatory qualifications and industry trend analysis.</p>
    <h2>Sources &amp; Updates</h2>
    <p>Content is compiled from company press releases, listed-company announcements and reporting by mainstream financial and industry media, with the original source cited on every story. Content from closed channels such as WeChat official accounts is captured via equivalent public press releases and authoritative republications.</p>
    <p>The site is static by architecture, generated by a local build script, and suited to static hosting platforms such as Cloudflare Pages.</p>
    <h2>Disclaimer</h2>
    <p>All content is for industry reference only and does not constitute investment advice. Data and facts are subject to official company disclosures. For copyright concerns, contact <a href="mailto:mdvrinsider@gmail.com">mdvrinsider@gmail.com</a>.</p>
  </div>
</main>'''


def lang_path(lang, p):
    """根路径绝对 URL。默认英文在根，中文在 /zh/（从任意子目录页面引用均正确）"""
    return f"/{p}" if lang == "en" else f"/zh/{p}"


def canonical_path(lang, p):
    if p == "index.html":
        return f"{DOMAIN}/" if lang == "en" else f"{DOMAIN}/zh/"
    return f"{DOMAIN}{lang_path(lang, p)}"


def hreflang_tags(lang, p):
    en = f"{DOMAIN}/" if p == "index.html" else f"{DOMAIN}/{p}"
    zh = f"{DOMAIN}/zh/" if p == "index.html" else f"{DOMAIN}/zh/{p}"
    return (f'<link rel="alternate" hreflang="zh-CN" href="{zh}">\n'
            f'<link rel="alternate" hreflang="en" href="{en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{en}">')


# 语言切换：点击写入 cxdmo_lang Cookie 记忆用户选择（普通字符串，非 f-string，避免 {} 被解析）
LANG_SWITCH_SCRIPT = '''<script>
document.querySelectorAll('.lang-switch').forEach(function(el){
  el.addEventListener('click', function(){
    document.cookie = 'cxdmo_lang=' + el.dataset.lang + '; path=/; max-age=31536000; samesite=lax';
  });
});
</script>'''


# ---------------- JSON-LD 结构化数据 ----------------
OG_IMG = f"{DOMAIN}/assets/og-image.png"


def _jsonld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False, separators=(",", ":"))}</script>'


def org_website_jsonld(lang):
    """全站 Organization + WebSite JSON-LD：搜索引擎品牌识别与 Bing 知识图谱。"""
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{DOMAIN}/#organization",
                "name": "CXDMO",
                "url": f"{DOMAIN}/",
                "logo": {"@type": "ImageObject", "url": OG_IMG},
                "description": T[lang]["footer_about"],
                "email": CONTACT_EMAIL,
                "contactPoint": {
                    "@type": "ContactPoint",
                    "contactType": "editorial",
                    "email": CONTACT_EMAIL,
                    "availableLanguage": ["en", "zh-CN"],
                },
            },
            {
                "@type": "WebSite",
                "@id": f"{DOMAIN}/#website",
                "name": "CXDMO",
                "url": f"{DOMAIN}/",
                "inLanguage": "en" if lang == "en" else "zh-CN",
                "publisher": {"@id": f"{DOMAIN}/#organization"},
                "copyrightNotice": "© 2026 cxdmo.com · CXDMO Insight",
            },
        ],
    }
    return _jsonld(data)


def breadcrumb_jsonld(lang, trail):
    """通用面包屑 JSON-LD。trail: [(显示名, 页面路径), ...]，含首页。"""
    items = [
        {"@type": "ListItem", "position": i,
         "name": name, "item": canonical_path(lang, path)}
        for i, (name, path) in enumerate(trail, 1)
    ]
    return _jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList",
                    "itemListElement": items})


def article_jsonld(lang, a):
    """文章页 NewsArticle + BreadcrumbList JSON-LD（含出处/实体信号，供 GEO 引用）。"""
    url = f"{DOMAIN}{lang_path(lang, 'articles/' + a['id'] + '.html')}"
    in_lang = "en" if lang == "en" else "zh-CN"
    src_url = a_source_url(a, lang)
    src_name = a_source(a, lang)
    article_img = f"{DOMAIN}/assets/img/{a['id']}{'-en' if lang == 'en' else ''}.png"

    entity = None
    cid = company_hub_id(a["company"])
    if cid:
        c = next((x for x in COMPANIES if x["id"] == cid), None)
        if c:
            entity = {"@type": "Organization",
                      "name": c["name_en"] if lang == "en" else c["name"],
                      "url": c["site"], "sameAs": c["site"]}

    article = {
        "@type": "NewsArticle",
        "@id": url + "#article",
        "identifier": a["id"],
        "headline": a_title(a, lang),
        "description": a_summary(a, lang),
        "datePublished": date_iso(a["date"]),
        "dateModified": date_iso(a["date"]),
        "inLanguage": in_lang,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "image": [article_img, OG_IMG],
        "author": {"@type": "Organization", "name": "CXDMO Editorial",
                   "url": f"{DOMAIN}{lang_path(lang, 'about.html')}"},
        "publisher": {"@type": "Organization", "name": "CXDMO", "url": DOMAIN,
                      "logo": {"@type": "ImageObject", "url": OG_IMG}},
        "articleSection": a_cat(a, lang),
        "keywords": f"{a_company(a, lang)}, {a_cat(a, lang)}, CXDMO",
        "isAccessibleForFree": True,
        "speakable": {"@type": "SpeakableSpecification",
                      "cssSelector": ["h1", ".prose .lead"]},
        "isPartOf": [
            {"@type": "WebSite", "@id": f"{DOMAIN}/#website"},
            {"@type": "CollectionPage", "@id": f"{DOMAIN}{lang_path(lang, 'news.html')}#collection"},
        ],
    }
    if src_url:
        article["citation"] = [src_url]
        article["sameAs"] = [src_url]
        article["isBasedOn"] = {"@type": "CreativeWork", "name": src_name, "url": src_url}
    if entity:
        article["about"] = [entity]
        article["mentions"] = [entity]

    crumb_third_path = company_hub_path(lang, a["company"]) or lang_path(lang, "news.html")
    crumb_third_name = a_company(a, lang) if cid else T[lang]["news_crumb"]
    data = {
        "@context": "https://schema.org",
        "@graph": [
            article,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": T[lang]["home"],
                     "item": f"{DOMAIN}{lang_path(lang, 'index.html')}"},
                    {"@type": "ListItem", "position": 2, "name": T[lang]["news_crumb"],
                     "item": f"{DOMAIN}{lang_path(lang, 'news.html')}"},
                    {"@type": "ListItem", "position": 3, "name": crumb_third_name,
                     "item": f"{DOMAIN}{crumb_third_path}"},
                ],
            },
        ],
    }
    return _jsonld(data)


def companies_jsonld(lang):
    """企业名录页 ItemList JSON-LD（10 家追踪企业，指向静态 hub 页）。"""
    items = []
    for i, c in enumerate(COMPANIES, 1):
        name = c["name_en"] if lang == "en" else c["name"]
        hub = f"{DOMAIN}{lang_path(lang, 'companies/' + c['id'] + '.html')}"
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": name,
            "url": hub,
            "item": {"@type": "Organization", "name": name, "url": hub, "sameAs": c["site"]},
        })
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": T[lang]["co_h1"],
        "numberOfItems": len(items),
        "itemListElement": items,
    }
    return _jsonld(data)


def news_jsonld(lang):
    """资讯列表页 CollectionPage + ItemList：让爬虫/LLM 看到完整文章清单。"""
    elements = [
        {"@type": "ListItem", "position": i,
         "name": a_title(a, lang),
         "url": f"{DOMAIN}{lang_path(lang, 'articles/' + a['id'] + '.html')}"}
        for i, a in enumerate(articles, 1)
    ]
    url = f"{DOMAIN}{lang_path(lang, 'news.html')}"
    return _jsonld({
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": url + "#collection",
        "url": url,
        "name": T[lang]["news_h1"],
        "inLanguage": "en" if lang == "en" else "zh-CN",
        "mainEntity": {"@type": "ItemList", "numberOfItems": len(elements),
                       "itemListElement": elements},
    })


def about_jsonld(lang):
    url = f"{DOMAIN}{lang_path(lang, 'about.html')}"
    return _jsonld({
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "@id": url + "#about",
        "url": url,
        "name": T[lang]["about_title"],
        "inLanguage": "en" if lang == "en" else "zh-CN",
        "description": T[lang]["about_desc"],
        "publisher": {"@id": f"{DOMAIN}/#organization"},
    })


def company_hub_jsonld(lang, c):
    """公司 hub 页：Organization + ItemList（该公司全部报道）。"""
    name = c["name_en"] if lang == "en" else c["name"]
    url = f"{DOMAIN}{lang_path(lang, 'companies/' + c['id'] + '.html')}"
    own = [a for a in articles if co_matches(a["company"], c["name"])]
    elements = [
        {"@type": "ListItem", "position": i, "name": a_title(a, lang),
         "url": f"{DOMAIN}{lang_path(lang, 'articles/' + a['id'] + '.html')}"}
        for i, a in enumerate(own, 1)
    ]
    return _jsonld({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "ProfilePage", "@id": url + "#profile", "url": url,
             "name": name, "inLanguage": "en" if lang == "en" else "zh-CN",
             "mainEntity": {"@type": "Organization", "name": name,
                            "identifier": c["ticker"], "url": c["site"], "sameAs": c["site"]}},
            {"@type": "ItemList", "name": f"{name} — {T[lang]['related']}",
             "numberOfItems": len(elements), "itemListElement": elements},
        ],
    })


# Google Analytics 4（GA）跟踪代码挂钩；GA_MEASUREMENT_ID 留空时不加载
GA_SNIPPET = '''<script async src="https://www.googletagmanager.com/gtag/js?id=__MID__"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","__MID__");</script>'''

def ga_head():
    """返回 GA4 gtag 跟踪代码；未配置 Measurement ID 时返回空字符串（不加载）。"""
    if not GA_MEASUREMENT_ID or GA_MEASUREMENT_ID.startswith("G-XXXX"):
        return ""
    return GA_SNIPPET.replace("__MID__", esc(GA_MEASUREMENT_ID))


def page(lang, title, desc, active, content, p="index.html", extra_head=""):
    t = T[lang]
    # 搜索/社交展示位统一截断；正文与 JSON-LD 仍使用完整原始标题与摘要。
    title, desc = seo_title(title, lang), seo_desc(desc, lang)
    # 首图（LCP 候选）立即加载，其余图片保持懒加载
    if 'loading="lazy"' in content:
        content = content.replace('loading="lazy"', 'loading="eager" fetchpriority="high"', 1)
    nav = "".join(
        f'<a href="{lang_path(lang, h)}"{" class=\"active\"" if h == active else ""}>{label}{f"<span>{en}</span>" if en else ""}</a>'
        for h, label, en in t["nav"])
    alt = "zh" if lang == "en" else "en"
    alt_label = "中文" if lang == "en" else "EN"
    og_type = "article" if p.startswith("articles/") else "website"
    og_locale = "en_US" if lang == "en" else "zh_CN"
    if p.startswith("articles/"):
        slug = p[len("articles/"):-len(".html")]
        og_img = f"{DOMAIN}/assets/img/{slug}{'-en' if lang == 'en' else ''}.png"
        og_image_alt = esc(title)
    else:
        og_img = OG_IMG
        og_image_alt = "CXDMO — Tracking the Global CXDMO Pulse"
    # 静态页自动补面包屑；文章页与公司 hub 已在各自 extra_head 中提供完整三级链路。
    if (p not in ("index.html", "404.html") and not p.startswith("articles/")
            and "BreadcrumbList" not in extra_head):
        crumb_label = next((label for h, label, _ in t["nav"] if h == p), "")
        if not crumb_label and p.startswith("companies/"):
            crumb_label = t["nav"][2][1]
        if crumb_label:
            extra_head += breadcrumb_jsonld(lang, [(t["home"], "index.html"), (crumb_label, p)])
    return f'''<!DOCTYPE html>
<html lang="{'en' if lang == 'en' else 'zh-CN'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#0a5c8c">
<meta name="author" content="CXDMO Editorial">
{"" if p == "404.html" else '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical_path(lang, p)}">
{hreflang_tags(lang, p)}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:url" content="{canonical_path(lang, p)}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_image_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="{og_image_alt}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
{ga_head()}
{org_website_jsonld(lang)}
{extra_head}
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{lang_path(lang, 'index.html')}"><span class="logo-mark">CX</span><span class="logo-text">CXDMO<em>.com</em></span></a>
    <div class="nav-right">
      <a class="lang-switch" href="{lang_path(alt, p)}" data-lang="{alt}">{alt_label}</a>
      <nav class="main-nav">{nav}</nav>
    </div>
  </div>
</header>
{content}
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <div class="logo footer-logo"><span class="logo-mark">CX</span><span class="logo-text light">CXDMO</span></div>
      <p>{t["footer_about"]}</p>
    </div>
      <div class="footer-col">
        <h4>{t["footer_cols"]}</h4>
        <a href="{lang_path(lang, 'news.html')}">{t["nav"][1][1]}</a>
        <a href="{lang_path(lang, 'companies.html')}">{t["nav"][2][1]}</a>
        <a href="{lang_path(lang, 'capacity.html')}">{t["nav"][3][1]}</a>
        <a href="{lang_path(lang, 'topics.html')}">{t["nav"][4][1]}</a>
        <a href="{lang_path(lang, 'metrics.html')}">{t["nav"][5][1]}</a>
      </div>
    <div class="footer-col">
      <h4>{t["footer_decl"]}</h4>
      <p class="small">{t["footer_decl_text"]}</p>
    </div>
  </div>
  {friendly_links(lang)}
  <div class="wrap footer-bottom"><span>© 2026 cxdmo.com · CXDMO Insight</span><span class="sep">·</span><span>{t["footer_contact"]}: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></span></div>
</footer>
{LANG_SWITCH_SCRIPT}
</body>
</html>'''


def friendly_links(lang):
    """页脚“友情链接”区：链接到各追踪企业的官方站点（复用 COMPANIES 的 site 字段）。"""
    t = T[lang]
    items = "".join(
        f'<a href="{esc(c["site"])}" target="_blank" rel="noopener noreferrer">'
        f'{esc(c["name_en"] if lang == "en" else c["name"])}</a>'
        for c in COMPANIES)
    return (f'<div class="wrap footer-links">'
            f'<span class="fl-label">{esc(t["footer_links"])}</span>'
            f'<nav class="fl-nav">{items}</nav>'
            f'</div>')


def tag(lang, company):
    """追踪企业标签指向静态可索引 hub；其余标签渲染为纯文本，避免产生被 robots 禁止的 ?company= 内链。"""
    color = COMPANY_COLORS.get(company, "#5b6b7a")
    label = a_company({"company": company}, lang)
    hub = company_hub_path(lang, company)
    if hub:
        return f'<a class="tag" href="{hub}" style="--tag-color:{color}">{esc(label)}</a>'
    return f'<span class="tag" style="--tag-color:{color}">{esc(label)}</span>'


def card(lang, a, featured=False):
    t = T[lang]
    cls = "card featured" if featured else "card"
    inner = f'''
        <div class="card-top">{tag(lang, a["company"])}<span class="cat">{esc(a_cat(a, lang))}</span></div>
        <h3 class="card-title"><a href="{lang_path(lang, f'articles/{a["id"]}.html')}">{esc(a_title(a, lang))}</a></h3>
        <p class="card-sum">{esc(a_summary(a, lang))}</p>
        <div class="card-meta"><time>{date_of(a["date"], lang)}</time><span class="more">{t["read"]}</span></div>'''
    return f'<article class="{cls}">{inner}</article>'


# ---------------- 首页 ----------------
def build_index(lang):
    t = T[lang]
    head = articles[0]
    rest = articles[1:7]
    co_chips = "".join(
        f'<a class="chip" href="{lang_path(lang, "companies/" + c["id"] + ".html")}"'
        f' style="--tag-color:{COMPANY_COLORS.get(c["name"], "#0a5c8c")}">{esc(c["name_en"] if lang == "en" else c["name"])}</a>'
        for c in COMPANIES)
    industry = [a for a in articles if a["company"] == "行业观察"][:2]
    newdrug = [a for a in articles if a["company"] == "新药动态"][:2]
    stats = "".join(f'<div class="stat"><b>{v.replace("{n}", str(len(articles)))}</b><span>{k}</span></div>'
                    for v, k in t["stats"])
    content = f'''
<section class="hero">
  <div class="wrap">
    <p class="hero-kicker">{t["hero_kicker"]}</p>
    <h1>{t["hero_h1"]}</h1>
    <p class="hero-sub">{t["hero_sub"]}</p>
    <div class="hero-stats">{stats}</div>
    <div class="hero-chips">{co_chips}</div>
  </div>
</section>
<main class="wrap">
  <section class="section">
    <div class="section-head"><h2>{t["top"]}{f' <span>{t["top_en"]}</span>' if t["top_en"] else ''}</h2><a class="see-all" href="{lang_path(lang, "news.html")}">{t["all_news"]}</a></div>
    <div class="card-grid single">{card(lang, head, featured=True)}</div>
  </section>
  <section class="section">
    <div class="section-head"><h2>{t["latest"]}{f' <span>{t["latest_en"]}</span>' if t["latest_en"] else ''}</h2></div>
    <div class="card-grid">{"".join(card(lang, a) for a in rest)}</div>
  </section>
  <section class="section">
    <div class="section-head"><h2>{t["insight"]}{f' <span>{t["insight_en"]}</span>' if t["insight_en"] else ''}</h2></div>
    <div class="card-grid two">{"".join(card(lang, a) for a in industry)}</div>
  </section>
  <section class="section">
    <div class="section-head"><h2>{t["newdrug"]}{f' <span>{t["newdrug_en"]}</span>' if t["newdrug_en"] else ''}</h2><a class="see-all" href="{lang_path(lang, "news.html")}">{t["all_news"]}</a></div>
    <div class="card-grid two">{"".join(card(lang, a) for a in newdrug)}</div>
  </section>
</main>'''
    return page(lang, t["site_title"], t["site_desc"], "index.html", content)


# ---------------- 资讯列表页 ----------------
def build_news(lang):
    t = T[lang]
    # 公司→板块映射（当前语言）
    if lang == "en":
        co_group_map = {}
        for a in articles:
            co_group_map[CO_EN.get(a["company"], a["company"])] = GROUP_EN.get(g_of(a["company"]))
        for c in COMPANIES:
            co_group_map[c["name_en"]] = GROUP_EN.get(g_of(c["name"]), "Global")
    else:
        co_group_map = {}
        for c in COMPANIES:
            co_group_map[c["name"]] = c["group"]
        for a in articles:
            co_group_map[a["company"]] = g_of(a["company"])
    map_json = json.dumps(co_group_map, ensure_ascii=False)
    cats = sorted({a["category"] for a in articles})
    co_btns = "".join(f'<button class="chip-btn" data-group="{g}">{g}</button>' for g in t["groups"])
    cat_btns = "".join(
        f'<button class="chip-btn" data-cat="{CAT_EN.get(c, c) if lang == "en" else c}">'
        f'{CAT_EN.get(c, c) if lang == "en" else c}</button>' for c in cats)
    items = "".join(f'''
      <article class="list-item" data-group="{esc(g_of_lang(a["company"], lang))}" data-cat="{esc(a_cat(a, lang))}"
               data-company="{esc(a_company(a, lang))}"
               data-title="{esc(a_title(a, lang))}{esc(a_summary(a, lang))}">
        <div class="card-top">{tag(lang, a["company"])}<span class="cat">{esc(a_cat(a, lang))}</span></div>
        <h3 class="card-title"><a href="{lang_path(lang, f'articles/{a["id"]}.html')}">{esc(a_title(a, lang))}</a></h3>
        <p class="card-sum">{esc(a_summary(a, lang))}</p>
        <div class="card-meta"><time>{date_of(a["date"], lang)}</time></div>
      </article>''' for a in articles)
    content = f'''
<section class="page-head">
  <div class="wrap">
    <h1>{t["news_h1"]}{f' <span>{t["news_h1_en"]}</span>' if t["news_h1_en"] else ''}</h1>
    <p>{t["news_sub"].replace("{n}", str(len(articles)))}</p>
  </div>
</section>
<main class="wrap">
  <div class="filter-bar">
    <div class="filter-row"><span class="filter-label">{t["seg"]}</span>{co_btns}<button class="chip-btn co-clear" id="coFilter" hidden></button></div>
    <div class="filter-row"><span class="filter-label">{t["catlabel"]}</span><button class="chip-btn" data-cat="{t["cat_all"]}">{t["cat_all"]}</button>{cat_btns}</div>
    <div class="filter-row"><span class="filter-label">{t["search"]}</span><input id="q" type="search" placeholder="{t["search_ph"]}"></div>
  </div>
  <div class="news-list" id="newsList">{items}</div>
  <p class="empty" id="empty" hidden>{t["empty"]}</p>
</main>
<script>
(function() {{
  var group = "{t["groups"][0]}", cat = "{t["cat_all"]}", q = "", company = "";
  var map = {map_json};
  var params = new URLSearchParams(location.search);
  var pc = params.get("company");
  var coBtn = document.getElementById("coFilter");
  function groupOf(name) {{
    if (map[name]) return map[name];
    for (var k in map) {{ if (name.indexOf(k) > -1 || k.indexOf(name) > -1) return map[k]; }}
    return null;
  }}
  function setCompany(c) {{
    company = c;
    if (c) {{
      coBtn.textContent = "{t["seg"]}: " + c + " ✕";
      coBtn.hidden = false;
      coBtn.classList.add("on");
    }} else {{
      coBtn.hidden = true;
      coBtn.classList.remove("on");
    }}
  }}
  if (pc) {{
    setCompany(pc);
    var g = groupOf(pc);
    if (g) {{
      group = g;
      var btn = document.querySelector('.chip-btn[data-group="' + g + '"]');
      if (btn) btn.classList.add("on");
    }}
  }}
  function apply() {{
    var items = document.querySelectorAll(".list-item");
    var n = 0;
    items.forEach(function(el) {{
      var ok = (group === "{t["groups"][0]}" || el.dataset.group === group) &&
               (cat === "{t["cat_all"]}" || el.dataset.cat === cat) &&
               (!company || el.dataset.company === company ||
                 company.indexOf(el.dataset.company) > -1 || el.dataset.company.indexOf(company) > -1) &&
               (!q || el.dataset.title.indexOf(q) > -1);
      el.style.display = ok ? "" : "none";
      if (ok) n++;
    }});
    document.getElementById("empty").hidden = n > 0;
  }}
  coBtn.addEventListener("click", function() {{
    setCompany("");
    group = "{t["groups"][0]}";
    document.querySelectorAll("[data-group]").forEach(function(x) {{ x.classList.remove("on"); }});
    document.querySelector('[data-group="{t["groups"][0]}"]').classList.add("on");
    apply();
  }});
  document.querySelectorAll(".chip-btn[data-group],.chip-btn[data-cat]").forEach(function(b) {{
    var isGroup = b.dataset.group !== undefined;
    if (!pc || !isGroup) {{
      if (isGroup && b.dataset.group === "{t["groups"][0]}") b.classList.add("on");
      if (!isGroup && b.dataset.cat === "{t["cat_all"]}") b.classList.add("on");
    }}
    b.addEventListener("click", function() {{
      document.querySelectorAll(isGroup ? "[data-group]" : "[data-cat]").forEach(function(x) {{ x.classList.remove("on"); }});
      b.classList.add("on");
      if (isGroup) {{ group = b.dataset.group; setCompany(""); }} else {{ cat = b.dataset.cat; }}
      apply();
    }});
  }});
  document.getElementById("q").addEventListener("input", function(e) {{
    q = e.target.value.trim(); apply();
  }});
  apply();
}})();
</script>'''
    return page(lang, t["news_title"], t["news_desc"], "news.html", content, "news.html",
                extra_head=news_jsonld(lang))


# ---------------- 企业页 ----------------
def build_companies(lang):
    t = T[lang]
    blocks = []
    for c in COMPANIES:
        color = COMPANY_COLORS.get(c["name"], "#0a5c8c")
        n = len([a for a in articles if co_matches(a["company"], c["name"])])
        ce = COMPANIES_EN.get(c["id"], {})
        name_disp = c["name_en"] if lang == "en" else c["name"]
        name_sub = c["name"] if lang == "en" else c["name_en"]
        tagline = ce.get("tagline", c["tagline"]) if lang == "en" else c["tagline"]
        desc = ce.get("desc", c["desc"]) if lang == "en" else c["desc"]
        group_disp = GROUP_EN.get(g_of(c["name"]), "") if lang == "en" else c["group"]
        related = [a for a in articles if co_matches(a["company"], c["name"])][:3]
        rel_html = ""
        if related:
            lis = "".join(
                f'<li><a href="{lang_path(lang, "articles/" + a["id"] + ".html")}">{esc(a_title(a, lang))}</a>'
                f'<span class="mini-date">{date_of(a["date"], lang)}</span></li>' for a in related)
            rel_html = f'<div class="co-news"><h4>{t["related"]}</h4><ul>{lis}</ul></div>'
        hub = lang_path(lang, "companies/" + c["id"] + ".html")
        blocks.append(f'''
  <section class="co-card" id="{c["id"]}" style="--co:{color}">
    <div class="co-head">
      <div class="co-avatar">{esc(c["name_en"][:2])}</div>
      <div class="co-title">
        <h3><a href="{hub}">{esc(name_disp)}</a> <span class="co-en">{esc(name_sub)}</span></h3>
        <p class="co-tagline">{esc(tagline)}</p>
      </div>
      <a class="co-link" href="{hub}">{t["co_news"].replace("{n}", str(n))}</a>
    </div>
    <div class="co-meta">
      <span>{t["ticker"]} {esc(c["ticker"])}</span><span>{t["hq"]} {esc(c["hq"] if lang == "zh" else _hq_en(c["hq"]))}</span><span>{esc(group_disp)}</span>
    </div>
    <p class="co-desc">{esc(desc)}</p>
    {rel_html}
    <a class="co-site" href="{c["site"]}" target="_blank" rel="noopener">{t["visit"]}</a>
  </section>''')
    content = f'''
<section class="page-head">
  <div class="wrap">
    <h1>{t["co_h1"]}{f' <span>{t["co_h1_en"]}</span>' if t["co_h1_en"] else ''}</h1>
    <p>{t["co_sub"]}</p>
  </div>
</section>
<main class="wrap">
  <div class="co-grid">{''.join(blocks)}</div>
</main>'''
    return page(lang, t["co_title"], t["co_desc"], "companies.html", content, "companies.html", extra_head=companies_jsonld(lang))


def build_company_hub(lang, c):
    """静态公司 hub：服务端渲染该企业全部报道，替代仅靠 JS 的 ?company= 深链。"""
    t = T[lang]
    ce = COMPANIES_EN.get(c["id"], {})
    name = c["name_en"] if lang == "en" else c["name"]
    sub = c["name"] if lang == "en" else c["name_en"]
    tagline = ce.get("tagline", c["tagline"]) if lang == "en" else c["tagline"]
    desc = ce.get("desc", c["desc"]) if lang == "en" else c["desc"]
    group = GROUP_EN.get(g_of(c["name"]), "") if lang == "en" else c["group"]
    hq = _hq_en(c["hq"]) if lang == "en" else c["hq"]
    own = [a for a in articles if co_matches(a["company"], c["name"])]
    coverage_label = "全部报道" if lang == "zh" else "All coverage"
    meta_label = "企业档案" if lang == "zh" else "Company profile"
    ticker_label = t["ticker"]
    hq_label = t["hq"]
    group_label = "所属板块" if lang == "zh" else "Segment"
    official_label = t["visit"]
    list_html = "".join(f'''
      <article class="list-item">
        <div class="card-top"><span class="cat">{esc(a_cat(a, lang))}</span></div>
        <h3 class="card-title"><a href="{lang_path(lang, "articles/" + a["id"] + ".html")}">{esc(a_title(a, lang))}</a></h3>
        <p class="card-sum">{esc(a_summary(a, lang))}</p>
        <div class="card-meta"><time>{date_of(a["date"], lang)}</time> · <a href="{a_source_url(a, lang)}" target="_blank" rel="noopener">{esc(a_source(a, lang))} ↗</a></div>
      </article>''' for a in own)
    if not list_html:
        list_html = f'<p>{("暂无收录报道。" if lang == "zh" else "No stories yet.")}</p>'
    peers = [x for x in COMPANIES if x["id"] != c["id"] and x["group"] == c["group"]]
    peer_html = ""
    if peers:
        peer_links = " · ".join(
            f'<a href="{lang_path(lang, "companies/" + x["id"] + ".html")}">'
            f'{esc(x["name_en"] if lang == "en" else x["name"])}</a>' for x in peers)
        peer_html = (f'<p class="peer-hubs"><b>{"同板块企业" if lang == "zh" else "Same segment"}</b>'
                     f'{"：" if lang == "zh" else ": "}{peer_links}</p>')
    content = f'''
<section class="page-head">
  <div class="wrap">
    <h1>{esc(name)} <span>{esc(sub)}</span></h1>
    <p>{esc(tagline)}</p>
  </div>
</section>
<main class="wrap">
  <section class="section">
    <div class="section-head"><h2>{meta_label}</h2></div>
    <div class="co-meta">
      <span>{ticker_label} {esc(c["ticker"])}</span>
      <span>{hq_label} {esc(hq)}</span>
      <span>{group_label} {esc(group)}</span>
    </div>
    <p>{esc(desc)}</p>
    {peer_html}
    <p><a class="see-all" href="{c["site"]}" target="_blank" rel="noopener">{official_label} ↗</a> ·
       <a class="see-all" href="{lang_path(lang, "companies.html")}">{("返回企业名录" if lang == "zh" else "Back to Companies")} →</a> ·
       <a class="see-all" href="{lang_path(lang, "metrics.html")}">{("关键指标" if lang == "zh" else "Key metrics")} →</a> ·
       <a class="see-all" href="{lang_path(lang, "capacity.html")}">{("产能数据库" if lang == "zh" else "Capacity data")} →</a></p>
  </section>
  <section class="section">
    <div class="section-head"><h2>{coverage_label} <span>{len(own)}</span></h2></div>
    <div class="news-list">{list_html}</div>
  </section>
</main>'''
    p = f'companies/{c["id"]}.html'
    extra = (company_hub_jsonld(lang, c)
             + breadcrumb_jsonld(lang, [(t["home"], "index.html"),
                                        (t["co_h1"], "companies.html"), (name, p)]))
    return page(lang, f"{name} — {SITE_NAME}",
                f"{name}: {tagline}. {coverage_label}: {len(own)} stories, sourced from company filings and industry reporting.",
                "companies.html", content, p, extra_head=extra)


HQ_EN = {"上海": "Shanghai", "北京": "Beijing", "天津": "Tianjin", "重庆 / 苏州": "Chongqing / Suzhou",
         "上海 / 无锡": "Shanghai / Wuxi", "韩国仁川": "Incheon, South Korea", "瑞士巴塞尔": "Basel, Switzerland"}


def _hq_en(hq):
    return HQ_EN.get(hq, hq)


def _static_article_section(lang, label, en_label, items):
    """静态页追加文章直达区块，强化静态页 → 文章的内链覆盖。"""
    if not items:
        return ""
    return (f'<section class="section">'
            f'<div class="section-head"><h2>{esc(label)}<span>{esc(en_label)}</span></h2>'
            f'<a class="see-all" href="{lang_path(lang, "news.html")}">{T[lang]["all_news"]}</a></div>'
            f'<div class="card-grid three">{"".join(card(lang, a) for a in items)}</div>'
            f'</section>')


# ---------------- 关于页 ----------------
def build_about(lang):
    if lang == "en":
        content = ABOUT_EN.replace("</main>", _static_article_section(lang, "Latest coverage", "From the newsroom", articles[:6]) + "\n</main>")
        return page(lang, T["en"]["about_title"], T["en"]["about_desc"], "about.html", content, "about.html",
                    extra_head=about_jsonld(lang))
    content = '''
<section class="page-head">
  <div class="wrap">
    <h1>关于本站 <span>About</span></h1>
    <p>cxdmo.com — CXDMO 行业资讯门户。</p>
  </div>
</section>
<main class="wrap">
  <div class="prose">
    <h2>什么是 CXDMO？</h2>
    <p>CXDMO 是 CRDMO（Contract Research, Development and Manufacturing Organization，合同研究、开发与生产组织）及其他类似医药外包业务形态的统称。它覆盖了从药物发现、工艺开发、临床前与临床研究，到商业化生产的全产业链服务，是创新药生态中连接 Biotech、Pharma 与产能的枢纽环节。</p>
    <p>近年来，随着 ADC/XDC 等新分子浪潮、多肽与寡核苷酸（TIDES）赛道爆发，以及全球产能地理重构，CXDMO 行业正经历深刻变局：中国龙头以"成本+速度+一体化"重塑竞争格局，海外巨头则以并购与归核应对。</p>
    <h2>本站定位</h2>
    <p>CXDMO（cxdmo.com）是一个独立的行业资讯门户，持续追踪以下企业动态：</p>
    <ul>
      <li><b>药明系</b>：药明康德（小分子 CRDMO）、药明生物（大分子 CRDMO）、药明合联（ADC/XDC CRDMO）</li>
      <li><b>国内 CXDMO</b>：康龙化成、凯莱英、博腾股份/博腾生物</li>
      <li><b>海外前沿</b>：三星生物（Samsung Biologics）、Lonza（龙沙）</li>
    </ul>
    <p>内容维度涵盖：财报业绩、产能扩建、并购整合、战略合作、监管资质与行业趋势观察。</p>
    <h2>内容来源与更新说明</h2>
    <p>本站内容基于各公司官网新闻稿、上市公司公告、主流财经与行业媒体的公开报道整理撰写，每篇资讯均标注原始来源。微信公众号等封闭渠道的内容，本站通过其公开发布的等效新闻稿与权威转载渠道收录。</p>
    <p>网站为静态架构，内容通过本地构建脚本生成，适合部署于 Cloudflare Pages 等静态托管平台。</p>
    <h2>免责声明</h2>
    <p>本站内容仅供行业资讯参考，不构成任何投资建议。数据与事实以企业官方披露为准；如内容涉及版权问题，请发邮件至 <a href="mailto:mdvrinsider@gmail.com">mdvrinsider@gmail.com</a> 联系处理。</p>
  </div>
</main>'''
    content = content.replace("</main>", _static_article_section(lang, "最新报道", "Latest coverage", articles[:6]) + "\n</main>")
    return page(lang, T["zh"]["about_title"], T["zh"]["about_desc"], "about.html", content, "about.html",
                extra_head=about_jsonld(lang))


# ---------------- 产能数据库页 ----------------
def _cap_article_link(lang, rid):
    a = next((x for x in articles if x["id"] == rid), None)
    if not a:
        return ""
    return f'<a href="{lang_path(lang, "articles/" + rid + ".html")}">{esc(a_title(a, lang))} →</a>'


def capacity_jsonld(lang):
    """产能数据库页 Dataset JSON-LD（描述这份 CDMO 生物制造产能数据集）。"""
    asof = CAPACITY[0]["as_of"]
    url = f"{DOMAIN}{lang_path(lang, 'capacity.html')}"
    name = "CDMO 生物制造产能数据库" if lang == "zh" else "CDMO Biomanufacturing Capacity Database"
    desc = T[lang]["cap_sub"].format(asof=asof)
    companies = [c["name_zh"] if lang == "zh" else c["name_en"] for c in CAPACITY]
    data = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "@id": url + "#dataset",
        "name": name,
        "description": desc,
        "url": url,
        "identifier": url,
        "keywords": [
            "CDMO", "biomanufacturing capacity", "bioreactor",
            "contract development and manufacturing organization",
            "mammalian cell culture", "biologics",
        ] + companies,
        "creator": {
            "@type": "Organization",
            "name": "CXDMO",
            "url": DOMAIN,
        },
        "dateModified": asof,
        "spatialCoverage": {"@type": "Place", "name": "Global"},
        "variableMeasured": {
            "@type": "PropertyValue",
            "name": "Biomanufacturing capacity",
            "unitText": "liters",
        },
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "distribution": [{
            "@type": "DataDownload",
            "encodingFormat": "text/html",
            "contentUrl": url,
        }],
    }
    return _jsonld(data)


def build_capacity(lang):
    t = T[lang]
    asof = CAPACITY[0]["as_of"]
    rows = sorted(CAPACITY, key=lambda c: (c["capacity_l"] is None, -(c["capacity_l"] or 0)))
    known_sum = sum(c["capacity_l"] for c in CAPACITY if c["capacity_l"])
    label_site = "基地" if lang == "zh" else "Sites"
    label_mod = "技术平台" if lang == "zh" else "Modalities"
    label_expand = "近期扩产" if lang == "zh" else "Expansion"
    cards = []
    for c in rows:
        tags = "".join(f'<span class="tag">{esc(m)}</span>' for m in c["modalities"])
        sites = "".join(f"<li>{esc(s)}</li>" for s in c["sites"])
        rel = "".join(_cap_article_link(lang, r) for r in c.get("related", []))
        star = "" if c["is_cdmo"] else ' <span class="cap-star" title="非生物药 CDMO">*</span>'
        hq = c["hq_zh"] if lang == "zh" else c["hq_en"]
        name = c["name_zh"] if lang == "zh" else c["name_en"]
        cards.append(f'''
        <article class="card cap-card">
          <div class="cap-card-head">
            <div>
              <h3>{esc(name)}{star}</h3>
              <span class="cap-ticker">{esc(c["ticker"])}</span>
            </div>
            <div class="cap-badge">{esc(c["capacity_display"])}</div>
          </div>
          <dl class="cap-meta">
            <dt>{t["hq"]}</dt><dd>{esc(hq)}</dd>
            <dt>{t["cap_source"]}</dt><dd><a href="{esc(c["source"])}" target="_blank" rel="noopener">{esc(c["source"])} ↗</a></dd>
          </dl>
          <div class="cap-section"><span class="cap-label">{label_mod}</span><div class="tags">{tags}</div></div>
          <div class="cap-section"><span class="cap-label">{label_site}</span><ul class="cap-sites">{sites}</ul></div>
          {f'<p class="cap-note">{esc(c["capacity_note"])}</p>' if c.get("capacity_note") else ""}
          {f'<p class="cap-expand"><b>{label_expand}：</b>{esc(c["expansion"])}</p>' if c.get("expansion") else ""}
          {f'<div class="cap-related"><span class="cap-label">{t["cap_related"]}</span>{rel}</div>' if rel else ""}
        </article>''')
    content = f'''
<section class="section">
  <div class="section-head"><h1>{t["cap_h1"]} <span>{t["cap_h1_en"]}</span></h1></div>
  <p class="lead">{t["cap_sub"].format(asof=asof)}</p>
  <div class="cap-summary">
    <div class="cap-stat"><b>{len(CAPACITY)}</b><span>{'追踪企业' if lang=='zh' else 'Companies'}</span></div>
    <div class="cap-stat"><b>{known_sum:,} L</b><span>{t["cap_total"]}</span></div>
    <div class="cap-stat"><b>{asof}</b><span>{t["cap_asof"]}</span></div>
  </div>
</section>
<section class="section">
  <div class="card-grid three">{''.join(cards)}</div>
  <div class="cap-notes">
    <h3>{t["cap_note_title"]}</h3>
    <p>{t["cap_note"].format(asof=asof)}</p>
  </div>
</section>'''
    title = (t["cap_h1"] + " — CXDMO") if lang == "zh" else (t["cap_h1"] + " — CXDMO")
    desc = t["cap_sub"].format(asof=asof)
    return page(lang, title, desc, "capacity.html", content, "capacity.html", extra_head=capacity_jsonld(lang))


# ---------------- 深度专题合集页 ----------------
def build_topics(lang):
    t = T[lang]
    insight_label = "核心结论" if lang == "zh" else "Key takeaway"
    # 叙事链：六步串起系列逻辑（中英各自表述）
    if lang == "zh":
        chain = [
            ("01 全景定调", "Q3 财报收官，先看谁在增长、谁在修复、谁在掉队。"),
            ("02 上游卖铲人", "把镜头对准设备与耗材，丈量国产替代的进度条。"),
            ("03 下游兑现", "TIDES / ADC / CGT，谁真正把新分子变成了收入。"),
            ("04 全球坐标", "增速差、订单转移，以及 232 关税如何再定价中国资产。"),
            ("05 扩产周期", "这轮资本开支是订单背书，还是产能过剩的前奏。"),
            ("06 模态淘金", "多肽、基因编辑、核酸、双多抗，下一轮订单埋在哪里。"),
        ]
    else:
        chain = [
            ("01 The panorama", "Q3 earnings close — who grew, who recovered, who lagged."),
            ("02 The pick-and-shovel layer", "Equipment and reagents, and the progress bar of import substitution."),
            ("03 Downstream realization", "TIDES / ADC / CGT — who actually turned new modalities into revenue."),
            ("04 The global coordinate", "Growth gap, order shift, and how Section 232 re-prices China."),
            ("05 The capex cycle", "Is this expansion order-backed, or a prelude to overcapacity."),
            ("06 Modality gold rush", "Peptides, gene editing, nucleic acids, bispecifics — where the next orders hide."),
        ]
    chain_html = "".join(
        f'<li><b>{esc(title)}</b>{esc(desc)}</li>' for title, desc in chain)

    # 合集成员：id + 一句话洞见（策展视角，与文章页标题解耦）
    members = [
        ("cxdmo-q3-2026-overview", "增长与修复并存：药明系修复、凯莱英新兴业务高增、部分上游仍承压。"),
        ("cxdmo-upstream-equipment-2026", "卖铲人分层：设备追赶、耗材破局、试剂稳高毛利，替代进度条拉满。"),
        ("cxdmo-newmol-q3-2026", "兑现度差一个数量级：TIDES 最强、ADC 最猛、CGT 仍欠火候。"),
        ("cxdmo-global-vs-china-2026", "中国基本盘恰在 232 关税豁免区，订单转移利好中国制造。"),
        ("cxdmo-capex-cycle-2026", "本轮扩产是订单背书型 capex，拐点偏正面而非过剩。"),
        ("cxdmo-modality-landscape-2026", "下一轮订单在复杂分子平台：多肽 / 核酸 / 双抗 / 基因编辑。"),
    ]
    if lang == "en":
        insights = {
            "cxdmo-q3-2026-overview": "Growth and recovery coexist: WuXi mends, Asymchem's emerging business surges, some upstream still lags.",
            "cxdmo-upstream-equipment-2026": "Pick-and-shovel layer: equipment catching up, consumables breaking through, reagents steady high-margin.",
            "cxdmo-newmol-q3-2026": "Realization differs by an order of magnitude: TIDES strongest, ADC fastest, CGT still premature.",
            "cxdmo-global-vs-china-2026": "China's core base sits squarely in the Section 232 exemption zone — order shift favors China.",
            "cxdmo-capex-cycle-2026": "This round of expansion is order-backed capex; the inflection leans positive, not excess.",
            "cxdmo-modality-landscape-2026": "Next orders lie in complex-molecule platforms: peptides / nucleic acids / bispecifics / gene editing.",
        }
    else:
        insights = {tid: ins for tid, ins in members}

    cards = []
    for tid, _ in members:
        a = next((x for x in articles if x["id"] == tid), None)
        if not a:
            continue
        ins = insights.get(tid, "")
        cards.append(f'''<article class="card topic-card">
          <div class="card-top">{tag(lang, a["company"])}<span class="cat">{esc(a_cat(a, lang))}</span></div>
          <h3 class="card-title"><a href="{lang_path(lang, 'articles/' + a['id'] + '.html')}">{esc(a_title(a, lang))}</a></h3>
          <p class="card-sum">{esc(a_summary(a, lang))}</p>
          <p class="topic-insight"><b>{esc(insight_label)}</b>{esc(ins)}</p>
          <div class="card-meta"><time>{date_of(a["date"], lang)}</time><span class="more">{t["read"]}</span></div>
        </article>''')

    content = f'''
<section class="page-head">
  <div class="wrap">
    <h1>{'深度专题合集' if lang == 'zh' else 'In-Depth Reports'} <span>{'In-Depth Reports' if lang == 'zh' else 'Deep-Dive Series'}</span></h1>
    <p>{'基于 2026 年 Q3 财报季的系列深度调研，串起从财报全景到新模态淘金的逻辑链。' if lang == 'zh' else 'A deep-dive series built on the 2026 Q3 earnings season, threading from the earnings panorama to the next-modality gold rush.'}</p>
  </div>
</section>
<main class="wrap">
  <section class="section">
    <div class="section-head"><h2>{'一条叙事链' if lang == 'zh' else 'The Narrative'}<span>{'The Narrative' if lang == 'zh' else 'How they connect'}</span></h2></div>
    <ol class="topic-chain">{chain_html}</ol>
  </section>
  <section class="section">
    <div class="section-head"><h2>{'六篇深度专题' if lang == 'zh' else 'Six Reports'}<span>{'6 Reports' if lang == 'zh' else 'The series'}</span></h2><a class="see-all" href="{lang_path(lang, 'news.html')}">{t["all_news"]}</a></div>
    <div class="card-grid two">{''.join(cards)}</div>
  </section>
  {_static_article_section(lang, '延伸深度阅读', 'Further reading', [a for a in articles if a['id'] not in SERIES_IDS][:6])}
</main>'''
    title = ("深度专题合集 — CXDMO" if lang == "zh" else "In-Depth Reports — CXDMO")
    desc = ("2026 Q3 CXDMO 深度专题合集：从财报全景、上游设备、新分子兑现，到全球坐标、扩产周期与模态淘金，六篇报告串起完整产业链逻辑。"
            if lang == "zh" else
            "Six 2026 Q3 CXDMO deep-dive reports: earnings panorama, upstream equipment, new modalities, global shifts, capex cycle and modality capacity.")
    return page(lang, title, desc, "topics.html", content, "topics.html",
                extra_head=topics_jsonld(lang))


def topics_jsonld(lang):
    """合集页 ItemList JSON-LD：列出六篇深度专题，强化 GEO/检索可见度。"""
    ids = ["cxdmo-q3-2026-overview", "cxdmo-upstream-equipment-2026",
           "cxdmo-newmol-q3-2026", "cxdmo-global-vs-china-2026",
           "cxdmo-capex-cycle-2026", "cxdmo-modality-landscape-2026"]
    items = []
    for i, tid in enumerate(ids, 1):
        a = next((x for x in articles if x["id"] == tid), None)
        if not a:
            continue
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": a_title(a, lang),
            "url": f"{DOMAIN}{lang_path(lang, 'articles/' + tid + '.html')}",
        })
    if not items:
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "CXDMO 深度专题合集" if lang == "zh" else "CXDMO In-Depth Reports",
        "numberOfItems": len(items),
        "itemListElement": items,
    }
    return _jsonld(data)


# ---------------- 可引用数据页（CXDMO Key Metrics 2026）----------------
def metrics_jsonld(lang):
    """数据页 Dataset 结构化数据：强化 GEO / 被引用时的实体识别。"""
    asof = max(a["date"] for a in articles)
    data = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": T[lang]["metrics_h1"],
        "description": T[lang]["metrics_sub"],
        "creator": {"@type": "Organization", "name": "CXDMO", "url": DOMAIN},
        "datePublished": asof,
        "dateModified": asof,
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "url": f"{DOMAIN}{lang_path(lang, 'metrics.html')}",
    }
    return _jsonld(data)


def build_metrics(lang):
    """可引用数据页：头部关键数字 + 各追踪企业「最新一篇」报道信号表 + 引用说明。
    每条信号/来源均链接到原始报道，便于同行与媒体自然引用（外链建设杠杆页）。"""
    t = T[lang]
    asof = max(a["date"] for a in articles)

    # 头部关键数字（均来自已收录报道，附来源链接）
    band_items = [
        (str(len(COMPANIES)), t["co_h1"] if lang == "zh" else "Companies Tracked",
         lang_path(lang, "companies.html")),
        (str(len(articles)), "收录资讯" if lang == "zh" else "Stories Tracked",
         lang_path(lang, "news.html")),
        ("¥767亿" if lang == "zh" else "¥76.7B", "药明康德在手订单" if lang == "zh" else "WuXi AppTec backlog",
         lang_path(lang, "articles/wuxi-apptec-investor-day-2026.html")),
        ("+30%", "康龙化成新签订单" if lang == "zh" else "Pharmaron new orders",
         lang_path(lang, "articles/pharmaron-q3-2026.html")),
        ("4→9", "Lonza 美国基地" if lang == "zh" else "Lonza US sites",
         lang_path(lang, "articles/lonza-merck-us-cdmo-2026.html")),
    ]
    band = "".join(
        f'<div class="cap-stat"><b>{esc(v)}</b>'
        f'<span><a href="{esc(href)}">{esc(label)} ↗</a></span></div>'
        for v, label, href in band_items)

    # 企业关键信号表：取每家公司「最新一篇」报道摘要
    rows = []
    for c in COMPANIES:
        cz = c["name"]
        cands = [a for a in articles if cz in a.get("company", "") or a.get("company", "") in cz]
        latest = max(cands, key=lambda a: a["date"]) if cands else None
        if latest:
            sig = (f'<a href="{lang_path(lang, "articles/" + latest["id"] + ".html")}">'
                   f'{esc(a_summary(latest, lang))}</a>')
            src = (f'<a href="{esc(a_source_url(latest, lang))}" target="_blank" rel="noopener">'
                   f'{esc(a_source(latest, lang))} ↗</a>')
            latest_date = date_of(latest["date"], lang)
        else:
            sig, src, latest_date = "—", "—", "—"
        name = c["name_en"] if lang == "en" else c["name"]
        hub = lang_path(lang, "companies/" + c["id"] + ".html")
        rows.append(f'''<tr>
          <td><a href="{hub}">{esc(name)}</a></td>
          <td>{esc(c["ticker"])}</td>
          <td>{sig}</td>
          <td>{latest_date}</td>
          <td>{src}</td>
        </tr>''')
    table = f'''<div class="tbl-wrap"><table class="cmp">
      <thead><tr>
        <th>{t["metrics_company"]}</th><th>{t["metrics_ticker"]}</th>
        <th>{t["metrics_signal"]}</th><th>{t["metrics_latest"]}</th><th>{t["metrics_src"]}</th>
      </tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table></div>'''

    crosslinks = (f'<p class="cap-note">{esc(t["metrics_note"])} '
                  f'<a href="{lang_path(lang, "capacity.html")}">'
                  f'{("产能口径见数据库页" if lang == "zh" else "Capacity figures follow the Data page")}</a> · '
                  f'<a href="{lang_path(lang, "companies.html")}">'
                  f'{("完整企业档案见企业名录" if lang == "zh" else "Full profiles on the Companies page")}</a></p>')

    content = f'''
<section class="page-head">
  <div class="wrap">
    <h1>{esc(t["metrics_h1"])} <span>{esc(t["metrics_h1_en"])}</span></h1>
    <p>{esc(t["metrics_sub"])}</p>
  </div>
</section>
<main class="wrap">
  <section class="section">
    <div class="section-head"><h2>{esc(t["metrics_band_title"])}<span>{esc(t["metrics_asof"])} {esc(asof)}</span></h2></div>
    <div class="cap-summary">{band}</div>
  </section>
  <section class="section">
    <div class="section-head"><h2>{esc(t["metrics_section"])}<span>{esc(t["metrics_section_en"])}</span></h2></div>
    {table}
    {crosslinks}
  </section>
  <section class="section">
    <div class="cap-notes">
      <h3>{esc(t["metrics_cite_title"])}</h3>
      <p>{esc(t["metrics_cite"])}</p>
    </div>
  </section>
</main>'''
    title = t["metrics_h1"] + " — CXDMO"
    desc = t["metrics_sub"]
    return page(lang, title, desc, "metrics.html", content, "metrics.html",
                extra_head=metrics_jsonld(lang))


# ---------------- 文章页 ----------------
def _series_strip(lang, aid):
    """T1–T6 系列导航：上一篇 / 合集 / 下一篇。"""
    if aid not in SERIES_IDS:
        return ""
    i = SERIES_IDS.index(aid)
    total = len(SERIES_IDS)
    by_id = {x["id"]: x for x in articles}
    label = (f"深度专题 {i + 1}/{total} · {SERIES_LABELS['zh'][i]}" if lang == "zh"
             else f"In-depth {i + 1}/{total} · {SERIES_LABELS['en'][i]}")
    parts = [f'<span class="series-label">{esc(label)}</span>']
    if i > 0:
        prev_id = SERIES_IDS[i - 1]
        parts.append(f'<a href="{lang_path(lang, "articles/" + prev_id + ".html")}">← {esc(a_title(by_id[prev_id], lang))}</a>')
    hub_label = "专题合集" if lang == "zh" else "All reports"
    parts.append(f'<a class="series-hub" href="{lang_path(lang, "topics.html")}">{hub_label} →</a>')
    if i < total - 1:
        next_id = SERIES_IDS[i + 1]
        parts.append(f'<a href="{lang_path(lang, "articles/" + next_id + ".html")}">{esc(a_title(by_id[next_id], lang))} →</a>')
    aria = "深度专题系列" if lang == "zh" else "In-depth series"
    return f'<nav class="series-strip" aria-label="{aria}">' + "".join(parts) + '</nav>'


def build_article(lang, a):
    t = T[lang]
    p = f'articles/{a["id"]}.html'
    by_id = {x["id"]: x for x in articles}
    related_ids = RELATED_BY_ID.get(a["id"], [])
    related = [by_id[rid] for rid in related_ids if rid in by_id and rid != a["id"]]
    rel_html = "".join(f'''
      <article class="card">
        <div class="card-top">{tag(lang, x["company"])}<span class="cat">{esc(a_cat(x, lang))}</span></div>
        <h3 class="card-title"><a href="{lang_path(lang, f"articles/{x['id']}.html")}">{esc(a_title(x, lang))}</a></h3>
        <div class="card-meta"><time>{date_of(x["date"], lang)}</time></div>
      </article>''' for x in related)
    if not rel_html:
        rel_html = f'<p><a class="see-all" href="{lang_path(lang, "news.html")}">{t["all_news"]}</a></p>'
    body = list(a_body(a, lang))
    if not any(isinstance(b, dict) and b.get("links") is not None for b in body):
        xref_ids = [rid for rid in BODY_XREF_BY_ID.get(a["id"], [])
                    if rid in by_id and rid != a["id"]]
        if xref_ids:
            # 第 1 条前置到导语之后（正文靠前），其余 2 条留文末延伸阅读
            first = xref_ids[0]
            inline_at = 1 if body and isinstance(body[0], dict) and body[0].get("lead") else 0
            body.insert(inline_at, {"inline_link": {"id": first,
                                                    "text": _anchor_text(by_id[first], lang, 0)}})
            tail = [{"text": _anchor_text(by_id[rid], lang, i + 1), "id": rid}
                    for i, rid in enumerate(xref_ids[1:])]
            if tail:
                body.append({"links": tail})
    paragraphs = "".join(_render_body(body, lang))
    faqs = _extract_faq(a_body(a, lang))
    crumb_co = a_company(a, lang)
    crumb_co_path = company_hub_path(lang, a["company"]) or lang_path(lang, "news.html")
    cap_label = "查看 CDMO 产能数据库 →" if lang == "zh" else "See the CDMO Capacity Database →"
    cap_xref = f'<p class="cap-xref"><a href="{lang_path(lang, "capacity.html")}">{cap_label}</a></p>'
    hub_topics = "深度专题合集 →" if lang == "zh" else "In-depth reports →"
    hub_metrics = "可引用关键指标 →" if lang == "zh" else "Citable key metrics →"
    art_hubs = (f'<div class="art-hubs">'
                f'<a href="{lang_path(lang, "topics.html")}">{hub_topics}</a>'
                f'<a href="{lang_path(lang, "metrics.html")}">{hub_metrics}</a></div>')
    faq_html = render_faq(lang, faqs)
    series_html = _series_strip(lang, a["id"])
    content = f'''
<article class="article">
  <div class="wrap">
    <nav class="crumb"><a href="{lang_path(lang, "index.html")}">{t["home"]}</a> / <a href="{lang_path(lang, "news.html")}">{t["news_crumb"]}</a> / <a href="{crumb_co_path}">{esc(crumb_co)}</a></nav>
    <div class="art-head">
      <div class="card-top">{tag(lang, a["company"])}<span class="cat">{esc(a_cat(a, lang))}</span></div>
      <h1>{esc(a_title(a, lang))}</h1>
      <div class="art-meta">
        <time>{date_of(a["date"], lang)}</time>
        <span>{t["source"]}<a href="{a_source_url(a, lang)}" target="_blank" rel="noopener">{esc(a_source(a, lang))} ↗</a></span>
      </div>
    </div>
    <div class="prose">
      <p class="lead">{esc(a_summary(a, lang))}</p>
      {series_html}
      {paragraphs}{faq_html}
    </div>
    {art_hubs}
    <div class="art-src">{t["art_note"].replace("{s}", f'<a href="{a_source_url(a, lang)}" target="_blank" rel="noopener">{esc(a_source(a, lang))}</a>')}</div>
  </div>
</article>
<section class="section related">
  <div class="wrap">
    <div class="section-head"><h2>{t["related"]}{f' <span>{t["related_en"]}</span>' if t["related_en"] else ''}</h2><a class="see-all" href="{lang_path(lang, "news.html")}">{t["all_news"]}</a></div>
    {cap_xref}
    <div class="card-grid three">{rel_html}</div>
  </div>
</section>'''
    head_extras = (
        f'<meta property="article:published_time" content="{date_iso(a["date"])}">\n'
        f'<meta property="article:author" content="CXDMO Editorial">\n'
        f'<meta property="article:section" content="{esc(a_cat(a, lang))}">\n'
        f'<meta property="article:tag" content="{esc(a_company(a, lang))}">\n'
        f'<meta property="article:tag" content="{esc(a_cat(a, lang))}">\n'
        + article_jsonld(lang, a)
        + faq_jsonld(faqs))
    return page(lang, f'{a_title(a, lang)} — {SITE_NAME}', a_summary(a, lang), "news.html", content, p, extra_head=head_extras)


# ---------------- CSS ----------------
STYLE = '''/* CXDMO 资讯站 样式 */
:root{
  --primary:#0a5c8c; --primary-dark:#08496f; --accent:#0d8a6e;
  --ink:#16232e; --muted:#5b6b7a; --faint:#8b98a5;
  --line:#e3e9ef; --bg:#f6f8fa; --card:#fff;
  --radius:12px;
}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"PingFang SC","Microsoft YaHei","Segoe UI",system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.75;font-size:16px}
a{color:inherit;text-decoration:none}
.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
img{max-width:100%;height:auto}

/* header */
.site-header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
.header-inner{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{display:flex;align-items:center;gap:10px}
.logo-mark{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:9px;background:linear-gradient(135deg,var(--primary),var(--accent));color:#fff;font-weight:800;font-size:15px;letter-spacing:.5px}
.logo-text{font-size:22px;font-weight:800;color:var(--ink);letter-spacing:.5px}
.logo-text em{font-style:normal;font-weight:500;color:var(--faint);font-size:15px}
.nav-right{display:flex;align-items:center;gap:14px}
.lang-switch{padding:5px 13px;border-radius:999px;border:1px solid var(--line);font-size:13px;font-weight:700;color:var(--primary);transition:.15s}
.lang-switch:hover{border-color:var(--primary);background:var(--primary);color:#fff}
.main-nav{display:flex;gap:6px}
.main-nav a{padding:8px 16px;border-radius:8px;font-weight:600;font-size:15px;color:var(--muted);display:flex;flex-direction:column;line-height:1.2}
.main-nav a span{font-size:11px;font-weight:400;color:var(--faint);letter-spacing:.5px}
.main-nav a:hover{background:var(--bg);color:var(--primary)}
.main-nav a.active{background:var(--primary);color:#fff}
.main-nav a.active span{color:rgba(255,255,255,.75)}

/* hero */
.hero{background:linear-gradient(160deg,#0a5c8c 0%,#08496f 55%,#0d3f5e 100%);color:#fff;padding:72px 0 64px}
.hero-kicker{font-size:13px;letter-spacing:3px;color:#9fd4c4;font-weight:700;margin-bottom:18px}
.hero h1{font-size:42px;font-weight:800;letter-spacing:1px;margin-bottom:18px}
.hero-sub{font-size:17px;color:rgba(255,255,255,.82);max-width:760px;margin-bottom:36px}
.hero-stats{display:flex;gap:48px;margin-bottom:32px;flex-wrap:wrap}
.stat b{display:block;font-size:34px;font-weight:800}
.stat span{font-size:13px;color:rgba(255,255,255,.7)}
.hero-chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{padding:7px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.35);color:#fff;font-size:14px;font-weight:600;transition:.2s}
.chip:hover{background:rgba(255,255,255,.15)}

/* sections */
.section{padding:44px 0 8px}
.section-head{display:flex;align-items:baseline;justify-content:space-between;margin-bottom:22px}
.section-head h1,.section-head h2{font-size:24px;font-weight:800}
.section-head h1 span,.section-head h2 span{font-size:12px;font-weight:600;color:var(--faint);letter-spacing:2px;margin-left:10px;text-transform:uppercase}
.see-all{font-size:14px;font-weight:600;color:var(--primary)}
.see-all:hover{text-decoration:underline}

/* cards */
.card-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.card-grid.two{grid-template-columns:repeat(2,1fr)}
.card-grid.three{grid-template-columns:repeat(3,1fr)}
.card-grid.single{grid-template-columns:1fr}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:24px;display:flex;flex-direction:column;gap:12px;transition:.2s}
.card:hover{box-shadow:0 8px 24px rgba(10,60,95,.09);transform:translateY(-2px)}
.card.featured{flex-direction:row;align-items:flex-start;gap:28px;padding:30px}
.card-top{display:flex;align-items:center;gap:10px}
.tag{font-size:12px;font-weight:700;color:var(--tag-color,#0a5c8c);background:color-mix(in srgb,var(--tag-color,#0a5c8c) 10%,white);padding:3px 10px;border-radius:6px}
.cat{font-size:12px;color:var(--faint);font-weight:600}
.card-title{font-size:18px;line-height:1.5;font-weight:700}
.card.featured .card-title{font-size:24px}
.card-title a:hover{color:var(--primary)}
.card-sum{font-size:14px;color:var(--muted);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.card.featured .card-sum{-webkit-line-clamp:4;font-size:15px}
.card-meta{margin-top:auto;display:flex;justify-content:space-between;font-size:13px;color:var(--faint)}
.more{color:var(--primary);font-weight:600;font-size:13px}

/* page head */
.page-head{background:#fff;border-bottom:1px solid var(--line);padding:48px 0 40px}
.page-head h1{font-size:32px;font-weight:800}
.page-head h1 span{font-size:13px;color:var(--faint);letter-spacing:2px;margin-left:12px;font-weight:600;text-transform:uppercase}
.page-head p{color:var(--muted);margin-top:10px}

/* filter bar */
.filter-bar{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:18px 22px;margin:28px 0;display:flex;flex-direction:column;gap:12px}
.filter-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.filter-label{font-size:13px;font-weight:700;color:var(--faint);width:64px;flex-shrink:0}
.chip-btn{padding:6px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;font-size:13px;font-weight:600;color:var(--muted);cursor:pointer;transition:.15s}
.chip-btn:hover{border-color:var(--primary);color:var(--primary)}
.chip-btn.on{background:var(--primary);border-color:var(--primary);color:#fff}
#q{flex:1;min-width:220px;padding:8px 14px;border:1px solid var(--line);border-radius:8px;font-size:14px;outline:none}
#q:focus{border-color:var(--primary)}

/* news list */
.news-list{display:flex;flex-direction:column;gap:16px;padding-bottom:40px}
.list-item{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 26px;display:flex;flex-direction:column;gap:10px;transition:.15s}
.list-item:hover{box-shadow:0 6px 18px rgba(10,60,95,.08)}
.list-item .card-title{font-size:19px}
.list-item .card-sum{-webkit-line-clamp:2}
.empty{color:var(--faint);text-align:center;padding:40px 0}

/* companies */
.co-grid{display:flex;flex-direction:column;gap:22px;padding:32px 0 48px}
.co-card{background:#fff;border:1px solid var(--line);border-left:4px solid var(--co,var(--primary));border-radius:var(--radius);padding:28px 32px}
.co-head{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.co-avatar{width:54px;height:54px;border-radius:12px;background:color-mix(in srgb,var(--co,var(--primary)) 12%,white);color:var(--co,var(--primary));display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;flex-shrink:0}
.co-title h3{font-size:22px;font-weight:800}
.co-en{font-size:14px;color:var(--faint);font-weight:500;margin-left:8px}
.co-tagline{font-size:14px;color:var(--co,var(--primary));font-weight:600;margin-top:2px}
.co-link{margin-left:auto;font-size:14px;font-weight:700;color:var(--primary);white-space:nowrap}
.co-meta{display:flex;gap:22px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin:16px 0 10px}
.co-meta span{background:var(--bg);padding:3px 12px;border-radius:6px}
.co-desc{font-size:15px;color:var(--muted);max-width:860px}
.co-news{margin-top:18px;border-top:1px dashed var(--line);padding-top:16px}
.co-news h4{font-size:14px;color:var(--ink);margin-bottom:10px}
.co-news ul{list-style:none;display:flex;flex-direction:column;gap:8px}
.co-news li{display:flex;justify-content:space-between;gap:16px;font-size:14px}
.co-news li a{color:var(--muted)}
.co-news li a:hover{color:var(--primary)}
.mini-date{color:var(--faint);font-size:12px;white-space:nowrap}
.co-site{display:inline-block;margin-top:16px;font-size:13px;font-weight:600;color:var(--primary)}

/* article */
.article{padding:36px 0 12px}
.crumb{font-size:13px;color:var(--faint);margin-bottom:24px}
.crumb a:hover{color:var(--primary)}
.art-head{max-width:820px;margin-bottom:28px}
.art-head h1{font-size:30px;line-height:1.45;font-weight:800;margin:14px 0 18px}
.art-meta{display:flex;gap:24px;font-size:14px;color:var(--faint);flex-wrap:wrap}
.art-meta a{color:var(--primary);font-weight:600}
.prose{max-width:820px}
.prose h2{font-size:22px;margin:34px 0 14px;font-weight:800}
.prose p{margin-bottom:18px;color:#2a3a47;font-size:16.5px}
.prose .lead{font-size:18px;color:var(--ink);font-weight:600;border-left:3px solid var(--primary);padding-left:18px}
.prose blockquote{margin:24px 0 26px;padding:16px 22px;background:var(--bg);border-left:3px solid var(--primary);border-radius:0 10px 10px 0}
.prose blockquote p{margin:0;color:#2a3a47;font-size:16px;line-height:1.75}
.prose blockquote footer{margin-top:10px;font-size:13px;color:var(--muted);font-weight:600}
.prose .body-xref{margin:22px 0;padding:13px 16px;background:#f4f9fc;border:1px solid #dcebf5;border-left:3px solid var(--primary);border-radius:0 8px 8px 0;font-size:13.5px;line-height:1.7;color:var(--muted)}
.prose .body-xref a{color:#0a5c8c;font-weight:600;text-decoration:none;border-bottom:1px dotted #7fb0cf}
.prose .body-xref a:hover{color:var(--primary-dark);border-bottom-style:solid}
.prose .inline-xref{margin:14px 0;padding:9px 14px;background:#f8fbfd;border-left:2px solid #9dc6e0;border-radius:0 6px 6px 0;font-size:13px;line-height:1.65;color:var(--muted)}
.prose .inline-xref a{color:#0a5c8c;font-weight:600;text-decoration:none;border-bottom:1px dotted #7fb0cf}
.prose .inline-xref a:hover{color:var(--primary-dark);border-bottom-style:solid}
.peer-hubs{margin:12px 0;font-size:13.5px;color:var(--muted)}
.peer-hubs a{color:var(--primary);font-weight:600;text-decoration:none}
.peer-hubs a:hover{text-decoration:underline}
.prose ul{margin:0 0 18px 22px;color:#2a3a47}
.prose li{margin-bottom:8px}
.prose .tbl-wrap{margin:26px 0;overflow-x:auto}
.prose .tbl-cap{font-size:13px;color:var(--muted);margin-bottom:8px;font-weight:600}
.prose table.cmp{border-collapse:collapse;width:100%;font-size:14px;min-width:620px;background:#fff}
.prose table.cmp th,.prose table.cmp td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top;line-height:1.5}
.prose table.cmp thead th{background:var(--primary);color:#fff;font-weight:700;white-space:nowrap}
.prose table.cmp tbody tr:nth-child(even) td{background:#fafcfd}
.prose table.cmp tbody td:first-child{background:#eef5fb;font-weight:700;color:var(--primary-dark);white-space:nowrap}
.prose .tbl-note{font-size:12.5px;color:var(--faint);margin-top:8px;line-height:1.6}
.art-src{max-width:820px;margin-top:28px;background:var(--bg);border-radius:10px;padding:14px 18px;font-size:13px;color:var(--muted)}
.art-src a{color:var(--primary);font-weight:600}
.prose figure.art-img{margin:30px 0}
.prose figure.art-img img{width:100%;border-radius:var(--radius);display:block;border:1px solid var(--line);background:#fff}
.prose figure.art-img figcaption{font-size:13px;color:var(--muted);margin-top:10px;text-align:center;line-height:1.5}
.prose figure.art-video{margin:30px 0}
.prose figure.art-video .video-link{display:block;position:relative;overflow:hidden;border-radius:var(--radius);border:1px solid var(--line);background:#000}
.prose figure.art-video img{width:100%;display:block;border-radius:var(--radius);opacity:.92;transition:.2s}
.prose figure.art-video .video-link:hover img{opacity:1}
.prose figure.art-video .play-btn{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:rgba(10,92,140,.9);color:#fff;display:flex;align-items:center;justify-content:center;font-size:22px;padding-left:4px;box-shadow:0 6px 20px rgba(0,0,0,.32);transition:.2s}
.prose figure.art-video .video-link:hover .play-btn{background:var(--primary);transform:translate(-50%,-50%) scale(1.06)}
.prose figure.art-video figcaption{font-size:13px;color:var(--muted);margin-top:10px;text-align:center;line-height:1.5}
.prose figure.art-video figcaption a{color:var(--primary);font-weight:600}
.related{padding-bottom:56px}

/* footer */
.site-footer{background:#0e2433;color:#aebccb;margin-top:56px}
.footer-inner{display:grid;grid-template-columns:2fr 1fr 1.4fr;gap:40px;padding:48px 24px 36px}
.footer-logo{margin-bottom:14px}
.footer-logo .logo-text{color:#fff}
.footer-brand p{font-size:14px;color:#8ba0b3}
.footer-col h4{color:#fff;font-size:15px;margin-bottom:14px}
.footer-col a{display:block;font-size:14px;color:#8ba0b3;margin-bottom:8px}
.footer-col a:hover{color:#fff}
.footer-col .small{font-size:13px;color:#71879b}
.footer-links{display:flex;align-items:center;gap:16px;flex-wrap:wrap;border-top:1px solid #1d3a4f;padding:18px 24px}
.fl-label{color:#fff;font-size:14px;font-weight:600;white-space:nowrap}
.fl-nav{display:flex;flex-wrap:wrap;gap:8px 18px}
.fl-nav a{font-size:13px;color:#8ba0b3;text-decoration:none}
.fl-nav a:hover{color:#fff;text-decoration:underline}
.footer-bottom{border-top:0;padding:18px 24px;font-size:13px;color:#71879b}
.footer-bottom .sep{margin:0 10px;color:#3a556b}
.footer-bottom a{color:#9fc3e0;text-decoration:none}
.footer-bottom a:hover{color:#cfe4f5;text-decoration:underline}

@media (max-width:900px){
  .card-grid,.card-grid.two,.card-grid.three{grid-template-columns:1fr 1fr}
  .card.featured{flex-direction:column}
  .hero h1{font-size:32px}
  .footer-inner{grid-template-columns:1fr}
  .br{display:none}
}
@media (max-width:620px){
  .card-grid,.card-grid.two,.card-grid.three{grid-template-columns:1fr}
  .main-nav a span{display:none}
  .main-nav a{padding:8px 10px;font-size:14px}
  .lang-switch{padding:4px 10px;font-size:12px}
  .co-link{margin-left:0}
  .hero{padding:48px 0}
  .hero h1{font-size:28px}
}
/* ===== 产能数据库页 ===== */
.cap-summary{display:flex;gap:18px;flex-wrap:wrap;margin:18px 0 6px}
.cap-stat{background:#f3f7fb;border:1px solid #dce7f0;border-radius:12px;padding:14px 20px;min-width:150px}
.cap-stat b{display:block;font-size:22px;color:#0a5c8c}
.cap-stat span{font-size:13px;color:#5b6b7a}
.cap-card-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:10px}
.cap-card-head h3{margin:0;font-size:17px}
.cap-ticker{font-size:12px;color:#7a8a98}
.cap-badge{background:#0a5c8c;color:#fff;border-radius:10px;padding:8px 12px;font-size:13px;font-weight:600;white-space:nowrap;text-align:center}
.cap-star{color:#c0392b;font-weight:700;margin-left:4px}
.cap-meta{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;margin:8px 0;font-size:13px}
.cap-meta dt{color:#5b6b7a}
.cap-meta dd{margin:0}
.cap-section{margin-top:10px}
.cap-label{display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:#90a0ad;margin-bottom:6px}
.cap-sites{margin:0;padding-left:18px;font-size:13px;color:#33424f}
.cap-note{font-size:12.5px;color:#5b6b7a;background:#f7f9fb;border-left:3px solid #dce7f0;padding:8px 10px;border-radius:0 6px 6px 0;margin:10px 0}
.cap-expand{font-size:13px;color:#33424f;margin:8px 0}
.cap-related{margin-top:10px;font-size:13px}
.cap-related a{display:inline-block;margin:2px 10px 2px 0;color:#0a5c8c}
.cap-notes{margin-top:26px;background:#fbfcfe;border:1px solid #eef2f6;border-radius:12px;padding:16px 20px}
.cap-notes h3{margin:0 0 6px;font-size:15px;color:#0a5c8c}
.cap-notes p{margin:0;font-size:13px;color:#5b6b7a;line-height:1.6}
/* 文章页 FAQ 区（配 FAQPage 结构化数据） */
.faq{margin:28px 0 8px;border-top:1px solid #eef2f6;padding-top:18px}
.faq h2{font-size:18px;color:#0a5c8c;margin:0 0 12px}
.faq-item{margin-bottom:14px}
.faq-item h3{margin:0 0 4px;font-size:15px;color:#16232e}
.faq-item p{margin:0;font-size:14px;color:#33424f;line-height:1.7}
/* 文章页 → 产能数据库 内链 */
.cap-xref{margin:0 0 14px}
.cap-xref a{display:inline-block;background:#eef5fb;color:#0a5c8c;border:1px solid #d6e6f2;border-radius:8px;padding:8px 14px;font-size:13px;font-weight:600}
.cap-xref a:hover{background:#0a5c8c;color:#fff}
/* 深度专题合集页 */
.topic-chain{list-style:none;counter-reset:step;display:flex;flex-direction:column;gap:14px;margin:6px 0 8px}
.topic-chain li{position:relative;background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:16px 20px 16px 64px;font-size:15px;color:#2a3a47;line-height:1.6}
.topic-chain li::before{counter-increment:step;content:counter(step,decimal-leading-zero);position:absolute;left:18px;top:14px;font-size:18px;font-weight:800;color:var(--primary)}
.topic-chain li b{color:var(--primary-dark);margin-right:6px}
.topic-card{border-top:3px solid var(--primary)}
.topic-insight{font-size:13.5px;color:var(--muted);border-top:1px dashed var(--line);padding-top:10px;margin-top:2px}
.topic-insight b{color:var(--accent);margin-right:4px}
/* 深度专题系列导航 & 文章页中心页回链 */
.series-strip{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;background:#f2f8fc;border:1px solid #d7e8f3;border-radius:10px;padding:10px 14px;margin:16px 0 4px;font-size:13px}
.series-strip .series-label{font-weight:700;color:var(--primary);letter-spacing:.02em}
.series-strip a{color:var(--primary);max-width:280px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.series-strip .series-hub{margin-left:auto;font-weight:600}
.art-hubs{display:flex;flex-wrap:wrap;gap:8px;margin:2px 0 14px}
.art-hubs a{display:inline-block;background:#f7f9fb;color:var(--primary);border:1px solid #e2eaf1;border-radius:8px;padding:6px 12px;font-size:12.5px;font-weight:600}
@media(max-width:640px){.series-strip .series-hub{margin-left:0}}
'''


def build_404(lang):
    """生成站点风格的 404 页面，供 Cloudflare not_found_handling=404-page 使用。"""
    if lang == "en":
        title = "Page not found · CXDMO"
        desc = "The page you requested could not be found."
        kicker = "ERROR 404"
        h1 = "Page not found"
        sub = "The page you are looking for may have been moved, removed, or never existed. Try one of these instead:"
        chips = [("/", "Home"), ("/news.html", "News"),
                 ("/companies.html", "Companies"), ("/about.html", "About")]
    else:
        title = "页面未找到 · CXDMO"
        desc = "您访问的页面不存在或已被移除。"
        kicker = "错误 404"
        h1 = "页面未找到"
        sub = "您访问的页面可能已被移动、删除，或从未存在。您可以："
        chips = [("/zh/", "首页"), ("/zh/news.html", "资讯"),
                 ("/zh/companies.html", "企业"), ("/zh/about.html", "关于")]
    chip_html = "".join(f'<a class="chip" href="{href}">{label}</a>' for href, label in chips)
    content = f'''<section class="hero">
  <div class="wrap">
    <div class="hero-kicker">{kicker}</div>
    <h1>{h1}</h1>
    <p class="hero-sub">{sub}</p>
    <div class="hero-chips">{chip_html}</div>
  </div>
</section>'''
    return page(lang, title, desc, "", content, p="404.html",
                extra_head='<meta name="robots" content="noindex">')


def build():
    validate_articles()  # 新增文章去重防护：重复 id / 来源 URL 中止，重复标题/同事件近似告警
    os.makedirs(os.path.join(ROOT, "dist", "articles"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "dist", "zh", "articles"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "dist", "companies"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "dist", "zh", "companies"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "dist", "assets"), exist_ok=True)

    # 复制源码级静态资源（favicon / og-image 等非生成资源）到 dist/assets，
    # 避免部署后这些引用 404；随后生成的 style.css 会覆盖复制进来的源码版本。
    src_assets = os.path.join(ROOT, "assets")
    if os.path.isdir(src_assets):
        shutil.copytree(src_assets, os.path.join(ROOT, "dist", "assets"), dirs_exist_ok=True)

    files = {}
    for lang in ("zh", "en"):
        pfx = "" if lang == "en" else "zh/"
        files[f"{pfx}index.html"] = build_index(lang)
        files[f"{pfx}news.html"] = build_news(lang)
        files[f"{pfx}companies.html"] = build_companies(lang)
        files[f"{pfx}capacity.html"] = build_capacity(lang)
        files[f"{pfx}topics.html"] = build_topics(lang)
        files[f"{pfx}metrics.html"] = build_metrics(lang)
        files[f"{pfx}about.html"] = build_about(lang)
        for c in COMPANIES:
            files[f"{pfx}companies/{c['id']}.html"] = build_company_hub(lang, c)
        for a in articles:
            files[f"{pfx}articles/{a['id']}.html"] = build_article(lang, a)
    # 404 页面（供 Cloudflare not_found_handling=404-page 服务缺失路径，避免 500）
    files["404.html"] = build_404("en")
    files["zh/404.html"] = build_404("zh")
    files["assets/style.css"] = STYLE

    # sitemap（双语 + hreflang 交替 + 文章页 lastmod）
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
          '        xmlns:xhtml="http://www.w3.org/1999/xhtml"\n'
          '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')

    def _alt_pair(pname):
        """给定路径（'' | 'news.html' | 'articles/x.html'），返回 (en_loc, zh_loc)。"""
        if pname.startswith("articles/"):
            base = pname  # articles/x.html
            return (f"{DOMAIN}/{base}", f"{DOMAIN}/zh/{base}")
        en = f"{DOMAIN}/{pname}" if pname else f"{DOMAIN}/"
        zh = f"{DOMAIN}/zh/{pname}" if pname else f"{DOMAIN}/zh/"
        return (en, zh)

    def _url(loc, lastmod, en_loc, zh_loc, img=None, img_title=None):
        s = f"  <url>\n    <loc>{loc}</loc>\n"
        if lastmod:
            s += f"    <lastmod>{lastmod}</lastmod>\n"
        s += (f'    <xhtml:link rel="alternate" hreflang="en" href="{en_loc}"/>\n'
              f'    <xhtml:link rel="alternate" hreflang="zh-CN" href="{zh_loc}"/>\n'
              f'    <xhtml:link rel="alternate" hreflang="x-default" href="{en_loc}"/>\n')
        if img:
            s += f"    <image:image>\n      <image:loc>{img}</image:loc>\n"
            if img_title:
                s += f"      <image:title>{esc(img_title)}</image:title>\n"
            s += "    </image:image>\n"
        s += "  </url>\n"
        return s

    # 静态页：双语各列一次（带全量 hreflang 交替；每次构建均刷新列表/内链，lastmod 用构建日）
    latest_all = max(a["date"] for a in articles)
    for pname in ("", "news.html", "companies.html", "capacity.html", "topics.html", "metrics.html", "about.html"):
        en_loc, zh_loc = _alt_pair(pname)
        sm += _url(en_loc, BUILD_DATE, en_loc, zh_loc)
        sm += _url(zh_loc, BUILD_DATE, en_loc, zh_loc)
    # 静态公司 hub：双语各列一次，lastmod 取该公司最新报道日期
    for c in COMPANIES:
        pname = f"companies/{c['id']}.html"
        own = [a["date"] for a in articles if co_matches(a["company"], c["name"])]
        lm = max(own) if own else latest_all
        en_loc, zh_loc = _alt_pair(pname)
        sm += _url(en_loc, lm, en_loc, zh_loc)
        sm += _url(zh_loc, lm, en_loc, zh_loc)
    # 文章页：双语各列一次
    for a in articles:
        pname = f"articles/{a['id']}.html"
        en_loc, zh_loc = _alt_pair(pname)
        lm = date_iso(a["date"])
        sm += _url(en_loc, lm, en_loc, zh_loc,
                   f"{DOMAIN}/assets/img/{a['id']}-en.png", a_title(a, "en"))
        sm += _url(zh_loc, lm, en_loc, zh_loc,
                   f"{DOMAIN}/assets/img/{a['id']}.png", a_title(a, "zh"))
    sm += "</urlset>\n"
    files["sitemap.xml"] = sm
    # 显式放行主流 AI 抓取器（GEO）；同时把仅靠 JS 筛选的 ?company= 变体排除抓取预算，
    # 该企业内容已由静态 /companies/<id>.html hub 承载。
    ai_agents = ("GPTBot", "ClaudeBot", "PerplexityBot", "CCBot", "Google-Extended", "Bingbot")
    robots_lines = []
    for ua in ai_agents:
        robots_lines += [f"User-agent: {ua}", "Allow: /", ""]
    robots_lines += ["User-agent: *", "Allow: /", "Disallow: /*?company=", "",
                     f"Sitemap: {DOMAIN}/sitemap.xml"]
    files["robots.txt"] = "\n".join(robots_lines) + "\n"

    # llms.txt / llms-full.txt：给 AI / LLM 的可读索引；全文索引只含标题/摘要/出处，不含正文全文。
    llms_lines = [
        "# CXDMO",
        "",
        "> CXDMO (Contract X Development & Manufacturing Organization) industry news portal —",
        "> tracking WuXi AppTec, WuXi Biologics, WuXi XDC, BioDlink, Pharmaron, Asymchem, Porton,",
        "> Samsung Biologics, Lonza and Insilico Medicine. Results, capacity, M&A and partnerships.",
        "",
        "## Pages",
        f"- [Home]({DOMAIN}/): hero, top story and latest news ({len(articles)} stories).",
        f"- [News]({DOMAIN}/news.html): full article index, filterable by segment, category and keyword.",
        f"- [Companies]({DOMAIN}/companies.html): profiles for {len(COMPANIES)} tracked CXDMO organizations.",
        f"- [Capacity database]({DOMAIN}/capacity.html): bioreactor capacity, sites and modalities (Dataset JSON-LD).",
        f"- [In-Depth Reports]({DOMAIN}/topics.html): the 2026 Q3 deep-dive series ({len(SERIES_IDS)} reports).",
        f"- [Key Metrics 2026]({DOMAIN}/metrics.html): citable operating signals, each linked to its original source.",
        f"- [About]({DOMAIN}/about.html): what a CXDMO is, editorial sources and disclaimer.",
        "",
        "## 中文入口 / Chinese entry points",
        f"- [首页]({DOMAIN}/zh/): 中文首页与最新报道。",
        f"- [资讯]({DOMAIN}/zh/news.html): 全部 {len(articles)} 篇中文报道。",
        f"- [企业]({DOMAIN}/zh/companies.html): {len(COMPANIES)} 家追踪企业档案。",
        f"- [产能数据库]({DOMAIN}/zh/capacity.html) · [深度专题]({DOMAIN}/zh/topics.html) · [关键指标]({DOMAIN}/zh/metrics.html) · [关于]({DOMAIN}/zh/about.html).",
        "",
        "## Deep-dive reports (2026 Q3)",
    ]
    for i, rid in enumerate(SERIES_IDS, 1):
        a = next((x for x in articles if x["id"] == rid), None)
        if a:
            llms_lines.append(
                f"- T{i}. [{a_title(a, 'en')}]({DOMAIN}/articles/{rid}.html) · "
                f"中文: {DOMAIN}/zh/articles/{rid}.html")
    llms_lines += ["", "## Company hubs (static, server-rendered coverage)"]
    for c in COMPANIES:
        ce = COMPANIES_EN.get(c["id"], {})
        tagline_en = ce.get("tagline", c["tagline"])
        n_own = len([a for a in articles if co_matches(a["company"], c["name"])])
        llms_lines.append(
            f"- [{c['name_en']} ({c['name']})]({DOMAIN}/companies/{c['id']}.html) · "
            f"中文档案: {DOMAIN}/zh/companies/{c['id']}.html: "
            f"{tagline_en}; {n_own} stories; official: {c['site']}")
    llms_lines += ["", "## Articles (English, newest first)"]
    for a in articles:
        llms_lines.append(f"- [{a_title(a, 'en')}]({DOMAIN}/articles/{a['id']}.html) ({a['date']})")
    llms_lines += ["", "## 中文文章（按日期倒序）"]
    for a in articles:
        llms_lines.append(f"- [{a['title']}]({DOMAIN}/zh/articles/{a['id']}.html) ({a['date']})")
    llms_lines += [
        "",
        "## Machine-readable details",
        f"- [Full index with summaries and sources]({DOMAIN}/llms-full.txt).",
        f"- [Sitemap]({DOMAIN}/sitemap.xml) · [Robots]({DOMAIN}/robots.txt).",
        "- Structured data: Organization, WebSite, NewsArticle (identifier, sameAs, speakable, citation), FAQPage, CollectionPage, Dataset, ItemList, BreadcrumbList.",
        "- Sitemap includes hreflang alternates and per-article image URLs.",
        "- Cite as: cxdmo.com / CXDMO, with the article URL and its listed original source.",
        "",
        "## Citation conventions",
        "- Each story is dated by publication date (ISO 8601) and names its original source with a direct URL.",
        "- Financial figures follow the reporting currency and period stated by the issuer (e.g. CNY/RMB, USD, KRW);",
        "  do not mix quarterly, nine-month and full-year figures without noting the period.",
        "- When two figures look similar, the article text and FAQ clarify whether they refer to the same metric.",
        "",
        "## Languages",
        "- English is the default at the root path.",
        f"- Chinese is served at {DOMAIN}/zh/ (explicit URLs are stable; only `/` auto-detects language).",
        "",
        "## Content sources",
        "- Public company announcements, financial filings and industry media reports.",
        "- Every article cites its original source; no full-text republishing of closed channels.",
        "",
        "## Last updated",
        f"- {max(a['date'] for a in articles)}",
    ]
    files["llms.txt"] = "\n".join(llms_lines) + "\n"

    full_lines = [
        "# CXDMO full index",
        "",
        "> Titles, summaries, entity labels, FAQs and source citations for all cxdmo.com stories.",
        "> Article body text is available at the URLs below in HTML.",
        "",
    ]
    for a in articles:
        aid = a["id"]
        en_faq = _extract_faq(a_body(a, "en"))
        zh_faq = _extract_faq(a_body(a, "zh"))
        full_lines += [
            f"## {aid} | {a['date']}",
            f"EN title: {a_title(a, 'en')}",
            f"EN summary: {a_summary(a, 'en')}",
            f"EN URL: {DOMAIN}/articles/{aid}.html",
            f"EN entity: {a_company(a, 'en')} | category: {a_cat(a, 'en')}",
            f"ZH title: {a['title']}",
            f"ZH summary: {a['summary']}",
            f"ZH URL: {DOMAIN}/zh/articles/{aid}.html",
            f"ZH entity: {a_company(a, 'zh')} | category: {a_cat(a, 'zh')}",
            f"Source: {a_source(a, 'en')} — {a_source_url(a, 'en')}",
        ]
        if en_faq:
            full_lines.append("EN FAQ:")
            for f in en_faq[:5]:
                full_lines.append(f"  Q: {f.get('q', '')}")
                full_lines.append(f"  A: {f.get('a', '')}")
        if zh_faq:
            full_lines.append("中文 FAQ:")
            for f in zh_faq[:5]:
                full_lines.append(f"  Q: {f.get('q', '')}")
                full_lines.append(f"  A: {f.get('a', '')}")
        full_lines.append("")
    files["llms-full.txt"] = "\n".join(full_lines) + "\n"

    # IndexNow 验证密钥文件：密钥即文件名与内容，部署后位于 https://cxdmo.com/<key>.txt，
    # 供 Bing/Yandex/Naver 等校验站点所有权；URL 推送见 submit_indexnow.py。
    files[f"{INDEXNOW_KEY}.txt"] = INDEXNOW_KEY

    for path, content in files.items():
        full = os.path.join(ROOT, "dist", path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)

    # 清理上次构建遗留、本次未生成的页面类文件（例如已下线文章的 .html）。
    # dist 是“增量覆盖”写入的：若不清理，被移除的文章页会继续在线可访问，
    # 且因资产优先路由，worker 根本不会被触发（301 别名也随之失效）。
    # 仅清理 build.py 自己生成的文本类产物，不动 assets 下的图片资源。
    prune_ext = (".html", ".xml", ".txt", ".css")
    written = {os.path.normpath(p) for p in files}
    dist_root = os.path.join(ROOT, "dist")
    pruned = []
    for root, _dirs, names in os.walk(dist_root):
        for name in names:
            rel = os.path.relpath(os.path.join(root, name), dist_root)
            if rel.endswith(prune_ext) and os.path.normpath(rel) not in written:
                os.remove(os.path.join(root, name))
                pruned.append(rel.replace(os.sep, "/"))
    if pruned:
        print(f"Pruned {len(pruned)} stale file(s): {', '.join(sorted(pruned))}")

    print(f"Done. {len(articles)} articles x 2 languages, {len(COMPANIES)} companies, {len(files)} files.")


if __name__ == "__main__":
    build()
