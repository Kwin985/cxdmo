#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按括号深度扫描，把 reg12e 三篇新稿安全追加到 content.py / content_en.py。

content_en.ARTICLES_EN 条目仅含 title/summary/body，其余字段由 a_* 函数从中文条目补齐。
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
    """读英文稿 dict，仅保留 title/summary/body，用 ast 安全序列化。"""
    s = open(path, encoding='utf-8').read().strip()
    d = ast.literal_eval(s)
    keep = {k: d[k] for k in ('title', 'summary', 'body')}
    body = repr(keep['body'])
    out = '    "%s": {\n' % aid
    out += '        "title": %s,\n' % repr(keep['title'])
    out += '        "summary": %s,\n' % repr(keep['summary'])
    out += '        "body": %s\n' % body
    out += '    }'
    return out

def main():
    zh_paths = ['reg12e_zh_1.txt', 'reg12e_zh_2.txt', 'reg12e_zh_3.txt']
    en_paths = ['reg12e_en_1.txt', 'reg12e_en_2.txt', 'reg12e_en_3.txt']
    ids = ['lonza-geminimab-syndivia-2026', 'bd-wuxi-bio-strategic-2026', 'insilico-ism6200-eye-2026']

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
