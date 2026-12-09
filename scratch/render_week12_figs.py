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
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
)
OUT_DIR = Path("img")
TMP_DIR = Path("scratch/fig12_html")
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
  font-size: 23px;
  font-weight: 700;
  padding: 11px 32px;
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
.arrow-line {
  width: 2.5px;
  height: 14px;
  background: #334155;
}
.arrow-head {
  width: 0; height: 0;
  border-left: 7px solid transparent;
  border-right: 7px solid transparent;
  border-top: 10px solid #334155;
}
"""

HTML_FIG1 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.box {{ border-radius: 14px; padding: 18px 20px; background: #ffffff; }}
.box-top {{ border: 2px solid #64748b; }}
.box-mid {{ border: 2.5px solid #2563eb; background: #f8fbff; }}
.box-bot {{ border: 2.5px solid #7c3aed; background: #faf5ff; }}
.box-h {{ text-align: center; font-size: 17.5px; font-weight: 700; margin-bottom: 14px; }}
.box-top .box-h {{ color: #1e293b; }}
.box-mid .box-h {{ color: #1d4ed8; }}
.box-bot .box-h {{ color: #6d28d9; text-align: center; margin-bottom: 8px; }}
.grid4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.mini {{ border: 1.5px solid #94a3b8; border-radius: 10px; padding: 12px 10px; background: #f8fafc; text-align: center; }}
.mini.hl {{ border-color: #0284c7; background: #f0f9ff; }}
.mini-t {{ font-size: 14.5px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.mini-b {{ font-size: 13px; line-height: 1.5; color: #475569; }}
.sub-note {{ text-align: center; font-size: 13.5px; color: #334155; margin-top: 12px; font-weight: 600; }}
.grid4-mid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.card3 {{ border: 1.5px solid #3b82f6; border-radius: 12px; padding: 13px 13px; background: #ffffff; }}
.card3-t {{ font-size: 14.5px; font-weight: 700; color: #1d4ed8; text-align: center; margin-bottom: 9px; padding-bottom: 6px; border-bottom: 1px solid #dbeafe; }}
.card3 ul {{ list-style: none; font-size: 12.8px; line-height: 1.62; color: #334155; }}
.card3 li::before {{ content: "• "; color: #2563eb; font-weight: bold; }}
.bot-p {{ text-align: center; font-size: 14.5px; line-height: 1.6; color: #4c1d95; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第十二週：專案上下游資產與 Google Flow 分鏡動態化管線架構】</div>
  <div class="box box-top">
    <div class="box-h">【上游資產整合輸入（第 4 週 ～ 第 11 週累積成果）】</div>
    <div class="grid4">
      <div class="mini"><div class="mini-t">第 4 週：Imagen 3</div><div class="mini-b">S-S-L-M 視覺屬性<br>主視覺風格與主角原型</div></div>
      <div class="mini"><div class="mini-t">第 5 &amp; 9 週：企劃書</div><div class="mini-b">權威統計數據洞察<br>Persona 痛點與階梯 CTA</div></div>
      <div class="mini"><div class="mini-t">第 10 週：活動網頁</div><div class="mini-b">PAS 說服邏輯動線<br>最終導流承諾表單</div></div>
      <div class="mini hl"><div class="mini-t">第 11 週：Google Pomelli</div><div class="mini-b">Business DNA 色票與字型<br>Photoshoot 生活情境美學</div></div>
    </div>
    <div class="sub-note">▼ 統整角色外貌、色調規格與說服訴求，轉化為分場敘事腳本 ▼</div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>三幕式劇本拆解與資產錨定匯入</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-mid">
    <div class="box-h">【第 12 週核心引擎：Google Flow（Storyboard Studio、Inpainting &amp; 靜態轉動畫）】</div>
    <div class="grid4-mid">
      <div class="card3">
        <div class="card3-t">1. 三幕式劇本結構化</div>
        <ul>
          <li>黃金 3 秒 Hook 設計</li>
          <li>衝突升級與數據視覺化</li>
          <li>結局解方與網頁 CTA 呼應</li>
          <li>精準切分 6～8 格分鏡場次</li>
        </ul>
      </div>
      <div class="card3">
        <div class="card3-t">2. 主體鎖定（Ingredients）</div>
        <ul>
          <li>清理重複暱稱，單一主資產</li>
          <li>撰寫不可變 Anchor 錨定字串</li>
          <li>綁定參考圖與 DNA 色調</li>
          <li>前置錨定逐格渲染 6～8 格</li>
        </ul>
      </div>
      <div class="card3">
        <div class="card3-t">3. Inpainting 局部修復</div>
        <ul>
          <li>筆刷遮罩涵蓋 10% 緩衝區</li>
          <li>以正向環境語彙局部置換</li>
          <li>修補手指、雜物與字卡留白</li>
          <li>保住 90% 原構圖與一致臉孔</li>
        </ul>
      </div>
      <div class="card3">
        <div class="card3-t">4. 靜態轉動畫與盲測</div>
        <ul>
          <li>單圖轉動態 Image-to-Video</li>
          <li>首尾影格 Frames to Video</li>
          <li>裁剪 3–4 秒物理穩定精華</li>
          <li>執行同儕「靜音看圖盲測」</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>輸出「6～8 格一致性分鏡圖 ＋ Inpainting 精修圖 ＋ 3～4 段穩定動態片段」</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-bot">
    <div class="box-h">【下游承接與跨週延伸（第 13～16 週聲音敘事、剪輯與 Demo Day）】</div>
    <div class="bot-p">將本週產出的動態鏡頭與旁白草稿導入 <b>第 13 週 Google Vids（Lyria 3 Pro 原創配樂、TTS 情緒旁白與數位人）</b>，<br>並於 <b>第 14 週透過 Veo 3.1 與 Scenebuilder</b> 剪輯成「概念 ➔ 網頁 ➔ 社群 ➔ 影音」四位一體的倡議短片！</div>
  </div>
</div>
</body></html>"""

HTML_FIG2 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.curve-wrap {{
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 14px;
  padding: 18px 22px 12px 22px;
  margin-bottom: 18px;
}}
.curve-label {{ font-size: 14px; font-weight: 700; color: #334155; margin-bottom: 6px; }}
.acts {{ display: grid; grid-template-columns: 1fr 1.35fr 1fr; gap: 16px; }}
.act {{ border-radius: 14px; padding: 16px 18px; background: #ffffff; }}
.act1 {{ border: 2px solid #ea580c; background: #fff7ed; }}
.act2 {{ border: 2px solid #2563eb; background: #eff6ff; }}
.act3 {{ border: 2px solid #059669; background: #ecfdf5; }}
.badge {{ display: inline-block; font-size: 12.5px; font-weight: 700; padding: 3px 10px; border-radius: 999px; color: #fff; margin-bottom: 8px; }}
.act1 .badge {{ background: #ea580c; }}
.act2 .badge {{ background: #2563eb; }}
.act3 .badge {{ background: #059669; }}
.act-t {{ font-size: 16.5px; font-weight: 700; color: #0f172a; margin-bottom: 8px; }}
.act p {{ font-size: 13.5px; line-height: 1.6; color: #334155; margin-bottom: 8px; }}
.act .tag {{ font-size: 12.5px; font-weight: 700; color: #475569; background: rgba(255,255,255,0.85); padding: 6px 10px; border-radius: 8px; border: 1px dashed #94a3b8; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【30–60 秒 SDGs 倡議短片：三幕式敘事結構與情感張力曲線】</div>
  <div class="curve-wrap">
    <div class="curve-label">觀眾注意力與情感張力變化（對應第 1 週《全家福》同理心三階法則：感知 Feel ➔ 理解 Understand ➔ 行動 Act）</div>
    <svg viewBox="0 0 1000 185" width="100%" height="185">
      <defs>
        <linearGradient id="grad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#ea580c"/>
          <stop offset="55%" stop-color="#2563eb"/>
          <stop offset="100%" stop-color="#059669"/>
        </linearGradient>
      </defs>
      <!-- Grid lines -->
      <line x1="40" y1="155" x2="970" y2="155" stroke="#94a3b8" stroke-width="1.5"/>
      <line x1="290" y1="15" x2="290" y2="155" stroke="#cbd5e1" stroke-dasharray="5,5" stroke-width="1.5"/>
      <line x1="710" y1="15" x2="710" y2="155" stroke="#cbd5e1" stroke-dasharray="5,5" stroke-width="1.5"/>
      <!-- Tension curve -->
      <path d="M 55 130 C 120 45, 190 45, 270 85 C 370 130, 520 25, 690 22 C 770 20, 845 75, 955 55" fill="none" stroke="url(#grad)" stroke-width="5" stroke-linecap="round"/>
      <!-- Key points -->
      <circle cx="155" cy="57" r="7" fill="#ea580c"/>
      <text x="155" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c">黃金 3 秒鉤子高峰</text>
      <circle cx="515" cy="68" r="7" fill="#2563eb"/>
      <text x="515" y="102" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">痛點深化與數據衝擊</text>
      <circle cx="690" cy="22" r="8" fill="#1d4ed8"/>
      <text x="690" y="13" text-anchor="middle" font-size="13" font-weight="700" fill="#1e40af">情緒最高峰 / 轉折點</text>
      <circle cx="945" cy="56" r="7" fill="#059669"/>
      <text x="875" y="105" text-anchor="middle" font-size="13" font-weight="700" fill="#047857">希望感釋放 ＋ 明確 CTA</text>
      <!-- Time axis -->
      <text x="165" y="175" text-anchor="middle" font-size="13" font-weight="700" fill="#475569">0–5 秒（約 2 格分鏡）</text>
      <text x="500" y="175" text-anchor="middle" font-size="13" font-weight="700" fill="#475569">6–40 秒（約 3–4 格分鏡）</text>
      <text x="840" y="175" text-anchor="middle" font-size="13" font-weight="700" fill="#475569">41–60 秒（約 2 格分鏡）</text>
    </svg>
  </div>
  <div class="acts">
    <div class="act act1">
      <div class="badge">第一幕：感知 Feel（0–5 秒）</div>
      <div class="act-t">黃金 3 秒鉤子與微觀衝突</div>
      <p>捨棄緩慢的 Logo 片頭與說教旁白，直接用「視覺反差」或「生活痛點特寫」開場，在滑動螢幕的 3 秒內留住目標受眾。</p>
      <div class="tag">常用鏡位：ECU 大特寫、低角度震撼構圖、反問字幕</div>
    </div>
    <div class="act act2">
      <div class="badge">第二幕：理解 Understand（6–40 秒）</div>
      <div class="act-t">情境推演與第 5 週數據轉折</div>
      <p>跟隨同一位主角經歷生活困境，自然帶入第 5 週 NotebookLM 萃取的量化事實，讓觀眾看清「個人日常與永續危機」的因果鏈。</p>
      <div class="tag">常用鏡位：MS 中景互動、POV 主觀視角、對比剪輯</div>
    </div>
    <div class="act act3">
      <div class="badge">第三幕：行動 Act（41–60 秒）</div>
      <div class="act-t">解方翻轉與網頁階梯 CTA</div>
      <p>給出具體且低門檻的改變畫面，光影由冷暗轉向品牌 Business DNA 暖色調，最後定格導流至第 10 週活動網頁完成承諾。</p>
      <div class="tag">常用鏡位：MCU 微笑眼神光、WS 開闊願景、CTA 卡片</div>
    </div>
  </div>
</div>
</body></html>"""

HTML_FIG3 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.sec-h {{ font-size: 16px; font-weight: 700; color: #1e293b; margin: 4px 0 10px 0; border-left: 5px solid #2563eb; padding-left: 10px; }}
.shots {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin-bottom: 18px; }}
.shot-card {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 12px; padding: 10px; text-align: center; }}
.shot-svg {{ background: #f1f5f9; border-radius: 8px; height: 95px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px; border: 1px solid #e2e8f0; }}
.shot-name {{ font-size: 13.5px; font-weight: 700; color: #0f172a; margin-bottom: 4px; }}
.shot-desc {{ font-size: 12px; line-height: 1.45; color: #475569; }}
.bottom-grid {{ display: grid; grid-template-columns: 1.3fr 1fr; gap: 16px; }}
.panel {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 14px 16px; }}
.ang-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }}
.ang-item {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 10px 12px; }}
.ang-t {{ font-size: 13.5px; font-weight: 700; color: #1d4ed8; margin-bottom: 4px; }}
.ang-b {{ font-size: 12.5px; line-height: 1.5; color: #334155; }}
.rule-box {{ background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 10px; padding: 12px 14px; margin-top: 8px; }}
.rule-t {{ font-size: 14px; font-weight: 700; color: #b45309; margin-bottom: 6px; }}
.rule-b {{ font-size: 13px; line-height: 1.55; color: #451a03; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【分鏡鏡頭語言矩陣：五大景別、拍攝角度與 180 度連續性原則】</div>
  <div class="sec-h">一、景別距離光譜（Shot Sizes）：決定觀眾看見「環境」還是「情緒」</div>
  <div class="shots">
    <div class="shot-card">
      <div class="shot-svg">
        <svg viewBox="0 0 140 85" width="130" height="80">
          <rect x="4" y="4" width="132" height="77" rx="4" fill="#dbeafe" stroke="#64748b"/>
          <path d="M4 62 Q40 48 80 58 T136 52 L136 81 L4 81 Z" fill="#93c5fd"/>
          <circle cx="70" cy="48" r="3" fill="#1e293b"/>
          <line x1="70" y1="51" x2="70" y2="62" stroke="#1e293b" stroke-width="2"/>
        </svg>
      </div>
      <div class="shot-name">遠景 (EWS / WS)</div>
      <div class="shot-desc">交代空間規模與環境全貌（如校園垃圾場、廣闊農田），常用於建立場域定場鏡頭。</div>
    </div>
    <div class="shot-card">
      <div class="shot-svg">
        <svg viewBox="0 0 140 85" width="130" height="80">
          <rect x="4" y="4" width="132" height="77" rx="4" fill="#e0f2fe" stroke="#64748b"/>
          <circle cx="70" cy="24" r="9" fill="#334155"/>
          <path d="M53 35 Q70 32 87 35 L90 78 L50 78 Z" fill="#475569"/>
        </svg>
      </div>
      <div class="shot-name">中景 (MS)</div>
      <div class="shot-desc">腰部以上構圖，平衡人物動作與周遭道具互動，是推進劇情的標準敘事景別。</div>
    </div>
    <div class="shot-card">
      <div class="shot-svg">
        <svg viewBox="0 0 140 85" width="130" height="80">
          <rect x="4" y="4" width="132" height="77" rx="4" fill="#fef3c7" stroke="#64748b"/>
          <circle cx="70" cy="34" r="15" fill="#334155"/>
          <path d="M40 56 Q70 48 100 56 L104 81 L36 81 Z" fill="#475569"/>
        </svg>
      </div>
      <div class="shot-name">中特寫 (MCU)</div>
      <div class="shot-desc">胸部以上構圖，聚焦人物表情微變化與對白神態，建立觀眾與主角的親近感。</div>
    </div>
    <div class="shot-card">
      <div class="shot-svg">
        <svg viewBox="0 0 140 85" width="130" height="80">
          <rect x="4" y="4" width="132" height="77" rx="4" fill="#fee2e2" stroke="#64748b"/>
          <circle cx="70" cy="42" r="24" fill="#334155"/>
          <circle cx="61" cy="38" r="2.8" fill="#fff"/>
          <circle cx="79" cy="38" r="2.8" fill="#fff"/>
        </svg>
      </div>
      <div class="shot-name">特寫 (CU)</div>
      <div class="shot-desc">臉部滿框或關鍵動作聚焦，放大眼淚、猶豫或驚訝，引發高度情感共鳴。</div>
    </div>
    <div class="shot-card">
      <div class="shot-svg">
        <svg viewBox="0 0 140 85" width="130" height="80">
          <rect x="4" y="4" width="132" height="77" rx="4" fill="#dcfce7" stroke="#64748b"/>
          <ellipse cx="70" cy="43" rx="34" ry="20" fill="#16a34a" opacity="0.25" stroke="#15803d" stroke-width="2"/>
          <circle cx="70" cy="43" r="10" fill="#15803d"/>
        </svg>
      </div>
      <div class="shot-name">大特寫 (ECU)</div>
      <div class="shot-desc">放大單一物品細節（如塑膠微粒、蔬菜傷痕、手機螢幕倒數），打造極致鉤子。</div>
    </div>
  </div>
  <div class="bottom-grid">
    <div class="panel">
      <div class="sec-h" style="margin-top:0;">二、拍攝角度（Camera Angles）：塑造心理權力與視角</div>
      <div class="ang-grid">
        <div class="ang-item"><div class="ang-t">平視角（Eye-Level）</div><div class="ang-b">與主角視線等高，傳遞平實、日常與零距離的同理感受。</div></div>
        <div class="ang-item"><div class="ang-t">低角度仰拍（Low Angle）</div><div class="ang-b">由下往上拍攝，賦予主體壓迫感、英雄氣勢或莊嚴力量。</div></div>
        <div class="ang-item"><div class="ang-t">高角度俯拍（High Angle）</div><div class="ang-b">由上往下俯視，突顯主角無助孤立，或展示整體混亂環境。</div></div>
        <div class="ang-item"><div class="ang-t">主觀視角（POV / OTS）</div><div class="ang-b">借代主角雙眼或過肩視線，讓觀眾直接走進現場做出選擇。</div></div>
      </div>
    </div>
    <div class="panel">
      <div class="sec-h" style="margin-top:0; border-color:#d97706;">三、跨格剪輯連續性防呆線</div>
      <div class="rule-box">
        <div class="rule-t">180 度軸線原則（180-Degree Rule）</div>
        <div class="rule-b">同一場戲中，攝影機應保持在主角視線或動線軸線的<b>同一側</b>。若上一格主角面向右側拿取食材，下一格不可突然跳到對側變成面向左側，否則會造成觀眾方向錯亂。</div>
      </div>
      <div class="rule-box" style="background:#eff6ff; border-color:#3b82f6;">
        <div class="rule-t" style="color:#1d4ed8;">光影與色票連貫（DNA Continuity）</div>
        <div class="rule-b" style="color:#1e3a8a;">相鄰分鏡需維持同一光源方向與色溫（承接第 11 週 Business DNA），避免前一格暖陽、下一格冷白螢光。</div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

HTML_FIG4 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.stage {{ border-radius: 14px; padding: 16px 20px; background: #ffffff; }}
.s1 {{ border: 2px solid #ea580c; background: #fffaf5; }}
.s2 {{ border: 2.5px solid #2563eb; background: #f5f9ff; }}
.s3 {{ border: 2px solid #d97706; background: #fffdf2; }}
.s4 {{ border: 2px solid #16a34a; background: #f4fbf7; }}
.s-title {{ font-size: 16.5px; font-weight: 700; margin-bottom: 8px; }}
.s1 .s-title {{ color: #c2410c; }}
.s2 .s-title {{ color: #1d4ed8; }}
.s3 .s-title {{ color: #b45309; }}
.s4 .s-title {{ color: #15803d; }}
.stage ul {{ list-style: none; font-size: 14px; line-height: 1.65; color: #1f2937; }}
.stage li::before {{ content: "• "; font-weight: bold; }}
.warn {{ display: inline-block; background: #fee2e2; color: #991b1b; font-size: 12.5px; font-weight: 700; padding: 2px 8px; border-radius: 6px; margin-left: 6px; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【Google Flow（Storyboard Studio）四階段一致性分鏡工作流】</div>
  <div class="stage s1">
    <div class="s-title">階段一：劇本結構化拆解與匯入（Script Breakdown &amp; Import）</div>
    <ul>
      <li>先透過 <b>Gemini</b> 將第 9 週企劃書與 Persona 故事改寫為 6～8 格三幕式分場劇本（含場次、景別、動作與對白）。</li>
      <li>將劇本貼入 <b>Google Flow Storyboard Studio</b>，啟動自動解析（AutoFill Breakdown），切分出各場分鏡架構。</li>
    </ul>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>先停下來！切勿直接點擊全部生成圖像</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="stage s2">
    <div class="s-title">階段二：Ingredients 資產鎖定與去重（Assets Lock &amp; Deduplication）<span class="warn">防漂移核心關鍵</span></div>
    <ul>
      <li>檢查 Assets 面板中的 <b>Characters / Locations / Props</b>，刪除因綽號或代名詞產生的重複角色條目（如合併「主角」與「小美」）。</li>
      <li>撰寫不可變的 <b>主體錨定字串（Anchor Prompt Formula）</b>，鎖定固定年齡、髮型、五官特徵、服裝款式與關鍵道具。</li>
      <li>上傳第 4 週主視覺角色或於 Flow 先生成正面標準設定圖作為 <b>Ingredients 參考資產</b>（綁定前先確認參考圖無瑕疵），並對齊第 11 週 DNA 色調。</li>
    </ul>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>將單一主體資產綁定至所有對應分鏡格</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="stage s3">
    <div class="s-title">階段三：前置錨定提示詞與逐格分鏡生成（Front-loaded Panel Generation）</div>
    <ul>
      <li>在每一格分鏡的 Prompt 最開頭強制置入 <b>[Master Anchor String]</b>，後方再接續「景別＋角度＋動作＋光影氛圍」。</li>
      <li>逐格生成並即時微調構圖（保持 9:16 豎屏或 16:9 橫屏統一比例），確保人物視線與 180 度空間方向連貫。</li>
    </ul>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>全套 6～8 格分鏡圖輸出與品質把關</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="stage s4">
    <div class="s-title">階段四：跨格一致性審查與修圖動態化交接（Consistency Audit &amp; Motion）</div>
    <ul>
      <li>逐格並排檢視服裝細節、道具造型與環境色溫，並邀請鄰組執行<b>「靜音看圖盲測」</b>驗證故事自明性。</li>
      <li>標記局部瑕疵並隨即於 Google Flow 執行 <b>Inpainting 修整</b> 與 <b>圖轉動畫 / Frames to Video</b> 動態鏡頭生成。</li>
    </ul>
  </div>
</div>
</body></html>"""

HTML_FIG5 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.flow4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 18px; }}
.step {{ background: #ffffff; border-radius: 14px; padding: 14px 14px; position: relative; }}
.st1 {{ border: 2px solid #ea580c; background: #fffaf5; }}
.st2 {{ border: 2px solid #2563eb; background: #f5f9ff; }}
.st3 {{ border: 2px solid #0891b2; background: #ecfeff; }}
.st4 {{ border: 2px solid #16a34a; background: #f4fbf7; }}
.st-num {{ display: inline-block; font-size: 12px; font-weight: 700; color: #fff; padding: 3px 10px; border-radius: 999px; margin-bottom: 8px; }}
.st1 .st-num {{ background: #ea580c; }}
.st2 .st-num {{ background: #2563eb; }}
.st3 .st-num {{ background: #0891b2; }}
.st4 .st-num {{ background: #16a34a; }}
.st-t {{ font-size: 15px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.st-b {{ font-size: 13px; line-height: 1.55; color: #334155; }}
.compare {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
.cbox {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 15px 18px; }}
.cbox-h {{ font-size: 15.5px; font-weight: 700; color: #1e293b; margin-bottom: 8px; border-left: 5px solid #2563eb; padding-left: 10px; }}
.cbox p {{ font-size: 13.5px; line-height: 1.6; color: #334155; margin-bottom: 8px; }}
.tag-row {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.pill {{ background: #eff6ff; border: 1px solid #93c5fd; color: #1d4ed8; font-size: 12.5px; font-weight: 700; padding: 4px 10px; border-radius: 8px; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【Google Flow：Inpainting 局部修復與靜態轉動畫雙重工作流】</div>
  <div class="flow4">
    <div class="step st1">
      <div class="st-num">步驟 1：瑕疵盤點</div>
      <div class="st-t">檢視待修整之分鏡格</div>
      <div class="st-b">鎖定分鏡生成時出現的手指變形、背景雜物或字卡區干擾，避免整張重算破壞主角臉孔一致性。</div>
    </div>
    <div class="step st2">
      <div class="st-num">步驟 2：遮罩重繪</div>
      <div class="st-t">Inpainting 局部精修</div>
      <div class="st-b">用筆刷僅塗抹異常區域（Mask），下達正向置換描述（如「乾淨木桌面」），保住 90% 原構圖與光影。</div>
    </div>
    <div class="step st3">
      <div class="st-num">步驟 3：動態喚醒</div>
      <div class="st-t">選用合適轉動態模式</div>
      <div class="st-b">依分鏡任務選擇「單圖微動態」烘托情緒，或「首尾影格（Frames to Video）」銜接兩格連續動作。</div>
    </div>
    <div class="step st4">
      <div class="st-num">步驟 4：物理品管</div>
      <div class="st-t">運鏡與精華秒數裁剪</div>
      <div class="st-b">檢視 4–8 秒成片中手部、文字與道具是否穩定，截取最穩定的前 3–4 秒匯出作為第 13–14 週音畫基底。</div>
    </div>
  </div>
  <div class="compare">
    <div class="cbox">
      <div class="cbox-h">模式 A：單圖轉動畫（Image-to-Video）</div>
      <p><b>適用情境：</b>單一情緒定格（如《全家福》眨眼呼吸、熱湯冒煙、樹葉微風擺動）。只需上傳一張精修分鏡，透過運鏡提示詞控制攝影機移動方向與主體動作幅度。</p>
      <div class="tag-row">
        <span class="pill">Slow Push-in（緩推聚焦）</span>
        <span class="pill">Gentle Pan（水平橫搖）</span>
        <span class="pill">Subtle Motion（微動態呼吸）</span>
      </div>
    </div>
    <div class="cbox">
      <div class="cbox-h" style="border-color:#0891b2;">模式 B：首尾影格橋接（Frames to Video）</div>
      <p><b>適用情境：</b>有明確前後狀態變化的相鄰分鏡（如「格 3 拿起彎曲紅蘿蔔」過渡到「格 4 切菜備料」）。在 Flow 指定 Start Frame 與 End Frame，讓模型自動補齊中間流暢動作。</p>
      <div class="tag-row">
        <span class="pill" style="background:#ecfeff; border-color:#67e8f9; color:#0e7490;">Start Frame 起點鎖定</span>
        <span class="pill" style="background:#ecfeff; border-color:#67e8f9; color:#0e7490;">End Frame 終點鎖定</span>
        <span class="pill" style="background:#ecfeff; border-color:#67e8f9; color:#0e7490;">Seamless Transition</span>
      </div>
    </div>
  </div>
</div>
</body></html>"""

HTML_FIG6 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.gantt-box {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 20px 22px; }}
.axis {{ display: grid; grid-template-columns: 300px repeat(6, 1fr); border-bottom: 2px solid #94a3b8; padding-bottom: 10px; margin-bottom: 14px; font-size: 13px; font-weight: 700; color: #475569; }}
.axis div:not(:first-child) {{ text-align: center; border-left: 1px dashed #cbd5e1; }}
.row {{ display: grid; grid-template-columns: 300px 1fr; align-items: center; margin-bottom: 14px; }}
.row:last-child {{ margin-bottom: 0; }}
.r-lbl {{ padding-right: 14px; }}
.r-t {{ font-size: 14px; font-weight: 700; color: #0f172a; }}
.r-sub {{ font-size: 12px; color: #64748b; margin-top: 2px; }}
.track {{ position: relative; height: 38px; background: repeating-linear-gradient(to right, #f8fafc, #f8fafc calc(16.666% - 1px), #e2e8f0 calc(16.666% - 1px), #e2e8f0 16.666%); border-radius: 8px; border: 1px solid #e2e8f0; }}
.bar {{ position: absolute; top: 5px; height: 26px; border-radius: 6px; color: #ffffff; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center; box-shadow: 0 2px 6px rgba(0,0,0,0.12); white-space: nowrap; }}
.b1 {{ left: 0%; width: 16.67%; background: #2563eb; }}
.b2 {{ left: 16.67%; width: 16.67%; background: #0284c7; }}
.b3 {{ left: 33.33%; width: 25%; background: #d97706; }}
.b4 {{ left: 58.33%; width: 25%; background: #0891b2; }}
.b5 {{ left: 83.33%; width: 16.67%; background: #16a34a; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第三階段 PBL 小組實作：60 分鐘五大任務進度甘特圖】</div>
  <div class="gantt-box">
    <div class="axis">
      <div>工作坊階段任務與主要負責角色</div>
      <div>0–10 分</div>
      <div>10–20 分</div>
      <div>20–30 分</div>
      <div>30–40 分</div>
      <div>40–50 分</div>
      <div>50–60 分</div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務一：三幕式劇本撰寫與拆解</div><div class="r-sub">內容策略師主導（產出 6–8 格文字腳本）</div></div>
      <div class="track"><div class="bar b1">10m｜劇本</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務二：Ingredients 資產鎖定</div><div class="r-sub">視覺總監主導（去重＋錨定字串＋參考圖）</div></div>
      <div class="track"><div class="bar b2">10m｜鎖定</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務三：分鏡生成與 Inpainting 修復</div><div class="r-sub">影音與視覺主導（6–8 格一致圖＋局部修補）</div></div>
      <div class="track"><div class="bar b3">15 min｜分鏡與局部修補</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務四：靜態轉動畫與影格橋接</div><div class="r-sub">影音製作主導（產出 3–4 段穩定動態片段）</div></div>
      <div class="track"><div class="bar b4">15 min｜圖轉動畫與橋接</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務五：靜音看圖盲測與教師簽章</div><div class="r-sub">PM 主導（跨組交換檢驗＋實作單簽核）</div></div>
      <div class="track"><div class="bar b5">10m｜盲測</div></div>
    </div>
  </div>
</div>
</body></html>"""

FIGS = [
    ("fig12_1", HTML_FIG1, 1200, 960),
    ("fig12_2", HTML_FIG2, 1200, 720),
    ("fig12_3", HTML_FIG3, 1200, 760),
    ("fig12_4", HTML_FIG4, 1200, 960),
    ("fig12_5", HTML_FIG5, 1200, 760),
    ("fig12_6", HTML_FIG6, 1200, 600),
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
