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
TMP_DIR = Path("scratch/fig14_html")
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

# 圖 14-1：專案上下游資產與 Google Flow（Veo 3.1 / Scenebuilder / Mockup）後製管線架構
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
.mini-t {{ font-size: 14.2px; font-weight: 700; color: #0f172a; margin-bottom: 6px; }}
.mini-b {{ font-size: 12.8px; line-height: 1.5; color: #475569; }}
.sub-note {{ text-align: center; font-size: 13.5px; color: #334155; margin-top: 12px; font-weight: 600; }}
.grid3-mid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }}
.track-card {{ border-radius: 12px; padding: 14px 16px; background: #ffffff; }}
.tc-veo {{ border: 2px solid #2563eb; }}
.tc-sb {{ border: 2px solid #d97706; }}
.tc-mock {{ border: 2px solid #059669; }}
.tc-t {{ font-size: 15px; font-weight: 700; text-align: center; margin-bottom: 9px; padding-bottom: 6px; border-bottom: 1px solid #e2e8f0; }}
.tc-veo .tc-t {{ color: #1d4ed8; }}
.tc-sb .tc-t {{ color: #b45309; }}
.tc-mock .tc-t {{ color: #047857; }}
.track-card ul {{ list-style: none; font-size: 13px; line-height: 1.65; color: #334155; }}
.track-card li::before {{ content: "• "; font-weight: bold; }}
.tc-veo li::before {{ color: #2563eb; }}
.tc-sb li::before {{ color: #d97706; }}
.tc-mock li::before {{ color: #059669; }}
.bot-p {{ text-align: center; font-size: 14.5px; line-height: 1.65; color: #4c1d95; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第十四週：全案上下游資產整合與 Google Flow 剪輯後製管線架構】</div>
  <div class="box box-top">
    <div class="box-h">【上游多模態資產匯流（第 4 週 ～ 第 13 週累積成果）】</div>
    <div class="grid4">
      <div class="mini"><div class="mini-t">第 4 &amp; 11 週：平面視覺</div><div class="mini-b">Imagen 3 主視覺海報<br>Pomelli 社群跨通路圖卡</div></div>
      <div class="mini"><div class="mini-t">第 10 週：活動網頁</div><div class="mini-b">Gemini Canvas 活動專頁<br>實機截圖與 CTA 終點</div></div>
      <div class="mini hl"><div class="mini-t">第 12 週：動態視覺基底</div><div class="mini-b">6–8 格一致性分鏡定稿<br>assets_motion/ 動態片段</div></div>
      <div class="mini hl"><div class="mini-t">第 13 週：聲音敘事骨架</div><div class="mini-b">Lyria 3 Pro 無版權配樂<br>TTS 旁白與 Ducking 混音</div></div>
    </div>
    <div class="sub-note">▼ 影音動態、聲音軌與平面網頁資產全面匯流，啟動最終壓合與 OMO 實體落地 ▼</div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>進入 Google Flow（Veo 3.1 ＋ Scenebuilder ＋ Mockup）與 Google Vids 終極壓合</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-mid">
    <div class="box-h">【第 14 週核心製作引擎：高階影音擴充、全片剪輯合成與實體情境 Mockup】</div>
    <div class="grid3-mid">
      <div class="track-card tc-veo">
        <div class="tc-t">1. Veo 3.1 高階電影鏡頭擴充</div>
        <ul>
          <li><b>補齊空缺場次</b>：補強高難度運鏡與轉場</li>
          <li><b>Ingredients 續鎖</b>：維持角色服裝與色溫一致</li>
          <li><b>原生環境音軌</b>：強化物理動作真實感</li>
          <li><b>精華裁切 Trim</b>：擷取 3–5 秒最穩片段</li>
        </ul>
      </div>
      <div class="track-card tc-sb">
        <div class="tc-t">2. Scenebuilder 剪輯與音畫壓合</div>
        <ul>
          <li><b>Extend 延長</b>：延續單一鏡頭動作與運鏡</li>
          <li><b>Jump To 銜接</b>：鎖定主角跨場次流暢轉場</li>
          <li><b>三軌壓合</b>：動態畫面 ＋ 13 週配樂旁白</li>
          <li><b>安全區字幕</b>：極簡字卡 ＋ 網頁 CTA 結尾</li>
        </ul>
      </div>
      <div class="track-card tc-mock">
        <div class="tc-t">3. OMO 實體生活情境 Mockup</div>
        <ul>
          <li><b>透視光影融合</b>：貼合真實載體反光與色溫</li>
          <li><b>戶外燈箱載體</b>：公車亭 / 捷運站 / 校園海報牆</li>
          <li><b>手持行動載體</b>：咖啡廳與宿舍手機網頁螢幕</li>
          <li><b>倫理水印品管</b>：SynthID 揭露與真實性複查</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="arrow-block"><div class="arrow-line"></div><div>輸出「30–60 秒完整倡議宣傳片（1080p MP4）」＋「2–3 張高擬真實體情境 Mockup 組圖」</div><div class="arrow-line"></div><div class="arrow-head"></div></div>
  <div class="box box-bot">
    <div class="box-h">【下游承接與期末展演（第 15 週進度總體檢 ➔ 第 16 週 Demo Day）】</div>
    <div class="bot-p">本週完成全案最後一塊多媒體拼圖後，第 15 週不排新進度，專注於 <b>一對一品質診斷、跨平台資產封裝與展演彩排</b>，<br>於第 16 週 Demo Day 完整呈現「議題洞察 ➔ 活動網頁 ➔ 跨通路視覺 ➔ 倡議短片 ➔ 實體落地情境」之全方位整合行銷成果！</div>
  </div>
</div>
</body></html>"""

# 圖 14-2：Scenebuilder（Extend / Jump To）跨鏡剪輯與 9:16 手機安全區構圖規範
HTML_FIG2 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.split {{ display: grid; grid-template-columns: 1.55fr 1fr; gap: 18px; align-items: stretch; }}
.panel {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 18px 20px; display: flex; flex-direction: column; justify-content: space-between; }}
.ph {{ font-size: 16px; font-weight: 700; color: #0f172a; margin-bottom: 12px; padding-left: 10px; border-left: 5px solid #2563eb; }}
.ph.green {{ border-left-color: #059669; }}
.op-card {{ border-radius: 12px; padding: 12px 14px; margin-bottom: 12px; }}
.op-ext {{ background: #eff6ff; border: 1.5px solid #93c5fd; }}
.op-jmp {{ background: #fff7ed; border: 1.5px solid #fdba74; }}
.op-t {{ font-size: 14.5px; font-weight: 700; margin-bottom: 5px; }}
.op-ext .op-t {{ color: #1d4ed8; }}
.op-jmp .op-t {{ color: #c2410c; }}
.op-b {{ font-size: 12.8px; line-height: 1.55; color: #334155; }}
.strip {{ display: grid; grid-template-columns: 1fr 24px 1fr 24px 1fr; align-items: center; gap: 4px; margin-top: 8px; }}
.clip {{ border-radius: 8px; padding: 8px 6px; text-align: center; font-size: 12px; font-weight: 700; color: #ffffff; }}
.c-a {{ background: #2563eb; }}
.c-b {{ background: #0284c7; }}
.c-c {{ background: #d97706; }}
.arr {{ text-align: center; font-size: 16px; font-weight: 900; color: #475569; }}
.cut-rules {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 11px 14px; font-size: 12.8px; line-height: 1.6; color: #334155; margin-top: 4px; }}
.phone-wrap {{ display: flex; gap: 14px; align-items: center; justify-content: center; flex: 1; }}
.phone {{ width: 178px; height: 316px; border: 5px solid #1e293b; border-radius: 24px; background: #e2e8f0; position: relative; overflow: hidden; flex-shrink: 0; }}
.z-top {{ position: absolute; top: 0; left: 0; right: 0; height: 14%; background: rgba(239,68,68,0.22); border-bottom: 1.5px dashed #dc2626; display: flex; align-items: center; justify-content: center; font-size: 10.5px; font-weight: 700; color: #991b1b; }}
.z-right {{ position: absolute; top: 44%; right: 0; width: 22%; height: 34%; background: rgba(239,68,68,0.22); border-left: 1.5px dashed #dc2626; border-top: 1.5px dashed #dc2626; border-bottom: 1.5px dashed #dc2626; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 10px; font-weight: 700; color: #991b1b; padding: 2px; }}
.z-bot {{ position: absolute; bottom: 0; left: 0; right: 0; height: 22%; background: rgba(239,68,68,0.22); border-top: 1.5px dashed #dc2626; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 10.5px; font-weight: 700; color: #991b1b; padding: 0 6px; }}
.z-safe {{ position: absolute; top: 16%; left: 7%; width: 68%; height: 42%; background: rgba(16,185,129,0.18); border: 2px solid #059669; border-radius: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; font-size: 11.5px; font-weight: 700; color: #065f46; padding: 4px; }}
.z-sub {{ position: absolute; top: 61%; left: 7%; width: 68%; height: 14%; background: #1e293b; color: #fde68a; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 700; }}
.legend {{ font-size: 12.5px; line-height: 1.65; color: #334155; }}
.leg-item {{ margin-bottom: 8px; }}
.dot {{ display: inline-block; width: 11px; height: 11px; border-radius: 3px; margin-right: 6px; vertical-align: middle; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【Google Flow Scenebuilder 剪輯銜接邏輯與 9:16 手機安全區字幕規範】</div>
  <div class="split">
    <div class="panel">
      <div>
        <div class="ph">Scenebuilder 雙核心跨鏡工具：Extend vs. Jump To</div>
        <div class="op-card op-ext">
          <div class="op-t">1. Extend（鏡頭延長）—— 單一空間的連續動作延展</div>
          <div class="op-b">以當前片段的<b>最後一格影格（Last Frame）</b>為起點，無縫延伸 4–8 秒物理動作與光影。適合拉長「熱湯冒煙微笑」或「切菜備料」的呼吸節奏。</div>
          <div class="strip">
            <div class="clip c-a">格 5 動態（4s）<br>鍋內熱湯滾沸</div>
            <div class="arr">➜</div>
            <div class="clip c-b">Extend（+4s）<br>鏡頭緩推至微笑</div>
            <div class="arr">➜</div>
            <div class="clip c-a">無縫單鏡（8s）<br>零跳切自然延展</div>
          </div>
        </div>
        <div class="op-card op-jmp">
          <div class="op-t">2. Jump To（跨鏡銜接）—— 鎖定主角跨越場次與時間</div>
          <div class="op-b">保留當前角色外觀與色彩 DNA，直接讓主角<b>切換至全新場景、景別或時間點</b>。適合從「第二幕超商嘆氣」流暢跳接至「第三幕宿舍暖光自煮」。</div>
          <div class="strip">
            <div class="clip c-a">第 2 幕結尾<br>流理台前皺眉</div>
            <div class="arr">⚡</div>
            <div class="clip c-c">Jump To 轉場<br>同主角跨幕變換</div>
            <div class="arr">➜</div>
            <div class="clip c-c">第 3 幕開場<br>暖光微笑端麵</div>
          </div>
        </div>
      </div>
      <div class="cut-rules">
        <b>短影音快剪節奏三守則：</b>① 單一鏡頭以 <b>2.5–4.5 秒</b> 切換最佳，善用 <b>動作剪接（Cut on Action）</b> 消除停滯感；② 讓剪輯點貼齊 <b>Lyria 音樂重拍</b> 與 <b>TTS 停頓氣口</b>；③ 禁止濫用炫目旋轉特效，85% 以上採用乾淨直切（Hard Cut）或 0.5 秒交叉淡化。
      </div>
    </div>
    <div class="panel">
      <div class="ph green">9:16 社群短影音安全區（Safe Zone）</div>
      <div class="phone-wrap">
        <div class="phone">
          <div class="z-top">頂部禁區（狀態列 / 返回鍵）</div>
          <div class="z-safe">核心視覺安全區<br>主角臉部 / 關鍵動作<br>（中央偏上 55%）</div>
          <div class="z-sub">極簡字幕區（≤12字）</div>
          <div class="z-right">右側互動<br>按讚/留言<br>分享按鈕</div>
          <div class="z-bot">底部禁區 22%<br>（帳號名稱 / 貼文文案 / 進度條）</div>
        </div>
        <div class="legend">
          <div class="leg-item"><span class="dot" style="background:#059669;"></span><b>綠框主視覺區：</b>主角五官、食材與數據字卡務必落在此區，確保 100% 無遮擋。</div>
          <div class="leg-item"><span class="dot" style="background:#1e293b;"></span><b>黃金字幕帶：</b>置於畫面下緣往上約 <b>25%–32%</b> 高度，每行不超過 12 字，加上半透明深色底框或細描邊提升對比。</div>
          <div class="leg-item"><span class="dot" style="background:#dc2626;"></span><b>紅框介面禁區：</b>Reels / Shorts 原生 UI 覆蓋區，嚴禁擺放字幕、QR Code 或網頁網址！</div>
        </div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

# 圖 14-3：OMO 實體生活情境 Mockup 合成四原則與三大 Demo Day 落地載體矩陣
HTML_FIG3 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.grid3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 18px; }}
.card {{ background: #ffffff; border-radius: 14px; padding: 16px 16px; display: flex; flex-direction: column; gap: 9px; }}
.m1 {{ border: 2px solid #2563eb; }}
.m2 {{ border: 2px solid #059669; }}
.m3 {{ border: 2px solid #d97706; }}
.ch {{ font-size: 15.5px; font-weight: 700; color: #fff; text-align: center; padding: 8px 10px; border-radius: 9px; }}
.m1 .ch {{ background: #2563eb; }}
.m2 .ch {{ background: #059669; }}
.m3 .ch {{ background: #d97706; }}
.src-tag {{ font-size: 12.2px; font-weight: 700; text-align: center; padding: 5px 8px; border-radius: 6px; background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }}
.cb {{ font-size: 12.8px; line-height: 1.58; color: #334155; }}
.cb b {{ color: #0f172a; }}
.rules {{ background: #ffffff; border: 2px solid #475569; border-radius: 14px; padding: 15px 18px; }}
.rh {{ font-size: 15.5px; font-weight: 700; color: #1e293b; text-align: center; margin-bottom: 12px; }}
.r4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.rb {{ background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 10px 12px; }}
.rb-t {{ font-size: 13.5px; font-weight: 700; color: #1d4ed8; margin-bottom: 4px; }}
.rb-b {{ font-size: 12.2px; line-height: 1.5; color: #475569; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【OMO 虛實整合：三大實體生活情境 Mockup 載體矩陣與擬真合成四原則】</div>
  <div class="grid3">
    <div class="card m1">
      <div class="ch">載體 A：城市戶外廣告燈箱</div>
      <div class="src-tag">匯入資產：第 4 週主視覺海報 / 第 11 週直式素材</div>
      <div class="cb"><b>實體落地場景：</b>大學校門口公車候車亭背光燈箱、捷運地下街立柱看板、商圈騎樓發光看板。</div>
      <div class="cb"><b>Demo Day 說服力：</b>證明小組視覺在遠距離閱讀下依然具備高對比標題辨識度，具備真實大型戶外投放（OOH）潛力。</div>
    </div>
    <div class="card m2">
      <div class="ch">載體 B：手持行動裝置與生活桌面</div>
      <div class="src-tag">匯入資產：第 10 週活動網頁截圖 / 第 11 週 IG 貼文</div>
      <div class="cb"><b>實體落地場景：</b>咖啡廳原木桌面上被大學生單手握持的智慧型手機、宿舍書桌筆電螢幕、超商外帶杯旁的平板畫面。</div>
      <div class="cb"><b>Demo Day 說服力：</b>具體還原第 9 週 Persona 的真實瀏覽情境，讓評審一眼看懂受眾如何「滑到貼文 ➔ 點進網頁 ➔ 完成 CTA」。</div>
    </div>
    <div class="card m3">
      <div class="ch">載體 C：校園場域展板與實體周邊</div>
      <div class="src-tag">匯入資產：第 11 週品牌 DNA 識別 / 活動 QR Code</div>
      <div class="cb"><b>實體落地場景：</b>大學餐廳入口直立易拉展、帆布環保提袋、生鮮超市格外品專區木箱吊牌與桌牌立架。</div>
      <div class="cb"><b>Demo Day 說服力：</b>打通「線下掃碼 ➔ 線上互動」的 OMO 最後一哩路，展現超越純螢幕作業的完整整合行銷企劃高度！</div>
    </div>
  </div>
  <div class="rules">
    <div class="rh">【高擬真 Mockup 合成四道物理品管原則（告別廉價「生硬貼圖感」）】</div>
    <div class="r4">
      <div class="rb">
        <div class="rb-t">1. 透視幾何對齊</div>
        <div class="rb-b">海報與手機螢幕四邊必須嚴格貼合載體消失點與曲面弧度，絕不出現扁平正面硬貼的浮空感。</div>
      </div>
      <div class="rb">
        <div class="rb-t">2. 環境光影與反光</div>
        <div class="rb-b">燈箱玻璃需帶細微街景反光與微弱背光暈，紙本海報與帆布袋需吃進環境陰影與材質紋理。</div>
      </div>
      <div class="rb">
        <div class="rb-t">3. 色彩與色溫融合</div>
        <div class="rb-b">保留第 11 週 Business DNA 主色辨識度，同時讓畫面自然受黃昏暖陽或室內檯燈色溫微幅染色。</div>
      </div>
      <div class="rb">
        <div class="rb-t">4. 文字保真零亂碼</div>
        <div class="rb-b">放大檢視合成後之繁體中文字體、數據與品牌標誌；若有變形扭曲，改以原圖覆貼或 Inpainting 修正。</div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

# 圖 14-4：第三階段 PBL 小組實作：60 分鐘四大任務進度甘特圖
HTML_FIG4 = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.gantt-box {{ background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 14px; padding: 20px 22px; }}
.axis {{ display: grid; grid-template-columns: 310px repeat(4, 1fr); border-bottom: 2px solid #94a3b8; padding-bottom: 10px; margin-bottom: 14px; font-size: 13.5px; font-weight: 700; color: #475569; }}
.axis div:not(:first-child) {{ text-align: center; border-left: 1px dashed #cbd5e1; }}
.row {{ display: grid; grid-template-columns: 310px 1fr; align-items: center; margin-bottom: 16px; }}
.row:last-child {{ margin-bottom: 0; }}
.r-lbl {{ padding-right: 14px; }}
.r-t {{ font-size: 14.5px; font-weight: 700; color: #0f172a; }}
.r-sub {{ font-size: 12.4px; color: #64748b; margin-top: 2px; }}
.track {{ position: relative; height: 40px; background: repeating-linear-gradient(to right, #f8fafc, #f8fafc calc(25% - 1px), #e2e8f0 calc(25% - 1px), #e2e8f0 25%); border-radius: 8px; border: 1px solid #e2e8f0; }}
.bar {{ position: absolute; top: 5px; height: 28px; border-radius: 6px; color: #ffffff; font-size: 12.5px; font-weight: 700; display: flex; align-items: center; justify-content: center; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }}
.b1 {{ left: 0%; width: 25%; background: #2563eb; }}
.b2 {{ left: 25%; width: 33.33%; background: #d97706; }}
.b3 {{ left: 58.33%; width: 25%; background: #059669; }}
.b4 {{ left: 83.33%; width: 16.67%; background: #7c3aed; }}
</style></head><body>
<div class="canvas" id="card">
  <div class="pill-title">【第三階段 PBL 小組實作：60 分鐘影音剪輯壓合與 Mockup 合成甘特圖】</div>
  <div class="gantt-box">
    <div class="axis">
      <div>工作坊階段任務與主要負責角色</div>
      <div>0 – 15 分鐘</div>
      <div>15 – 30 分鐘</div>
      <div>30 – 45 分鐘</div>
      <div>45 – 60 分鐘</div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務一：Veo 3.1 補鏡與 Scenebuilder 粗剪</div><div class="r-sub">影音製作主導（Extend／Jump To 串接 6–8 鏡）</div></div>
      <div class="track"><div class="bar b1">15 min｜補鏡與串接</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務二：全片音畫壓合、安全區字幕與匯出</div><div class="r-sub">影音＋內容協作（合入 13 週音軌＋CTA 結尾）</div></div>
      <div class="track"><div class="bar b2">20 min｜壓合精剪與 1080p 匯出</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務三：OMO 實體生活情境 Mockup 合成</div><div class="r-sub">視覺總監主導（燈箱＋手機網頁＋校園展板 2–3 張）</div></div>
      <div class="track"><div class="bar b3">15 min｜實體 Mockup</div></div>
    </div>
    <div class="row">
      <div class="r-lbl"><div class="r-t">任務四：全片盲審、SynthID 查核與簽章</div><div class="r-sub">PM 主導（手機外放互評＋實作單查核簽章）</div></div>
      <div class="track"><div class="bar b4">10 min｜驗收簽核</div></div>
    </div>
  </div>
</div>
</body></html>"""

FIGS = [
    ("fig14_1", HTML_FIG1, 1200, 960),
    ("fig14_2", HTML_FIG2, 1200, 760),
    ("fig14_3", HTML_FIG3, 1200, 760),
    ("fig14_4", HTML_FIG4, 1200, 560),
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
