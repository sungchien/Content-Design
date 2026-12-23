import os
import subprocess
from pathlib import Path
from PIL import Image, ImageChops

CHROME_PATH = next(
    (p for p in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ] if os.path.exists(p)),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
)
OUT_DIR = Path("img")
TMP_DIR = Path("scratch/fig15_html")
OUT_DIR.mkdir(parents=True, exist_ok=True)
TMP_DIR.mkdir(parents=True, exist_ok=True)

BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: "Microsoft JhengHei", "PingFang TC", "Noto Sans TC", sans-serif;
  background: #ffffff;
  padding: 24px;
  color: #1f2937;
}
.canvas {
  width: 1120px;
  margin: 0 auto;
  background: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 20px;
  padding: 28px 30px 30px 30px;
  box-shadow: 0 6px 24px rgba(15, 23, 42, 0.06);
}
.pill-title {
  display: block;
  width: fit-content;
  margin: 0 auto 22px auto;
  background: #1e293b;
  color: #ffffff;
  font-size: 22.5px;
  font-weight: 700;
  padding: 11px 30px;
  border-radius: 999px;
  letter-spacing: 0.5px;
}
.arrow-block {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin: 10px 0;
  color: #334155;
  font-size: 14.5px;
  font-weight: 600;
}
.arrow-line { width: 2.5px; height: 14px; background: #334155; }
.arrow-head {
  width: 0; height: 0;
  border-left: 7px solid transparent;
  border-right: 7px solid transparent;
  border-top: 10px solid #334155;
}
"""

# 圖 15-1：全案四維度資產總盤點與 Google Workspace 協作交付架構
HTML_FIG1 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.box {{ border-radius: 14px; padding: 18px 20px; background: #ffffff; }}
.box-top {{ border: 2px solid #64748b; }}
.box-mid {{ border: 2.5px solid #2563eb; background: #f8fbff; }}
.box-bot {{ border: 2.5px solid #059669; background: #ecfdf5; }}
.box-h {{ text-align: center; font-size: 17.5px; font-weight: 700; margin-bottom: 14px; }}
.box-top .box-h {{ color: #1e293b; }}
.box-mid .box-h {{ color: #1d4ed8; }}
.box-bot .box-h {{ color: #047857; margin-bottom: 8px; }}
.grid4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.mini {{ border: 1.5px solid #94a3b8; border-radius: 10px; padding: 12px 10px; background: #f8fafc; text-align: center; }}
.mini.hl1 {{ border-color: #2563eb; background: #eff6ff; }}
.mini.hl2 {{ border-color: #0284c7; background: #f0f9ff; }}
.mini.hl3 {{ border-color: #d97706; background: #fffbeb; }}
.mini.hl4 {{ border-color: #7c3aed; background: #f5f3ff; }}
.mini-t {{ font-size: 14.2px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.mini-b {{ font-size: 12.8px; line-height: 1.5; color: #475569; }}
.sub-note {{ text-align: center; font-size: 13.5px; color: #334155; margin-top: 12px; font-weight: 600; }}
.grid3-mid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }}
.track-card {{ border-radius: 12px; padding: 14px 16px; background: #ffffff; }}
.tc-a {{ border: 2px solid #2563eb; }}
.tc-b {{ border: 2px solid #d97706; }}
.tc-c {{ border: 2px solid #059669; }}
.tc-t {{ font-size: 15px; font-weight: 700; text-align: center; margin-bottom: 9px; padding-bottom: 6px; border-bottom: 1px solid #e2e8f0; }}
.tc-a .tc-t {{ color: #1d4ed8; }}
.tc-b .tc-t {{ color: #b45309; }}
.tc-c .tc-t {{ color: #047857; }}
.track-card ul {{ list-style: none; font-size: 13px; line-height: 1.65; color: #334155; }}
.track-card li::before {{ content: "• "; font-weight: bold; }}
.tc-a li::before {{ color: #2563eb; }}
.tc-b li::before {{ color: #d97706; }}
.tc-c li::before {{ color: #059669; }}
.bot-p {{ text-align: center; font-size: 14.5px; line-height: 1.65; color: #065f46; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第十五週：全案四維度資產總盤點與 Google Workspace 協作交付架構】</div>
  <div class="box box-top">
    <div class="box-h">【第 1 週 ～ 第 14 週累積之四大核心數位資產支柱】</div>
    <div class="grid4">
      <div class="mini hl1"><div class="mini-t">支柱一：策略與數據</div><div class="mini-b">W5 NotebookLM 文獻洞察<br>W9 情緒分析與企劃書<br>W6–7 智財與偏誤查核</div></div>
      <div class="mini hl2"><div class="mini-t">支柱二：活動網頁原型</div><div class="mini-b">W10 Gemini Canvas 專頁<br>可互動 HTML/CSS 原型<br>明確 CTA 行動轉換終點</div></div>
      <div class="mini hl3"><div class="mini-t">支柱三：品牌視覺矩陣</div><div class="mini-b">W4 Imagen 3 核心主視覺<br>W11 Pomelli Business DNA<br>IG / FB 跨通路規格圖卡</div></div>
      <div class="mini hl4"><div class="mini-t">支柱四：多模態宣傳短片</div><div class="mini-b">W12 Flow 一致性分鏡動態<br>W13 Vids 配樂與情緒旁白<br>W14 1080p MP4 安全區成片</div></div>
    </div>
    <div class="sub-note">▼ 不排新進度：全面轉入「跨通路一致性總體檢 × 缺口急救 × Demo Day 彩排」 ▼</div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>匯入 Google Workspace 標準化專案封存與一對一品質打磨</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-mid">
    <div class="box-h">【第 15 週核心打磨引擎：三道終極品管關卡】</div>
    <div class="grid3-mid">
      <div class="track-card tc-a">
        <div class="tc-t">1. 跨平台一致性總體檢</div>
        <ul>
          <li><b>語意對齊</b>：Slogan 與數據全案統一</li>
          <li><b>視覺 DNA</b>：色票、字型、主角零漂移</li>
          <li><b>導流閉環</b>：圖卡➔短片➔網頁無斷鏈</li>
          <li><b>合規複查</b>：SynthID 與 AI 揭露完整</li>
        </ul>
      </div>
      <div class="track-card tc-b">
        <div class="tc-t">2. Google Workspace 封存</div>
        <ul>
          <li><b>Drive 目錄</b>：01~05 編號標準歸檔</li>
          <li><b>共用權限</b>：開啟檢視權限防 403 擋門</li>
          <li><b>Slides 簡報</b>：嵌入影片與網頁 QR Code</li>
          <li><b>離線備援</b>：本機備份 MP4 與網頁截圖</li>
        </ul>
      </div>
      <div class="track-card tc-c">
        <div class="tc-t">3. 一對一診斷與計時彩排</div>
        <ul>
          <li><b>教師門診</b>：10 分鐘精準揪出失分死角</li>
          <li><b>雙軌修補</b>：分組同步修復音畫與排版</li>
          <li><b>5 分鐘計時</b>：演練接棒節奏與 Live Demo</li>
          <li><b>Q&amp;A 防禦</b>：模擬評審倫理與實務拷問</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>取得教師總體檢簽核，鎖定最終封存版本（Freeze v1.0）</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-bot">
    <div class="box-h">【第 16 週 Demo Day 正式舞台：零失誤整合展演】</div>
    <div class="bot-p"><b>交付成果：</b>雲端標準交付資料夾 ＋ 5 分鐘高張力簡報（Google Slides） ＋ 網頁 Live Demo ＋ 1080p 宣傳片播映 ＋ 離線雙重備援</div>
  </div>
</div>
</body></html>"""

# 圖 15-2：Demo Day 5 分鐘黃金提案節奏與 Live Demo 風險備援藍圖
HTML_FIG2 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.timeline-wrap {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 12px;
  margin-bottom: 20px;
}}
.stage {{
  background: #ffffff;
  border-radius: 14px;
  padding: 14px 12px;
  border-top: 6px solid #2563eb;
  border-left: 1.5px solid #cbd5e1;
  border-right: 1.5px solid #cbd5e1;
  border-bottom: 1.5px solid #cbd5e1;
  display: flex;
  flex-direction: column;
}}
.st1 {{ border-top-color: #dc2626; }}
.st2 {{ border-top-color: #d97706; }}
.st3 {{ border-top-color: #2563eb; }}
.st4 {{ border-top-color: #7c3aed; }}
.st5 {{ border-top-color: #059669; }}
.st-time {{
  display: inline-block;
  width: fit-content;
  font-size: 12.5px;
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 999px;
  margin-bottom: 8px;
  color: #ffffff;
}}
.st1 .st-time {{ background: #dc2626; }}
.st2 .st-time {{ background: #d97706; }}
.st3 .st-time {{ background: #2563eb; }}
.st4 .st-time {{ background: #7c3aed; }}
.st5 .st-time {{ background: #059669; }}
.st-title {{ font-size: 15px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.st-role {{ font-size: 12.2px; font-weight: 700; color: #475569; margin-bottom: 8px; padding-bottom: 6px; border-bottom: 1px dashed #cbd5e1; }}
.st-desc {{ font-size: 12.5px; line-height: 1.55; color: #334155; }}
.backup-box {{
  background: #fffbeb;
  border: 2px solid #f59e0b;
  border-radius: 14px;
  padding: 16px 20px;
}}
.backup-h {{
  font-size: 16px;
  font-weight: 700;
  color: #92400e;
  margin-bottom: 10px;
  text-align: center;
}}
.backup-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}}
.b-card {{
  background: #ffffff;
  border: 1.5px solid #fcd34d;
  border-radius: 10px;
  padding: 10px 12px;
}}
.b-t {{ font-size: 13.8px; font-weight: 700; color: #b45309; margin-bottom: 4px; }}
.b-d {{ font-size: 12.5px; line-height: 1.5; color: #475569; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【Demo Day 五分鐘黃金提案節奏與 Live Demo 風險備援藍圖】</div>
  <div class="timeline-wrap">
    <div class="stage st1">
      <div class="st-time">0:00 – 0:45 (45s)</div>
      <div class="st-title">① 痛點鉤子與數據</div>
      <div class="st-role">主講：PM / 內容策略</div>
      <div class="st-desc">以生活微觀情境破題，拋出 W5 NotebookLM 權威數據（如 30% 格外品損耗）與 W9 情緒洞察，確立 SDGs 命題。</div>
    </div>
    <div class="stage st2">
      <div class="st-time">0:45 – 1:30 (45s)</div>
      <div class="st-title">② 品牌 DNA 與視覺</div>
      <div class="st-role">主講：視覺品牌總監</div>
      <div class="st-desc">展示 W4 主視覺與 W11 Pomelli 提煉之品牌色票字型，對照 IG / FB 跨通路圖卡如何達成高辨識度。</div>
    </div>
    <div class="stage st3">
      <div class="st-time">1:30 – 2:30 (60s)</div>
      <div class="st-title">③ 活動網頁 Live Demo</div>
      <div class="st-role">主講：內容 / 網頁操作</div>
      <div class="st-desc">現場開啟 W10 互動專頁，流暢捲動示範核心功能與行動呼籲 CTA（嚴格控時 1 分鐘內，避免迷航）。</div>
    </div>
    <div class="stage st4">
      <div class="st-time">2:30 – 3:50 (80s)</div>
      <div class="st-title">④ 1080p 宣傳片播映</div>
      <div class="st-role">主講：多模態影音製作</div>
      <div class="st-desc">全螢幕播放 W14 完稿短片（30–60s），播畢用 20 秒點出 Flow 一致性、Lyria 配樂與安全區後製巧思。</div>
    </div>
    <div class="stage st5">
      <div class="st-time">3:50 – 5:00 (70s)</div>
      <div class="st-title">⑤ 倫理揭露與 CTA 總結</div>
      <div class="st-role">主講：PM 總收尾</div>
      <div class="st-desc">說明 W6–7 著作權、SynthID 浮水印保留與 AI 誠實揭露，以金句＋網頁 QR Code 收尾並進入 Q&amp;A。</div>
    </div>
  </div>
  <div class="backup-box">
    <div class="backup-h">【Live Demo 莫非定律（Murphy's Law）三層現場備援防線】</div>
    <div class="backup-grid">
      <div class="b-card">
        <div class="b-t">Plan A：標準線上即時展演</div>
        <div class="b-d">提前 10 分鐘測試教室電腦 Wi-Fi、瀏覽器分頁預載活動網頁、確認擴音音量與 Google Slides 內嵌影片播放。</div>
      </div>
      <div class="b-card">
        <div class="b-t">Plan B：本機隨身碟離線切換</div>
        <div class="b-d">隨身碟內建 1080p MP4 原檔、本機 HTML 網頁資料夾與 PDF 版簡報；遇斷網 5 秒內無縫切換本機播放。</div>
      </div>
      <div class="b-card">
        <div class="b-t">Plan C：錄影預錄與靜態高畫質備案</div>
        <div class="b-d">事前錄製一段 30 秒網頁操作螢幕錄影嵌入投影片；若連本機瀏覽器都異常，直接播預錄影帶講解不停場。</div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

# 圖 15-3：第三階段 PBL 小組實作 60 分鐘甘特圖
HTML_FIG3 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.gantt {{
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 14px;
  overflow: hidden;
}}
.g-head {{
  display: grid;
  grid-template-columns: 340px repeat(4, 1fr);
  background: #1e293b;
  color: #ffffff;
  font-size: 13.5px;
  font-weight: 700;
  text-align: center;
}}
.g-head > div {{ padding: 11px 8px; border-right: 1px solid #334155; }}
.g-head > div:first-child {{ text-align: left; padding-left: 16px; }}
.row {{
  display: grid;
  grid-template-columns: 340px 1fr;
  border-top: 1px solid #e2e8f0;
  align-items: center;
}}
.r-lbl {{ padding: 13px 16px; border-right: 1.5px solid #cbd5e1; background: #f8fafc; }}
.r-t {{ font-size: 14.5px; font-weight: 700; color: #0f172a; margin-bottom: 3px; }}
.r-sub {{ font-size: 12.2px; color: #475569; }}
.track {{
  position: relative;
  height: 54px;
  background: repeating-linear-gradient(
    to right,
    transparent 0%,
    transparent calc(25% - 1px),
    #e2e8f0 calc(25% - 1px),
    #e2e8f0 25%
  );
  display: flex;
  align-items: center;
}}
.bar {{
  position: absolute;
  height: 32px;
  border-radius: 8px;
  color: #ffffff;
  font-size: 12.8px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.12);
}}
.b1 {{ left: 0%; width: 25%; background: linear-gradient(90deg, #2563eb, #3b82f6); }}
.b2 {{ left: 25%; width: 33.33%; background: linear-gradient(90deg, #d97706, #f59e0b); }}
.b3 {{ left: 58.33%; width: 25%; background: linear-gradient(90deg, #7c3aed, #8b5cf6); }}
.b4 {{ left: 83.33%; width: 16.67%; background: linear-gradient(90deg, #059669, #10b981); }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第三階段 PBL 小組實作：60 分鐘總體檢、作品打磨與計時彩排甘特圖】</div>
  <div class="gantt">
    <div class="g-head">
      <div>任務模組與主導角色</div>
      <div>0 – 15 分鐘</div>
      <div>15 – 30 分鐘</div>
      <div>30 – 45 分鐘</div>
      <div>45 – 60 分鐘</div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務一：全案資產盤點與 Drive 封存</div><div class="r-sub">PM 主導（01~05 目錄歸檔＋權限與斷鏈檢測）</div></div>
      <div class="track"><div class="bar b1">15 min｜盤點封存</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務二：Slides 簡報定稿與 5 分鐘講稿</div><div class="r-sub">內容＋視覺協作（嵌入短片、QR Code 與備援）</div></div>
      <div class="track"><div class="bar b2">20 min｜簡報定稿與講稿</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務三：教師一對一診斷與雙軌打磨</div><div class="r-sub">全組平行修補（門診揪錯＋即時修正影音/網頁）</div></div>
      <div class="track"><div class="bar b3">15 min｜門診打磨</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務四：跨組 5 分鐘模擬彩排與簽核</div><div class="r-sub">全組接力上陣（計時彩排＋模擬 Q&amp;A＋簽章）</div></div>
      <div class="track"><div class="bar b4">10 min｜彩排簽核</div></div>
    </div>
  </div>
</div>
</body></html>"""

FIGS = [
    ("fig15_1", HTML_FIG1, 1200, 960),
    ("fig15_2", HTML_FIG2, 1200, 760),
    ("fig15_3", HTML_FIG3, 1200, 560),
]

def autocrop(png_path):
    im = Image.open(png_path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 24
        left = max(0, bbox[0] - pad)
        top = max(0, bbox[1] - pad)
        right = min(im.width, bbox[2] + pad)
        bottom = min(im.height, bbox[3] + pad)
        im.crop((left, top, right, bottom)).save(png_path)

for name, html, w, h in FIGS:
    html_path = (TMP_DIR / f"{name}.html").resolve()
    png_path = (OUT_DIR / f"{name}.png").resolve()
    html_path.write_text(html, encoding="utf-8")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={w},{h}",
        "--force-device-scale-factor=2",
        f"--screenshot={png_path}",
        html_path.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    autocrop(png_path)
    print(f"Rendered {png_path.name}: {Image.open(png_path).size}")
