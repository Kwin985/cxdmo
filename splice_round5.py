#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""插入药明生物新泽西 PPQ 一文（中英）到 content.py / content_en.py。"""
import io, ast

PAIRS = [
    ("content.py", "ARTICLES = [", "]", ["wuxi-biologics-frost-sullivan-2026_zh_inner.txt"]),
    ("content_en.py", "ARTICLES_EN = {", "}", ["wuxi-biologics-frost-sullivan-2026_en_inner.txt"]),
]

def indent_block(text, n=4):
    return "\n".join((" " * n + line) if line.strip() else "" for line in text.split("\n"))

def find_close(src, decl, close_ch):
    i = src.index(decl) + len(decl); depth = 1
    op = "[" if close_ch == "]" else "{"
    while i < len(src):
        if src[i] == op: depth += 1
        elif src[i] == close_ch:
            depth -= 1
            if depth == 0: return i
        i += 1
    raise RuntimeError("no close")

def main():
    for target, decl, close_ch, inners in PAIRS:
        src = io.open(target, encoding="utf-8").read()
        blocks = []
        for fn in inners:
            raw = io.open(fn, encoding="utf-8").read()
            if decl.endswith("["):
                assert isinstance(ast.literal_eval(raw), dict), fn
            else:
                obj = ast.literal_eval("{" + raw.strip() + "}")
                assert isinstance(obj, dict) and len(obj) == 1, fn
            blocks.append(indent_block(raw.strip("\n")))
        ci = find_close(src, decl, close_ch)
        new_src = src[:ci].rstrip() + ",\n\n" + ",\n\n".join(blocks) + "\n\n" + src[ci:]
        io.open(target, "w", encoding="utf-8").write(new_src)
        print("已更新", target, "新增", len(blocks), "篇")

if __name__ == "__main__":
    main()
