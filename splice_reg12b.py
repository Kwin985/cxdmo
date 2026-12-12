# -*- coding: utf-8 -*-
"""插入 12 月中旬第二批常规更新两条（Lonza Visp 小分子 / 宜明生物-Miltenyi iPSC）。
复用已验证的「容器起始括号深度扫描 + 末条去逗号防护」逻辑。"""
import io

def find_close(src, open_idx, open_ch, close_ch):
    depth = 0
    j = open_idx
    in_str = None
    esc = False
    while j < len(src):
        c = src[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == in_str:
                in_str = None
        else:
            if c in ("'", '"'):
                in_str = c
            elif c == open_ch:
                depth += 1
            elif c == close_ch:
                depth -= 1
                if depth == 0:
                    return j
        j += 1
    raise ValueError("no matching close bracket")

def insert_at_end(src, marker, inner):
    base = src.index(marker)
    open_idx = base + len(marker) - 1
    open_ch = src[open_idx]
    close_ch = "]" if open_ch == "[" else "}"
    close = find_close(src, open_idx, open_ch, close_ch)
    pre = src[:close].rstrip()
    if pre.endswith(","):
        pre = pre[:-1]
    return pre + ",\n" + inner + "\n" + src[close:]

def main():
    zh = io.open("content.py", encoding="utf-8").read()
    en = io.open("content_en.py", encoding="utf-8").read()
    inner_zh = (io.open("reg12b_zh_1.txt", encoding="utf-8").read().rstrip("\n") + "\n" +
                io.open("reg12b_zh_2.txt", encoding="utf-8").read().rstrip("\n"))
    inner_en = (io.open("reg12b_en_1.txt", encoding="utf-8").read().rstrip("\n") + "\n" +
                io.open("reg12b_en_2.txt", encoding="utf-8").read().rstrip("\n"))

    new_zh = insert_at_end(zh, "ARTICLES = [", inner_zh)
    new_en = insert_at_end(en, "ARTICLES_EN = {", inner_en)

    io.open("content.py", "w", encoding="utf-8", newline="\n").write(new_zh)
    io.open("content_en.py", "w", encoding="utf-8", newline="\n").write(new_en)
    print("inserted; content.py +%d chars, content_en.py +%d chars" %
          (len(new_zh) - len(zh), len(new_en) - len(en)))

if __name__ == "__main__":
    main()
