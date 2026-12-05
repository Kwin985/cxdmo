#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""为本轮 2 篇生成 OG 卡。"""
import content
import make_og_articles as og

IDS = ["wuxi-apptec-middletown-2026", "wuxi-xdc-singapore-first-gmp-2026"]

def main():
    by_id = {a["id"]: a for a in content.ARTICLES}
    for aid in IDS:
        a = by_id[aid]
        og.make_card(a, "zh")
        og.make_card(a, "en")
        print("OG done:", aid)

if __name__ == "__main__":
    main()
