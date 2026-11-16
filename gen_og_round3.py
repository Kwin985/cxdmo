#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""只为两篇新多肽专题生成 OG 卡（中英各 2 张），避免全量重绘。"""
import content
import make_og_articles as og

IDS = ["peptide-conversion-q3-2026", "peptide-two-businesses-2026"]

def main():
    by_id = {a["id"]: a for a in content.ARTICLES}
    for aid in IDS:
        a = by_id[aid]
        og.make_card(a, "zh")
        og.make_card(a, "en")
        print("OG done:", aid)

if __name__ == "__main__":
    main()
