#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""药明生物爱尔兰基地 EMA 批准双语条目（官方中英原文 + 3 图）。"""
import json, re

AID = "wuxi-biologics-ireland-ema-2026"
IMG_BASE = f"/assets/img/{AID}"
seq = json.load(open("_wx10_seq.json", encoding="utf-8"))

# 图片 URL 特征（中英版 CDN 前缀不同）
URL_MAP = [
    (("iaicbBbPm",), "ireland-site.jpg",
     "药明生物爱尔兰敦多克基地航拍：欧洲核心商业化生产基地，原液产能 54000 升",
     "Aerial view of WuXi Biologics' Dundalk, Ireland site: key European commercial hub with 54,000 L DS capacity"),
    (("3auLLXSWS",), "ceo-chen.png",
     "陈智胜博士，药明生物首席执行官", "Dr. Chris Chen, CEO of WuXi Biologics"),
    (("Rlx9aTXC",), "logo.jpg",
     "药明生物 WuXi Biologics — Global Solution Provider", "WuXi Biologics — Global Solution Provider"),
]

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def fix_en(s):
    s = s.replace("importantmilestone", "important milestone")
    return clean(s)

def build(seg, is_en):
    out = []
    seen_imgs = set()
    for s in seg:
        if s["t"] == "img":
            for keys, fn, cz, ce in URL_MAP:
                if any(k in s["v"] for k in keys):
                    if fn not in seen_imgs:
                        out.append({"img": f"{IMG_BASE}/{fn}", "caption": ce if is_en else cz})
                        seen_imgs.add(fn)
                    break
            continue
        t = clean(s["v"])
        if t:
            out.append({"p": fix_en(t) if is_en else t})
    return out

zh_blocks = build(seq[2:34], False)
en_blocks = build(seq[34:66], True)

zh_body = [
    {"lead": "爱尔兰敦多克，2026 年 12 月 7 日——全球领先的 CRDMO 药明生物（2269.HK）宣布，其爱尔兰基地再获欧洲药品管理局（EMA）批准，将为一家全球制药企业的创新生物药开展商业化生产。"},
] + zh_blocks

en_body = [
    {"lead": "DUNDALK, Ireland, December 7, 2026 - WuXi Biologics (2269.HK), a leading global CRDMO, today announced that its Ireland site has received another approval from the European Medicines Agency (EMA) for commercial manufacture of an innovative biologic for a global pharmaceutical client."},
    {"img": f"{IMG_BASE}/ireland-site.jpg", "caption": "Aerial view of WuXi Biologics' Dundalk, Ireland site: key European commercial hub with 54,000 L DS capacity"},
] + en_blocks

FAQ_ZH = [
    {"q": "这次 EMA 批准的核心意义是什么？", "a": "这是爱尔兰基地商业化项目组合的又一次扩容——将为一家全球药企的创新生物药开展商业化生产。对基地而言，是继 12/03 无锡马山 6 厂零发现项过 EMA 检查后，欧洲监管体系对药明生物商业化交付能力的又一次背书。"},
    {"q": "爱尔兰基地的产能与能力有多大？", "a": "基地拥有 54000 升原液产能（流加 48000 升 + 灌流 6000 升），单批次生产规模最高 16000 升，是药明生物欧洲核心商业化生产基地之一；已成功完成多个大规模 PPQ（工艺性能确认）项目。"},
    {"q": "药明生物的质量合规记录如何？", "a": "截至 2026 年 6 月，累计成功通过 49 次监管机构检查，包括 23 次 FDA 和 EMA 检查；依托全球统一的质量体系，全球网络持续支撑客户的商业化供应。12 月内连续两次 EMA 相关利好（无锡检查零发现项 + 爱尔兰新获批）。"},
    {"q": "爱尔兰基地还获得过哪些行业认可？", "a": "过去四年屡获殊荣：2023 年 ISPE 国际制药工程协会最佳设施奖（Facility of the Year）、2024 年劳斯郡商业大奖「年度最佳企业奖」、2025 年亦有重要奖项——从设施建设到运营表现均获业界认可。"},
]
FAQ_EN = [
    {"q": "What is the significance of this EMA approval?", "a": "It expands the Ireland site's commercial project portfolio with commercial manufacture of an innovative biologic for a global pharma client. Following the zero-finding EMA inspection of six Wuxi Mashan facilities on Dec 3, it is another EU regulatory endorsement of WuXi Biologics' commercial delivery capability."},
    {"q": "What are the Ireland site's capacity and capabilities?", "a": "54,000 L of drug substance capacity (48,000 L fed-batch + 6,000 L perfusion), with maximum batch size up to 16,000 L - one of the company's key European commercial hubs, having completed multiple large-scale PPQ campaigns."},
    {"q": "What is the company's quality and compliance record?", "a": "As of June 2026, 49 regulatory inspections passed, including 23 by FDA and EMA; its unified global quality system underpins commercial supply worldwide. December brought two EMA positives: zero findings at Wuxi Mashan and this new Ireland approval."},
    {"q": "What other recognition has the Ireland site received?", "a": "Major industry awards in each of the past four years, including the 2023 ISPE Facility of the Year Award and the 2024 Louth Business Awards 'Company of the Year' - recognition spanning facility design and operational excellence."},
]

zh_body += [{"h": "FAQ"}, {"faq": FAQ_ZH}]
en_body += [{"h": "FAQ"}, {"faq": FAQ_EN}]

zh = {
    "id": AID, "date": "2026-12-07", "company": "药明生物", "category": "里程碑",
    "title": "药明生物爱尔兰基地再获 EMA 批准：54000 升原液产能的商业化项目组合继续扩容",
    "summary": "药明生物爱尔兰敦多克基地 12 月 7 日再获 EMA 批准，将为一家全球药企的创新生物药开展商业化生产。基地拥有 54000 升原液产能（流加 48000L + 灌流 6000L）、单批次最高 16000 升，已成功完成多个大规模 PPQ 项目——12 月内第二次获得欧洲监管背书。",
    "source": "药明生物官方微信公众号（2026-12-07），含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s/RenWjk4j9KrcYQ07FCfH2Q",
    "body": zh_body,
}
en = {
    "title": "WuXi Biologics' Ireland Site Receives Another EMA Approval, Expanding Commercial Portfolio at 54,000 L DS Capacity",
    "summary": "WuXi Biologics' Dundalk, Ireland site received another EMA approval on December 7 for commercial manufacture of an innovative biologic for a global pharma client. The site has 54,000 L DS capacity (48,000 L fed-batch + 6,000 L perfusion), up to 16,000 L batch size, and multiple completed large-scale PPQ campaigns - its second EU regulatory endorsement in December.",
    "source": "WuXi Biologics official WeChat post (Dec 7, 2026), original English text",
    "source_url": "https://mp.weixin.qq.com/s/RenWjk4j9KrcYQ07FCfH2Q",
    "body": en_body,
}

open(f"{AID}_zh_inner.txt", "w", encoding="utf-8").write(json.dumps(zh, ensure_ascii=False, indent=2))
lines = json.dumps(en, ensure_ascii=False, indent=2).split("\n")
lines[0] = f'"{AID}": ' + lines[0]
open(f"{AID}_en_inner.txt", "w", encoding="utf-8").write("\n".join(lines))
print("zh:", len(zh_body), "en:", len(en_body))
