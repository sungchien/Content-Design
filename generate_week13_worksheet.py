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
    r1 = p1.add_run('第十三週：SDGs 專題 Google Vids AI 配樂與情緒旁白實作單')
    r1.font.name = 'Microsoft JhengHei'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r1.font.size = Pt(17.0)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(
        '本實作單用於第十三週課堂工作坊（60 分鐘）。各小組專注於 Google Vids 聲音敘事引擎，將第 12 週產出的動態鏡頭與旁白草稿升級為具感染力的聽覺骨架：\n'
        '1. 將旁白稿瘦身至 120 字以內（預留 15–20% 停頓呼吸空間），於 Google Vids Voiceover 調校語速與 [pause] 標記（可選配一致聲線的 AI Avatars 數位人）；\n'
        '2. 啟用 Lyria 3 Pro 撰寫涵蓋曲風、樂器、BPM 與情緒轉折的提示詞，生成 100% 原創免版權的純器樂 BGM（Pure instrumental, no vocals）；\n'
        '3. 完成黃金三層混音（TTS 旁白 ＋ Lyria 配樂 ＋ 1–2 處 SFX），設定 Audio Ducking 將配樂壓低至 15%–25% 確保人聲清晰穿透；\n'
        '4. 執行同儕「閉眼聽覺盲測（Eyes-Closed Audio Test）」與第 14 週對位秒數註記，完成教師查核簽章！'
    )
    r2.font.name = 'Microsoft JhengHei'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = COLOR_BODY

    # ------------------ 模組一：專案基本資訊與 Google Vids 音訊製作分工 ------------------
    add_heading_paragraph('【模組一：專案基本資訊與 Google Vids 音訊製作分工】')

    t1 = doc.add_table(rows=4, cols=2)
    set_table_props(t1)
    fields_t1 = [
        ('小組組別與專案名稱', '組別：第 ______ 組 ｜ 專案名稱：《__________________________________________________》'),
        ('選定之 SDGs 目標', '第 ______ 號核心目標：________________________（中文完整名稱）'),
        ('第 12 週視覺素材匯入規格',
         '• 畫幅比例：□ 9:16（IG Reels / Shorts 導流）　□ 16:9（活動網頁嵌入 / Demo Day）\n'
         '• 預計影片總長：______ 秒 ｜ 已匯入 Google Vids 時間軸之第 12 週動態片段：共 ______ 段'),
        ('小組成員聲音敘事分工',
         '內容策略師（旁白瘦身與 TTS 調校）：______________ ｜ 影音製作（Lyria 3 Pro 原創配樂）：__________\n'
         '視覺總監（AI Avatars／音畫對位）：______________ ｜ 專案經理（PM / 閉眼盲測與記錄）：__________')
    ]
    fill_two_col_table(t1, fields_t1)

    # ------------------ 模組二：Lyria 3 Pro 三幕式原創配樂設計 ------------------
    add_heading_paragraph('【模組二：Google Vids Lyria 3 Pro 三幕式無版權原創配樂設計】')

    t2 = doc.add_table(rows=3, cols=2)
    set_table_props(t2)
    fields_t2 = [
        ('音樂段落 A（第 1–2 幕）\n懸念鉤子與衝突推進期',
         '• 對應時間區間：____ s ～ ____ s ｜ 主奏樂器與曲風：____________________________________\n'
         '• 節奏 BPM 與情緒基調（如 98 BPM / 低調懸念）：_______________________________________\n'
         '• 完整提示詞重點（確認含 Pure instrumental, no vocals 與 room for voiceover）：\n'
         '  「________________________________________________________________________________」'),
        ('音樂段落 B（第 3 幕）\n解方翻轉與希望行動期',
         '• 對應時間區間：____ s ～ ____ s ｜ 主奏樂器與曲風：____________________________________\n'
         '• 節奏 BPM 與轉折銜接方式（如 118 BPM / 1 秒 Crossfade）：____________________________\n'
         '• 完整提示詞重點（確認含 Pure instrumental, no vocals 與 smooth clean ending）：\n'
         '  「________________________________________________________________________________」'),
        ('第 6 週智財合規與\n人聲頻段干擾檢核',
         '• □ 確認配樂為 Lyria 3 Pro 100% 原創生成，無使用未授權商業流行音樂\n'
         '• □ 試聽全段音樂完全無背景英文唱詞或模糊人聲哼唱，不會與中文旁白搶拍打架')
    ]
    fill_two_col_table(t2, fields_t2)

    # ------------------ 模組三：TTS 情緒旁白與 AI Avatars 數位人設定 ------------------
    add_heading_paragraph('【模組三：Google Vids TTS 情緒旁白與 AI Avatars 數位人設定】')

    t3 = doc.add_table(rows=3, cols=2)
    set_table_props(t3)
    fields_t3 = [
        ('旁白瘦身與呼吸留白控制\n（Voiceover Script）',
         '• 刪除看圖說故事贅字後之總字數：約 ______ 字（建議 120 字以內）｜ 預估口播時長：約 ______ 秒\n'
         '• □ 已於鉤子與重點數據前後保留 15%–20% 停頓呼吸空間（0.3s–0.8s 氣口）'),
        ('語調聲線與韻律標記調校\n（Pronunciation & Pauses）',
         '• 選定聲線人格（對齊第 9 週 Persona 與第 11 週 Business DNA 語氣）：_______________________\n'
         '• 語速微調設定：______ x（建議 0.95x ～ 1.05x）｜ □ 已加入 [pause] 標記與口語化數字改寫'),
        ('AI Avatars 數位人選配\n（若適用）',
         '• 使用方式：□ 本片採純畫面＋旁白，未使用數位人　□ 於結尾 ____ 秒啟用 AI Avatar 主播\n'
         '• 一致性檢核：□ 若啟用數位人，已確認其語音角色與前段 TTS 旁白維持同一組聲線特徵')
    ]
    fill_two_col_table(t3, fields_t3)

    # ------------------ 模組四：Google Vids 黃金三層混音與 Audio Ducking 調校 ------------------
    add_heading_paragraph('【模組四：Google Vids 黃金三層混音、SFX 點綴與 Audio Ducking 調校】')

    t4 = doc.add_table(rows=3, cols=2)
    set_table_props(t4)
    fields_t4 = [
        ('Audio Ducking 閃避混音比例',
         '• 音軌音量設定：TTS 旁白主軌 `100%` ｜ Lyria 配樂襯底音量設定為 ______ %（建議 `15%–25%`）\n'
         '• □ 已試聽確認旁白發言時配樂自動／手動降壓，呼吸留白與結尾 CTA 時配樂適度抬升'),
        ('環境與動作音效（SFX）點綴',
         '• 精準點綴之關鍵 SFX 項目與秒數位置（建議至多 1–3 處，切忌過密吵雜）：\n'
         '  __________________________________________________________________________________'),
        ('Google Vids 專案保存與\n第 14 週對位備註',
         '• □ 已於 Google Vids 儲存含「配樂＋旁白＋SFX」之時間軸專案，並記錄第 14 週壓合剪輯參考秒數：\n'
         '  __________________________________________________________________________________')
    ]
    fill_two_col_table(t4, fields_t4)

    # ------------------ 模組五：同儕「閉眼聽覺盲測」與教師審查簽章 ------------------
    add_heading_paragraph('【模組五：同儕「閉眼聽覺盲測（Eyes-Closed Audio Test）」與教師審查簽章】')

    t5 = doc.add_table(rows=3, cols=2)
    set_table_props(t5)
    fields_t5 = [
        ('同儕「閉眼聽覺盲測」互評\n（受測對手組：第 _____ 組）',
         '【請鄰組受測者閉上雙眼、完全不看畫面，完整聆聽 Google Vids 混音試播音軌後真實作答】：\n'
         '1. 人聲清晰度與閃避混音：背景音樂是否蓋過旁白？ □ 非常清晰　□ 略為吵雜需再降配樂\n'
         '2. 語氣溫度與呼吸節奏：旁白聽起來是否自然有感染力？ □ 真誠流暢　□ 略顯急促或機械感\n'
         '3. 情緒弧線感知：能否僅憑聲音聽出「懸念／衝突 ➔ 溫暖希望 CTA」？ □ 可以　□ 不明顯\n'
         '   受測者真實建議：「________________________________________________________________」'),
        ('第 6–7 週法規倫理與微調項',
         '• □ 確認配樂為 Lyria 100% 原創免版權音樂；TTS 唸出之數據與第 5 週真實文獻完全一致\n'
         '• 依據同儕閉眼盲測回饋，課後預計微調之音訊、停頓或混音比例項目：\n'
         '  __________________________________________________________________________________'),
        ('課堂即時諮詢與\n審查回饋欄\n（授課教師／助教專用）',
         '【Google Vids 配樂、旁白與聲音敘事審查判定】：\n'
         '□ 審核通過（Lyria 純器樂無版權且貼合三幕情緒、TTS 具呼吸感與正確讀音、Ducking 平衡清晰）\n'
         '□ 建議微調（配樂音量略高蓋過人聲需調降 Ducking，或旁白語速偏快需補充 [pause] 留白）\n'
         '□ 需重新產出（配樂夾帶唱詞干擾人聲、或旁白過長無呼吸空間且未完成盲測，需重新調整）\n\n'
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
