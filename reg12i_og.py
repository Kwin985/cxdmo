#!/usr/bin/env python
# -*- coding: utf-8 -*-
import content
import make_og_articles as og

IDS = [
    "bicara-wuxi-bio-ficerafusp-commercial-2026",
    "fujifilm-toyama-penicillin-api-2026",
    "vetter-clinical-fill-finish-2026",
]


def main():
    for aid in IDS:
        a = next(x for x in content.ARTICLES if x["id"] == aid)
        og.make_card(a, "zh")
        og.make_card(a, "en")
        print("OG done:", aid)


if __name__ == "__main__":
    main()
