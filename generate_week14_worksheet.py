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
    r0 = p0.add_run('數位內容設計（Digital Content Design）｜ PBL 專題實作導引（第十四週）')
    r0.font.name = 'Microsoft JhengHei'
    r0._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r0.font.size = Pt(9.0)
    r0.font.color.rgb = COLOR_MUTED

    p1 = doc.add_paragraph()
    p1.paragraph_format.space_after = Pt(4)
    p1.paragraph_format.space_before = Pt(0)
    r1 = p1.add_run('第十四週：SDGs 專題影片剪輯後製與生活情境 Mockup 實作單')
    r1.font.name = 'Microsoft JhengHei'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r1.font.size = Pt(17.0)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(
        '本實作單用於第十四週課堂工作坊（60 分鐘）。各小組整合第 4–13 週累積之視覺、網頁與聲音資產，完成全案兩大壓軸交付物：\n'
        '1. 於 Google Flow 運用 Veo 3.1 補齊關鍵動態鏡頭，並透過 Scenebuilder（Extend / Jump To）完成 6–8 鏡視覺粗剪與裁切（2.5–4.5 秒精華）；\n'
        '2. 匯入第 13 週 Google Vids 配樂與 TTS 旁白軌進行對拍壓合，加上 9:16／16:9 安全區極簡字幕與第 10 週網頁 CTA 定格，匯出 1080p MP4；\n'
        '3. 產出至少 2–3 張 OMO 高擬真實體生活情境 Mockup 組圖（公車亭燈箱、咖啡廳手持手機網頁、校園展板），把關四道物理品管原則；\n'
        '4. 執行同儕「手機外放全片盲審」、第 6–7 週 SynthID 倫理複查並記錄第 15 週打磨清單，完成教師現場查核簽章！'
    )
    r2.font.name = 'Microsoft JhengHei'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = COLOR_BODY

    # ------------------ 模組一：專案基本資訊與後製分工 ------------------
    add_heading_paragraph('【模組一：專案基本資訊與終極後製雙線分工】')

    t1 = doc.add_table(rows=4, cols=2)
    set_table_props(t1)
    fields_t1 = [
        ('小組組別與專案名稱', '組別：第 ______ 組 ｜ 專案名稱：《__________________________________________________》'),
        ('選定之 SDGs 目標', '第 ______ 號核心目標：________________________（中文完整名稱）'),
        ('宣傳短片匯出規格',
         '• 畫幅比例：□ 9:16（IG Reels / Shorts 導流）　□ 16:9（活動網頁嵌入 / Demo Day）\n'
         '• 成片總長：______ 秒（建議 30–60 秒）｜ 輸出規格：□ 1080p (Full HD) / 30fps / MP4'),
        ('雙線並行角色分工',
         '影音製作（Veo 3.1 補鏡與 Scenebuilder 壓合）：____________ ｜ 內容策略（安全區字幕與 CTA）：__________\n'
         '視覺總監（OMO 實體 Mockup 組圖合成）：__________________ ｜ 專案經理（PM / 盲審與倫理檢核）：________')
    ]
    fill_two_col_table(t1, fields_t1)

    # ------------------ 模組二：Veo 3.1 補鏡與 Scenebuilder 剪輯壓合 ------------------
    add_heading_paragraph('【模組二：Veo 3.1 高階補鏡、Scenebuilder 銜接與音畫壓合記錄】')

    t2 = doc.add_table(rows=3, cols=2)
    set_table_props(t2)
    fields_t2 = [
        ('Veo 3.1 補鏡與\nIngredients 主體續鎖',
         '• 本週新補動態鏡頭數：______ 段 ｜ 匯入第 12 週動態鏡頭數：______ 段（全片共 ______ 鏡）\n'
         '• □ 補鏡時皆已綁定既有主角／道具 Ingredients，無跨鏡換臉或服裝色票漂移\n'
         '• □ 已果斷裁切（Trim）掉起手遲疑與尾端輕微變形影格，單鏡控制在 2.5–4.5 秒精華'),
        ('Scenebuilder 跨鏡銜接\n（Extend / Jump To）',
         '• Extend（鏡頭延長）應用場次與目的：________________________________________________\n'
         '• Jump To（跨鏡銜接）應用場次與目的：_______________________________________________\n'
         '• □ 全片 85% 以上採用乾淨直切（Hard Cut）與動作剪接，未濫用花俏旋轉特效'),
        ('音畫對拍壓合與\n手機安全區字幕檢核',
         '• □ 已完整匯入第 13 週 Lyria 原創配樂、TTS 旁白與 SFX，畫面切點對齊音樂重拍與氣口\n'
         '• □ 每行字幕 ≤12 字且落於黃金字幕帶（避開底部 22% 與右側互動按鈕禁區），具高對比底框\n'
         '• □ 片尾預留 2.5–3 秒乾淨定格，完整呈現專案名稱與第 10 週活動專頁行動呼籲（CTA）')
    ]
    fill_two_col_table(t2, fields_t2)

    # ------------------ 模組三：OMO 實體生活情境 Mockup 合成組圖 ------------------
    add_heading_paragraph('【模組三：OMO 實體生活情境 Mockup 組圖合成與物理品管】')

    t3 = doc.add_table(rows=4, cols=2)
    set_table_props(t3)
    fields_t3 = [
        ('載體 A（必選）：\n戶外／場域燈箱與海報',
         '• 匯入上游資產：□ 第 4 週主視覺海報　□ 第 11 週 Pomelli 直式視覺\n'
         '• 實體落地場域描述（例：校門口黃昏公車候車亭燈箱／捷運站看板）：\n'
         '  __________________________________________________________________________________'),
        ('載體 B（必選）：\n手持行動裝置與生活桌面',
         '• 匯入上游資產：□ 第 10 週活動網頁實機截圖　□ 第 11 週 IG 社群貼文\n'
         '• 實體落地場域描述（例：校園咖啡廳原木桌上手持手機／宿舍書桌筆電）：\n'
         '  __________________________________________________________________________________'),
        ('載體 C（選配加分）：\n校園展板或 OMO 實體周邊',
         '• 規劃載體與場域（例：學生餐廳入口直立易拉展／環保帆布提袋／超市格外品桌牌）：\n'
         '  __________________________________________________________________________________'),
        ('四道物理擬真品管檢核\n（放大至 100% 檢查）',
         '• □ 透視幾何對齊（海報與螢幕四邊緊密貼合載體透視消失點，無浮空硬貼感）\n'
         '• □ 環境光影與反光（具備真實燈箱玻璃反光、霧面紙張／布紋材質與陰影融合）\n'
         '• □ 色彩色溫融合（維持第 11 週 Business DNA 識別度且自然融入環境光源）\n'
         '• □ 繁體中文字零亂碼（標題、數據與按鈕清晰可讀；若有微糊已採混合工作流精修）')
    ]
    fill_two_col_table(t3, fields_t3)

    # ------------------ 模組四：第 6–7 週法規倫理與 SynthID 發行前終極防線 ------------------
    add_heading_paragraph('【模組四：發行前終極防線——第 6–7 週智財倫理與 SynthID 數位浮水印複查】')

    t4 = doc.add_table(rows=2, cols=2)
    set_table_props(t4)
    fields_t4 = [
        ('SynthID 浮水印保留與\nAI 協作誠實揭露',
         '• □ 保留 Google Flow / Veo 3.1 / Lyria 3 Pro 原生嵌入之 SynthID 不可見數位浮水印\n'
         '• □ 已於影片片尾角落或 Demo Day 簡報處明確標示「本片影音與情境示意由 Google AI 協作生成」'),
        ('數據零幻覺、版權淨空與\n肖像權合規複查',
         '• □ 影片字幕、旁白與 Mockup 呈現之所有統計數據與第 5 週 NotebookLM 來源報告 100% 一致\n'
         '• □ 全片無未授權流行音樂、無侵權商用字型，且 Mockup 路人無未授權之真實清晰人臉或第三方商標')
    ]
    fill_two_col_table(t4, fields_t4)

    # ------------------ 模組五：同儕「手機外放全片盲審」與教師審查簽章 ------------------
    add_heading_paragraph('【模組五：同儕「手機外放全片盲審（Mobile-First Screening）」與教師審查簽章】')

    t5 = doc.add_table(rows=3, cols=2)
    set_table_props(t5)
    fields_t5 = [
        ('同儕「手機外放全片盲審」\n（受測對手組：第 _____ 組）',
         '【請鄰組代表以手機外放直接觀看 1080p MP4 成品與 Mockup 組圖（不聽口頭解說）後真實作答】：\n'
         '1. 視聽節奏與一致性：全片切換是否流暢、主角無漂移？ □ 流暢自然　□ 部分鏡頭略拖沓／跳躍\n'
         '2. 安全區字幕與外放聲音：字幕無遮擋且人聲清晰嗎？ □ 非常清晰　□ 字幕偏小／配樂略搶戲\n'
         '3. 實體 Mockup 擬真度：燈箱與手機圖具真實商拍感嗎？ □ 高度擬真　□ 略帶貼圖感或文字待修\n'
         '4. 行動轉換意願（CTA）：看完願意點擊連結了解倡議嗎？ □ 願意參與　□ 動機仍需強化\n'
         '   受測者真實建議：「________________________________________________________________」'),
        ('第 15 週一對一打磨清單\n（Demo Day 拋光待辦）',
         '• 依據同儕手機盲審回饋，下週（第 15 週）預計優先微調之鏡頭、混音、字幕或 Mockup 項目：\n'
         '  1. ________________________________________________________________________________\n'
         '  2. ________________________________________________________________________________'),
        ('課堂即時諮詢與\n審查回饋欄\n（授課教師／助教專用）',
         '【影片剪輯合成、Mockup 落地與發行合規審查判定】：\n'
         '□ 審核通過（30–60 秒成片流暢完整、安全區與音畫平衡優良、≥2 張高擬真 Mockup 且通過合規查核）\n'
         '□ 建議微調（部分鏡頭切點或字幕安全區需修正，或 Mockup 光影／中文字需於第 15 週精修拋光）\n'
         '□ 需重新產出（音畫嚴重不同步、片長超標無 CTA、或缺少高擬真 Mockup 尚未完成全片盲審）\n\n'
         '教師／助教指導意見：\n'
         '__________________________________________________________________________________\n\n'
         '查核簽章：______________________ ｜ 審核日期：2026 年 12 月 16 日')
    ]
    fill_two_col_table(t5, fields_t5, review_last_row=True)

    output_path = 'SDGs_專題影片剪輯後製與生活情境Mockup實作單.docx'
    doc.save(output_path)
    print(f"Successfully generated week 14 worksheet: {output_path}")


if __name__ == '__main__':
    create_document()
