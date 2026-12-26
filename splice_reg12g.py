#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按括号深度扫描，把 reg12g 三篇新稿安全追加到 content.py / content_en.py。

按日期倒序插入：12/25 博腾 QP、12/23 三星追加、12/10 康龙新加坡增资。
content_en.ARTICLES_EN 条目保留 title/summary/source/source_url/body。
"""
import ast

def find_close(src, open_idx, open_ch, close_ch):
    depth = 0
    j = open_idx
    while j < len(src):
        c = src[j]
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ValueError("no close found")

def insert_at_end(src, marker, inner):
    base = src.index(marker)
    open_idx = base + len(marker) - 1
    open_ch = src[open_idx]
    close_ch = ']' if open_ch == '[' else '}'
    close = find_close(src, open_idx, open_ch, close_ch)
    pre = src[:close].rstrip()
    if pre.endswith(','):
        pre = pre[:-1]
    return pre + ',\n' + inner + '\n' + src[close:]

def en_entry_from_file(path, aid):
    s = open(path, encoding='utf-8').read().strip()
    d = ast.literal_eval(s)
    keys = ('title', 'summary', 'source', 'source_url', 'body')
    out = '    "%s": {\n' % aid
    parts = []
    for k in keys:
        if k in d:
            parts.append('        "%s": %s' % (k, repr(d[k])))
    out += ',\n'.join(parts) + '\n'
    out += '    }'
    return out

def main():
    ids = ['porton-suzhou-eu-qp-2026',
           'samsung-existing-contract-addons-2026',
           'pharmaron-singapore-pharmagend-2026']
    zh_paths = ['reg12g_zh_1.txt', 'reg12g_zh_3.txt', 'reg12g_zh_2.txt']
    en_paths = ['reg12g_en_1.txt', 'reg12g_en_3.txt', 'reg12g_en_2.txt']

    s = open('content.py', encoding='utf-8').read()
    for p in zh_paths:
        inner = open(p, encoding='utf-8').read().strip()
        s = insert_at_end(s, 'ARTICLES = [', inner)
    open('content.py', 'w', encoding='utf-8').write(s)

    s = open('content_en.py', encoding='utf-8').read()
    for p, aid in zip(en_paths, ids):
        s = insert_at_end(s, 'ARTICLES_EN = {', en_entry_from_file(p, aid))
    open('content_en.py', 'w', encoding='utf-8').write(s)

    print('splice done, 3 articles x 2 langs')

if __name__ == '__main__':
    main()
