#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""为本轮 3 篇企业动态生成 OG 卡（中英各 3 张）。"""
import content
import make_og_articles as og

IDS = ["samsung-biosecure-first-2026", "insilico-ism9528-fih-2026", "lonza-visp-bioconjugation-2026"]

def main():
    by_id = {a["id"]: a for a in content.ARTICLES}
    for aid in IDS:
        a = by_id[aid]
        og.make_card(a, "zh")
        og.make_card(a, "en")
        print("OG done:", aid)

if __name__ == "__main__":
    main()
