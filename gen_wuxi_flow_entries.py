#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""药明康德流动化学双语微信原文 -> cxdmo 条目源文件（保留小标题/图片/Key Takeaways）。"""
import json, re

AID = "wuxi-apptec-flow-chemistry-2026"
IMG_BASE = f"/assets/img/{AID}"
d = json.load(open("_wx3_body.json", encoding="utf-8"))

ZH_H = {5, 23, 35}
EN_H = {7, 22, 33, 41}

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

URL_MAP = [
    (("IT82okp6p",), "cover-zh.jpg", "药明康德流动化学技术平台（车间实拍）", "__SKIP__"),
    (("RBnQbV9z",), "cover-en.jpg", "__SKIP__", "WuXi AppTec flow chemistry technology platform"),
    (("5LgibyDX",), "yang-hongwei.png", "杨洪伟博士，药明康德副总裁、小分子原料药工艺技术平台负责人", "Dr. Hongwei Yang, VP of WuXi AppTec, head of small-molecule API process technology platform"),
    (("5F7EaRq5",), "flow-lifecycle.jpg", "流动化学平台贯穿药物发现与开发全生命周期：R 端 13.4 万+ 次流动反应、D 端 2700+ 放大步骤、M 端 730+ MTCM 产品与 16 款商业化药物", "Flow chemistry platform across the full R/D/M lifecycle: 134,000+ flow reactions, 2,700+ scale-up steps, 730+ MTCM products and 16 commercial drugs"),
    (("6Hvpp53j",), "photo-flow-line.jpg", "连续光反应商业化生产线", "Commercial continuous photochemistry production line"),
]

def build(seq, is_en):
    out = []
    hs = EN_H if is_en else ZH_H
    for i, s in enumerate(seq):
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
        if i in hs:
            out.append({"h": t})
        else:
            out.append({"p": t})
    return out

zh_blocks = build(d["zh"], False)
en_blocks = build(d["en"], True)

zh = {
    "id": AID,
    "date": "2026-11-27",
    "company": "药明康德",
    "category": "行业观察",
    "title": "从 100 到 600 公斤/天：药明康德流动化学如何把复杂分子合成做成产业「底座」",
    "summary": "流动化学正从可选项演变为药物生产的基础设施。药明康德副总裁杨洪伟详解：单条产线日产能从 100 多公斤提升至 600 公斤以上、反应类型从 20 种扩至 60 多种、13.4 万次流动反应、2025 年减少超 8000 吨废弃物——安全、效率与绿色三重推力下，连续化制造正在重写小分子 CDMO 的工艺边界。",
    "source": "药明康德官方微信公众号（2026-11-27，Bilingual），含官方英文原文",
    "source_url": "https://mp.weixin.qq.com/s/iK-wnfAimbCrwfKYh2_mhw",
    "body": [{"lead": "新药研发正在进入一个愈发复杂的时代：候选分子结构日益精巧，高活性、高危险性反应占比不断攀升。能通过密闭系统中的连续化处理让高难、高危反应变得安全可控的流动化学，正从可选项加速演变为药物生产的重要「底座」。"},
             {"img": f"{IMG_BASE}/cover-zh.jpg", "caption": "药明康德流动化学技术平台（车间实拍）"}] + zh_blocks,
}

en = {
    "title": "From 100 kg/day to 600 kg/day: How WuXi AppTec Achieves the Scale-Up",
    "summary": "Flow chemistry is evolving from an optional tool into core infrastructure for drug manufacturing. WuXi AppTec VP Dr. Hongwei Yang details how a single line's daily output rose from ~100 kg to over 600 kg, reaction types expanded from 20 to 60+, 134,000+ flow reactions were run, and over 8,000 tonnes of waste were avoided in 2025 - as safety, efficiency and green manufacturing rewrite the boundaries of small-molecule CDMO processing.",
    "source": "WuXi AppTec official WeChat post (Nov 27, 2026, Bilingual), original English text",
    "source_url": "https://mp.weixin.qq.com/s/iK-wnfAimbCrwfKYh2_mhw",
    "body": [{"lead": "Drug discovery and development is growing more complex. Flow chemistry - enclosing reactive chemistries within a continuous, closed-loop process - is moving from an option to a foundational pillar of drug manufacturing."}] + en_blocks,
}

# FAQ（站点惯例，基于原文 Key Takeaways 与核心事实）
FAQ_ZH = [
    {"q": "流动化学为什么在近 20 年重新崛起？", "a": "三重推力：① 新药分子结构复杂度攀升，传统批次放大的传热传质瓶颈、批次一致性与高危反应安全难以靠参数优化解决；② 产业分工算经济账——技术投资密集、单家企业管线有限，CXO 整合资源使用更快更灵活、成本更低；③ 绿色制造要求，流动化学精准控制反应条件、减少试剂溶剂与催化剂使用。"},
    {"q": "从 100 到 600 公斤/天是怎么做到的？", "a": "药明康德一个 API 项目原本用间歇反应釜一天只能产 100 多公斤，而客户需求达每年上百吨。团队引入连续固体进料、优化反应设备结构、用工程模拟结合实验验证制定参数边界，跨越了「流动化学不能用固体试剂、通道必堵」的业界共识，最终把单条产线日产能提升到 600 公斤以上，效率提升近四倍。"},
    {"q": "药明康德流动化学平台的规模有多大？", "a": "已有超 50 条车间连续化生产线，规模覆盖公斤级到吨级；可开展反应类型从早期 20 种扩至 60 多种，分子类型从小分子覆盖到多肽、寡核苷酸载荷-连接子、核苷单体。过去 12 个月 R 端执行超 13.4 万次流动反应、D 端完成 2700 多个放大步骤，2025 年支持 150+ 家客户在 600+ 工艺步骤中应用连续化技术。"},
    {"q": "流动化学在绿色制造上的实际成效？", "a": "据药明康德 2025 可持续发展报告，仅 2025 年就支持超过 150 家全球客户在 600 多个工艺步骤中应用连续化生产技术，截至年末累计减少超过 8000 吨废弃物排放。精准控制反应条件本身减少了试剂、溶剂与催化剂使用，环保是流程优化的副产品而非刻意追求。"},
]
FAQ_EN = [
    {"q": "Why is flow chemistry resurging now?", "a": "Three forces: (1) rising molecular complexity makes batch-scale heat/mass transfer, consistency and hazardous-reaction safety hard to solve by parameter tuning alone; (2) economic logic - the technology is capital-intensive while any single company's pipeline is limited, so CDMOs pooling resources deploy it faster, more flexibly and cheaper; (3) green manufacturing, as precise control cuts reagents, solvents and catalysts."},
    {"q": "How did output go from 100 to over 600 kg/day?", "a": "An API project could make only ~100 kg/day in batch reactors against annual demand of hundreds of tonnes. WuXi AppTec introduced continuous solid feeding, optimized reactor structure, and used process simulation plus experiments to set parameter boundaries - overcoming the industry belief that flow chemistry 'cannot handle solids.' Single-line daily output rose above 600 kg, nearly 4x the efficiency."},
    {"q": "How large is WuXi AppTec's flow chemistry platform?", "a": "Over 50 workshop-scale continuous production lines spanning kilogram to tonne scale; reaction types expanded from 20 to 60+, and molecules from small molecules to peptides, oligonucleotide payload-linkers and nucleoside monomers. In the past 12 months the R side ran 134,000+ flow reactions and the D side completed 2,700+ scale-up steps; in 2025 it supported 150+ clients across 600+ process steps."},
    {"q": "What is the tangible green-manufacturing impact?", "a": "Per WuXi AppTec's 2025 Sustainability Report, in 2025 alone the company supported 150+ global clients applying continuous manufacturing across 600+ process steps, cumulatively avoiding over 8,000 tonnes of waste by year-end. Precise control reduces reagents, solvents and catalysts, so sustainability is a byproduct of process optimization rather than a separate goal."},
]
zh["body"].append({"h": "FAQ"})
zh["body"].append({"faq": FAQ_ZH})
en["body"].append({"h": "FAQ"})
en["body"].append({"faq": FAQ_EN})

def dump_zh(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)

def dump_en(key, obj):
    lines = json.dumps(obj, ensure_ascii=False, indent=2).split("\n")
    lines[0] = f'"{key}": ' + lines[0]
    return "\n".join(lines)

open(f"{AID}_zh_inner.txt", "w", encoding="utf-8").write(dump_zh(zh))
open(f"{AID}_en_inner.txt", "w", encoding="utf-8").write(dump_en(AID, en))
print("zh blocks:", len(zh["body"]), "en blocks:", len(en["body"]))
