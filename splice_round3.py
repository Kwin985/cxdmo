#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""插入两篇多肽专题（flush-left 条目源）到 content.py 列表与 content_en.py 字典。
括号深度扫描定位容器闭合括号；统一缩进 4 格。
"""
import io, ast

PAIRS = [
    ("content.py", "ARTICLES = [", "]", [
        "peptide-conversion-q3-2026_zh_inner.txt",
        "peptide-two-businesses-2026_zh_inner.txt",
    ]),
    ("content_en.py", "ARTICLES_EN = {", "}", [
        "peptide-conversion-q3-2026_en_inner.txt",
        "peptide-two-businesses-2026_en_inner.txt",
    ]),
]

def indent_block(text, n=4):
    out = []
    for line in text.split("\n"):
        out.append((" " * n + line) if line.strip() else "")
    return "\n".join(out)

def find_container_close(src, decl, close_ch):
    i = src.index(decl) + len(decl)
    depth = 1
    op = "[" if close_ch == "]" else "{"
    while i < len(src):
        c = src[i]
        if c == op:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise RuntimeError("未找到容器闭合括号: " + decl)

def main():
    for target, decl, close_ch, inners in PAIRS:
        with io.open(target, encoding="utf-8") as f:
            src = f.read()
        blocks = []
        for fn in inners:
            with io.open(fn, encoding="utf-8") as f:
                raw = f.read()
            if decl.endswith("["):
                obj = ast.literal_eval(raw)
                assert isinstance(obj, dict), fn
            else:
                obj = ast.literal_eval("{" + raw.strip() + "}")
                assert isinstance(obj, dict) and len(obj) == 1, fn
            blocks.append(indent_block(raw.strip("\n")))
        close_i = find_container_close(src, decl, close_ch)
        pre = src[:close_i].rstrip()
        joined = ",\n\n".join(blocks)
        new_src = pre + ",\n\n" + joined + "\n\n" + src[close_i:]
        with io.open(target, "w", encoding="utf-8") as f:
            f.write(new_src)
        print("已更新", target, "（新增", len(blocks), "篇）")

if __name__ == "__main__":
    main()
