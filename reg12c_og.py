# -*- coding: utf-8 -*-
"""Generate only the 12/12 batch-3 OG cards (zh + en) without re-rendering all."""
import content
import make_og_articles as og

slug = "asymchem-kadasha-first-shipment-2026"
a = next(x for x in content.ARTICLES if x["id"] == slug)
zh = og.make_card(a, "zh")
en = og.make_card(a, "en")
print("Generated:")
print(" ", zh)
print(" ", en)
