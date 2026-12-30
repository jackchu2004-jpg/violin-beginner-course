#!/usr/bin/env python3
"""
Builds 8 publication-grade A4 vertical quick-reference infographic posters (HTML)
and a combined all-8-posters HTML for batch A4 PDF printing.
"""

import sys
from pathlib import Path

ROOT = Path("/Users/bunnyjack/Desktop/Violin Training Materials")
sys.path.insert(0, str(ROOT / "build"))
import music_svg  # noqa: E402

POSTER_HTML_DIR = ROOT / "build" / "_poster_html"
POSTER_HTML_DIR.mkdir(parents=True, exist_ok=True)
ILLUS = (ROOT / "assets" / "illustrations").as_uri()

BASE_CSS = """
@page { size: 210mm 297mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1240px;
  background: #FAF6EE;
  color: #2A2421;
  font-family: "PingFang HK", "Hiragino Sans CNS", -apple-system, sans-serif;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
.poster-page {
  width: 1240px;
  height: 1754px;
  overflow: hidden;
  background: #FAF6EE;
}
.poster {
  width: 1240px;
  height: 1754px;
  padding: 46px 52px 38px 52px;
  background: radial-gradient(circle at 12% 8%, #FFFDF9 0%, #FAF4E8 100%);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
}
@media print {
  html, body {
    width: 210mm;
    margin: 0;
    padding: 0;
    background: #FAF6EE;
  }
  .poster-page {
    width: 210mm;
    height: 296.6mm;
    overflow: hidden;
    position: relative;
    page-break-after: always;
    break-after: page;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .poster-page:last-child {
    page-break-after: auto;
    break-after: auto;
  }
  .poster {
    width: 1240px;
    height: 1754px;
    transform: scale(0.6396);
    transform-origin: top left;
  }
}
.poster::before {
  content: "";
  position: absolute;
  inset: 18px;
  border: 2px solid #D9C8B0;
  border-radius: 12px;
  pointer-events: none;
}
.p-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 3px solid #C59B5F;
  padding-bottom: 16px;
  margin-bottom: 20px;
}
.p-kicker {
  display: inline-block;
  background: #2E4A3E;
  color: #FFFDF9;
  font-size: 16px;
  font-weight: 700;
  letter-spacing: 2px;
  padding: 5px 16px;
  border-radius: 20px;
  margin-bottom: 8px;
}
.p-title {
  font-family: "Songti TC", "STSong", serif;
  font-size: 40px;
  font-weight: 700;
  color: #8B4A2B;
  line-height: 1.2;
}
.p-en {
  font-size: 18px;
  color: #6E655E;
  font-weight: 600;
  text-align: right;
  line-height: 1.4;
}
.p-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 18px;
}
.p-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1.5px solid #D9C8B0;
  padding-top: 12px;
  margin-top: 14px;
  font-size: 15px;
  color: #7A7068;
}
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.grid-55-45 { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 22px; }
.grid-45-55 { display: grid; grid-template-columns: 0.88fr 1.12fr; gap: 22px; }
.card {
  background: #FFFDF9;
  border: 1.5px solid #E2D5C3;
  border-radius: 12px;
  padding: 18px 20px;
  box-shadow: 0 4px 12px rgba(42,36,33,0.04);
}
.card-forest { border-top: 5px solid #2E4A3E; }
.card-wood   { border-top: 5px solid #8B4A2B; }
.card-burg   { border-top: 5px solid #8F2D3A; }
.card-gold   { border-top: 5px solid #C59B5F; }
.card h2 {
  font-family: "Songti TC", serif;
  font-size: 22px;
  color: #2E4A3E;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.card-wood h2 { color: #8B4A2B; }
.card-burg h2 { color: #8F2D3A; }
.art-frame {
  background: #FFFDF9;
  border: 1.5px solid #E2D5C3;
  border-radius: 12px;
  padding: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}
.art-frame img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  border-radius: 6px;
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 15.5px;
}
th {
  background: #2E4A3E;
  color: #FFF;
  padding: 8px 10px;
  text-align: left;
  font-weight: 600;
}
td {
  padding: 7.5px 10px;
  border-bottom: 1px solid #EAE0D2;
  vertical-align: top;
  line-height: 1.45;
}
tr:nth-child(even) td { background: #FBF7F0; }
.pill {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  color: #FFF;
}
.pill-g { background: #2E4A3E; }
.pill-w { background: #8B4A2B; }
.pill-r { background: #8F2D3A; }
.pill-y { background: #B8894A; }
.callout {
  background: #EAF1ED;
  border-left: 5px solid #2E4A3E;
  border-radius: 0 10px 10px 0;
  padding: 14px 18px;
  font-size: 16.5px;
  line-height: 1.55;
  color: #1F352C;
}
.callout-warn {
  background: #F8ECEE;
  border-left: 5px solid #8F2D3A;
  color: #5C1A24;
}
ul.clean { list-style: none; padding: 0; }
ul.clean li {
  padding: 6px 0 6px 24px;
  position: relative;
  font-size: 16px;
  line-height: 1.5;
}
ul.clean li::before {
  content: "✦";
  position: absolute; left: 0; top: 6px;
  color: #8B4A2B; font-size: 14px;
}
ul.check li::before { content: "☐"; color: #2E4A3E; font-size: 17px; font-weight: 700; top: 4px; }
"""


def wrap_poster(num: str, title: str, en_title: str, body_html: str) -> str:
    return f"""<div class="poster-page"><section class="poster">
  <header class="p-header">
    <div>
      <span class="p-kicker">A4 譜架速查海報 ・ POSTER {num}</span>
      <h1 class="p-title">{title}</h1>
    </div>
    <div class="p-en">{en_title}<br>《零基礎成人的第一本小提琴自學手冊》</div>
  </header>
  <main class="p-body">
    {body_html}
  </main>
  <footer class="p-footer">
    <span>香港繁體中文版（附英文專有名詞對照） ・ 建議彩色列印夾於譜架旁對照</span>
    <span>Poster {num} / 08</span>
  </footer>
</section></div>"""


def build_all_posters():
    posters = []

    # --- POSTER 01: Violin & Bow Anatomy + Maintenance ---
    p1 = wrap_poster(
        "01",
        "小提琴與琴弓構造總覽",
        "Violin & Bow Anatomy + Daily Care",
        f"""
        <div class="grid-45-55" style="flex:1;">
          <div class="art-frame" style="height:1080px;">
            <img src="{ILLUS}/01_violin_anatomy.png" alt="小提琴與琴弓構造">
          </div>
          <div style="display:flex; flex-direction:column; gap:16px;">
            <div class="card card-wood">
              <h2>小提琴本體主要部位（由上至下）</h2>
              <table>
                <thead><tr><th style="width:36%;">香港繁中／英文</th><th>功能與新手須知</th></tr></thead>
                <tbody>
                  <tr><td><strong>琴頭／渦捲</strong><br>Scroll</td><td>頂端雕刻裝飾，平衡整體重心。</td></tr>
                  <tr><td><strong>弦軸</strong> Pegs</td><td>大幅度調音；轉動時須同時輕往內推緊。</td></tr>
                  <tr><td><strong>弦枕</strong> Nut</td><td>指板頂端支撐琴弦的小黑木脊。</td></tr>
                  <tr><td><strong>指板</strong> Fingerboard</td><td>烏木製按弦區，忌松香粉長期堆積。</td></tr>
                  <tr><td><strong>琴頸</strong> Neck</td><td>左手拇指與食指輕扶處，原木不上漆。</td></tr>
                  <tr><td><strong>F 孔</strong> F-holes</td><td>面板左右音孔，釋放共鳴箱聲波。</td></tr>
                  <tr><td><strong>琴橋</strong> Bridge</td><td><strong>僅靠弦張力直立！</strong>必須與面板呈 90° 垂直。</td></tr>
                  <tr><td><strong>拉弦板與微調</strong><br>Tailpiece &amp; Fine Tuners</td><td>四顆微調供精細調音：順時針升音、逆時針降音。</td></tr>
                  <tr><td><strong>腮托</strong> Chinrest</td><td>左側下巴輕放處，防止汗水侵蝕琴漆。</td></tr>
                </tbody>
              </table>
            </div>
            <div class="card card-forest">
              <h2>琴弓關鍵部位（Bow Anatomy）</h2>
              <table>
                <tbody>
                  <tr><td style="width:34%;"><strong>弓尖 Tip</strong></td><td>最細最輕端，運至此處靠食指補重。</td></tr>
                  <tr><td><strong>弓桿 Stick</strong></td><td>保留微內彎弧度，嚴禁拉直或反彎！</td></tr>
                  <tr><td><strong>弓毛 Bow Hair</strong></td><td>白馬尾毛，<strong>嚴禁用手觸摸</strong>（手油會打滑）。</td></tr>
                  <tr><td><strong>弓根 Frog</strong></td><td>右手持弓核心位置，重量最重。</td></tr>
                  <tr><td><strong>弓尾螺絲 Screw</strong></td><td>順時針拉緊（中段間距約一支鉛筆 7–9mm）。</td></tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
        <div class="card card-gold">
          <h2>練琴後「60 秒保養五步曲」（香港潮濕氣候必備！）</h2>
          <div class="grid-55-45" style="grid-template-columns: repeat(5, 1fr); gap:12px; text-align:center; font-size:15px;">
            <div style="background:#FAF6EE; padding:10px; border-radius:8px;"><strong>1. 鬆開弓毛</strong><br>逆時針轉鬆螺絲至微弛</div>
            <div style="background:#FAF6EE; padding:10px; border-radius:8px;"><strong>2. 擦松香粉</strong><br>專用布拭琴弦與面板</div>
            <div style="background:#FAF6EE; padding:10px; border-radius:8px;"><strong>3. 拭除手汗</strong><br>另一塊布擦琴頸與腮托</div>
            <div style="background:#FAF6EE; padding:10px; border-radius:8px;"><strong>4. 檢查琴橋</strong><br>確認直立 90° 無前傾</div>
            <div style="background:#FAF6EE; padding:10px; border-radius:8px;"><strong>5. 入盒扣緊</strong><br>保持濕度 45%–55%</div>
          </div>
        </div>
        """
    )
    posters.append(("Poster_01_小提琴與琴弓構造總覽", p1))

    # --- POSTER 02: Pain-Free Hold & Bow Hold ---
    p2 = wrap_poster(
        "02",
        "無痛夾琴與持弓黃金檢核",
        "Pain-Free Posture & Right-Hand Bow Hold",
        f"""
        <div class="grid-2">
          <div class="art-frame" style="height:490px;">
            <img src="{ILLUS}/02_posture_hold.png" alt="正確站姿與夾琴">
          </div>
          <div class="art-frame" style="height:490px;">
            <img src="{ILLUS}/03_bow_hold.png" alt="右手持弓示範">
          </div>
        </div>
        <div class="grid-2" style="flex:1;">
          <div class="card card-forest">
            <h2>無痛夾琴 5 大黃金要點</h2>
            <ul class="clean">
              <li><strong>頭部自然重量（4.5 kg）</strong>：只靠頭部微轉 20–30° 自然垂放壓穩琴身，<strong>絕不用左肩往上頂</strong>。</li>
              <li><strong>肩墊高度剛剛好</strong>：平視站直把琴放鎖骨上，若需低頭或聳肩即代表肩墊過矮，請旋高支腳。</li>
              <li><strong>琴身水平略高</strong>：琴頭與地面平行（略高 2–5°），指向左前方約 45°，切勿垂墜。</li>
              <li><strong>站姿平衡不鎖膝</strong>：雙腳與肩同寬、左腳微前半步、膝蓋微鬆、脊椎自然挺拔。</li>
              <li><strong>坐姿只坐前 1/3</strong>：不靠椅背、右腳微後收以免拉 E 弦時撞到大腿。</li>
            </ul>
            <div class="callout" style="margin-top:14px;">
              <strong>每日自測：</strong>在床邊安全位置放開雙手，能輕鬆微笑呼吸夾穩 <strong>15–30 秒</strong>，即代表肩墊與夾琴角度完全達標！
            </div>
          </div>
          <div class="card card-wood">
            <h2>右手持弓五指分工圖解</h2>
            <table>
              <thead><tr><th style="width:28%;">手指</th><th>位置與核心角色</th></tr></thead>
              <tbody>
                <tr><td><strong>大拇指</strong><br>Thumb</td><td>指尖頂於<strong>弓根與皮墊交界</strong>，關節向外彎成圓弧（下方支點）。</td></tr>
                <tr><td><strong>食指</strong><br>Index</td><td>第一至二指節斜靠繞線，傳遞手臂自然重量與控制音量。</td></tr>
                <tr><td><strong>中指</strong><br>Middle</td><td>自然下垂包覆弓根外側，與拇指形成圓環支撐。</td></tr>
                <tr><td><strong>無名指</strong><br>Ring</td><td>貼近中指、指腹輕觸弓根貝殼圓點，穩定弓桿方向。</td></tr>
                <tr><td><strong>小指／尾指</strong><br>Pinky</td><td><strong>微彎以指尖立於弓桿最上方</strong>，負責下半弓配重平衡。</td></tr>
              </tbody>
            </table>
            <div class="callout callout-warn" style="margin-top:12px;">
              <strong>禁區紅燈：</strong>大拇指反折打直、小指僵硬鎖死或滑落側邊、手掌壓扁無空隙（掌心須留出可藏一顆小葡萄的空間）。
            </div>
          </div>
        </div>
        """
    )
    posters.append(("Poster_02_無痛夾琴與持弓黃金檢核", p2))

    # --- POSTER 03: Open Strings & Bowing Planes ---
    p3 = wrap_poster(
        "03",
        "四弦空弦與運弓平面速查",
        "Open Strings, Bowing Planes & Tone Triangle",
        f"""
        <div class="grid-2">
          <div class="art-frame" style="height:490px;">
            <img src="{ILLUS}/04_bowing_planes.png" alt="四弦手肘高度平面">
          </div>
          <div class="art-frame" style="height:490px;">
            <img src="{ILLUS}/05_bow_straight_contact.png" alt="直弓與五區接觸點">
          </div>
        </div>
        <div class="card card-forest">
          <h2>四條空弦與「四層樓手肘高度」對照（A4 = 440 Hz）</h2>
          <table>
            <thead>
              <tr><th>樓層</th><th>琴弦</th><th>音高／頻率</th><th>右手肘高度與體感</th><th>音色特質</th></tr>
            </thead>
            <tbody>
              <tr><td><span class="pill pill-r">4 樓（最高）</span></td><td><strong>G 弦（第 4 弦・最粗）</strong></td><td>G3 ・ 196.0 Hz</td><td>抬至近肩下水平（<strong>右肩切勿聳起</strong>）</td><td>低沉醇厚、共鳴深沉</td></tr>
              <tr><td><span class="pill pill-w">3 樓（中高）</span></td><td><strong>D 弦（第 3 弦）</strong></td><td>D4 ・ 293.7 Hz</td><td>胸口上緣高度，自然展開</td><td>溫潤飽滿、柔和甜美</td></tr>
              <tr><td><span class="pill pill-g">2 樓（中低）</span></td><td><strong>A 弦（第 2 弦）</strong></td><td>A4 ・ 440.0 Hz</td><td>最舒適放鬆高度（調音基準弦）</td><td>明亮清澈、最接近人聲</td></tr>
              <tr><td><span class="pill pill-y">1 樓（最低）</span></td><td><strong>E 弦（第 1 弦・最細）</strong></td><td>E5 ・ 659.3 Hz</td><td>自然垂貼右側腰際</td><td>清脆穿透、反應極靈敏</td></tr>
            </tbody>
          </table>
        </div>
        <div class="grid-2" style="flex:1;">
          <div class="card card-wood">
            <h2>音色黃金三角（Tone Triangle）</h2>
            <ul class="clean">
              <li><strong>1. 弓速（Bow Speed）</strong>：速度越快，聲音越亮越大聲。</li>
              <li><strong>2. 弓壓／重量（Weight）</strong>：靠手臂自然垂落重量透過食指傳遞，絕非死壓。</li>
              <li><strong>3. 接觸點（Contact Point）</strong>：指板至琴橋間分 5 條車道——<strong>第 3 道正中央是新手黃金甜區</strong>！</li>
            </ul>
            <div class="callout" style="margin-top:10px;">
              <strong>口訣：</strong>「靠琴橋慢而沉（<em>f</em>），靠指板快而輕（<em>p</em>），中央平行最甜美！」
            </div>
          </div>
          <div class="card card-burg">
            <h2>直弓鐵軌法則（Parallel to Bridge）</h2>
            <ul class="clean">
              <li><strong>下弓 ⊓（弓根 → 弓尖）</strong>：過中弓後上臂停住，<strong>前臂主動向前打開</strong>（切勿向背後縮肘！）。</li>
              <li><strong>上弓 V（弓尖 → 弓根）</strong>：前臂先摺疊收回，上臂再順暢帶回，手腕微拱緩衝。</li>
              <li><strong>弓段重心</strong>：弓根靠尾指輕托減重；弓尖靠食指自然加壓補重，全弓音量均一。</li>
            </ul>
          </div>
        </div>
        """
    )
    posters.append(("Poster_03_四弦空弦與運弓平面速查", p3))

    # --- POSTER 04: Staff Notation & Basic Rhythm ---
    open_staff_svg = music_svg.get_svg_by_key("open_strings_staff")
    p4 = wrap_poster(
        "04",
        "五線譜與基礎節奏速查表",
        "Treble Clef, Note Values & Bowing Symbols",
        f"""
        <div class="card card-wood">
          <h2>高音譜號（Treble Clef）四大空弦坐標燈塔</h2>
          {open_staff_svg}
          <div class="callout" style="margin-top:12px;">
            <strong>五線譜超快記憶法：</strong>由下往上四個「間（Spaces）」剛好拼出 <strong>F – A – C – E</strong>（A 弦在第 2 間、E 弦在第 4 間）；五條「線（Lines）」為 <strong>E – G – B – D – F</strong>（Every Good Boy Deserves Fudge）！
          </div>
        </div>
        <div class="card card-forest">
          <h2>基礎音符與休止符時值總表（以 4/4 拍為基準）</h2>
          <table>
            <thead>
              <tr><th>音符名稱</th><th>英式 (ABRSM) ／ 美式名稱</th><th>拍數</th><th>休止符外觀</th><th>建議運弓分配</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>全音符</strong></td><td>Semibreve / Whole Note</td><td><strong>4 拍</strong></td><td>懸掛於第 4 線下方黑塊</td><td>慢速均勻全弓（100%）</td></tr>
              <tr><td><strong>附點二分音符</strong></td><td>Dotted Minim / Dotted Half</td><td><strong>3 拍</strong></td><td>二分休止符＋附點</td><td>穩定流暢全弓（90–100%）</td></tr>
              <tr><td><strong>二分音符</strong></td><td>Minim / Half Note</td><td><strong>2 拍</strong></td><td>坐於第 3 線上方向上黑塊</td><td>寬廣大半弓或全弓（75%）</td></tr>
              <tr><td><strong>附點四分音符</strong></td><td>Dotted Crotchet / Dotted Quarter</td><td><strong>1.5 拍</strong></td><td>四分休止符＋附點</td><td>略慢中大半弓（60%）</td></tr>
              <tr><td><strong>四分音符</strong></td><td>Crotchet / Quarter Note</td><td><strong>1 拍</strong></td><td>閃電狀豎形休止符</td><td>中弓／上半弓（40–50%）</td></tr>
              <tr><td><strong>八分音符</strong></td><td>Quaver / Eighth Note</td><td><strong>0.5 拍</strong></td><td>單旗小彎鉤（常兩兩相連）</td><td>輕快小段弓毛（20–25%）</td></tr>
            </tbody>
          </table>
        </div>
        <div class="grid-2" style="flex:1;">
          <div class="card card-gold">
            <h2>常用拍號（Time Signatures）</h2>
            <ul class="clean">
              <li><strong>4/4 拍（C 拍）</strong>：每小節 4 拍，以四分音符為 1 拍。律動感：<strong>強 – 弱 – 次強 – 弱</strong>（《小星星》、《歡樂頌》）。</li>
              <li><strong>3/4 拍（圓舞曲拍）</strong>：每小節 3 拍，以四分音符為 1 拍。律動感：<strong>強 – 弱 – 弱</strong>（《奇異恩典》、《小步舞曲》）。</li>
              <li><strong>弱起小節（Anacrusis）</strong>：開頭不足一小節的進拍，通常用<strong>上弓 V</strong> 起步，讓第 1 拍自然落於下弓 ⊓。</li>
            </ul>
          </div>
          <div class="card card-burg">
            <h2>小提琴專用樂譜符號速記</h2>
            <table>
              <tbody>
                <tr><td style="width:26%; font-size:20px; text-align:center; color:#8F2D3A; font-weight:700;">⊓</td><td><strong>下弓 Down-bow</strong>：弓根拉向弓尖</td></tr>
                <tr><td style="font-size:20px; text-align:center; color:#2E4A3E; font-weight:700;">V</td><td><strong>上弓 Up-bow</strong>：弓尖推回弓根</td></tr>
                <tr><td style="font-size:18px; text-align:center; color:#8B4A2B; font-weight:700;">0, 1, 2, 3, 4</td><td><strong>左手指法</strong>：0=空弦，1=食指 … 4=尾指</td></tr>
                <tr><td style="font-size:18px; text-align:center; color:#2E4A3E; font-weight:700;">⌒ / .</td><td><strong>圓滑線</strong>＝連弓；<strong>小圓點</strong>＝頓弓</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        """
    )
    posters.append(("Poster_04_五線譜與基礎節奏速查表", p4))

    # --- POSTER 05: First Position Fingerboard Map ---
    full_fb_svg = music_svg.get_svg_by_key("full_fingerboard_map")
    p5 = wrap_poster(
        "05",
        "第一把位全指板音位地圖",
        "Complete First-Position Fingerboard Map",
        f"""
        <div class="card card-wood">
          <h2>四弦第一把位半音格線全圖（由弦枕向琴橋方向）</h2>
          {full_fb_svg}
        </div>
        <div class="art-frame" style="height:520px;">
          <img src="{ILLUS}/08_finger_patterns.png" alt="高二指與低二指指距對照">
        </div>
        <div class="grid-3" style="flex:1;">
          <div class="card card-forest">
            <h2>G 大調（1 個升記號 F#）</h2>
            <ul class="clean">
              <li><strong>G 弦</strong>：高二指（B3 貼 C4）</li>
              <li><strong>D 弦</strong>：高二指（F#4 貼 G4）</li>
              <li><strong>A 弦</strong>：<strong>低二指（C5 貼 B4！）</strong></li>
              <li><strong>E 弦</strong>：<strong>低二指（G5 貼 F#5！）</strong></li>
            </ul>
          </div>
          <div class="card card-wood">
            <h2>D 大調（2 個升記號 F#, C#）</h2>
            <ul class="clean">
              <li><strong>G 弦</strong>：高二指（B3）</li>
              <li><strong>D 弦</strong>：高二指（F#4 貼 G4）</li>
              <li><strong>A 弦</strong>：高二指（C#5 貼 D5）</li>
              <li><strong>E 弦</strong>：低二指（G5 貼 F#5）</li>
            </ul>
          </div>
          <div class="card card-burg">
            <h2>A 大調（3 個升記號 F#, C#, G#）</h2>
            <ul class="clean">
              <li><strong>D 弦</strong>：高二指（F#4 貼 G4）</li>
              <li><strong>A 弦</strong>：高二指（C#5 貼 D5）</li>
              <li><strong>E 弦</strong>：高二指（G#5 貼 A5）</li>
              <li><strong>音準秘訣</strong>：3 指皆與低鄰空弦八度共鳴！</li>
            </ul>
          </div>
        </div>
        <div class="callout">
          <strong>左手黃金四鐵律：</strong>① 手腕平直不塌陷　② 虎口留空不死夾　③ 指尖立起垂直落弦　④ 上行保持「保留指原則（Keep Fingers Down）」，4 指可用高鄰空弦核對同音！
        </div>
        """
    )
    posters.append(("Poster_05_第一把位全指板音位地圖", p5))

    # --- POSTER 06: 3 Bow Strokes & Musical Terms ---
    p6 = wrap_poster(
        "06",
        "三大核心弓法與常用音樂術語",
        "Essential Bow Strokes, Dynamics & Tempo Terms",
        f"""
        <div class="art-frame" style="height:490px;">
          <img src="{ILLUS}/11_bow_strokes.png" alt="三大核心弓法示範">
        </div>
        <div class="grid-3">
          <div class="card card-forest">
            <h2>1. 分弓 Détaché</h2>
            <p style="font-size:15.5px; line-height:1.55;"><strong>記號：</strong>無特別記號（一音一弓）<br><strong>性格：</strong>寬廣飽滿、平滑連貫<br><strong>要訣：</strong>每次換弓方向但絕不斷裂，維持均勻弓速與手腕自然折返緩衝。</p>
          </div>
          <div class="card card-wood">
            <h2>2. 連弓 Legato / Slur</h2>
            <p style="font-size:15.5px; line-height:1.55;"><strong>記號：</strong>圓滑弧線連結多音<br><strong>性格：</strong>如歌絲滑、綿長連貫<br><strong>要訣：</strong>採用「蛋糕切分法」平均分配弓段，左手俐落換指而右手紋絲不動。</p>
          </div>
          <div class="card card-burg">
            <h2>3. 頓弓 Staccato</h2>
            <p style="font-size:15.5px; line-height:1.55;"><strong>記號：</strong>音符上方／下方小圓點（.）<br><strong>性格：</strong>顆粒清晰、短促有彈性<br><strong>要訣：</strong>弓毛全程貼弦，嚴守「<strong>停－咬－拉－停</strong>」四字訣，絕不砸弦！</p>
          </div>
        </div>
        <div class="grid-2" style="flex:1;">
          <div class="card card-gold">
            <h2>力度術語（Dynamics）</h2>
            <table>
              <thead><tr><th>符號</th><th>原文／香港繁中</th><th>運弓執行法</th></tr></thead>
              <tbody>
                <tr><td><strong>pp</strong></td><td>Pianissimo 極弱</td><td>靠指板、極輕重量、柔順</td></tr>
                <tr><td><strong>p</strong></td><td>Piano 弱</td><td>偏指板車道、輕柔放鬆</td></tr>
                <tr><td><strong>mp</strong></td><td>Mezzo Piano 中弱</td><td>溫和如日常輕聲交談</td></tr>
                <tr><td><strong>mf</strong></td><td>Mezzo Forte 中強</td><td>中央第 3 車道、飽滿自然</td></tr>
                <tr><td><strong>f</strong></td><td>Forte 強</td><td>稍靠琴橋、充足手臂重量</td></tr>
                <tr><td><strong>ff</strong></td><td>Fortissimo 極強</td><td>靠琴橋、深沉重量＋快弓速</td></tr>
                <tr><td><strong>cresc. / dim.</strong></td><td>漸強 (&lt;) ／ 漸弱 (&gt;)</td><td>平滑增減弓速與接觸點位置</td></tr>
              </tbody>
            </table>
          </div>
          <div class="card card-forest">
            <h2>速度與演奏指示（Tempo &amp; Articulation）</h2>
            <table>
              <thead><tr><th>術語</th><th>香港繁中意義</th><th>BPM / 提示</th></tr></thead>
              <tbody>
                <tr><td><strong>Adagio</strong></td><td>柔板／慢板</td><td>56 – 68 BPM</td></tr>
                <tr><td><strong>Andante</strong></td><td>行板（如散步從容）</td><td>72 – 88 BPM</td></tr>
                <tr><td><strong>Moderato</strong></td><td>中板</td><td>92 – 108 BPM</td></tr>
                <tr><td><strong>Allegretto</strong></td><td>小快板（輕快優雅）</td><td>108 – 120 BPM</td></tr>
                <tr><td><strong>Allegro</strong></td><td>快板（活潑明快）</td><td>120 – 144 BPM</td></tr>
                <tr><td><strong>rit. / a tempo</strong></td><td>漸慢 ／ 恢復原速</td><td>常見於樂句結尾</td></tr>
                <tr><td><strong>pizz. / arco</strong></td><td>撥弦 ／ 恢復拉弓</td><td>右手食指輕撥／持弓</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        """
    )
    posters.append(("Poster_06_三大核心弓法與常用音樂術語", p6))

    # --- POSTER 07: Troubleshooting Emergency Room ---
    p7 = wrap_poster(
        "07",
        "常見雜音與姿勢問題急診室",
        "Tone & Posture Troubleshooting Chart",
        f"""
        <div class="art-frame" style="height:470px;">
          <img src="{ILLUS}/06_posture_mistakes.png" alt="三大常見錯誤姿勢對照">
        </div>
        <div class="card card-burg" style="flex:1;">
          <h2>新手四大「音色異常」急診對照表</h2>
          <table>
            <thead>
              <tr><th style="width:24%;">聽到的異常症狀</th><th style="width:33%;">背後真正元兇</th><th>3 秒立即急救方案</th></tr>
            </thead>
            <tbody>
              <tr>
                <td><span class="pill pill-r">沙啞嘎吱聲</span><br>Scratchy Tone</td>
                <td>弓壓太重＋弓速太慢，把琴弦壓死無法自由振動；或松香擦太多結塊。</td>
                <td>放鬆右肩與食指蠻力，<strong>將弓速加快 20%</strong> 讓琴弦呼吸；用乾布輕抹多餘松香粉。</td>
              </tr>
              <tr>
                <td><span class="pill pill-y">虛弱漏風聲</span><br>Airy / Wispy</td>
                <td>手臂太輕不敢放重量、琴弓飄到指板上，或新弓松香不足打滑。</td>
                <td>把弓移回<strong>指板與琴橋正中央</strong>，讓手臂自然重量沉入弦中；必要時補擦 3 下松香。</td>
              </tr>
              <tr>
                <td><span class="pill pill-r">高頻刺耳尖叫</span><br>E-String Whistling</td>
                <td>弓拉歪了未平行琴橋、接觸點過度貼近琴橋，或起弓瞬間切入太急。</td>
                <td>對鏡鎖定 90° 平行直弓，把接觸點向指板移 3mm，以平穩均速啟動 E 弦。</td>
              </tr>
              <tr>
                <td><span class="pill pill-w">誤碰鄰弦雙音</span><br>Hitting Adjacent String</td>
                <td>右手肘高度卡在兩弦之間，或換弦時未先調整手肘樓層。</td>
                <td>拉動前先靜止停在目標弦樓層 1 秒，以圓弧手肘高度精準區分 G-D-A-E 四層。</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="card card-forest" style="flex:1;">
          <h2>成人自學者四大「身體痠痛與音準」急診室</h2>
          <table>
            <thead>
              <tr><th style="width:24%;">身體／音準警號</th><th style="width:33%;">常見代償姿勢</th><th>防受傷立即修正</th></tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>左肩頸緊繃痠痛</strong></td>
                <td>肩墊過矮導致左肩高聳頂琴，或烏龜頸前伸找琴。</td>
                <td>調高肩墊支腳；照鏡子確認雙肩水平下沉，只靠頭部自然重量托琴。</td>
              </tr>
              <tr>
                <td><strong>左手腕麻痺痠痛</strong></td>
                <td>「塌腕」把掌心貼在琴頸下方，或左手虎口死夾托琴。</td>
                <td>手背至前臂打直呈一直線，虎口留出 C 字形空氣隧道，左手絕不承重！</td>
              </tr>
              <tr>
                <td><strong>3 指與 4 指總偏低</strong></td>
                <td>2–3 指半音沒靠緊，或左手肘偏左令小指無法構到弦。</td>
                <td>高二指時 2–3 指側邊確實相貼；按 4 指前把<strong>左手肘向胸口內旋 2 cm</strong>。</td>
              </tr>
              <tr>
                <td><strong>拉到弓尖總歪掉</strong></td>
                <td>過中弓後右手肘往身體背後縮。</td>
                <td>想像過中弓後把右手「往前推向鏡子」，全程盯鏡修正平行鐵軌！</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="callout callout-warn">
          <strong>安全守則：</strong>任何「尖銳刺痛」或「手指發麻」都是身體發出的停機警號！請立即放下琴做 2 分鐘溫和伸展，切勿忍痛硬練。
        </div>
        """
    )
    posters.append(("Poster_07_常見雜音與姿勢問題急診室", p7))

    # --- POSTER 08: 12-Week Roadmap & Daily 20-Min Practice Sheet ---
    p8 = wrap_poster(
        "08",
        "12 週成人每日 20 分鐘練琴課表",
        "12-Week Milestone Roadmap & Daily Practice Tracker",
        f"""
        <div class="card card-wood">
          <h2>上班族黃金「5 + 10 + 5」每日 20 分鐘高效練琴公式</h2>
          <div class="grid-3">
            <div style="background:#EAF1ED; padding:14px 16px; border-radius:10px; border-left:5px solid #2E4A3E;">
              <div style="font-size:14px; font-weight:700; color:#2E4A3E;">首 5 分鐘 ・ WARM-UP</div>
              <div style="font-size:20px; font-weight:700; margin:4px 0;">身體伸展＋空弦直弓</div>
              <div style="font-size:15px; line-height:1.5;">1 分鐘頸肩手腕暖身操＋調音＋4 分鐘 60 BPM 對鏡空弦長弓，喚醒純淨音色。</div>
            </div>
            <div style="background:#F3E8DC; padding:14px 16px; border-radius:10px; border-left:5px solid #8B4A2B;">
              <div style="font-size:14px; font-weight:700; color:#8B4A2B;">中 10 分鐘 ・ CORE FOCUS</div>
              <div style="font-size:20px; font-weight:700; margin:4px 0;">本週技巧精準拆練</div>
              <div style="font-size:15px; line-height:1.5;">專攻本單元音階、指型或弓法；卡關處拆成 2 音～1 小節慢練 5 次，不盲目從頭拉。</div>
            </div>
            <div style="background:#F8ECEE; padding:14px 16px; border-radius:10px; border-left:5px solid #8F2D3A;">
              <div style="font-size:14px; font-weight:700; color:#8F2D3A;">末 5 分鐘 ・ REPERTOIRE</div>
              <div style="font-size:20px; font-weight:700; margin:4px 0;">曲目實戰＋自檢保養</div>
              <div style="font-size:15px; line-height:1.5;">以慢 20% 穩定速度完整演奏曲目，核對自檢清單並完成 60 秒擦琴鬆弓儀式。</div>
            </div>
          </div>
        </div>
        <div class="card card-forest" style="flex:1;">
          <h2>12 週學習里程碑與打卡總表（勾選你的每週成就！）</h2>
          <table>
            <thead>
              <tr><th style="width:11%;">週次</th><th style="width:27%;">單元主題</th><th style="width:40%;">核心達成目標／代表曲目</th><th style="width:22%; text-align:center;">每週 5 天打卡</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>Week 01</strong></td><td>構造、調音與保養</td><td>熟記全琴部位、A4=440Hz 調音、上松香與 60 秒保養</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 02</strong></td><td>無痛夾琴與站坐姿</td><td>調好肩墊零聳肩、無手支撐微笑夾琴達 15–30 秒</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 03</strong></td><td>右手持弓與暖身操</td><td>圓弧拇指、立起小指、流暢完成雨刷擺動與暖身操</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 04</strong></td><td>四條空弦與運弓平面</td><td>掌握 G-D-A-E 四層手肘高度，對鏡拉出平行直弓</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 05</strong></td><td>弓段分配與雜音診斷</td><td>全弓音量均勻、掌握音色黃金三角並消除三大雜音</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 06</strong></td><td>五線譜與基礎節奏</td><td>秒認四條空弦譜位，準確完成《四弦節奏巡禮》</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 07</strong></td><td>左手架型與 A 弦指法</td><td>手腕平直不塌腕、A 弦高二指 1-2-3 音準與保留指</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 08</strong></td><td>D/E 弦指法與首支名曲</td><td>完整演奏 <strong>《小星星》（A 大調）</strong> 並錄影紀念！</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 09</strong></td><td>G 弦與流暢換弦</td><td>移除音名提示，以標準指法演奏 <strong>《歡樂頌》（D 大調）</strong></td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 10</strong></td><td>A/D 大調音階與 3/4 拍</td><td>弱起上弓進拍與歌唱長弓演奏 <strong>《奇異恩典》</strong></td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 11</strong></td><td>三大核心弓法實戰</td><td>流暢切換分弓（Détaché）、連弓（Legato）、頓弓（Staccato）</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
              <tr><td><strong>Week 12</strong></td><td>G 大調、4 指與結業曲</td><td>精通低二指與圓弧小指，正式視奏 <strong>巴哈《G 大調小步舞曲》</strong>！</td><td style="text-align:center; letter-spacing:4px;">☐ ☐ ☐ ☐ ☐</td></tr>
            </tbody>
          </table>
        </div>
        <div class="art-frame" style="height:260px;">
          <img src="{ILLUS}/13_violin_care_rosin.png" alt="日常保養四步曲">
        </div>
        """
    )
    posters.append(("Poster_08_12週成人每日20分鐘練琴課表", p8))

    # Write individual poster HTMLs
    for name, section_html in posters:
        doc = f"""<!DOCTYPE html>
<html lang="zh-HK">
<head><meta charset="utf-8"><title>{name}</title><style>{BASE_CSS}</style></head>
<body>{section_html}</body>
</html>"""
        (POSTER_HTML_DIR / f"{name}.html").write_text(doc, encoding="utf-8")

    # Write combined All-8-Posters HTML for single printable PDF
    combined = f"""<!DOCTYPE html>
<html lang="zh-HK">
<head><meta charset="utf-8"><title>All 8 Violin Posters A4</title><style>{BASE_CSS}</style></head>
<body>{"".join(s for _, s in posters)}</body>
</html>"""
    (POSTER_HTML_DIR / "All_8_Posters_A4_合訂列印版.html").write_text(combined, encoding="utf-8")
    print(f"Generated {len(posters)} poster HTML files + combined print HTML in {POSTER_HTML_DIR}")


if __name__ == "__main__":
    build_all_posters()
