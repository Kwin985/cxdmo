#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""药明康德米德尔顿基地投产双语条目（官方 Bilingual 原文 + 2 张实拍图）。"""
import json, re

AID = "wuxi-apptec-middletown-2026"
seq = json.load(open("_wx9_seq.json", encoding="utf-8"))

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

# 中文 1-9, 英文 10-20
zh_paras = [clean(s["v"]) for s in seq[1:10] if s["t"] == "p" and clean(s["v"])]
en_paras = [clean(s["v"]) for s in seq[10:21] if s["t"] == "p" and clean(s["v"])]

zh_body = [
    {"lead": "美国特拉华州米德尔顿，2026 年 11 月 30 日——药明康德全新制药生产基地正式投入运营：投资 5 亿美元、占地 174 万平方英尺，全面运营后提供约 500 个全职岗位，是公司在美国规模最大的运营基地。"},
    {"img": f"/assets/img/{AID}/cover-middletown.jpg", "caption": "药明康德米德尔顿基地航拍（特拉华州，美国最大运营基地）"},
]
for t in zh_paras[1:]:  # 第 0 段已并入 lead
    zh_body.append({"p": t})
zh_body.insert(3, {"img": f"/assets/img/{AID}/site-aerial.jpg", "caption": "米德尔顿基地高清航拍：临床及商业化制剂成品生产（口服固体制剂 + 无菌灌装，官网原图）"})

en_body = [
    {"lead": "MIDDLETOWN, Delaware, November 30, 2026 - WuXi AppTec today announced the start of operations at its new pharmaceutical manufacturing facility in Middletown, Delaware: USD 500 million invested, 1.74 million square feet, and approximately 500 full-time jobs once fully operational - the company's largest site in the United States."},
    {"img": f"/assets/img/{AID}/cover-middletown.jpg", "caption": "Aerial view of WuXi AppTec's Middletown, Delaware site - the company's largest U.S. facility"},
]
for t in en_paras[1:]:
    en_body.append({"p": t})
en_body.insert(3, {"img": f"/assets/img/{AID}/site-aerial.jpg", "caption": "The Middletown site: clinical and commercial finished-dose manufacturing (oral solids + sterile fill-finish)"})

FAQ_ZH = [
    {"q": "米德尔顿基地的规模与投产节奏？", "a": "投资 5 亿美元、占地 174 万平方英尺，是药明康德在美国最大运营基地，全面运营后约 500 个全职岗位。实验室与口服固体制剂产线已投运；配套包装贴标 2027 Q3 上线；无菌灌装线 2027 Q4 启用、其包装贴标 2028 Q2 投用。"},
    {"q": "基地提供哪些能力？", "a": "临床及商业化阶段的制剂成品生产：口服固体制剂、无菌灌装制剂，以及配套包装与贴标服务——把候选药物制成可用于临床试验、最终惠及患者的成品药。"},
    {"q": "与美国圣地亚哥基地是什么关系？", "a": "米德尔顿建立在药明康德自 2016 年起在加州圣地亚哥开展的新药开发与生产业务之上，并纳入横跨美国、欧洲、亚洲的全球生产网络；2026 年已完成瑞士业务扩展，新加坡产能在建。"},
    {"q": "对客户意味着什么？", "a": "新增一个美国本地生产选项：更贴近客户运营所在地、由全球网络支撑，在规划药品供应时获得更大灵活性与效率；公司全球统一质量体系与运营标准直接复制到位。"},
]
FAQ_EN = [
    {"q": "What is the scale and start-up timeline of the Middletown site?", "a": "USD 500 million invested, 1.74 million square feet, the company's largest U.S. facility, with ~500 full-time jobs at full operation. Labs and oral solid dosage lines are operational; packaging/labeling follows in Q3 2027; sterile fill-finish starts Q4 2027 with its packaging/labeling in Q2 2028."},
    {"q": "What capabilities does it provide?", "a": "Finished drug product manufacturing for clinical and commercial supply - oral solid dosage forms and sterile fill-finish - plus packaging and labeling: turning candidates into medicines ready for trials and ultimately patients."},
    {"q": "How does it relate to the San Diego site?", "a": "Middletown builds on WuXi AppTec's U.S. operations in San Diego since 2016 and joins a global network across the U.S., Europe and Asia; Swiss operations expanded in 2026 and Singapore capacity is under development."},
    {"q": "What does it mean for clients?", "a": "A new U.S.-based manufacturing option: closer to where clients operate, backed by the global network, giving greater flexibility and efficiency in planning medicine supply under one global quality system."},
]
for lang, faq in [("zh", FAQ_ZH), ("en", FAQ_EN)]:
    pass
zh_body += [{"h": "FAQ"}, {"faq": FAQ_ZH}]
en_body += [{"h": "FAQ"}, {"faq": FAQ_EN}]

zh = {
    "id": AID, "date": "2026-11-30", "company": "药明康德", "category": "产能",
    "title": "药明康德美国最大基地投产：5 亿美元、174 万平方英尺，把制剂成品产能搬到客户身边",
    "summary": "药明康德位于特拉华州米德尔顿的新基地 11 月 30 日正式投产：投资 5 亿美元、占地 174 万平方英尺、约 500 个岗位，为公司在美最大运营基地。口服固体制剂已投运，无菌灌装 2027 Q4 启用——全球统一 CRDMO 能力进一步贴近美国客户。",
    "source": "药明康德官方微信公众号 Bilingual News（2026-11-30）及公司官网新闻稿，含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s?__biz=MzAwMDA5NTIxNQ==&mid=2650129861&idx=1&sn=9111f1bb34af54b6f787276c3152ea05",
    "body": zh_body,
}
en = {
    "title": "WuXi AppTec's Largest U.S. Site Begins Operations: USD 500M, 1.74M Sq Ft, Finished-Dose Capacity Closer to Clients",
    "summary": "WuXi AppTec's new facility in Middletown, Delaware began operations on November 30: USD 500 million invested, 1.74 million square feet, ~500 jobs - the company's largest U.S. site. Oral solids are online; sterile fill-finish starts Q4 2027 - bringing its unified global CRDMO capabilities closer to U.S. clients.",
    "source": "WuXi AppTec official WeChat Bilingual News (Nov 30, 2026) and company press release, original English text",
    "source_url": "https://mp.weixin.qq.com/s?__biz=MzAwMDA5NTIxNQ==&mid=2650129861&idx=1&sn=9111f1bb34af54b6f787276c3152ea05",
    "body": en_body,
}

def dump_zh(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)

def dump_en(key, obj):
    lines = json.dumps(obj, ensure_ascii=False, indent=2).split("\n")
    lines[0] = f'"{key}": ' + lines[0]
    return "\n".join(lines)

open(f"{AID}_zh_inner.txt", "w", encoding="utf-8").write(dump_zh(zh))
open(f"{AID}_en_inner.txt", "w", encoding="utf-8").write(dump_en(AID, en))
print("zh:", len(zh_body), "en:", len(en_body))
