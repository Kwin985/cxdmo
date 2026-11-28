#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从弗若斯特沙利文奖项微信原文 JSON 生成中英条目源文件（忠实官方原文）。"""
import json, re

AID = "wuxi-biologics-frost-sullivan-2026"
IMG_BASE = f"/assets/img/{AID}"
d = json.load(open("_wx2_body.json", encoding="utf-8"))

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def fix_en(s):
    s = s.replace("Frost & Sullivan'sGlobal", "Frost & Sullivan's Global")
    s = s.replace("andfurther", "and further")
    s = s.replace("\u2019", "'")
    return re.sub(r"\s+", " ", s).strip()

# 按 URL 特征匹配：奖项图仅中文版有；logo 两版都有
URL_MAP = [
    (("rEJJR6dT",), "award-2026.png", "弗若斯特沙利文 2026 全球生物药 CRDMO 客户价值领导力奖", "__SKIP__"),
    (("A7Z1R58d",), "logo.png", "药明生物 WuXi Biologics — Global Solution Provider", "WuXi Biologics — Global Solution Provider"),
]

def build_blocks(seq, is_en):
    out = []
    for s in seq:
        if s["t"] == "img":
            for keys, fn, cap_zh, cap_en in URL_MAP:
                cap = cap_en if is_en else cap_zh
                if cap == "__SKIP__":
                    continue
                if any(k in s["v"] for k in keys):
                    out.append({"img": f"{IMG_BASE}/{fn}", "caption": cap})
                    break
            continue
        t = clean(s["v"])
        if not t:
            continue
        out.append({"p": fix_en(t) if is_en else t})
    return out

zh_blocks = build_blocks(d["zh"], False)
en_blocks = build_blocks(d["en"], True)

zh = {
    "id": AID,
    "date": "2026-11-24",
    "company": "药明生物",
    "category": "里程碑",
    "title": "药明生物蝉联弗若斯特沙利文「全球客户价值领导力奖」",
    "summary": "药明生物连续第二年荣获弗若斯特沙利文「全球客户价值领导力奖」。截至 2026 年 6 月底平台综合项目达 1064 个、上半年新增 169 个（复杂分子占 71%），PPQ 成功率 100%、累计通过 49 次全球监管检查——奖项背后是一体化 CRDMO 平台与全球交付能力的兑现。",
    "source": "药明生物官方微信公众号（2026-11-24），含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s/gWTmvCZt14_4xwD2iJB_Dw",
    "body": [{"lead": "中国上海，2026 年 11 月 24 日——全球领先的 CRDMO 服务公司药明生物（2269.HK）宣布，连续第二年荣获弗若斯特沙利文「全球客户价值领导力奖」。"}],
}
for b in zh_blocks[2:]:  # 跳过地点/日期
    zh["body"].append(b)

en = {
    "title": "WuXi Biologics Again Honored with Frost & Sullivan's Global Customer Value Leadership Recognition",
    "summary": "WuXi Biologics has received Frost & Sullivan's Global Customer Value Leadership Recognition for the second consecutive year. With 1,064 integrated projects as of June 30, 2026 (169 added in H1, 71% complex modalities), a 100% PPQ success rate and 49 global regulatory inspections, the award underscores the delivery of its integrated CRDMO platform.",
    "source": "WuXi Biologics official WeChat post (Nov 24, 2026), original English text",
    "source_url": "https://mp.weixin.qq.com/s/gWTmvCZt14_4xwD2iJB_Dw",
    "body": [{"lead": "SHANGHAI, China, November 24, 2026 - WuXi Biologics (2269.HK), a leading global CRDMO, today announced it has been honored with Frost & Sullivan's Global Customer Value Leadership Recognition for the second consecutive year."}],
}
for b in en_blocks[2:]:
    en["body"].append(b)

def dump_zh(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)

def dump_en(key, obj):
    lines = json.dumps(obj, ensure_ascii=False, indent=2).split("\n")
    lines[0] = f'"{key}": ' + lines[0]
    return "\n".join(lines)

open(f"{AID}_zh_inner.txt", "w", encoding="utf-8").write(dump_zh(zh))
open(f"{AID}_en_inner.txt", "w", encoding="utf-8").write(dump_en(AID, en))
print("zh blocks:", len(zh["body"]), "en blocks:", len(en["body"]))
