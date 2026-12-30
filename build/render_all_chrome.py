#!/usr/bin/env python3
"""
Renders all Chrome-headless outputs in one clean pass:
  1. 2 vector watercolor illustrations -> assets/illustrations/08_*.png, 10_*.png
  2. 8 A4 posters -> posters/Poster_0X_*.png (2480x3508 @ 2x) + posters/Poster_0X_*.pdf
  3. Combined 8-poster PDF -> posters/All_8_Posters_A4_合訂列印版.pdf
  4. Complete 12-unit textbook PDF -> book/Violin_Beginner_Course_Book.pdf
"""

import shutil
import subprocess
from pathlib import Path

ROOT = Path("/Users/bunnyjack/Desktop/Violin Training Materials")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
USER_DATA = Path("/tmp/chrome_violin_render")
if USER_DATA.exists():
    shutil.rmtree(USER_DATA, ignore_errors=True)
USER_DATA.mkdir(parents=True, exist_ok=True)


def chrome_screenshot(html_path: Path, png_path: Path, width: int, height: int, scale: int = 2):
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={USER_DATA}",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--force-device-scale-factor={scale}",
        f"--screenshot={png_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not png_path.exists():
        raise RuntimeError(f"Screenshot failed for {png_path.name}:\n{res.stderr}")
    print(f"[PNG] {png_path.name} ({png_path.stat().st_size // 1024} KB)")


def chrome_pdf(html_path: Path, pdf_path: Path):
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={USER_DATA}",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"PDF failed for {pdf_path.name}:\n{res.stderr}")
    print(f"[PDF] {pdf_path.name} ({pdf_path.stat().st_size // 1024} KB)")


def main():
    # 1. Generate 2 vector illustration HTMLs & render PNGs
    import sys
    sys.path.insert(0, str(ROOT / "build"))
    import generate_vector_illustrations as gvi

    tmp_vec = ROOT / "build" / "_tmp_vec"
    tmp_vec.mkdir(parents=True, exist_ok=True)
    ill_dir = ROOT / "assets" / "illustrations"

    h08 = tmp_vec / "08_finger_patterns.html"
    h08.write_text(gvi.make_08_finger_patterns_html(), encoding="utf-8")
    chrome_screenshot(h08, ill_dir / "08_finger_patterns.png", 1440, 810, scale=2)

    h10 = tmp_vec / "10_stretching_warmup.html"
    h10.write_text(gvi.make_10_stretching_warmup_html(), encoding="utf-8")
    chrome_screenshot(h10, ill_dir / "10_stretching_warmup.png", 1440, 810, scale=2)

    # 2. Render 8 A4 posters (PNG 2480x3508 + individual PDF)
    poster_html_dir = ROOT / "build" / "_poster_html"
    posters_out = ROOT / "posters"
    posters_out.mkdir(parents=True, exist_ok=True)

    for html_file in sorted(poster_html_dir.glob("Poster_*.html")):
        stem = html_file.stem
        chrome_screenshot(html_file, posters_out / f"{stem}.png", 1240, 1754, scale=2)
        chrome_pdf(html_file, posters_out / f"{stem}.pdf")

    # 3. Render combined 8-poster PDF
    combined_html = poster_html_dir / "All_8_Posters_A4_合訂列印版.html"
    chrome_pdf(combined_html, posters_out / "All_8_Posters_A4_合訂列印版.pdf")

    # 4. Render complete 12-unit textbook PDF
    book_html = ROOT / "book" / "Violin_Beginner_Course_Book.html"
    book_pdf = ROOT / "book" / "Violin_Beginner_Course_Book.pdf"
    chrome_pdf(book_html, book_pdf)

    print("ALL CHROME RENDERS COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
