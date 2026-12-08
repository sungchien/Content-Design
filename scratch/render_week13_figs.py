import subprocess
from pathlib import Path
from PIL import Image, ImageChops

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = Path("img")
TMP_DIR = Path("scratch/fig13_html")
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
.arrow-line { width: 2.5px; height: 14px; background: #334155; }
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
.box-bot .box-h {{ color: #6d28d9; margin-bottom: 8px; }}
.grid4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.mini {{ border: 1.5px solid #94a3b8; border-radius: 10px; padding: 12px 10px; background: #f8fafc; text-align: center; }}
.mini.hl {{ border-color: #0284c7; background: #f0f9ff; }}
.mini-t {{ font-size: 14.5px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.mini-b {{ font-size: 13px; line-height: 1.5; color: #475569; }}
.sub-note {{ text-align: center; font-size: 13.5px; color: #334155; margin-top: 12px; font-weight: 600; }}
.grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
.track-card {{ border-radius: 12px; padding: 15px 18px; background: #ffffff; }}
.tc-flow {{ border: 2px solid #0284c7; }}
.tc-vids {{ border: 2px solid #d97706; }}
.tc-t {{ font-size: 16px; font-weight: 700; text-align: center; margin-bottom: 10px; padding-bottom: 7px; border-bottom: 1px solid #e2e8f0; }}
.tc-flow .tc-t {{ color: #0369a1; }}
.tc-vids .tc-t {{ color: #b45309; }}
.track-card ul {{ list-style: none; font-size: 13.5px; line-height: 1.7; color: #334155; }}
.track-card li::before {{ content: "• "; font-weight: bold; }}
.tc-flow li::before {{ color: #0284c7; }}
.tc-vids li::before {{ color: #d97706; }}
.bot-p {{ text-align: center; font-size: 14.5px; line-height: 1.65; color: #4c1d95; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第十三週：專案上下游資產與視聽動態化雙軌管線架構】</div>
  <div class="box box-top">
    <div class="box-h">【上游資產整合輸入（第 4 週 ～ 第 12 週累積成果）】</div>
    <div class="grid4">
      <div class="mini"><div class="mini-t">第 4 &amp; 11 週：視覺基因</div><div class="mini-b">S-S-L-M 寫實質感<br>Business DNA 品牌色調</div></div>
      <div class="mini"><div class="mini-t">第 7 &amp; 9 週：策略與倫理</div><div class="mini-b">Persona 情感語氣設定<br>SynthID 透明揭露原則</div></div>
      <div class="mini hl"><div class="mini-t">第 12 週：一致性分鏡圖</div><div class="mini-b">6～8 格定稿影格圖檔<br>待修整格號與動態標註</div></div>
      <div class="mini hl"><div class="mini-t">第 12 週：旁白與腳本</div><div class="mini-b">三幕式分場秒數分配<br>精簡字幕與旁白初稿</div></div>
    </div>
    <div class="sub-note">▼ 靜態分鏡與文字草稿分流進入「視覺動態引擎」與「聲音敘事引擎」 ▼</div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>雙軌視聽並進製作（Visual Motion ＋ Audio Storytelling）</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-mid">
    <div class="box-h">【第 13 週雙核心引擎：Google Flow（視覺修整與動畫）× Google Vids（配樂與旁白）】</div>
    <div class="grid2">
      <div class="track-card tc-flow">
        <div class="tc-t">軌道 A：Google Flow 圖像編修與動態化</div>
        <ul>
          <li><b>Inpainting 局部修復</b>：筆刷遮罩消除瑕疵、替換破損道具</li>
          <li><b>單圖轉動態（Image-to-Video）</b>：注入呼吸感微動與運鏡指令</li>
          <li><b>首尾影格橋接（Frames to Video）</b>：銜接相鄰分鏡流暢過場</li>
          <li><b>物理穩定品管</b>：檢核五官不變形、手部無閃爍扭曲</li>
        </ul>
      </div>
      <div class="track-card tc-vids">
        <div class="tc-t">軌道 B：Google Vids 配樂與 TTS 旁白</div>
        <ul>
          <li><b>Lyria 3 Pro 原創配樂</b>：依三幕情緒生成無版權 BGM（零侵權）</li>
          <li><b>TTS 情緒旁白調校</b>：注入語氣標記、停頓節奏與重音控制</li>
          <li><b>AI 數位人（選用）</b>：一致化主播口播或收尾行動呼籲</li>
          <li><b>三層混音與閃避（Ducking）</b>：確保人聲旁白清晰穿透配樂</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>輸出「精修動態鏡頭片段 ＋ Lyria 無版權配樂軌 ＋ TTS 情緒旁白軌」</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-bot">
    <div class="box-h">【下游承接與跨週延伸（第 14～16 週剪輯後製與 Demo Day）】</div>
    <div class="bot-p">將本週產製的動態視聽素材包導入 <b>第 14 週 Google Flow（Veo 3.1 高階擴充、Mockup 生活情境合成與 Scenebuilder 剪輯）</b>，<br>並搭配第 10 週活動網頁與第 11 週社群圖卡，完成第 15–16 週全案打磨與 Demo Day 正式展演！</div>
  </div>
</div>
</body></html>"""

HTML_FIG2 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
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
      <div class="st-t">匯入第 12 週待修分鏡</div>
      <div class="st-b">鎖定《實作單》標註的手指變形、背景雜物或食物比例不對之分鏡格，避免整張重算破壞主角臉孔。</div>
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
      <div class="st-t">運鏡與閃爍檢查</div>
      <div class="st-b">檢視 4–8 秒成片中手部、文字與道具是否出現融化變形，合格片段匯出作為下週剪輯基底。</div>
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

HTML_FIG3 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.timeline {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 18px 20px; }}
.track-row {{ display: grid; grid-template-columns: 230px 1fr; gap: 14px; align-items: center; margin-bottom: 14px; }}
.track-row:last-child {{ margin-bottom: 0; }}
.t-lbl {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 10px 12px; }}
.t-name {{ font-size: 14.5px; font-weight: 700; color: #0f172a; margin-bottom: 3px; }}
.t-desc {{ font-size: 12px; color: #475569; line-height: 1.45; }}
.lane {{ background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 10px; height: 74px; padding: 8px 12px; display: flex; align-items: center; position: relative; overflow: hidden; }}
.vo-seg {{ height: 42px; border-radius: 8px; background: #2563eb; color: #fff; font-size: 12.5px; font-weight: 700; display: flex; align-items: center; justify-content: center; box-shadow: 0 2px 5px rgba(37,99,235,0.25); }}
.gap {{ height: 42px; display: flex; align-items: center; justify-content: center; font-size: 11.5px; color: #64748b; font-weight: 700; border: 1.5px dashed #94a3b8; border-radius: 8px; background: #ffffff; }}
.sfx-seg {{ height: 34px; border-radius: 8px; background: #059669; color: #fff; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center; padding: 0 10px; }}
.note-bar {{ margin-top: 16px; background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 12px; padding: 12px 16px; font-size: 13.5px; line-height: 1.6; color: #451a03; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【短影音聲音設計黃金三層與 Audio Ducking（閃避混音）示意圖】</div>
  <div class="timeline">
    <div class="track-row">
      <div class="t-lbl">
        <div class="t-name" style="color:#1d4ed8;">音軌 1：TTS 情緒旁白（主聲）</div>
        <div class="t-desc">核心說服語言與數據傳遞；適度保留 15–20% 停頓呼吸空間</div>
      </div>
      <div class="lane" style="gap: 10px;">
        <div class="vo-seg" style="width: 18%;">Hook 反問（3s）</div>
        <div class="gap" style="width: 8%;">呼吸 0.8s</div>
        <div class="vo-seg" style="width: 34%;">痛點鋪陳 ＋ 30% 數據重音</div>
        <div class="gap" style="width: 8%;">轉折停頓</div>
        <div class="vo-seg" style="width: 32%;">解方翻轉 ＋ 網頁 CTA</div>
      </div>
    </div>
    <div class="track-row">
      <div class="t-lbl">
        <div class="t-name" style="color:#b45309;">音軌 2：Lyria 3 Pro 原創配樂</div>
        <div class="t-desc">人聲發聲時自動壓低音量（Ducking），停頓時溫柔推升</div>
      </div>
      <div class="lane" style="padding: 4px 10px; background: #fff7ed; border-color: #fdba74;">
        <svg viewBox="0 0 800 62" width="100%" height="62" preserveAspectRatio="none">
          <path d="M 0 55 L 0 26 L 140 42 L 155 16 L 205 16 L 220 42 L 470 42 L 485 18 L 535 18 L 550 40 L 740 34 L 760 12 L 800 12 L 800 55 Z" fill="#f59e0b" opacity="0.32"/>
          <path d="M 0 26 L 140 42 L 155 16 L 205 16 L 220 42 L 470 42 L 485 18 L 535 18 L 550 40 L 740 34 L 760 12 L 800 12" fill="none" stroke="#d97706" stroke-width="3"/>
          <text x="80" y="34" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">Ducking 降壓 (-12dB)</text>
          <text x="180" y="13" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">呼吸抬升</text>
          <text x="345" y="36" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">人聲主導區：配樂穩定墊底不搶戲</text>
          <text x="510" y="13" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">轉折推升</text>
          <text x="772" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">收尾揚起</text>
        </svg>
      </div>
    </div>
    <div class="track-row">
      <div class="t-lbl">
        <div class="t-name" style="color:#047857;">音軌 3：環境與動作音效（SFX）</div>
        <div class="t-desc">點綴物理真實感（丟棄聲、切菜聲、提示音），切忌過密吵雜</div>
      </div>
      <div class="lane" style="justify-content: space-between; background: #ecfdf5; border-color: #6ee7b7;">
        <div class="sfx-seg">垃圾袋摩擦 / 碰撞聲</div>
        <div class="sfx-seg" style="background:#0d9488;">手機提示音 / 嘆氣</div>
        <div class="sfx-seg">清脆切菜與滾水沸騰</div>
        <div class="sfx-seg" style="background:#0d9488;">輕快點擊轉場音</div>
      </div>
    </div>
  </div>
  <div class="note-bar">
    <b>實務混音黃金原則：</b>在手機外放喇叭下，人聲清晰度永遠高於配樂華麗度！若 TTS 旁白與 Lyria 配樂發生頻率打架，請在 Google Vids 音軌設定將背景音樂音量調降至 <b>15%～25%</b>（或開啟自動閃避 Ducking），並避免選用「帶有人聲合唱」的純歌曲作為旁白襯底。
  </div>
</div>
</body></html>"""

HTML_FIG4 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.grid3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }}
.col {{ background: #ffffff; border-radius: 14px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; }}
.c1 {{ border: 2px solid #ea580c; }}
.c2 {{ border: 2px solid #2563eb; }}
.c3 {{ border: 2px solid #059669; }}
.col-h {{ font-size: 16px; font-weight: 700; padding: 8px 12px; border-radius: 10px; text-align: center; color: #fff; }}
.c1 .col-h {{ background: #ea580c; }}
.c2 .col-h {{ background: #2563eb; }}
.c3 .col-h {{ background: #059669; }}
.blk {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 11px 12px; }}
.blk-t {{ font-size: 13.5px; font-weight: 700; color: #0f172a; margin-bottom: 5px; }}
.blk-b {{ font-size: 12.8px; line-height: 1.55; color: #334155; }}
.prompt-ex {{ background: #f1f5f9; border-left: 4px solid #64748b; padding: 8px 10px; font-family: Consolas, "Microsoft JhengHei", monospace; font-size: 12px; color: #1e293b; border-radius: 6px; line-height: 1.5; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【Google Vids（Lyria 3 Pro ＋ TTS）三幕式聲音與配樂對位藍圖】</div>
  <div class="grid3">
    <div class="col c1">
      <div class="col-h">第一幕：感知鉤子（0–5 秒）</div>
      <div class="blk">
        <div class="blk-t">Lyria 3 Pro 配樂屬性</div>
        <div class="blk-b"><b>樂器與節奏：</b>極簡懸疑感撥弦、低音鋼琴單音，或輕巧頓點節拍（90–100 BPM），營造懸念。</div>
      </div>
      <div class="blk">
        <div class="blk-t">TTS 旁白調校要訣</div>
        <div class="blk-b"><b>語氣與斷句：</b>略帶好奇或微反問口吻，開頭留 0.3 秒讓畫面衝擊先出現，句子不超過 15 字。</div>
      </div>
      <div class="prompt-ex">「長得不夠直，[pause] 就只能被丟進垃圾桶嗎？」</div>
    </div>
    <div class="col c2">
      <div class="col-h">第二幕：衝突數據（6–40 秒）</div>
      <div class="blk">
        <div class="blk-t">Lyria 3 Pro 配樂屬性</div>
        <div class="blk-b"><b>樂器與節奏：</b>漸進加入原聲木吉他與柔和脈動鼓點（105–115 BPM），純器樂無歌詞（Instrumental）。</div>
      </div>
      <div class="blk">
        <div class="blk-t">TTS 旁白調校要訣</div>
        <div class="blk-b"><b>語氣與斷句：</b>沈穩同理的敘事聲線，唸到第 5 週量化數據前加入短暫停頓，放慢語速凸顯重量。</div>
      </div>
      <div class="prompt-ex">「其實台灣每年有超過 [emphasis] 三成格外品蔬果，營養完全相同卻遭到浪費。」</div>
    </div>
    <div class="col c3">
      <div class="col-h">第三幕：解方行動（41–60 秒）</div>
      <div class="blk">
        <div class="blk-t">Lyria 3 Pro 配樂屬性</div>
        <div class="blk-b"><b>樂器與節奏：</b>轉為明亮溫暖的弦樂合奏、Ukulele 或輕快合成器節拍（120 BPM），傳遞希望感。</div>
      </div>
      <div class="blk">
        <div class="blk-t">TTS 旁白調校要訣</div>
        <div class="blk-b"><b>語氣與斷句：</b>朝氣親切的邀請口吻，語調上揚帶出第 10 週網頁低門檻 CTA，結尾留白讓音樂收束。</div>
      </div>
      <div class="prompt-ex">「三分鐘打造深夜美味！現在就點下方連結，領取本週 300 元宿舍食譜。」</div>
    </div>
  </div>
</div>
</body></html>"""

HTML_FIG5 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.gantt-box {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 20px 22px; }}
.axis {{ display: grid; grid-template-columns: 295px repeat(4, 1fr); border-bottom: 2px solid #94a3b8; padding-bottom: 10px; margin-bottom: 14px; font-size: 13.5px; font-weight: 700; color: #475569; }}
.axis div:not(:first-child) {{ text-align: center; border-left: 1px dashed #cbd5e1; }}
.row {{ display: grid; grid-template-columns: 295px 1fr; align-items: center; margin-bottom: 16px; }}
.row:last-child {{ margin-bottom: 0; }}
.r-lbl {{ padding-right: 14px; }}
.r-t {{ font-size: 14.5px; font-weight: 700; color: #0f172a; }}
.r-sub {{ font-size: 12.5px; color: #64748b; margin-top: 2px; }}
.track {{ position: relative; height: 40px; background: repeating-linear-gradient(to right, #f8fafc, #f8fafc calc(25% - 1px), #e2e8f0 calc(25% - 1px), #e2e8f0 25%); border-radius: 8px; border: 1px solid #e2e8f0; }}
.bar {{ position: absolute; top: 5px; height: 28px; border-radius: 6px; color: #ffffff; font-size: 12.5px; font-weight: 700; display: flex; align-items: center; justify-content: center; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }}
.b1 {{ left: 0%; width: 25%; background: #2563eb; }}
.b2 {{ left: 25%; width: 33.33%; background: #0891b2; }}
.b3 {{ left: 58.33%; width: 25%; background: #d97706; }}
.b4 {{ left: 83.33%; width: 16.67%; background: #16a34a; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第三階段 PBL 小組實作：60 分鐘四大任務進度甘特圖】</div>
  <div class="gantt-box">
    <div class="axis">
      <div>工作坊階段任務與主要負責角色</div>
      <div>0 – 15 分鐘</div>
      <div>15 – 30 分鐘</div>
      <div>30 – 45 分鐘</div>
      <div>45 – 60 分鐘</div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務一：Inpainting 分鏡瑕疵修復</div><div class="r-sub">視覺總監主導（局部遮罩修補第 12 週缺陷）</div></div>
      <div class="track"><div class="bar b1">15 min｜局部修復</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務二：靜態圖轉動畫與影格橋接</div><div class="r-sub">影音製作主導（產出 3–4 段核心動態鏡頭）</div></div>
      <div class="track"><div class="bar b2">20 min｜動態生成與運鏡</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務三：Lyria 配樂與 TTS 旁白</div><div class="r-sub">內容策略師主導（原創無版權音樂＋人聲調校）</div></div>
      <div class="track"><div class="bar b3">15 min｜配樂與旁白</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務四：閉眼聽覺盲測與教師簽章</div><div class="r-sub">PM 主導（音畫對位試播＋實作單查核簽章）</div></div>
      <div class="track"><div class="bar b4">10 min｜盲測簽核</div></div>
    </div>
  </div>
</div>
</body></html>"""

FIGS = [
    ("fig13_1", HTML_FIG1, 1200, 960),
    ("fig13_2", HTML_FIG2, 1200, 760),
    ("fig13_3", HTML_FIG3, 1200, 720),
    ("fig13_4", HTML_FIG4, 1200, 720),
    ("fig13_5", HTML_FIG5, 1200, 560),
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
