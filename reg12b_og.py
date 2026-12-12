# -*- coding: utf-8 -*-
"""Generate only the 12/12 batch-2 OG cards (zh + en) without re-rendering all."""
import content
import make_og_articles as og

for slug in ("lonza-visp-small-molecule-2026", "ubrigene-miltenyi-ipsc-2026"):
    a = next(x for x in content.ARTICLES if x["id"] == slug)
    zh = og.make_card(a, "zh")
    en = og.make_card(a, "en")
    print("Generated:", slug)
    print(" ", zh)
    print(" ", en)
