# -*- coding: utf-8 -*-
"""Generate only the 12/12 regular-update OG card (zh + en) for the Asymchem TIDES project."""
import content
import make_og_articles as og

slug = "asymchem-tides-tianjin-35b-2026"
a = next(x for x in content.ARTICLES if x["id"] == slug)
zh = og.make_card(a, "zh")
en = og.make_card(a, "en")
print("Generated:", zh, en)
