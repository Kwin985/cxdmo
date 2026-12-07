#!/usr/bin/env python
# -*- coding: utf-8 -*-
import content
import make_og_articles as og
AID = "wuxi-biologics-ireland-ema-2026"
def main():
    a = next(x for x in content.ARTICLES if x["id"] == AID)
    og.make_card(a, "zh")
    og.make_card(a, "en")
    print("OG done:", AID)
if __name__ == "__main__":
    main()
