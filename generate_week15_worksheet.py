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
    r0 = p0.add_run('數位內容設計（Digital Content Design）｜ PBL 專題實作導引（第十五週）')
    r0.font.name = 'Microsoft JhengHei'
    r0._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r0.font.size = Pt(9.0)
    r0.font.color.rgb = COLOR_MUTED

    p1 = doc.add_paragraph()
    p1.paragraph_format.space_after = Pt(4)
    p1.paragraph_format.space_before = Pt(0)
    r1 = p1.add_run('第十五週：SDGs 專題全案進度總檢核與 Demo Day 排練打磨單')
    r1.font.name = 'Microsoft JhengHei'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r1.font.size = Pt(17.0)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(
        '本實作單用於第十五週「期末專題進度檢查與作品打磨」工作坊（60 分鐘）。本週不排新進度，聚焦於全案品質保證與上台前總彩排：\n'
        '1. 於 Google Drive 建立 01~05 標準化期末總交付包，完成無痕瀏覽器權限測試與四維度跨平台一致性總體檢；\n'
        '2. 完成 8–10 頁 Google Slides 五分鐘提案簡報、Gemini 講稿瘦身（850–950 字）與 Plan A / B / C 三層防災備援；\n'
        '3. 接受教師一對一深度診斷門診，同步修補第 14 週盲審與門診揪出的 P0 細節缺口並鎖定最終版本（Freeze v1.0）；\n'
        '4. 執行跨組 5 分鐘模擬計時彩排與即興 Q&A 預演，取得教師總體檢簽章核可，正式迎戰第 16 週 Demo Day！'
    )
    r2.font.name = 'Microsoft JhengHei'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = COLOR_BODY

    # ------------------ 模組一：專案基本資訊與 Google Drive 標準封存 ------------------
    add_heading_paragraph('【模組一：專案基本資訊與 Google Workspace 標準化封存檢核】')

    t1 = doc.add_table(rows=4, cols=2)
    set_table_props(t1)
    fields_t1 = [
        ('小組組別與專案名稱', '組別：第 ______ 組 ｜ 專案名稱：《__________________________________________________》'),
        ('選定之 SDGs 目標', '第 ______ 號核心目標：________________________（中文完整名稱）'),
        ('Google Drive 總交付包\n標準架構與權限實測',
         '• 標準目錄檢核：□ 01_企劃與洞察　□ 02_活動網頁　□ 03_品牌視覺　□ 04_影音成品　□ 05_Demo簡報\n'
         '• 權限與導覽確認：□ 已附 00_專案資產總導覽_README　□ 已通過「無痕瀏覽器」實測零 403 阻擋'),
        ('Demo Day 5 分鐘\n舞台接棒分工',
         '① 痛點數據（0:00–0:45）：____________ ｜ ② 品牌視覺（0:45–1:30）：____________\n'
         '③ 網頁 Live Demo（1:30–2:30）：______ ｜ ④ 短片與拆解（2:30–3:50）：________ ｜ ⑤ 總結（3:50–5:00）：________')
    ]
    fill_two_col_table(t1, fields_t1)

    # ------------------ 模組二：跨平台一致性四維度總體檢 ------------------
    add_heading_paragraph('【模組二：跨平台品牌一致性（Cross-Channel Consistency）四維度總體檢】')

    t2 = doc.add_table(rows=4, cols=2)
    set_table_props(t2)
    fields_t2 = [
        ('1. 語意與數據一致性',
         '• □ 企劃書、活動網頁、Pomelli 圖卡、1080p 短片字幕與簡報之「專案名稱與 Slogan」100% 統一\n'
         '• □ 所有載體引用之統計數字均與第 5 週 NotebookLM 權威文獻報告一致，無前後矛盾或幻覺'),
        ('2. 視覺 DNA 與\n主角連貫一致性',
         '• □ 活動網頁、社群圖卡、短片字卡與 Google Slides 均嚴守第 11 週提煉之 Business DNA 色票字型\n'
         '• □ 第 14 週 1080p 宣傳短片主角外型、服裝色調與鏡頭光影流暢，無明顯穿幫或跳接'),
        ('3. 導流閉環與\nCTA 連貫性',
         '• □ IG/FB 圖卡與短片片尾 12 字內行動呼籲（CTA），與第 10 週活動網頁首屏主按鈕文字完全呼應\n'
         '• □ 簡報尾頁已置入實測可用手機掃描之活動網頁 QR Code，線上轉換動線零斷鏈'),
        ('4. 最終法規倫理與\nAI 協作誠實揭露',
         '• □ 保留 Google Flow / Veo 3.1 / Lyria 3 Pro 原生 SynthID 不可見數位浮水印\n'
         '• □ 已於宣傳短片片尾、活動網頁頁尾與簡報尾頁明確標註 AI 協作揭露，且全案零版權／肖像爭議')
    ]
    fill_two_col_table(t2, fields_t2)

    # ------------------ 模組三：一對一深度診斷與最後打磨清單 ------------------
    add_heading_paragraph('【模組三：教師一對一深度診斷與雙軌平行打磨清單（P0 缺口急救）】')

    t3 = doc.add_table(rows=2, cols=2)
    set_table_props(t3)
    fields_t3 = [
        ('最優先修補項目\n（整合 W14 盲審與\nW15 教師門診建議）',
         '1. ________________________________________________（負責人：__________ ｜ □ 已完成修補）\n'
         '2. ________________________________________________（負責人：__________ ｜ □ 已完成修補）\n'
         '3. ________________________________________________（負責人：__________ ｜ □ 已完成修補）'),
        ('版本鎖定宣告\n（Freeze v1.0）',
         '• □ 已完成上述所有 P0 細節微調並重新上傳更新 Google Drive 交付包與隨身碟備份\n'
         '• □ 全組同意於 Demo Day 前 24 小時鎖定最終版本（Freeze v1.0），不於發表前夜冒險大改')
    ]
    fill_two_col_table(t3, fields_t3)

    # ------------------ 模組四：Demo Day 提案簡報與三層防災備援 ------------------
    add_heading_paragraph('【模組四：Demo Day Google Slides 定稿與 Live Demo 三層防災備援（Plan A / B / C）】')

    t4 = doc.add_table(rows=2, cols=2)
    set_table_props(t4)
    fields_t4 = [
        ('Google Slides 簡報與\nGemini 講稿收斂',
         '• 簡報總頁數：______ 頁（建議精簡於 8–10 頁，每頁文字 ≤30 字）｜ 講稿總字數：約 ______ 字\n'
         '• □ 已運用 Gemini 模擬魔鬼評審完成「落地可行性、AI 倫理著作權、導流成效」3 題 Q&A 防禦預演'),
        ('Live Demo 三層防線\n（Murphy\'s Law 備援）',
         '• □ Plan A（線上即時）：已規劃提早 10 分鐘測試教室 Wi-Fi、預載網頁分頁與喇叭音量\n'
         '• □ Plan B（本機離線）：已備妥兩支實體隨身碟（含 1080p MP4、離線 HTML 網頁資料夾與 PDF 簡報）\n'
         '• □ Plan C（預錄影帶）：已錄製 30 秒網頁互動操作螢幕錄影並嵌入簡報備用頁')
    ]
    fill_two_col_table(t4, fields_t4)

    # ------------------ 模組五：跨組 5 分鐘計時模擬彩排與教師總體檢簽核 ------------------
    add_heading_paragraph('【模組五：跨組 5 分鐘模擬計時彩排（Timed Dress Rehearsal）與上台通行簽核】')

    t5 = doc.add_table(rows=2, cols=2)
    set_table_props(t5)
    fields_t5 = [
        ('跨組 5 分鐘計時彩排\n（互評計時組：第 ____ 組）',
         '【請配對組按下 5 分鐘碼表，全程實測接棒、點擊網頁與播放短片後誠實紀錄】：\n'
         '• 實測總耗時：_____ 分 _____ 秒（標準區間：4:30 – 5:00 ｜ □ 精準達標　□ 超時需刪減講稿）\n'
         '• 切換流暢度與音量：□ 網頁／短片切換流暢、聲音清晰　□ 切換耗時過久或口語過快需調整\n'
         '• 互評組拋出之即興尖銳提問與本組改進備忘：\n'
         '  「_______________________________________________________________________________」'),
        ('課堂總體檢與\n上台通行審查欄\n（授課教師／助教專用）',
         '【第 16 週 Demo Day 上台通行資格審查判定】：\n'
         '□ 核可通行（Drive 封存與無痕權限過關、四維度一致性與倫理揭露完整、5 分鐘彩排與備援齊備）\n'
         '□ 條件通行（請於本週課後 48 小時內補齊門診指定修補項並更新雲端檔案後即自動鎖定版本）\n'
         '□ 需加強輔導（跨平台資產仍有明顯缺漏、尚未完成簡報定稿或嚴重超時，須約談補檢）\n\n'
         '教師／助教總體檢意見：\n'
         '__________________________________________________________________________________\n\n'
         '查核簽章：______________________ ｜ 審核日期：2026 年 12 月 23 日')
    ]
    fill_two_col_table(t5, fields_t5, review_last_row=True)

    output_path = 'SDGs_專題全案進度總檢核與Demo_Day排練打磨單.docx'
    doc.save(output_path)
    print(f"Successfully generated week 15 worksheet: {output_path}")


if __name__ == '__main__':
    create_document()
