import docx
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn


def create_document():
    doc = docx.Document()

    # 頁面邊界設定 (2.032 cm / 0.8 inch 全等邊界)
    section = doc.sections[0]
    section.top_margin = Cm(2.032)
    section.bottom_margin = Cm(2.032)
    section.left_margin = Cm(2.032)
    section.right_margin = Cm(2.032)
    section.page_width = Cm(21.59)
    section.page_height = Cm(27.94)

    # 全域樣式設定
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Microsoft JhengHei'
    normal_style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    normal_style.font.size = Pt(9.5)
    normal_style.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    normal_style.paragraph_format.line_spacing = 1.2
    normal_style.paragraph_format.space_after = Pt(3)

    # 樣式常數定義
    COLOR_PRIMARY = RGBColor(0x1a, 0x56, 0xb8)     # 皇家藍 (標題與章節標題)
    COLOR_MUTED = RGBColor(0x7f, 0x8c, 0x8d)       # 灰字 (頂部引導備註)
    COLOR_BODY = RGBColor(0x55, 0x55, 0x55)        # 說明次要字
    COLOR_REVIEW = RGBColor(0xc0, 0x39, 0x2b)      # 緋紅色 (教師審查欄)

    FILL_HEADER = "F0F4F8"                         # 欄位標籤淺藍灰底色
    BORDER_COLOR = "D0D7DE"                        # 表格細邊框淺灰色

    LABEL_WIDTH_DXA = 2880                         # 5.08 cm
    CONTENT_WIDTH_DXA = 7056                       # 12.446 cm

    def set_cell_format(cell, width_dxa=None, fill_hex=None, v_align="center",
                        pad_top=100, pad_bottom=100, pad_left=130, pad_right=130):
        tcPr = cell._tc.get_or_add_tcPr()

        # 寬度
        if width_dxa is not None:
            tcW = tcPr.find(qn('w:tcW'))
            if tcW is None:
                tcW = OxmlElement('w:tcW')
                tcPr.append(tcW)
            tcW.set(qn('w:type'), 'dxa')
            tcW.set(qn('w:w'), str(width_dxa))

        # 垂直對齊
        vAlign = tcPr.find(qn('w:vAlign'))
        if vAlign is None:
            vAlign = OxmlElement('w:vAlign')
            tcPr.append(vAlign)
        vAlign.set(qn('w:val'), v_align)

        # 內距 padding
        tcMar = tcPr.find(qn('w:tcMar'))
        if tcMar is None:
            tcMar = OxmlElement('w:tcMar')
            tcPr.append(tcMar)
        for side, pad in [('top', pad_top), ('bottom', pad_bottom), ('left', pad_left), ('right', pad_right)]:
            m = tcMar.find(qn(f'w:{side}'))
            if m is None:
                m = OxmlElement(f'w:{side}')
                tcMar.append(m)
            m.set(qn('w:w'), str(pad))
            m.set(qn('w:type'), 'dxa')

        # 邊框
        borders_xml = f'''
        <w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
            <w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_COLOR}"/>
            <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_COLOR}"/>
            <w:left w:val="single" w:sz="4" w:space="0" w:color="{BORDER_COLOR}"/>
            <w:right w:val="single" w:sz="4" w:space="0" w:color="{BORDER_COLOR}"/>
        </w:tcBorders>
        '''
        existing_borders = tcPr.find(qn('w:tcBorders'))
        if existing_borders is not None:
            tcPr.remove(existing_borders)
        tcPr.append(parse_xml(borders_xml))

        # 底色
        if fill_hex:
            shd = tcPr.find(qn('w:shd'))
            if shd is None:
                shd = OxmlElement('w:shd')
                tcPr.append(shd)
            shd.set(qn('w:fill'), fill_hex)

    def set_table_props(table):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = table._tbl.tblPr
        tblW = tblPr.find(qn('w:tblW'))
        if tblW is not None:
            tblW.set(qn('w:type'), 'auto')
            tblW.set(qn('w:w'), '0')
        for row in table.rows:
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml('<w:cantSplit xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>'))

    def add_heading_paragraph(text, color=COLOR_PRIMARY, size_pt=11.5, space_before=10, space_after=3):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Microsoft JhengHei'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
        run.font.size = Pt(size_pt)
        run.font.bold = True
        run.font.color.rgb = color
        return p

    def fill_two_col_table(table, fields, review_last_row=False):
        for i, (label, val) in enumerate(fields):
            c0 = table.cell(i, 0)
            c1 = table.cell(i, 1)
            is_review = review_last_row and (i == len(fields) - 1)
            if is_review:
                set_cell_format(c0, width_dxa=LABEL_WIDTH_DXA, fill_hex="FDEDEC")
                set_cell_format(c1, width_dxa=CONTENT_WIDTH_DXA, fill_hex="FDFEFE")
                p_lbl = c0.paragraphs[0]
                r_lbl = p_lbl.add_run(label)
                r_lbl.font.bold = True
                r_lbl.font.size = Pt(9.5)
                r_lbl.font.color.rgb = COLOR_REVIEW
            else:
                set_cell_format(c0, width_dxa=LABEL_WIDTH_DXA, fill_hex=FILL_HEADER)
                set_cell_format(c1, width_dxa=CONTENT_WIDTH_DXA)
                p_lbl = c0.paragraphs[0]
                r_lbl = p_lbl.add_run(label)
                r_lbl.font.bold = True
                r_lbl.font.size = Pt(9.5)

            p_val = c1.paragraphs[0]
            r_val = p_val.add_run(val)
            r_val.font.size = Pt(9.0)

    # ------------------ 文件頂部抬頭 ------------------
    p0 = doc.add_paragraph()
    p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p0.paragraph_format.space_after = Pt(2)
    r0 = p0.add_run('數位內容設計（Digital Content Design）｜ PBL 專題實作導引（第十三週）')
    r0.font.name = 'Microsoft JhengHei'
    r0._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r0.font.size = Pt(9.0)
    r0.font.color.rgb = COLOR_MUTED

    p1 = doc.add_paragraph()
    p1.paragraph_format.space_after = Pt(4)
    p1.paragraph_format.space_before = Pt(0)
    r1 = p1.add_run('第十三週：SDGs 專題圖像編修動畫與 AI 配樂旁白實作單')
    r1.font.name = 'Microsoft JhengHei'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r1.font.size = Pt(17.0)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(
        '本實作單用於第十三週課堂工作坊（60 分鐘）。各小組以雙軌並進方式，在 Google Flow 與 Google Vids 完成視聽動態化素材備料：\n'
        '1. 針對第 12 週標記瑕疵之分鏡圖，運用 Google Flow Inpainting 局部遮罩與正向置換完成精修（保住 90% 原構圖）；\n'
        '2. 運用單圖轉動畫（Image-to-Video）與首尾影格橋接（Frames to Video）產出 3–4 段物理穩定之動態鏡頭片段；\n'
        '3. 啟用 Google Vids 旗下 Lyria 3 Pro 生成純器樂無版權配樂，並調校具呼吸感與正確讀音之 TTS 情緒旁白（含 Audio Ducking 音量測試）；\n'
        '4. 執行同儕「閉眼聽覺盲測（Eyes-Closed Audio Test）」與第 14 週剪輯秒數交接標註，完成教師查核簽章！'
    )
    r2.font.name = 'Microsoft JhengHei'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = COLOR_BODY

    # ------------------ 模組一：專案基本資訊與雙軌分工設定 ------------------
    add_heading_paragraph('【模組一：專案基本資訊與雙軌視聽製作分工】')

    t1 = doc.add_table(rows=4, cols=2)
    set_table_props(t1)
    fields_t1 = [
        ('小組組別與專案名稱', '組別：第 ______ 組 ｜ 專案名稱：《__________________________________________________》'),
        ('選定之 SDGs 目標', '第 ______ 號核心目標：________________________（中文完整名稱）'),
        ('延續第 12 週之影像規格',
         '• 鎖定短片畫幅比例：□ 9:16（IG Reels / Shorts 導流）　□ 16:9（活動網頁嵌入 / Demo Day）\n'
         '• 本週計畫轉動態之核心分鏡格數：共 ______ 格（建議至少 3–4 段核心動態片段）'),
        ('小組成員雙軌分工',
         '視覺總監（Inpainting 局部修復）：______________ ｜ 多模態影音（Flow 圖轉動畫與運鏡）：__________\n'
         '內容策略師（Lyria 配樂與 TTS 旁白）：__________ ｜ 專案經理（PM / 聽覺盲測與記錄）：__________')
    ]
    fill_two_col_table(t1, fields_t1)

    # ------------------ 模組二：Google Flow Inpainting 局部瑕疵修復紀錄 ------------------
    add_heading_paragraph('【模組二：Google Flow Inpainting 局部遮罩修復紀錄（軌道 A－精修階段）】')

    t2 = doc.add_table(rows=3, cols=2)
    set_table_props(t2)
    fields_t2 = [
        ('待修復分鏡目標與原始瑕疵',
         '• 修復目標格號：第 ______ 格（檔名：________________________________________________）\n'
         '• 原始畫面局部缺陷描述（如多餘手指、背景雜物、道具破損或預留字卡區干擾）：\n'
         '  __________________________________________________________________________________'),
        ('局部遮罩範圍與正向置換詞',
         '• 遮罩繪製檢核：□ 已塗抹瑕疵區域並向外保留約 10% 周邊陰影緩衝區\n'
         '• 正向環境置換描述詞（不含「不要」等否定命令）：\n'
         '  「________________________________________________________________________________」'),
        ('一致性保留比對與歸檔',
         '• □ 已比對修復前後截圖，確認主角五官、服裝與 Business DNA 色調 100% 未跑版\n'
         '• 修復定稿檔名：assets_storyboard/shot_____inpainted.png（□ 已保留修復前對照截圖）')
    ]
    fill_two_col_table(t2, fields_t2)

    # ------------------ 模組三：靜態轉動畫與 Frames to Video 動態片段清點 ------------------
    add_heading_paragraph('【模組三：Google Flow 靜態轉動畫與首尾影格橋接清點（assets_motion/ 目錄）】')

    t3 = doc.add_table(rows=3, cols=2)
    set_table_props(t3)
    fields_t3 = [
        ('模式 A：單圖轉動畫片段\n（Image-to-Video）',
         '• 產出片段數與對應格號：共 ______ 段（對應第 ____________ 格）\n'
         '• 使用之單一運鏡關鍵詞（如 Slow Push-in / Gentle Pan / Subtle Breathing）：\n'
         '  __________________________________________________________________________________'),
        ('模式 B：首尾影格橋接片段\n（Frames to Video）',
         '• 橋接起點與終點：Start Frame（第 ____ 格）➔ End Frame（第 ____ 格）\n'
         '• 動作橋接描述詞與轉場表現評估：\n'
         '  __________________________________________________________________________________'),
        ('物理穩定審查與\n第 14 週精華裁剪區間標註',
         '• 物理穩定檢核：□ 無五官融化、手部閃爍或多餘肢體穿幫\n'
         '• 擷取之精華穩定秒數紀錄（供第 14 週 Scenebuilder 剪輯直接採用）：\n'
         '  - 片段 1（clip_01）：取 ____ s ～ ____ s ｜ 片段 2（clip_02）：取 ____ s ～ ____ s\n'
         '  - 片段 3（clip_03）：取 ____ s ～ ____ s ｜ 片段 4（clip_04）：取 ____ s ～ ____ s')
    ]
    fill_two_col_table(t3, fields_t3)

    # ------------------ 模組四：Google Vids（Lyria 3 Pro ＋ TTS）配樂與旁白調校 ------------------
    add_heading_paragraph('【模組四：Google Vids（Lyria 3 Pro 原創配樂 ＋ TTS 情緒旁白）調校紀錄（軌道 B）】')

    t4 = doc.add_table(rows=4, cols=2)
    set_table_props(t4)
    fields_t4 = [
        ('Lyria 3 Pro 原創配樂提示\n（無版權純器樂設計）',
         '• 曲風與主奏樂器組合：____________________________________________________________\n'
         '• 節奏 BPM 與三幕情緒轉折（懸念 ➔ 推進 ➔ 溫暖希望）：_______________________________\n'
         '• 提示詞合規確認：□ 已明確指定 Pure instrumental, no vocals（絕無背景唱詞干擾人聲）'),
        ('TTS 旁白瘦身與呼吸標記\n（Voiceover Script）',
         '• 旁白總字數與預估唸讀秒數：約 ______ 字 ／ 約 ______ 秒（□ 已預留 15–20% 停頓空間）\n'
         '• 聲線選擇與停頓調校：□ 貼合 Persona 語氣　□ 已加入 [pause] 標記與口語化數字寫法\n'
         '• 選用 AI 數位人（選配）：□ 無使用　□ 已啟用，且已鎖定與旁白相同之一致聲線'),
        ('Audio Ducking 混音比例\n與環境音效點綴',
         '• 閃避混音音量設定：旁白主軌 `100%` ｜ Lyria 配樂襯底音量設定為 ______ %（建議 `15%–25%`）\n'
         '• 點綴之關鍵環境動作音效（SFX，至多 1–3 處）：______________________________________'),
        ('Google Vids 音軌專案保存',
         '• □ 已於 Google Vids 儲存含「配樂＋旁白＋SFX」之試聽時間軸專案，準備銜接第 14 週合成')
    ]
    fill_two_col_table(t4, fields_t4)

    # ------------------ 模組五：同儕「閉眼聽覺盲測」與教師審查簽章 ------------------
    add_heading_paragraph('【模組五：同儕「閉眼聽覺盲測（Eyes-Closed Audio Test）」與教師審查簽章】')

    t5 = doc.add_table(rows=3, cols=2)
    set_table_props(t5)
    fields_t5 = [
        ('同儕「閉眼聽覺盲測」互評\n（受測對手組：第 _____ 組）',
         '【請鄰組受測者閉上雙眼、完全不看畫面，完整聆聽配樂與 TTS 旁白試播音軌後真實作答】：\n'
         '1. 人聲清晰度與閃避混音：背景音樂是否蓋過旁白？ □ 非常清晰　□ 略為吵雜需再降配樂\n'
         '2. 語氣溫度與呼吸節奏：旁白聽起來是否自然有感染力？ □ 真誠流暢　□ 略顯急促或機械感\n'
         '3. 情緒弧線感知：能否僅憑聲音聽出「懸念／衝突 ➔ 溫暖希望 CTA」？ □ 可以　□ 不明顯\n'
         '   受測者真實建議：「________________________________________________________________」'),
        ('第 6–7 週法規倫理與微調項',
         '• □ 確認配樂為 Lyria 100% 原創免版權音樂；TTS 唸出之數據與第 5 週真實文獻完全一致\n'
         '• 依據同儕閉眼盲測回饋，課後預計微調之音訊或動態片段項目：\n'
         '  __________________________________________________________________________________'),
        ('課堂即時諮詢與\n審查回饋欄\n（授課教師／助教專用）',
         '【創意內容製作（編修、動畫、配樂與旁白）審查判定】：\n'
         '□ 審核通過（Inpainting 無痕修復、動態鏡頭物理穩定、Lyria 純器樂無版權且 TTS 具呼吸感）\n'
         '□ 建議微調（部分動態後段略顯閃爍需裁剪秒數，或配樂音量過大蓋過人聲，請調降 Ducking）\n'
         '□ 需重新產出（動態片段嚴重穿幫、或配樂夾帶唱詞干擾旁白、缺乏 TTS 停頓留白，需重製）\n\n'
         '教師／助教指導意見：\n'
         '__________________________________________________________________________________\n\n'
         '查核簽章：______________________ ｜ 審核日期：2026 年 12 月 09 日')
    ]
    fill_two_col_table(t5, fields_t5, review_last_row=True)

    output_path = 'SDGs_專題圖像編修動畫與AI配樂旁白實作單.docx'
    doc.save(output_path)
    print(f"Successfully generated week 13 worksheet: {output_path}")


if __name__ == '__main__':
    create_document()
