#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""将新分析文章（flush-left 条目源）插入 content.py 列表与 content_en.py 字典。
采用括号深度扫描定位容器闭合括号，避免误删上一条尾部；统一缩进 4 格以匹配现有风格。
"""
import io, sys, ast

PAIRS = [
    # (源文件, 目标文件, 容器声明, 闭合括号, 条目源文件列表)
    ("content.py", "ARTICLES = [", "]", [
        "peptide-glp1-cdmo-2026_zh_inner.txt",
        "adc-cdmo-landscape-2026_zh_inner.txt",
        "cdmo-2027-outlook-2026_zh_inner.txt",
    ]),
    ("content_en.py", "ARTICLES_EN = {", "}", [
        "peptide-glp1-cdmo-2026_en_inner.txt",
        "adc-cdmo-landscape-2026_en_inner.txt",
        "cdmo-2027-outlook-2026_en_inner.txt",
    ]),
]

def indent_block(text, n=4):
    out = []
    for line in text.split("\n"):
        if line.strip() == "":
            out.append("")
        else:
            out.append(" " * n + line)
    return "\n".join(out)

def find_container_close(src, decl, close_ch):
    i = src.index(decl) + len(decl)
    depth = 1
    step = 1 if close_ch == "]" else 1  # both 1 char
    while i < len(src):
        c = src[i]
        if c == ("[" if close_ch == "]" else "{"):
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
        # 校验每个源文件可解析为合法 Python 字面量
        blocks = []
        for fn in inners:
            with io.open(fn, encoding="utf-8") as f:
                raw = f.read()
            if decl.endswith("["):
                # content.py：单条 dict 字面量
                obj = ast.literal_eval(raw)
                assert isinstance(obj, dict), fn
            else:
                # content_en.py：字典项 "id": {...}，包裹成完整 dict 校验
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
