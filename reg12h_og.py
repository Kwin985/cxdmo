#!/usr/bin/env python
# -*- coding: utf-8 -*-
import content
import make_og_articles as og

IDS = [
    "bioxcellence-eur1b-orders-2026",
    "schott-pharma-psm-45pct-2026",
    "shilpa-peptide-50m-raichur-2026",
]


def main():
    for aid in IDS:
        a = next(x for x in content.ARTICLES if x["id"] == aid)
        og.make_card(a, "zh")
        og.make_card(a, "en")
        print("OG done:", aid)


if __name__ == "__main__":
    main()
