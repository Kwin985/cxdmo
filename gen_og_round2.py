#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""仅为本轮新增的 3 篇分析文章生成 OG 卡（避开全量重绘 ~9 分钟）。"""
import content, content_en
import make_og_articles as og

NEW_IDS = [
    "peptide-glp1-cdmo-2026",
    "adc-cdmo-landscape-2026",
    "cdmo-2027-outlook-2026",
]

def main():
    by_id = {a["id"]: a for a in content.ARTICLES}
    n = 0
    for aid in NEW_IDS:
        a = by_id.get(aid)
        if not a:
            print("跳过（未找到）:", aid)
            continue
        og.make_card(a, "zh")
        if aid in content_en.ARTICLES_EN:
            og.make_card(a, "en")
        n += 1
        print("已生成 OG:", aid)
    print(f"完成，共 {n} 篇")

if __name__ == "__main__":
    main()
