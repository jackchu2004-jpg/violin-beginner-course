#!/usr/bin/env python3
"""
Generates high-resolution watercolor-styled vector illustrations for:
  - assets/illustrations/08_finger_patterns.png (High 2nd vs Low 2nd Finger Spacing)
  - assets/illustrations/10_stretching_warmup.png (4-panel Adult Violin Warm-up Stretches)
Renders via local headless Google Chrome at crisp 2x resolution.
"""

import os
import subprocess
from pathlib import Path

ROOT = Path("/Users/bunnyjack/Desktop/Violin Training Materials")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT_DIR = ROOT / "assets" / "illustrations"
TMP_DIR = ROOT / "build" / "_tmp_vec"
TMP_DIR.mkdir(parents=True, exist_ok=True)


def make_08_finger_patterns_html() -> str:
    return """<!DOCTYPE html>
<html lang="zh-HK">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1440px; height: 810px;
    background: #FAF6EE;
    font-family: "Songti TC", "PingFang HK", serif;
    display: flex; align-items: center; justify-content: center;
    padding: 36px;
  }
  .canvas {
    width: 100%; height: 100%;
    background: radial-gradient(circle at 20% 20%, #FFFDF9 0%, #F7EFE1 100%);
    border: 2px solid #DECBB6;
    border-radius: 18px;
    padding: 34px 42px;
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .header {
    display: flex; justify-content: space-between; align-items: baseline;
    border-bottom: 2px solid #C59B5F; padding-bottom: 14px;
  }
  .header h1 { font-size: 32px; color: #8B4A2B; letter-spacing: 1px; }
  .header span { font-family: "PingFang HK", sans-serif; font-size: 18px; color: #2E4A3E; font-weight: 600; }
  .grid {
    display: grid; grid-template-columns: 1fr 1fr; gap: 36px; flex: 1; margin-top: 24px;
  }
  .panel {
    background: #FFFDF9;
    border: 1.5px solid #E5DAC9;
    border-radius: 14px;
    padding: 24px 28px;
    display: flex; flex-direction: column; justify-content: space-between;
    box-shadow: 0 6px 20px rgba(42,36,33,0.05);
  }
  .panel-title {
    display: flex; align-items: center; justify-content: space-between;
  }
  .badge {
    font-family: "PingFang HK", sans-serif;
    padding: 5px 14px; border-radius: 20px; font-size: 16px; font-weight: 700; color: #FFF;
  }
  .badge-high { background: #8B4A2B; }
  .badge-low  { background: #2E4A3E; }
  .panel h2 { font-size: 25px; color: #2A2421; }
  .desc {
    font-family: "PingFang HK", sans-serif;
    font-size: 16.5px; color: #5C524B; line-height: 1.55;
    background: #FAF6EE; padding: 12px 16px; border-radius: 8px;
    border-left: 4px solid #C59B5F;
  }
</style>
</head>
<body>
<div class="canvas">
  <div class="header">
    <h1>第一把位兩大核心指型對照（全音分開・半音靠緊）</h1>
    <span>High 2nd Finger vs. Low 2nd Finger</span>
  </div>
  <div class="grid">
    <!-- Left Panel: High 2nd -->
    <div class="panel">
      <div class="panel-title">
        <h2>高二指指型（2–3 指緊貼）</h2>
        <span class="badge badge-high">A 大調 ・ D 大調</span>
      </div>
      <svg viewBox="0 0 560 360" width="100%" xmlns="http://www.w3.org/2000/svg">
        <!-- Warm watercolor wash behind neck -->
        <ellipse cx="280" cy="180" rx="230" ry="130" fill="#F3E5D3" opacity="0.55"/>
        <!-- Violin scroll & pegbox top -->
        <rect x="215" y="18" width="130" height="22" rx="4" fill="#6E391E"/>
        <rect x="200" y="38" width="160" height="14" rx="3" fill="#1C1817"/>
        <text x="182" y="49" text-anchor="end" font-family="PingFang HK" font-size="15" fill="#6E655E">弦枕 Nut</text>
        <!-- Ebony Fingerboard -->
        <polygon points="205,52 355,52 372,340 188,340" fill="#2A2523"/>
        <!-- 4 Strings -->
        <line x1="226" y1="52" x2="214" y2="340" stroke="#B89162" stroke-width="3.2"/>
        <line x1="262" y1="52" x2="258" y2="340" stroke="#C9A574" stroke-width="2.6"/>
        <line x1="298" y1="52" x2="302" y2="340" stroke="#E0BE80" stroke-width="2.2"/>
        <line x1="334" y1="52" x2="346" y2="340" stroke="#E8CE96" stroke-width="1.6"/>
        <!-- String names at bottom -->
        <text x="214" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">G</text>
        <text x="258" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">D</text>
        <text x="302" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#8B4A2B">A</text>
        <text x="346" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">E</text>

        <!-- Finger 1 on A string (Whole step from nut) -->
        <circle cx="299" cy="118" r="24" fill="#8B4A2B" stroke="#FFFDF9" stroke-width="3"/>
        <text x="299" y="125" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">1</text>

        <!-- Whole step bracket between 1 and 2 -->
        <path d="M 385 118 L 405 118 L 405 224 L 385 224" fill="none" stroke="#2E4A3E" stroke-width="2.5"/>
        <text x="418" y="168" font-family="PingFang HK" font-size="17" font-weight="700" fill="#2E4A3E">全音（分開）</text>
        <text x="418" y="190" font-family="PingFang HK" font-size="14" fill="#6E655E">Whole Step</text>

        <!-- Finger 2 (High 2) & Finger 3 TOUCHING -->
        <circle cx="300" cy="224" r="24" fill="#8F2D3A" stroke="#FFFDF9" stroke-width="3"/>
        <text x="300" y="231" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">2</text>

        <circle cx="301" cy="274" r="24" fill="#8F2D3A" stroke="#FFFDF9" stroke-width="3"/>
        <text x="301" y="281" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">3</text>

        <!-- Half step highlight brace between 2 and 3 -->
        <path d="M 385 228 L 405 228 L 405 274 L 385 274" fill="none" stroke="#8F2D3A" stroke-width="3"/>
        <text x="418" y="250" font-family="PingFang HK" font-size="18" font-weight="700" fill="#8F2D3A">半音（緊貼！）</text>
        <text x="418" y="272" font-family="PingFang HK" font-size="14" fill="#8F2D3A">2–3 指側邊相靠</text>

        <!-- Pitch annotations on left -->
        <text x="172" y="124" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#2A2421">B4 (1指)</text>
        <text x="172" y="230" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#8F2D3A">C#5 (高2)</text>
        <text x="172" y="280" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#8F2D3A">D5 (3指)</text>
      </svg>
      <div class="desc">
        <strong>常見曲目：</strong>《小星星》、《歡樂頌》、《奇異恩典》<br>
        <strong>手感口訣：</strong>「1 指獨立站好，2 指與 3 指親密靠在一起！」
      </div>
    </div>

    <!-- Right Panel: Low 2nd -->
    <div class="panel">
      <div class="panel-title">
        <h2>低二指指型（1–2 指緊貼）</h2>
        <span class="badge badge-low">G 大調 A/E 弦</span>
      </div>
      <svg viewBox="0 0 560 360" width="100%" xmlns="http://www.w3.org/2000/svg">
        <ellipse cx="280" cy="180" rx="230" ry="130" fill="#E4EFE9" opacity="0.65"/>
        <rect x="215" y="18" width="130" height="22" rx="4" fill="#6E391E"/>
        <rect x="200" y="38" width="160" height="14" rx="3" fill="#1C1817"/>
        <text x="182" y="49" text-anchor="end" font-family="PingFang HK" font-size="15" fill="#6E655E">弦枕 Nut</text>
        <polygon points="205,52 355,52 372,340 188,340" fill="#2A2523"/>
        <line x1="226" y1="52" x2="214" y2="340" stroke="#B89162" stroke-width="3.2"/>
        <line x1="262" y1="52" x2="258" y2="340" stroke="#C9A574" stroke-width="2.6"/>
        <line x1="298" y1="52" x2="302" y2="340" stroke="#E0BE80" stroke-width="2.2"/>
        <line x1="334" y1="52" x2="346" y2="340" stroke="#E8CE96" stroke-width="1.6"/>
        <text x="214" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">G</text>
        <text x="258" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">D</text>
        <text x="302" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#2E4A3E">A</text>
        <text x="346" y="356" text-anchor="middle" font-family="PingFang HK" font-size="15" font-weight="700" fill="#6E655E">E</text>

        <!-- Finger 1 & Low Finger 2 TOUCHING -->
        <circle cx="299" cy="118" r="24" fill="#2E4A3E" stroke="#FFFDF9" stroke-width="3"/>
        <text x="299" y="125" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">1</text>

        <circle cx="300" cy="168" r="24" fill="#2E4A3E" stroke="#FFFDF9" stroke-width="3"/>
        <text x="300" y="175" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">2</text>

        <!-- Half step highlight brace between 1 and 2 -->
        <path d="M 385 118 L 405 118 L 405 168 L 385 168" fill="none" stroke="#2E4A3E" stroke-width="3"/>
        <text x="418" y="142" font-family="PingFang HK" font-size="18" font-weight="700" fill="#2E4A3E">半音（緊貼！）</text>
        <text x="418" y="164" font-family="PingFang HK" font-size="14" fill="#2E4A3E">1–2 指側邊相靠</text>

        <!-- Whole step bracket between 2 and 3 -->
        <path d="M 385 174 L 405 174 L 405 274 L 385 274" fill="none" stroke="#8B4A2B" stroke-width="2.5"/>
        <text x="418" y="222" font-family="PingFang HK" font-size="17" font-weight="700" fill="#8B4A2B">全音（分開）</text>
        <text x="418" y="244" font-family="PingFang HK" font-size="14" fill="#6E655E">Whole Step</text>

        <!-- Finger 3 -->
        <circle cx="301" cy="274" r="24" fill="#8B4A2B" stroke="#FFFDF9" stroke-width="3"/>
        <text x="301" y="281" text-anchor="middle" font-family="PingFang HK" font-size="20" font-weight="700" fill="#FFF">3</text>

        <!-- Pitch annotations on left -->
        <text x="172" y="124" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#2E4A3E">B4 (1指)</text>
        <text x="172" y="174" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#2E4A3E">C♮5 (低2)</text>
        <text x="172" y="280" text-anchor="end" font-family="PingFang HK" font-size="16" font-weight="700" fill="#2A2421">D5 (3指)</text>
      </svg>
      <div class="desc">
        <strong>常見曲目：</strong>巴哈《G 大調小步舞曲》（A 弦 C♮、E 弦 G♮）<br>
        <strong>手感口訣：</strong>「2 指往後退半步貼近 1 指，3 指位置保持不變！」
      </div>
    </div>
  </div>
</div>
</body>
</html>"""


def make_10_stretching_warmup_html() -> str:
    return """<!DOCTYPE html>
<html lang="zh-HK">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1440px; height: 810px;
    background: #FAF6EE;
    font-family: "Songti TC", "PingFang HK", serif;
    display: flex; align-items: center; justify-content: center;
    padding: 36px;
  }
  .canvas {
    width: 100%; height: 100%;
    background: radial-gradient(circle at 80% 15%, #FFFDF9 0%, #F7EFE1 100%);
    border: 2px solid #DECBB6;
    border-radius: 18px;
    padding: 32px 38px;
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .header {
    display: flex; justify-content: space-between; align-items: baseline;
    border-bottom: 2px solid #C59B5F; padding-bottom: 12px;
  }
  .header h1 { font-size: 31px; color: #2E4A3E; letter-spacing: 1px; }
  .header span { font-family: "PingFang HK", sans-serif; font-size: 17px; color: #8B4A2B; font-weight: 600; }
  .grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; flex: 1; margin-top: 24px;
  }
  .card {
    background: #FFFDF9;
    border: 1.5px solid #E5DAC9;
    border-radius: 14px;
    padding: 20px 18px;
    display: flex; flex-direction: column; justify-content: space-between; align-items: center;
    text-align: center;
    box-shadow: 0 5px 16px rgba(42,36,33,0.05);
  }
  .step-num {
    font-family: "PingFang HK", sans-serif;
    background: #2E4A3E; color: #FFF; font-size: 14px; font-weight: 700;
    padding: 4px 14px; border-radius: 20px;
  }
  .card h2 { font-size: 22px; color: #8B4A2B; margin: 10px 0 4px 0; }
  .time { font-family: "PingFang HK", sans-serif; font-size: 14px; color: #8F2D3A; font-weight: 700; }
  .tip {
    font-family: "PingFang HK", sans-serif; font-size: 14.5px; color: #4E4640; line-height: 1.55;
    background: #FAF6EE; padding: 10px 12px; border-radius: 8px; width: 100%;
  }
</style>
</head>
<body>
<div class="canvas">
  <div class="header">
    <h1>成人練琴前 5 分鐘：頸肩手腕無痛放鬆暖身操</h1>
    <span>Warm-up & Ergonomic Stretching Routine</span>
  </div>
  <div class="grid">
    <!-- Step 1: Neck Tilt -->
    <div class="card">
      <span class="step-num">STEP 01</span>
      <h2>溫和側頸伸展</h2>
      <div class="time">左右各 30 秒 ・ 配合深呼吸</div>
      <svg viewBox="0 0 240 240" width="210" height="210" xmlns="http://www.w3.org/2000/svg">
        <circle cx="120" cy="120" r="96" fill="#EAF1ED" opacity="0.7"/>
        <!-- Shoulders & Torso -->
        <path d="M 55 210 Q 62 156 120 156 Q 178 156 185 210 Z" fill="#E8D8C3" stroke="#8B4A2B" stroke-width="2.5"/>
        <!-- Neck -->
        <rect x="108" y="128" width="24" height="32" rx="8" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2"/>
        <!-- Tilted Head -->
        <g transform="rotate(18 120 110)">
          <ellipse cx="120" cy="92" rx="34" ry="40" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.5"/>
          <path d="M 86 86 Q 90 48 122 48 Q 154 48 154 88 Q 138 66 118 68 Q 98 68 86 86 Z" fill="#4A382E"/>
          <path d="M 106 95 Q 110 92 114 95" stroke="#4A382E" stroke-width="2" fill="none"/>
          <path d="M 126 95 Q 130 92 134 95" stroke="#4A382E" stroke-width="2" fill="none"/>
          <path d="M 113 112 Q 120 118 127 112" stroke="#8B4A2B" stroke-width="2" fill="none" stroke-linecap="round"/>
        </g>
        <!-- Gentle motion arc -->
        <path d="M 74 72 Q 62 94 74 118" fill="none" stroke="#2E4A3E" stroke-width="3" stroke-dasharray="5,4"/>
        <path d="M 164 60 Q 186 78 182 106" fill="none" stroke="#8F2D3A" stroke-width="3" marker-end="url(#arr)"/>
        <polygon points="182,110 175,98 189,100" fill="#8F2D3A"/>
      </svg>
      <div class="tip">雙肩自然下沉，耳朵緩慢靠向肩膀，感受對側頸肌溫和拉長；<strong>切勿用手猛扳頭部</strong>。</div>
    </div>

    <!-- Step 2: Shoulder Rolls -->
    <div class="card">
      <span class="step-num">STEP 02</span>
      <h2>慢速向後繞肩</h2>
      <div class="time">向後畫圓 10 次 ・ 釋放斜方肌</div>
      <svg viewBox="0 0 240 240" width="210" height="210" xmlns="http://www.w3.org/2000/svg">
        <circle cx="120" cy="120" r="96" fill="#F3E8DC" opacity="0.7"/>
        <path d="M 52 212 Q 60 152 120 152 Q 180 152 188 212 Z" fill="#2E4A3E" opacity="0.88" stroke="#2A2421" stroke-width="2"/>
        <rect x="108" y="124" width="24" height="32" rx="8" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2"/>
        <ellipse cx="120" cy="88" rx="33" ry="39" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.5"/>
        <path d="M 87 82 Q 90 44 120 44 Q 152 44 153 84 Q 138 62 118 64 Q 98 64 87 82 Z" fill="#4A382E"/>
        <path d="M 106 90 Q 110 87 114 90" stroke="#4A382E" stroke-width="2" fill="none"/>
        <path d="M 126 90 Q 130 87 134 90" stroke="#4A382E" stroke-width="2" fill="none"/>
        <path d="M 113 106 Q 120 112 127 106" stroke="#8B4A2B" stroke-width="2" fill="none" stroke-linecap="round"/>
        <!-- Circular shoulder roll arrows -->
        <circle cx="64" cy="166" r="24" fill="none" stroke="#C59B5F" stroke-width="3.2" stroke-dasharray="105 30"/>
        <polygon points="44,154 54,144 57,158" fill="#C59B5F"/>
        <circle cx="176" cy="166" r="24" fill="none" stroke="#C59B5F" stroke-width="3.2" stroke-dasharray="105 30"/>
        <polygon points="196,154 186,144 183,158" fill="#C59B5F"/>
      </svg>
      <div class="tip">吸氣提肩、向後收緊肩胛骨、吐氣徹底往下沉到底，記住這個<strong>放鬆下沉的高度</strong>。</div>
    </div>

    <!-- Step 3: Wrist Stretch -->
    <div class="card">
      <span class="step-num">STEP 03</span>
      <h2>手腕屈伸舒展</h2>
      <div class="time">雙手正反各 20 秒</div>
      <svg viewBox="0 0 240 240" width="210" height="210" xmlns="http://www.w3.org/2000/svg">
        <circle cx="120" cy="120" r="96" fill="#EAF1ED" opacity="0.7"/>
        <!-- Forearm extended -->
        <path d="M 32 132 L 136 124 L 138 152 L 32 162 Z" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.5"/>
        <!-- Sleeve -->
        <path d="M 24 128 L 72 124 L 74 162 L 24 166 Z" fill="#E8D8C3" stroke="#8B4A2B" stroke-width="2.2"/>
        <!-- Hand bent upward -->
        <path d="M 136 124 Q 152 122 162 84 Q 168 68 176 74 Q 182 82 174 114 Q 168 148 138 152 Z" fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.5"/>
        <!-- Opposite hand gently pulling fingers back -->
        <path d="M 148 76 Q 162 66 178 72 L 172 94 Q 154 92 146 86 Z" fill="#E6BE9E" stroke="#8B4A2B" stroke-width="2.2"/>
        <!-- Gentle pull arrow -->
        <path d="M 164 56 Q 134 52 114 68" fill="none" stroke="#8F2D3A" stroke-width="3"/>
        <polygon points="108,73 116,60 123,71" fill="#8F2D3A"/>
      </svg>
      <div class="tip">單手向前伸直、掌心朝前，另一手溫和將四指往身體方向輕拉；再換掌心朝下伸展手背。</div>
    </div>

    <!-- Step 4: Finger Blossom & Shake -->
    <div class="card">
      <span class="step-num">STEP 04</span>
      <h2>手指開花與甩手</h2>
      <div class="time">開合 5 次 ＋ 輕甩 20 秒</div>
      <svg viewBox="0 0 240 240" width="210" height="210" xmlns="http://www.w3.org/2000/svg">
        <circle cx="120" cy="120" r="96" fill="#F8ECEE" opacity="0.65"/>
        <!-- Left & Right open hands -->
        <g transform="translate(18, 12)">
          <!-- Left hand -->
          <path d="M 66 168 L 62 128 L 44 96 L 52 92 L 68 116 L 64 78 L 74 78 L 78 114 L 84 74 L 94 76 L 90 116 L 102 88 L 110 92 L 96 132 L 94 168 Z"
                fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.3" stroke-linejoin="round"/>
          <!-- Right hand -->
          <path d="M 134 168 L 138 128 L 156 96 L 148 92 L 132 116 L 136 78 L 126 78 L 122 114 L 116 74 L 106 76 L 110 116 L 98 88 L 90 92 L 104 132 L 106 168 Z"
                fill="#F4D7C0" stroke="#8B4A2B" stroke-width="2.3" stroke-linejoin="round" transform="translate(18,0)"/>
        </g>
        <!-- Radiating gentle sparkle lines -->
        <g stroke="#2E4A3E" stroke-width="2.5" stroke-linecap="round">
          <line x1="56" y1="86" x2="44" y2="74"/>
          <line x1="88" y1="68" x2="86" y2="52"/>
          <line x1="152" y1="68" x2="154" y2="52"/>
          <line x1="184" y1="86" x2="196" y2="74"/>
        </g>
      </svg>
      <div class="tip">十指張開至最寬停留 2 秒，瞬間徹底放鬆垂落，輕輕抖動手腕如甩掉水珠，喚醒靈活度！</div>
    </div>
  </div>
</div>
</body>
</html>"""


def render_html_to_png(html_str: str, out_png: Path, width: int = 1440, height: int = 810):
    html_path = TMP_DIR / (out_png.stem + ".html")
    html_path.write_text(html_str, encoding="utf-8")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        "--force-device-scale-factor=2",
        f"--screenshot={out_png}",
        f"file://{html_path}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not out_png.exists():
        raise RuntimeError(f"Chrome screenshot failed for {out_png}: {res.stderr}")
    print(f"Rendered {out_png} ({out_png.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    render_html_to_png(make_08_finger_patterns_html(), OUT_DIR / "08_finger_patterns.png")
    render_html_to_png(make_10_stretching_warmup_html(), OUT_DIR / "10_stretching_warmup.png")
