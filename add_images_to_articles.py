#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""给已有文章条目的 body 插入图片块（按锚点段落文本定位行，精确插入）。"""
import io

# (源文件, id, [(锚点段落开头片段, 图片块行(不含缩进)), ...])
PLAN = [
    ("content.py", "samsung-biosecure-first-2026", [
        ("这笔合同真正值得记录的", '{"img": "/assets/img/samsung-biosecure-first-2026/campus-songdo.jpg", "caption": "三星生物松岛 Bio Campus 园区航拍：全球最大生物药 CDMO 基地之一（© Samsung Biologics）"},'),
    ]),
    ("content_en.py", "samsung-biosecure-first-2026", [
        ("What makes this deal worth recording", '{"img": "/assets/img/samsung-biosecure-first-2026/campus-songdo.jpg", "caption": "Aerial view of Samsung Biologics\' Bio Campus in Songdo, Korea (© Samsung Biologics)"},'),
    ]),
    ("content.py", "insilico-ism9528-fih-2026", [
        ("公司层面，11 月创始人兼 CEO", '{"img": "/assets/img/insilico-ism9528-fih-2026/clarivate-2026.jpg", "caption": "创始人 Alex Zhavoronkov 博士第四次入选 Clarivate 2026 全球高被引科学家（药理学与毒理学）"},'),
    ]),
    ("content_en.py", "insilico-ism9528-fih-2026", [
        ("At the company level, November brought founder", '{"img": "/assets/img/insilico-ism9528-fih-2026/clarivate-2026.jpg", "caption": "Founder Alex Zhavoronkov named to Clarivate\'s 2026 Highly Cited Researchers list for the fourth time"},'),
    ]),
    ("content.py", "lonza-visp-bioconjugation-2026", [
        ("根据公告，Visp 的扩产分两条线推进", '{"img": "/assets/img/lonza-visp-bioconjugation-2026/bioconjugation-suite.jpg", "caption": "Lonza Visp 生物偶联生产车间：操作人员在洁净区内监控偶联工艺（© Lonza，媒体库授权使用）"},'),
        ("行业背景是 ADC 与其他生物偶联物的需求持续走高", '{"img": "/assets/img/lonza-visp-bioconjugation-2026/large-scale-suite.jpg", "caption": "Visp 大规模生物偶联 suite：不锈钢反应罐与一次性技术并行，支持最高 1200 升商业化生产（© Lonza，媒体库授权使用）"},'),
    ]),
    ("content_en.py", "lonza-visp-bioconjugation-2026", [
        ("The Visp expansion runs on two tracks", '{"img": "/assets/img/lonza-visp-bioconjugation-2026/bioconjugation-suite.jpg", "caption": "Bioconjugation manufacturing at Lonza Visp: operators monitoring the conjugation process (© Lonza)"},'),
        ("The backdrop is sustained demand growth for ADCs", '{"img": "/assets/img/lonza-visp-bioconjugation-2026/large-scale-suite.jpg", "caption": "Large-scale bioconjugation suite at Visp: stainless-steel and single-use manufacturing up to 1,200 liters (© Lonza)"},'),
    ]),
    # EMA 篇英文版补一张基地航拍（中文版已有）
    ("content_en.py", "wuxi-biologics-ema-zero-finding-2026", [
        ("The five-day inspection covered 10 products", '{"img": "/assets/img/wuxi-biologics-ema-zero-finding-2026/masahan-site.jpg", "caption": "WuXi Biologics\' Mashan, Wuxi site (3 DS and 3 DP facilities covered by the EMA inspection)"},'),
    ]),
]

def process(target, aid, inserts):
    lines = io.open(target, encoding="utf-8").read().split("\n")
    # 找条目起点
    start = None
    for i, line in enumerate(lines):
        if f'"id": "{aid}"' in line or f'"{aid}": {{' in line:
            start = i
            break
    if start is None:
        raise RuntimeError(f"未找到条目 {aid} in {target}")
    # 找条目结束（下一个同级条目或容器尾）——用 body 结束的 ']' 近似：从 start 往后找第一个 '# ' 注释或 '}\n]' 不好判，直接用锚点匹配
    for anchor, imgline in inserts:
        found = 0
        for i in range(start, len(lines)):
            if anchor in lines[i]:
                indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
                lines.insert(i + 1, indent + imgline)
                found += 1
                break
        if found == 0:
            print(f"  WARN 锚点未命中: {target} {aid} {anchor[:30]}")
    io.open(target, "w", encoding="utf-8").write("\n".join(lines))
    print("已更新", target, aid, "插入", len(inserts), "图")

def main():
    # 按文件聚合
    from collections import defaultdict
    byfile = defaultdict(list)
    for target, aid, inserts in PLAN:
        byfile[target].append((aid, inserts))
    for target, items in byfile.items():
        lines = io.open(target, encoding="utf-8").read().split("\n")
        for aid, inserts in items:
            start = None
            for i, line in enumerate(lines):
                if f'"id": "{aid}"' in line or f'"{aid}": {{' in line:
                    start = i
                    break
            if start is None:
                print(f"  WARN 条目未找到 {target} {aid}")
                continue
            for anchor, imgline in inserts:
                hit = False
                for i in range(start, len(lines)):
                    if anchor in lines[i]:
                        indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
                        lines.insert(i + 1, indent + imgline)
                        hit = True
                        break
                if not hit:
                    print(f"  WARN 锚点未命中 {target} {aid} {anchor[:30]}")
        io.open(target, "w", encoding="utf-8").write("\n".join(lines))
        print("已更新", target, "条目数", len(items))

if __name__ == "__main__":
    main()
