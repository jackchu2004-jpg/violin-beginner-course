#!/usr/bin/env python3
"""
Compiles all 14 Hong Kong Traditional Chinese Markdown curriculum files,
14 watercolor illustrations, and embedded precision SVG sheet music/fingerboards
into book/Violin_Beginner_Course_Book.html (ready for browser viewing & Chrome A4 PDF export).

Pagination architecture:
  - Every chapter starts on a new page (<article class="unit-section">).
  - Lead-in title + metadata are wrapped in <div class="unit-intro">.
  - Every ## major section is wrapped in <section class="unit-part"> with
    break-inside: avoid so NO section is ever split across two pages; when it
    cannot fit on the remaining space, the entire section starts cleanly on a new page.
  - Only sections whose total vertical height genuinely exceeds 1 full A4 page
    (multi-subpart sections) use `unit-part-multi` so breaks occur strictly between
    complete ### subparts (<div class="unit-subpart">), keeping <h2> glued to its
    first subpart.
"""

import html
import re
import sys
from pathlib import Path
from typing import List, Tuple

ROOT = Path("/Users/bunnyjack/Desktop/Violin Training Materials")
MD_DIR = ROOT / "markdown"
BOOK_DIR = ROOT / "book"
BOOK_DIR.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "build"))
import music_svg  # noqa: E402

CHAPTER_ORDER = [
    ("00_課程總覽與行前準備.md", "ch-00", "行前準備｜課程總覽與裝備指南"),
    ("Unit_01_認識小提琴與日常保養.md", "ch-01", "Unit 01｜認識小提琴構造、調音、上松香與日常保養"),
    ("Unit_02_無痛夾琴與正確站姿.md", "ch-02", "Unit 02｜無痛夾琴、肩墊調整與正確站姿／坐姿"),
    ("Unit_03_右手持弓法與放鬆暖身.md", "ch-03", "Unit 03｜右手持弓法與成人頸肩手腕暖身操"),
    ("Unit_04_四條空弦與運弓平面.md", "ch-04", "Unit 04｜四條空弦（G-D-A-E）、運弓平面與平行直弓"),
    ("Unit_05_弓段分配與音色雜音診斷.md", "ch-05", "Unit 05｜弓段分配、音色控制與三大常見雜音診斷"),
    ("Unit_06_五線譜與基礎節奏入門.md", "ch-06", "Unit 06｜五線譜高音譜號、基礎音符節奏與空弦視奏"),
    ("Unit_07_左手標準手型與A弦指法.md", "ch-07", "Unit 07｜左手標準架型與 A 弦第一把位 1–2–3 指"),
    ("Unit_08_D弦E弦指法與小星星.md", "ch-08", "Unit 08｜D 弦與 E 弦指法、高二指指距與《小星星》"),
    ("Unit_09_G弦換弦流暢度與歡樂頌.md", "ch-09", "Unit 09｜G 弦指法、流暢換弦與《歡樂頌》"),
    ("Unit_10_A大調D大調與奇異恩典.md", "ch-10", "Unit 10｜A 大調／D 大調音階、八分音符與《奇異恩典》"),
    ("Unit_11_三大核心弓法分弓連弓頓弓.md", "ch-11", "Unit 11｜三大核心弓法：分弓、連弓、頓弓"),
    ("Unit_12_G大調四指訓練與小步舞曲.md", "ch-12", "Unit 12｜G 大調（低二指）、第四指訓練與巴哈《G 大調小步舞曲》"),
    ("Appendix_樂理速查與進階路線圖.md", "ch-app", "附錄｜樂理速查表、常用音樂術語英中對照與進階路線圖"),
]

# Sections explicitly starting on a fresh page for clean visual balance
# (e.g., pairing practice routine + checklist neatly together on the last page of Unit 07).
FORCE_NEW_PAGE_HEADINGS = set()

# Zero sections need mid-section splitting anymore! Every ## section fits cleanly on 1 page.
MULTI_SUBPART_HEADINGS = set()


def inline_md(text: str) -> str:
    """Converts inline Markdown formatting (bold, italic, code) safely."""
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    return t


def blocks_to_html(lines: List[str]) -> str:
    """Converts a flat slice of Markdown lines (without ## splitting) into HTML."""
    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped or stripped in ("---", "***"):
            i += 1
            continue

        # SVG placeholder: <!-- SVG:key -->
        m_svg = re.match(r"^<!--\s*SVG:([a-zA-Z0-9_]+)\s*-->$", stripped)
        if m_svg:
            out.append(music_svg.get_svg_by_key(m_svg.group(1)))
            i += 1
            continue

        # Image: ![alt](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            alt, src = m_img.group(1), m_img.group(2)
            out.append(
                f'<figure class="figure-box">'
                f'<img src="{html.escape(src)}" alt="{html.escape(alt)}">'
                f'<figcaption class="figure-caption">▲ {html.escape(alt)}</figcaption>'
                f'</figure>'
            )
            i += 1
            continue

        # Headings
        if stripped.startswith("### "):
            out.append(f"<h3>{inline_md(stripped[4:])}</h3>")
            i += 1
            continue
        if stripped.startswith("## "):
            out.append(f"<h2>{inline_md(stripped[3:])}</h2>")
            i += 1
            continue
        if stripped.startswith("# "):
            out.append(f"<h1>{inline_md(stripped[2:])}</h1>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith("> "):
            bq_lines = []
            while i < n and lines[i].strip().startswith("> "):
                bq_lines.append(inline_md(lines[i].strip()[2:]))
                i += 1
            out.append("<blockquote><p>" + "<br>".join(bq_lines) + "</p></blockquote>")
            continue

        # Table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            tbl = ["<table><thead><tr>"]
            for h in headers:
                tbl.append(f"<th>{inline_md(h)}</th>")
            tbl.append("</tr></thead><tbody>")
            for r in rows:
                tbl.append("<tr>")
                for c in r:
                    tbl.append(f"<td>{inline_md(c)}</td>")
                tbl.append("</tr>")
            tbl.append("</tbody></table>")
            out.append("".join(tbl))
            continue

        # Checklist (- [ ] ...)
        if stripped.startswith("- [ ] ") or stripped.startswith("- [x] "):
            items = []
            while i < n and (lines[i].strip().startswith("- [ ] ") or lines[i].strip().startswith("- [x] ")):
                items.append(f"<li>{inline_md(lines[i].strip()[6:])}</li>")
                i += 1
            out.append('<ul class="checklist">' + "".join(items) + "</ul>")
            continue

        # Unordered list
        if stripped.startswith("- "):
            items = []
            while i < n and (lines[i].strip().startswith("- ") or lines[i].startswith("  - ")):
                s = lines[i].strip()
                items.append(f"<li>{inline_md(s[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and (re.match(r"^\d+\.\s+", lines[i].strip()) or lines[i].startswith("   ")):
                s = lines[i].strip()
                if re.match(r"^\d+\.\s+", s):
                    cleaned = re.sub(r"^\d+\.\s+", "", s)
                    items.append(f"<li>{inline_md(cleaned)}</li>")
                elif s.startswith("- "):
                    if items:
                        items[-1] = items[-1][:-5] + f"<br>• {inline_md(s[2:])}</li>"
                else:
                    if items:
                        items[-1] = items[-1][:-5] + f"<br>{inline_md(s)}</li>"
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Paragraph
        p_lines = []
        while i < n and lines[i].strip() and not any(
            lines[i].strip().startswith(p) for p in ("# ", "## ", "### ", "> ", "- ", "|", "![", "<!--", "---")
        ) and not re.match(r"^\d+\.\s+", lines[i].strip()):
            p_lines.append(inline_md(lines[i].strip()))
            i += 1
        out.append("<p>" + "<br>".join(p_lines) + "</p>")

    return "\n".join(out)


def split_into_parts(md_text: str) -> Tuple[List[str], List[Tuple[str, List[str]]]]:
    """Splits a chapter into (intro_lines, [(h2_title, h2_block_lines), ...])."""
    lines = md_text.splitlines()
    intro: List[str] = []
    parts: List[Tuple[str, List[str]]] = []
    cur_title = None
    cur_lines: List[str] = []

    for line in lines:
        s = line.strip()
        if s.startswith("## "):
            if cur_title is not None:
                parts.append((cur_title, cur_lines))
            cur_title = s[3:].strip()
            cur_lines = [line]
        else:
            if cur_title is None:
                intro.append(line)
            else:
                cur_lines.append(line)

    if cur_title is not None:
        parts.append((cur_title, cur_lines))

    return intro, parts


def render_multi_subpart(h2_lines: List[str]) -> str:
    """
    For a multi-subpart ## section taller than 1 page:
    Keeps <h2> + intro + first ### subsection together in the first .unit-subpart,
    and wraps each subsequent ### subsection in its own .unit-subpart.
    """
    subgroups: List[List[str]] = []
    cur: List[str] = []
    seen_first_h3 = False

    for line in h2_lines:
        s = line.strip()
        if s.startswith("### "):
            if not seen_first_h3:
                # Attach first ### directly to <h2> + lead-in so <h2> is never orphaned
                seen_first_h3 = True
                cur.append(line)
            else:
                subgroups.append(cur)
                cur = [line]
        else:
            cur.append(line)
    if cur:
        subgroups.append(cur)

    rendered = []
    for sg in subgroups:
        rendered.append(f'<div class="unit-subpart">\n{blocks_to_html(sg)}\n</div>')
    return "\n".join(rendered)


def render_unit01_anatomy_part(h2_lines: List[str]) -> str:
    """
    Renders Unit 01 Part 1 (一、小提琴與琴弓構造全圖解) with the vertical portrait
    anatomy illustration side-by-side next to the violin-body table, followed by
    the bow anatomy list below — keeping the ENTIRE section intact on 1 single page!
    """
    head_lines: List[str] = []
    fig_lines: List[str] = []
    body_table_lines: List[str] = []
    bow_lines: List[str] = []
    state = "head"

    for line in h2_lines:
        s = line.strip()
        if s.startswith("![") and state == "head":
            fig_lines.append(line)
            state = "after_fig"
        elif s.startswith("### 1."):
            state = "body_table"
            body_table_lines.append(line)
        elif s.startswith("### 2."):
            state = "bow"
            bow_lines.append(line)
        else:
            if state == "head":
                head_lines.append(line)
            elif state == "body_table":
                body_table_lines.append(line)
            elif state == "bow":
                bow_lines.append(line)

    return (
        f'{blocks_to_html(head_lines)}\n'
        f'<div class="anatomy-split">\n'
        f'  <div>{blocks_to_html(fig_lines)}</div>\n'
        f'  <div>{blocks_to_html(body_table_lines)}</div>\n'
        f'</div>\n'
        f'{blocks_to_html(bow_lines)}'
    )


def md_to_structured_chapter_html(md_text: str) -> str:
    intro_lines, parts = split_into_parts(md_text)
    chunks = []
    if any(l.strip() for l in intro_lines):
        chunks.append(f'<div class="unit-intro">\n{blocks_to_html(intro_lines)}\n</div>')

    for h2_title, h2_lines in parts:
        extra_cls = " page-start" if h2_title in FORCE_NEW_PAGE_HEADINGS else ""
        if h2_title == "一、小提琴與琴弓構造全圖解":
            inner = render_unit01_anatomy_part(h2_lines)
            chunks.append(f'<section class="unit-part{extra_cls}">\n{inner}\n</section>')
        elif h2_title in MULTI_SUBPART_HEADINGS:
            inner = render_multi_subpart(h2_lines)
            chunks.append(f'<section class="unit-part unit-part-multi{extra_cls}">\n{inner}\n</section>')
        else:
            inner = blocks_to_html(h2_lines)
            chunks.append(f'<section class="unit-part{extra_cls}">\n{inner}\n</section>')

    return "\n".join(chunks)


def build_book():
    css_text = (ROOT / "build" / "styles.css").read_text(encoding="utf-8")

    cover_html = """
    <section class="cover-page">
      <div class="cover-header">
        <span class="cover-badge">12 週成人零基礎系統教材 ・ 香港繁體中文版</span>
        <h1 class="cover-title">零基礎成人的第一本<br>小提琴自學手冊</h1>
        <p class="cover-subtitle">12 週系統入門、手繪彩色圖解、SVG 樂譜與每日 20 分鐘練琴指南</p>
      </div>
      <div class="cover-art">
        <img src="../assets/illustrations/00_cover_violin.png" alt="小提琴自學手冊封面水彩插畫">
      </div>
      <div class="cover-footer">
        <div>
          <strong>涵蓋四大階段・12 完整單元・4 首經典名曲</strong><br>
          《小星星》・《歡樂頌》・《奇異恩典》・巴哈《G 大調小步舞曲》
        </div>
        <div style="text-align:right;">
          隨書附贈：8 張 A4 譜架速查海報<br>
          香港繁中慣用語＋英文音樂術語對照
        </div>
      </div>
    </section>
    """

    toc_html = """
    <section class="toc-page">
      <h1 class="toc-title">課程目錄（Table of Contents）</h1>
      <div class="toc-phase">
        <h3>行前準備（Preparation）</h3>
        <ul>
          <li><a href="#ch-00">課程總覽、4/4 開箱裝備清單與上班族每日 20 分鐘練琴公式</a></li>
        </ul>
      </div>
      <div class="toc-phase">
        <h3>第一階段：認識樂器與建立正確姿勢（第 1–3 週）</h3>
        <ul>
          <li><a href="#ch-01">Unit 01｜認識小提琴構造、調音、上松香與日常保養</a></li>
          <li><a href="#ch-02">Unit 02｜無痛夾琴、肩墊調整與正確站姿／坐姿</a></li>
          <li><a href="#ch-03">Unit 03｜右手持弓法與成人頸肩手腕暖身操</a></li>
        </ul>
      </div>
      <div class="toc-phase">
        <h3>第二階段：運弓控制、空弦發聲與節奏入門（第 4–6 週）</h3>
        <ul>
          <li><a href="#ch-04">Unit 04｜四條空弦（G-D-A-E）、運弓平面與平行直弓</a></li>
          <li><a href="#ch-05">Unit 05｜弓段分配、音色控制與三大常見雜音診斷</a></li>
          <li><a href="#ch-06">Unit 06｜五線譜高音譜號、基礎音符節奏與空弦視奏</a></li>
        </ul>
      </div>
      <div class="toc-phase">
        <h3>第三階段：左手架型、第一把位指法與首支名曲（第 7–9 週）</h3>
        <ul>
          <li><a href="#ch-07">Unit 07｜左手標準架型與 A 弦第一把位 1–2–3 指</a></li>
          <li><a href="#ch-08">Unit 08｜D 弦與 E 弦指法、高二指指距與《小星星》</a></li>
          <li><a href="#ch-09">Unit 09｜G 弦指法、流暢換弦與《歡樂頌》</a></li>
        </ul>
      </div>
      <div class="toc-phase">
        <h3>第四階段：調性音階、核心弓法與經典小品實戰（第 10–12 週）</h3>
        <ul>
          <li><a href="#ch-10">Unit 10｜A 大調／D 大調音階、八分音符與《奇異恩典》</a></li>
          <li><a href="#ch-11">Unit 11｜三大核心弓法：分弓（Détaché）、連弓（Legato）、頓弓（Staccato）</a></li>
          <li><a href="#ch-12">Unit 12｜G 大調（低二指）、第四指訓練與巴哈《G 大調小步舞曲》</a></li>
          <li><a href="#ch-app">附錄｜第一把位全指板地圖、常用音樂術語英中對照與進階路線圖</a></li>
        </ul>
      </div>
    </section>
    """

    chapters_html = []
    for fname, anchor_id, _ in CHAPTER_ORDER:
        md_path = MD_DIR / fname
        body = md_to_structured_chapter_html(md_path.read_text(encoding="utf-8"))
        chapters_html.append(f'<article class="unit-section" id="{anchor_id}">\n{body}\n</article>')

    full_html = f"""<!DOCTYPE html>
<html lang="zh-HK">
<head>
  <meta charset="utf-8">
  <title>零基礎成人的第一本小提琴自學手冊（12 週完整教材）</title>
  <style>{css_text}</style>
</head>
<body>
  <div class="book-container">
    {cover_html}
    {toc_html}
    {"".join(chapters_html)}
  </div>
</body>
</html>"""

    out_html = BOOK_DIR / "Violin_Beginner_Course_Book.html"
    out_html.write_text(full_html, encoding="utf-8")
    print(f"Built {out_html} ({out_html.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    build_book()
