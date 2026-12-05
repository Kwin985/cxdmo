#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""药明生物 EMA 检查 + 杭州扩产 两篇双语条目生成（忠实官方中英原文）。"""
import json, re

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def fix_en(s):
    fixes = [("andfurther", "and further"), ("againreflects", "again reflects"),
             ("once againreflects", "once again reflects")]
    for a, b in fixes:
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()

def build(seq, imgmap, is_en):
    out = []
    for s in seq:
        if s["t"] == "img":
            for keys, fn, cap_zh, cap_en in imgmap:
                cap = cap_en if is_en else cap_zh
                if cap == "__SKIP__":
                    continue
                if any(k in s["v"] for k in keys):
                    out.append({"img": f"/assets/img/{{id}}/{fn}", "caption": cap})
                    break
            continue
        t = clean(s["v"])
        if t:
            out.append({"p": fix_en(t) if is_en else t})
    return out

# ============ 篇 7：EMA 零发现项 ============
A7 = "wuxi-biologics-ema-zero-finding-2026"
MAP7 = [
    (("oTicMyvdU9eVOQ",), "masahan-site.jpg", "药明生物无锡马山基地（本次 EMA 检查覆盖 3 个原液厂与 3 个制剂厂）", "WuXi Biologics' Mashan, Wuxi site (3 DS and 3 DP facilities covered by the EMA inspection)"),
    (("rbgCbPRQZGL1z",), "ceo-chen.png", "陈智胜博士，药明生物首席执行官", "Dr. Chris Chen, CEO of WuXi Biologics"),
    (("reFv1JJgnEG6w",), "__SKIP__", "", ""),
]
seq7 = json.load(open("_wx7_seq.json", encoding="utf-8"))
zh7_blocks, en7_blocks = [], []
for s in seq7[2:32]:
    if s["t"] == "img":
        for keys, fn, cz, ce in MAP7:
            if fn == "__SKIP__":
                continue
            if any(k in s["v"] for k in keys):
                zh7_blocks.append({"img": f"/assets/img/{A7}/{fn}", "caption": cz})
                break
        continue
    t = clean(s["v"])
    if t: zh7_blocks.append({"p": t})
for s in seq7[32:62]:
    if s["t"] == "img":
        for keys, fn, cz, ce in MAP7:
            if fn == "__SKIP__":
                continue
            if any(k in s["v"] for k in keys):
                en7_blocks.append({"img": f"/assets/img/{A7}/{fn}", "caption": ce})
                break
        continue
    t = clean(s["v"])
    if t: en7_blocks.append({"p": fix_en(t)})

zh7 = {
    "id": A7,
    "date": "2026-12-03",
    "company": "药明生物",
    "category": "里程碑",
    "title": "零关键、零重大发现项：药明生物 6 厂同过 EMA GMP 检查，质量体系再获背书",
    "summary": "药明生物无锡马山基地 6 个生产厂（3 原液 + 3 制剂）以零关键、零重大发现项再次通过 EMA GMP 检查：5 天检查覆盖 10 个产品、单抗/双抗/融合蛋白/酶制剂多类型。截至 2026 年 6 月底累计通过 49 次监管检查（含 23 次 FDA/EMA）、接受超 2000 次客户 GMP 审计——质量记录正成为生物药 CDMO 最硬的护城河。",
    "source": "药明生物官方微信公众号（2026-12-03），含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s/G9dp8uZ0ltkiU1XCvjE5Ng",
    "body": [{"lead": "中国无锡，2026 年 12 月 3 日——全球领先的 CRDMO 药明生物（2269.HK）宣布，其位于无锡马山基地的 6 个生产厂（3 个生物药原液厂及 3 个生物药制剂厂），以零关键发现项、零重大发现项再次通过 EMA GMP 检查。"}] + zh7_blocks,
}
en7 = {
    "title": "WuXi Biologics Achieves Zero Critical and Major Findings in Another EMA GMP Inspection",
    "summary": "Six facilities at WuXi Biologics' Mashan, Wuxi site (3 DS and 3 DP) passed another EMA GMP inspection with zero critical and zero major findings: the five-day inspection covered 10 products spanning mAbs, bispecifics, fusion proteins and enzymes. As of June 2026 the company has passed 49 regulatory inspections (23 by FDA/EMA) and hosted 2,000+ client GMP audits - quality records are becoming the hardest moat in biologics CDMO.",
    "source": "WuXi Biologics official WeChat post (Dec 3, 2026), original English text",
    "source_url": "https://mp.weixin.qq.com/s/G9dp8uZ0ltkiU1XCvjE5Ng",
    "body": [{"lead": "Wuxi, China, December 3, 2026 - WuXi Biologics (2269.HK), a leading global CRDMO, announced that six facilities at its Mashan site in Wuxi (three drug substance and three drug product plants) passed another EMA GMP inspection with zero critical and zero major findings."}] + en7_blocks,
}

# ============ 篇 8：杭州扩产 ============
A8 = "wuxi-biologics-hangzhou-expansion-2026"
MAP8 = [
    (("piaJGhaWncTS8",), "ceo-chen.png", "陈智胜博士，药明生物首席执行官", "Dr. Chris Chen, CEO of WuXi Biologics"),
    (("zWp9icaAwLy0FG",), "logo.jpg", "药明生物 WuXi Biologics — Global Solution Provider", "WuXi Biologics — Global Solution Provider"),
]
seq8 = json.load(open("_wx8_seq.json", encoding="utf-8"))
zh8_blocks, en8_blocks = [], []
for s in seq8[2:38]:
    if s["t"] == "img":
        for keys, fn, cz, ce in MAP8:
            if any(k in s["v"] for k in keys):
                zh8_blocks.append({"img": f"/assets/img/{A8}/{fn}", "caption": cz})
                break
        continue
    t = clean(s["v"])
    if t and t not in ("1", "2", "3"):
        zh8_blocks.append({"p": t})
for s in seq8[38:75]:
    if s["t"] == "img":
        for keys, fn, cz, ce in MAP8:
            if any(k in s["v"] for k in keys):
                en8_blocks.append({"img": f"/assets/img/{A8}/{fn}", "caption": ce})
                break
        continue
    t = clean(s["v"])
    if t and t not in ("1", "2", "3"):
        en8_blocks.append({"p": fix_en(t)})

zh8 = {
    "id": A8,
    "date": "2026-12-02",
    "company": "药明生物",
    "category": "产能",
    "title": "收购杭州萧山一体化基地：药明生物原液总产能预计提升 20%，制剂厂增至 21 个",
    "summary": "药明生物宣布收购杭州萧山原液及制剂一体化基地：占地近 7 万平米、规划原液总产能约 9 万升，投产后原液总产能预计提升 20% 至超 60 万升、制剂厂增至 21 个；临床原液产能翻番、每年新增约 300 批次、支持 400 个新增项目，并建设全球首个高活性生物药商业化生产设施与首条卡式瓶制剂产线。",
    "source": "药明生物官方微信公众号（2026-12-02），含官方英文原文；此前报道：药明生物拟收购创胜医药杭州生产基地（2026-08-07）",
    "source_url": "https://mp.weixin.qq.com/s/3xX-S1uWwNE1Oio6IxF4_w",
    "body": [{"lead": "中国杭州，2026 年 12 月 2 日——药明生物（2269.HK）宣布，为满足快速增长的市场需求，公司拟收购杭州萧山一原液及制剂一体化生物药生产基地，为全球客户提供从临床供应到商业化生产的全流程服务。这是继 8 月披露收购意向后，该交易的落地与新产能数据首次披露。"}] + zh8_blocks,
}
en8 = {
    "title": "WuXi Biologics Expands Global Network with Hangzhou Site Acquisition: DS Capacity +20%, DP Sites to 21",
    "summary": "WuXi Biologics announced the acquisition of an integrated DS/DP site in Xiaoshan, Hangzhou: nearly 70,000 sqm, ~90,000 liters planned DS capacity, lifting global planned DS capacity by ~20% to over 600,000 liters and DP facilities to 21; clinical DS capacity doubles with ~300 added batches per year supporting 400 new programs, plus the company's first commercial high-potency biologics facility and first cartridge-line.",
    "source": "WuXi Biologics official WeChat post (Dec 2, 2026), original English text; prior coverage: acquisition intent reported Aug 2026",
    "source_url": "https://mp.weixin.qq.com/s/3xX-S1uWwNE1Oio6IxF4_w",
    "body": [{"lead": "Hangzhou, China, December 2, 2026 - WuXi Biologics (2269.HK) announced the planned acquisition of an integrated drug substance and drug product biologics site in Xiaoshan, Hangzhou, to serve growing market demand from clinical supply through commercial manufacturing."}] + en8_blocks,
}

# FAQ
zh7["body"] += [{"h": "FAQ"}, {"faq": [
    {"q": "这次 EMA 检查有什么特别之处？", "a": "5 天检查覆盖多家客户的 10 个产品（单抗、双抗、融合蛋白、酶制剂），6 个生产厂在同一次检查中均零关键、零重大发现项——从原液到制剂全链条一次通过，体现全球统一质量体系在不同厂区、不同产品类型上的可复制性。"},
    {"q": "药明生物的整体质量记录如何？", "a": "截至 2026 年 6 月底，累计通过 49 次全球监管机构检查（含 23 次 FDA/EMA）、获厂房许可批准 166 次，并接受全球客户逾 2000 次 GMP 质量审计。9 月刚以零关键发现项通过 FDA 飞行检查，12 月再过 EMA，覆盖两大主力监管机构。"},
    {"q": "质量记录对 CDMO 意味着什么？", "a": "对客户而言，监管检查记录决定能否承接商业化订单与是否需要补充审计；对 CDMO 而言，零发现项记录是议价权与续单率的根基——这类资产无法用资本开支复制，是行业公认的最硬护城河之一。"}
]}]
en7["body"] += [{"h": "FAQ"}, {"faq": [
    {"q": "What makes this EMA inspection notable?", "a": "The five-day inspection covered 10 products from multiple clients (mAbs, bispecifics, fusion proteins, enzymes), and all six facilities passed in one inspection with zero critical and zero major findings - a full DS-to-DP pass demonstrating the reproducibility of the company's global unified quality system across sites and modalities."},
    {"q": "What is WuXi Biologics' overall quality track record?", "a": "As of June 2026: 49 regulatory inspections passed (23 by FDA/EMA), 166 facility licenses granted, and over 2,000 client GMP audits hosted. It passed an FDA for-cause inspection with zero critical findings in September and now EMA in December - covering both major agencies."},
    {"q": "What does a quality record mean for a CDMO?", "a": "For clients, inspection records determine whether commercial orders can be placed without supplemental audits; for CDMOs, zero-finding records underpin pricing power and renewal rates. Such assets cannot be replicated with capex alone - widely seen as the hardest moat in the industry."}
]}]

zh8["body"] += [{"h": "FAQ"}, {"faq": [
    {"q": "杭州萧山基地的规模与产能数据？", "a": "基地位于杭州临空经济示范区生物科技谷，占地近 7 万平米；规划建设三个原液生产设施（总产能约 9 万升）与三条无菌制剂产线（卡式瓶、预充针、液体及冻干西林瓶）。投产后公司原液总产能预计提升 20% 至超 60 万升，制剂厂从 19 个增至 21 个。"},
    {"q": "临床产能的提升幅度？", "a": "基地现有两个临床原液设施，投产后每年新增约 300 个临床原液批次，公司临床产能实现翻番，每年可支持 400 个新增生物药项目；另将建设商业化原液设施，包括药明生物全球首个高活性生物药商业化生产设施及首条卡式瓶制剂产线。"},
    {"q": "与 8 月的收购公告是什么关系？", "a": "8 月公司披露拟收购该基地（原创胜医药杭州基地，约 1.9 亿元），本次公告确认推进并首次披露完整产能数据与战略定位——同一资产的落地阶段，核心信息从「交易」转向「产能」。"},
    {"q": "这次扩产释放了什么信号？", "a": "CEO 陈智胜表示新项目数量超预期快速增长、商业化需求增加，「迅速扩大产能已成为近期战略重点」。在 Q3 已披露项目高增长（上半年新增 169 个综合项目）的背景下，中国本土大规模扩产说明需求主导的是增量而非转移；产能卡位与全球双厂战略同步推进。"}
]}]
en8["body"] += [{"h": "FAQ"}, {"faq": [
    {"q": "What are the Xiaoshan site's scale and capacity figures?", "a": "Located in Hangzhou Biotech Valley, nearly 70,000 sqm; three planned DS facilities totaling ~90,000 liters plus three sterile DP lines (cartridge, prefilled syringe, liquid and lyophilized vials). Once operational, global planned DS capacity rises ~20% to over 600,000 liters and DP facilities from 19 to 21."},
    {"q": "How much does clinical capacity increase?", "a": "Two existing clinical DS facilities will add ~300 clinical batches per year, doubling clinical DS capacity and supporting 400 new biologics programs annually; a commercial DS facility will also be built, including the company's first commercial high-potency biologics facility and first cartridge DP line."},
    {"q": "How does this relate to the August announcement?", "a": "In August the company disclosed its intent to acquire the site (the former Transcenta Hangzhou base, ~RMB 190m); this announcement confirms the deal and reveals full capacity data - the same asset at its closing stage, shifting focus from the transaction to the capacity."},
    {"q": "What signal does this expansion send?", "a": "CEO Dr. Chris Chen cited faster-than-expected new project growth and rising commercial demand, making capacity expansion a near-term strategic priority. With 169 integrated projects added in H1, large-scale domestic expansion indicates demand-driven growth rather than shift; capacity positioning and the dual-sourcing strategy advance in parallel."}
]}]

def dump_zh(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)

def dump_en(key, obj):
    lines = json.dumps(obj, ensure_ascii=False, indent=2).split("\n")
    lines[0] = f'"{key}": ' + lines[0]
    return "\n".join(lines)

for tag, z, e in [("ema", zh7, en7), ("hz", zh8, en8)]:
    open(f"{z['id']}_zh_inner.txt", "w", encoding="utf-8").write(dump_zh(z))
    open(f"{z['id']}_en_inner.txt", "w", encoding="utf-8").write(dump_en(z["id"], e))
    print(tag, "zh:", len(z["body"]), "en:", len(e["body"]))
