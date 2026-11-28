#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从微信原文结构化 JSON 生成 cxdmo 双语条目源文件（flush-left），忠实原文。"""
import json, re, io

AID = "wuxi-biologics-nj-ppq-2026"
IMG_BASE = f"/assets/img/{AID}"
d = json.load(open("_wx_body.json", encoding="utf-8"))

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def fix_en(s):
    # 修正微信 HTML 抽取导致的粘连（缺空格）
    for a, b in [("andfurther", "and further"), (" manufacturing network.Through", " manufacturing network. Through"),
                 ("broaderglobalnetwork", "broader global network"), ("globalnetwork", "global network"),
                 ("processdevelopment", "process development"), ("development,", "development, "),
                 ("clinical-to-commercial manufacturing", "clinical-to-commercial manufacturing"),
                 ("moreefficient", "more efficient"), ("life-saving", "life-saving")]:
        s = s.replace(a, b)
    s = re.sub(r"(?<=\.) (?=[a-z])", " ", s)  # no-op safe
    s = re.sub(r"\s+", " ", s).strip()
    return s

# 图片块映射（按 seq 编号，来自 zh/en 数组索引）
# zh 数组索引: 3=nj-site(seq05),6=ceo(seq08),12=logo(seq21)
# en 数组索引: 4=nj-site,9=ceo,15=logo
# 按图片 URL 中的唯一片段匹配（避免有效块索引与原始 seq 索引错位）
# URL 尾段特征：nj-site=OibvxOCL / ceo=LVmv9tGX / logo=rK5ILN6Z
# 中文与英文版同一张图可能用不同 CDN 前缀，故每个 key 支持多个候选片段
URL_MAP = [
    (("OibvxOCL",), "nj-site.jpg", "药明生物美国新泽西州克兰伯里基地（MFG18 所在地）", "WuXi Biologics' Cranbury, New Jersey site (home of MFG18)"),
    (("LVmv9tGX",), "ceo-chen.png", "陈智胜博士，药明生物首席执行官", "Dr. Chris Chen, CEO of WuXi Biologics"),
    (("pRQHlJXB",), "ceo-chen.png", "__EN_ONLY__", "Dr. Chris Chen, CEO of WuXi Biologics"),
    (("rK5ILN6Z",), "logo.png", "药明生物 WuXi Biologics — Global Solution Provider", "WuXi Biologics — Global Solution Provider"),
]

def build_blocks(seq, imgmap, is_en):
    out = []
    for i, s in enumerate(seq):
        if s["t"] == "img":
            for keys, fn, cap_zh, cap_en in URL_MAP:
                if cap_zh == "__EN_ONLY__" and not is_en:
                    continue
                if any(k in s["v"] for k in keys):
                    out.append({"img": f"{IMG_BASE}/{fn}", "caption": cap_en if is_en else cap_zh})
                    break
            continue
        t = clean(s["v"])
        if not t:
            continue
        out.append({"p": fix_en(t) if is_en else t})
    return out

zh_seq, en_seq = d["zh"], d["en"]
zh_blocks = build_blocks(zh_seq, URL_MAP, False)
en_blocks = build_blocks(en_seq, URL_MAP, True)

# 中文：去掉开头的 "Swipe Left For English News"（在 seq[1]，未纳入 zh_seq 从 index2 起，OK）
# 构造中文条目
zh_entry = {
    "id": AID,
    "date": "2026-11-23",
    "company": "药明生物",
    "category": "里程碑",
    "title": "药明生物美国新泽西基地完成商业化项目 PPQ 生产：MFG18 正式迈入商业化",
    "summary": "药明生物宣布其位于美国新泽西州克兰伯里的生物药原液十八厂（MFG18）成功完成商业化项目工艺性能确认（PPQ）生产，标志着该基地正式迈入商业化生产阶段。MFG18 总产能预计 2027 年达 13300 升，叠加伍斯特基地 36000 升规划，美国一体化生物药服务网络进一步夯实。",
    "source": "药明生物官方微信公众号（2026-11-23），含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s/iShc3XzVzNH1Pjx3FSaWig",
    "body": [],
}
# 导语（站点惯例）+ 原文正文
zh_entry["body"].append({"lead": "美国新泽西州克兰伯里，2026 年 11 月 23 日——全球领先的 CRDMO 药明生物（2269.HK）宣布，其位于新泽西州的生物药原液十八厂（MFG18）成功完成商业化项目工艺性能确认（PPQ）生产，标志该基地正式迈入商业化生产阶段。"})
# 跳过 zh_blocks 前两条（地点/日期，已并入导语），保留其余
for b in zh_blocks[2:]:
    zh_entry["body"].append(b)

en_entry = {
    "title": "WuXi Biologics' U.S. Site in New Jersey Completes Commercial PPQ Campaign",
    "summary": "WuXi Biologics announced the successful completion of the commercial Process Performance Qualification (PPQ) campaign at MFG18, its drug substance facility in Cranbury, New Jersey, marking the site's entry into commercial manufacturing. MFG18 is expected to reach 13,300 liters by 2027, complementing the 36,000-liter planned capacity in Worcester, Massachusetts.",
    "source": "WuXi Biologics official WeChat post (Nov 23, 2026), original English text",
    "source_url": "https://mp.weixin.qq.com/s/iShc3XzVzNH1Pjx3FSaWig",
    "body": [],
}
en_entry["body"].append({"lead": "Cranbury, New Jersey, United States, November 23, 2026 - WuXi Biologics (2269.HK), a leading global CRDMO, today announced the successful completion of the commercial Process Performance Qualification (PPQ) campaign at MFG18, its drug substance facility in Cranbury, New Jersey, marking the site's entry into commercial manufacturing."})
for b in en_blocks[3:]:
    en_entry["body"].append(b)

# 序列化：zh 是完整 dict，en 是 "id": {...} 项
def dump_zh(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)

def dump_en(key, obj):
    s = json.dumps(obj, ensure_ascii=False, indent=2)
    # 首行替换为 "id": {
    lines = s.split("\n")
    lines[0] = f'"{key}": ' + lines[0]
    return "\n".join(lines)

open(f"{AID}_zh_inner.txt", "w", encoding="utf-8").write(dump_zh(zh_entry))
open(f"{AID}_en_inner.txt", "w", encoding="utf-8").write(dump_en(AID, en_entry))
print("zh body blocks:", len(zh_entry["body"]))
print("en body blocks:", len(en_entry["body"]))
print("written", AID, "inner files")
