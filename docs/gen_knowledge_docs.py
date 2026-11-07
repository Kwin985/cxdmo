# -*- coding: utf-8 -*-
"""从《CXDMO 站点知识库.md》生成可分享的 docx 与自包含 HTML 单页。

用法: python docs/gen_knowledge_docs.py

参照 WebP 项目 docs/PixConvert 产品知识库 + scripts/md-to-docx.mjs 的做法：
md 是唯一内容源，docx 供文档分享，HTML 供离线打开 / 转发 / 发布在线链接。
解析规则保持一致：# / ## / ### / - / > / 空行 / **加粗**；不使用 Markdown 表格。
"""
import os
import re
import html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(DOCS, "CXDMO 站点知识库.md")
OUT_DOCX = os.path.join(DOCS, "CXDMO 站点知识库.docx")
OUT_HTML = os.path.join(DOCS, "CXDMO 站点知识库.html")

URL_RE = re.compile(r"https?://[^\s｜<>\"'，。；）)]+")


def parse(md_text):
    items = []
    pending_quote = []
    for raw in md_text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("### "):
            items.append(("h3", line[4:]))
        elif line.startswith("## "):
            items.append(("h2", line[3:]))
        elif line.startswith("# "):
            items.append(("h1", line[2:]))
        elif line.startswith("> "):
            pending_quote.append(line[2:])
        elif line.startswith("- "):
            items.append(("li", line[2:]))
        else:
            items.append(("p", line))
    return items, pending_quote


def bold_runs(doc, paragraph, text):
    """把 **加粗** 转成真正的粗体 run（与 WebP 脚本同规则）。"""
    for i, part in enumerate(text.split("**")):
        if not part:
            continue
        run = paragraph.add_run(part)
        if i % 2 == 1:
            run.bold = True


def build_docx(items, quote_lines):
    from docx import Document
    from docx.shared import Pt, RGBColor
    from docx.oxml.ns import qn

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Microsoft YaHei"
    style.font.size = Pt(10.5)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

    for kind, text in items:
        if kind == "h1":
            p = doc.add_heading(level=0)
        elif kind == "h2":
            p = doc.add_heading(level=1)
        elif kind == "h3":
            p = doc.add_heading(level=2)
        elif kind == "li":
            p = doc.add_paragraph(style="List Bullet")
        else:
            p = doc.add_paragraph()
        bold_runs(doc, p, text)

    if quote_lines:
        for q in quote_lines:
            p = doc.add_paragraph()
            r = p.add_run(q)
            r.italic = True
            r.font.color.rgb = RGBColor(0x5B, 0x6B, 0x7A)

    doc.save(OUT_DOCX)
    return OUT_DOCX


def inline(text):
    """转义 + **加粗** + 裸 URL 自动链接。"""
    out = []
    for i, part in enumerate(text.split("**")):
        chunk = html.escape(part)
        chunk = URL_RE.sub(
            lambda m: f'<a href="{html.escape(m.group(0), quote=True)}" target="_blank" rel="noopener">{m.group(0)}</a>',
            chunk,
        )
        if i % 2 == 1:
            out.append(f"<strong>{chunk}</strong>")
        else:
            out.append(chunk)
    return "".join(out)


def build_html(items, quote_lines):
    sections = []
    toc = []
    buf = []
    sec_idx = 0

    def flush():
        if buf:
            sections.append("\n".join(buf))
            buf.clear()

    for kind, text in items:
        if kind == "h1":
            continue  # 页头单独渲染
        if kind == "h2":
            flush()
            sec_idx += 1
            anchor = f"sec-{sec_idx}"
            toc.append((anchor, text))
            buf.append(f'<section class="card" id="{anchor}"><h2>{inline(text)}</h2>')
        elif kind == "h3":
            buf.append(f"<h3>{inline(text)}</h3>")
        elif kind == "li":
            buf.append(f"<li>{inline(text)}</li>")
        else:
            buf.append(f"<p>{inline(text)}</p>")
    flush()

    # 相邻 li 包进 ul，避免裸 <li>
    body_parts = []
    for sec in sections:
        sec = re.sub(r"(?:<li>.*?</li>\n?)+",
                     lambda m: "<ul>" + m.group(0) + "</ul>", sec, flags=re.S)
        sec = sec.replace("</h2>\n<ul>", "</h2>\n<ul>")
        if not sec.rstrip().endswith("</section>"):
            sec += "\n</section>"
        body_parts.append(sec)

    toc_html = "".join(
        f'<a href="#{a}">{html.escape(t)}</a>' for a, t in toc
    )
    quote_html = "".join(f"<p>{inline(q)}</p>" for q in quote_lines)

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CXDMO 站点知识库 · cxdmo.com</title>
<meta name="description" content="cxdmo.com 中英双语 CXDMO 行业资讯门户的站点知识库：定位、内容覆盖、页面 URL 清单、关键数据、FAQ 与引用说明。">
<style>
  :root {{ --primary:#0a5c8c; --primary-dark:#08466b; --ink:#1c2b36; --muted:#5b6b7a; --line:#dce6ee; --bg:#f4f8fb; --card:#fff; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"Microsoft YaHei","PingFang SC","Segoe UI",sans-serif;
    font-size:15px; line-height:1.75; }}
  .wrap {{ max-width:940px; margin:0 auto; padding:0 20px 64px; }}
  header {{ background:linear-gradient(135deg,#0a5c8c,#1179ad); color:#fff; padding:44px 0 38px; margin-bottom:26px; }}
  header .wrap {{ padding-bottom:0; }}
  .kicker {{ font-size:12px; letter-spacing:.18em; text-transform:uppercase; opacity:.82; margin:0 0 10px; }}
  h1 {{ font-size:30px; margin:0 0 12px; font-weight:700; letter-spacing:.5px; }}
  header p.sub {{ margin:0; opacity:.93; font-size:14px; max-width:720px; }}
  .badges {{ margin-top:18px; display:flex; flex-wrap:wrap; gap:8px; }}
  .badge {{ background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.3);
    border-radius:20px; padding:4px 13px; font-size:12px; }}
  .quote {{ background:#eaf3f9; border-left:4px solid var(--primary); border-radius:0 8px 8px 0;
    padding:14px 18px; margin:0 0 24px; color:#3a5263; font-size:13.5px; }}
  .quote p {{ margin:0 0 6px; }} .quote p:last-child {{ margin:0; }}
  nav.toc {{ background:var(--card); border:1px solid var(--line); border-radius:10px;
    padding:16px 18px; margin-bottom:24px; display:flex; flex-wrap:wrap; gap:8px 16px; }}
  nav.toc b {{ width:100%; font-size:12px; color:var(--muted); letter-spacing:.1em; font-weight:600; }}
  nav.toc a {{ color:var(--primary); text-decoration:none; font-size:13.5px; }}
  nav.toc a:hover {{ text-decoration:underline; }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:10px;
    padding:22px 26px; margin-bottom:18px; box-shadow:0 1px 3px rgba(10,60,100,.04); }}
  h2 {{ font-size:20px; color:var(--primary-dark); margin:0 0 14px; padding-bottom:10px;
    border-bottom:2px solid #e7f0f7; }}
  h3 {{ font-size:16px; color:var(--primary); margin:20px 0 8px; }}
  p {{ margin:8px 0; }}
  ul {{ margin:8px 0 12px; padding-left:22px; }}
  li {{ margin:5px 0; }}
  a {{ color:var(--primary); word-break:break-all; }}
  strong {{ color:var(--primary-dark); }}
  footer {{ text-align:center; color:var(--muted); font-size:12.5px; margin-top:30px; line-height:1.9; }}
  @media (max-width:640px) {{
    h1 {{ font-size:23px; }} .card {{ padding:18px; }} header {{ padding:32px 0 28px; }}
  }}
  @media print {{
    body {{ background:#fff; }} header {{ background:#0a5c8c !important; -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
    nav.toc {{ display:none; }} .card {{ box-shadow:none; break-inside:avoid; }}
  }}
</style>
</head>
<body>
<header><div class="wrap">
  <p class="kicker">cxdmo.com · Knowledge Base</p>
  <h1>CXDMO 站点知识库</h1>
  <p class="sub">中英双语 CXDMO / CDMO 行业资讯门户的站点资料包 —— 供 AI 知识库导入、媒体引用与行业研究检索。</p>
  <div class="badges"><span class="badge">131 篇资讯 × 2 语言</span><span class="badge">10 家追踪企业</span><span class="badge">276 个 URL</span><span class="badge">更新至 2026-11-07</span></div>
</div></header>
<div class="wrap">
  <div class="quote">{quote_html}</div>
  <nav class="toc"><b>目录</b>{toc_html}</nav>
  {''.join(body_parts)}
  <footer>
    <div>cxdmo.com · CXDMO 站点知识库 · 文档最后更新 2026-11-07</div>
    <div>内容仅供行业资讯参考，不构成投资建议 · 侵权联系 mdvrinsider@gmail.com</div>
  </footer>
</div>
</body>
</html>'''


def main():
    with open(SRC, encoding="utf-8") as f:
        md = f.read()
    items, quotes = parse(md)
    print("DOCX:", build_docx(items, quotes))
    out = build_html(items, quotes)
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(out)
    print("HTML:", OUT_HTML)
    print(f"解析条目 {len(items)}，章节 {sum(1 for k, _ in items if k == 'h2')}")


if __name__ == "__main__":
    main()
