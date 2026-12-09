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
    r0 = p0.add_run('數位內容設計（Digital Content Design）｜ PBL 專題實作導引（第十二週）')
    r0.font.name = 'Microsoft JhengHei'
    r0._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r0.font.size = Pt(9.0)
    r0.font.color.rgb = COLOR_MUTED

    p1 = doc.add_paragraph()
    p1.paragraph_format.space_after = Pt(4)
    p1.paragraph_format.space_before = Pt(0)
    r1 = p1.add_run('第十二週：SDGs 專題劇本撰寫、一致性分鏡與 Google Flow 動態化實作單')
    r1.font.name = 'Microsoft JhengHei'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r1.font.size = Pt(17.0)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(
        '本實作單用於第十二週課堂工作坊（60 分鐘）。各小組在 Google Flow 完成從劇本拆解、一致性分鏡、Inpainting 局部修復到靜態轉動畫的完整視覺產製：\n'
        '1. 運用 Gemini 將第 9 週 Persona 痛點、第 5 週數據與第 10 週網頁 CTA 轉寫為 6–8 格三幕式短片腳本；\n'
        '2. 進入 Storyboard Studio 資產面板執行 Ingredients 去重、寫入不可變 Anchor 錨定字串並綁定參考圖，生成兼具景別與 Business DNA 色調之連續分鏡圖；\n'
        '3. 針對局部瑕疵運用 Inpainting 筆刷遮罩與正向置換描述完成精修（保住 90% 原構圖與一致臉孔）；\n'
        '4. 透過單圖轉動畫（Image-to-Video）與首尾影格橋接（Frames to Video）產出 3–4 段物理穩定動態鏡頭（assets_motion/），並執行同儕「靜音看圖盲測」與教師查核簽章！'
    )
    r2.font.name = 'Microsoft JhengHei'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')
    r2.font.size = Pt(9.0)
    r2.font.color.rgb = COLOR_BODY

    # ------------------ 模組一：專案基本資訊與短片規格設定 ------------------
    add_heading_paragraph('【模組一：專案基本資訊與短片規格設定】')

    t1 = doc.add_table(rows=4, cols=2)
    set_table_props(t1)
    fields_t1 = [
        ('小組組別與專案名稱', '組別：第 ______ 組 ｜ 專案名稱：《__________________________________________________》'),
        ('選定之 SDGs 目標', '第 ______ 號核心目標：________________________（中文完整名稱）'),
        ('短片規格與核心版位',
         '• 畫面比例鎖定：□ 9:16（IG Reels / YouTube Shorts 社群導流）　□ 16:9（活動網頁嵌入 / Demo Day 播放）\n'
         '• 預計影片總長：______ 秒（共 ______ 格分鏡，建議 6–8 格；至少產出 3–4 段動態片段）\n'
         '• 延續之第 11 週 Business DNA 主色調：主色 #________ ｜ 輔色 #________ ｜ 強調色 #________'),
        ('小組成員與分鏡分工',
         '內容策略師（Gemini 三幕式劇本與旁白草稿）：__________ ｜ 視覺總監（Ingredients 錨定與 Inpainting 修復）：______\n'
         '多模態影音製作（Storyboard 與圖轉動畫）：__________ ｜ 專案經理（PM / 靜音盲測與查核記錄）：__________')
    ]
    fill_two_col_table(t1, fields_t1)

    # ------------------ 模組二：三幕式敘事結構與跨週資產對齊 ------------------
    add_heading_paragraph('【模組二：三幕式敘事結構規劃（Feel ➔ Understand ➔ Act）】')

    t2 = doc.add_table(rows=3, cols=2)
    set_table_props(t2)
    fields_t2 = [
        ('第一幕：感知（Feel）\n黃金 3 秒鉤子設計（0–5 秒）',
         '• 格號範圍：第 ____ ～ ____ 格 ｜ 採用景別與角度：________________________________________\n'
         '• 核心視覺反差或痛點衝突畫面描述（無說教開場）：\n'
         '  __________________________________________________________________________________\n'
         '• 開場 12 字內極簡字幕：《__________________________________________________________》'),
        ('第二幕：理解（Understand）\n衝突深化與數據轉折（6–40 秒）',
         '• 格號範圍：第 ____ ～ ____ 格 ｜ 鎖定之第 9 週 Persona：____________________________\n'
         '• 故事衝突推進與注入之第 5 週量化數據事實：\n'
         '  __________________________________________________________________________________'),
        ('第三幕：行動（Act）\n解方翻轉與網頁 CTA（41–60 秒）',
         '• 格號範圍：第 ____ ～ ____ 格 ｜ 光影色調轉場（對齊 Business DNA）：____________________\n'
         '• 低門檻解方畫面與第 10 週活動網頁導流 CTA：【 ____________________________________ 】')
    ]
    fill_two_col_table(t2, fields_t2)

    # ------------------ 模組三：Google Flow Ingredients 主體一致性鎖定紀錄 ------------------
    add_heading_paragraph('【模組三：Google Flow（Storyboard Studio）Ingredients 主體一致性鎖定紀錄】')

    t3 = doc.add_table(rows=4, cols=2)
    set_table_props(t3)
    fields_t3 = [
        ('劇本解析去重檢核\n（Deduplication）',
         '• □ 已匯入劇本並於生成前暫停，檢查 Characters / Locations / Props 面板\n'
         '• □ 已合併或刪除因代名詞（「他／她／主角」）產生之重複條目，確認所有場次指向單一主資產'),
        ('核心主角不可變錨定字串\n（Master Anchor Prompt）',
         '【請貼上置於每一格 Prompt 最前端之固定年齡、五官、髮型、服裝配色描述】：\n'
         '「__________________________________________________________________________________\n'
         '  __________________________________________________________________________________」'),
        ('關鍵道具與主場景錨定\n（Props & Locations）',
         '• 貫穿全片之核心道具（Prop）：______________________________________________________\n'
         '• 主要固定場景（Location）與光源方向：______________________________________________'),
        ('參考圖綁定與截圖存證\n（Ingredients Binding）',
         '• 參考圖來源：□ 上傳第 4 週主視覺角色圖　□ 於 Flow 生成正面標準定裝照作為 Ingredient\n'
         '• □ 綁定前已確認參考圖無瑕疵（無六指、五官歪斜等帶傷基準），完成綁定並截圖「Ingredients 面板總覽」存證')
    ]
    fill_two_col_table(t3, fields_t3)

    # ------------------ 模組四：連續分鏡、Inpainting 修復與靜態轉動畫清點 ------------------
    add_heading_paragraph('【模組四：連續分鏡、Inpainting 修復與靜態轉動畫產出清點（assets_storyboard/ & assets_motion/）】')

    t4 = doc.add_table(rows=4, cols=2)
    set_table_props(t4)
    fields_t4 = [
        ('鏡頭語言與分鏡圖檔清點\n（assets_storyboard/）',
         '• 涵蓋景別確認：□ 遠景（WS）　□ 中景（MS）　□ 中特寫（MCU）　□ 特寫／大特寫（CU/ECU）\n'
         '• 連續性防呆：□ 跨格遵循 180 度軸線原則，人物朝向無錯亂　□ 已預留字幕與安全區留白\n'
         '• 已匯出完整分鏡圖數：共 ______ 格（□ 已歸檔至小組雲端 assets_storyboard/ 目錄）'),
        ('Google Flow Inpainting\n局部遮罩修復紀錄',
         '• 修復目標格號與原始瑕疵：第 ______ 格（瑕疵描述：____________________________________）\n'
         '• 正向環境置換描述詞（不含「不要」等否定詞，遮罩含 10% 周邊陰影緩衝）：\n'
         '  「________________________________________________________________________________」\n'
         '• □ 已比對修復前後截圖，確認主角五官與 Business DNA 色調完全保留（存為 shot_XX_inpainted.png）'),
        ('靜態轉動畫與影格橋接清點\n（assets_motion/ 目錄）',
         '• 單圖轉動畫（Image-to-Video）：共 ______ 段（對應第 ________ 格）｜ 運鏡詞：________________\n'
         '• 首尾影格橋接（Frames to Video）：Start Frame（第 ____ 格）➔ End Frame（第 ____ 格）\n'
         '• 物理穩定審查與精華秒數標註（擷取前 3–4 秒無閃爍融化精華，供第 13–14 週使用）：\n'
         '  clip_01：____ s ～ ____ s ｜ clip_02：____ s ～ ____ s ｜ clip_03：____ s ～ ____ s ｜ clip_04：____ s ～ ____ s'),
        ('第 13 週 Google Vids\n聲音敘事交接備註',
         '• □ 三幕式旁白文字草稿與預估每格秒數已整理完成，準備匯入第 13 週 Google Vids 瘦身調校\n'
         '• 預計搭配之 Lyria 3 Pro 三幕情緒基調備註（如前段懸念懸疑 ➔ 第 ____ 秒轉溫暖希望）：\n'
         '  __________________________________________________________________________________')
    ]
    fill_two_col_table(t4, fields_t4)

    # ------------------ 模組五：同儕「靜音看圖盲測」與教師審查簽章 ------------------
    add_heading_paragraph('【模組五：同儕「靜音看圖盲測（Silent Storyboard Test）」與教師審查簽章】')

    t5 = doc.add_table(rows=3, cols=2)
    set_table_props(t5)
    fields_t5 = [
        ('同儕「靜音看圖盲測」互評\n（受測對手組：第 _____ 組）',
         '【在不播放聲音且遮住旁白文字的情況下，邀請鄰組依序觀看分鏡圖與動態片段並真實作答】：\n'
         '1. 故事自明性：光看畫面轉折能否理解痛點衝突與最終解方？ □ 完全看懂　□ 部分模糊　□ 需調序\n'
         '2. 主體一致性（防跳戲評分 1–5 分）：______ 分（主角臉孔、服裝與核心道具是否始終一致？）\n'
         '3. 品牌與安全區：色調是否延續第 11 週風格、尾格是否留足 CTA 空間？ □ 清晰合規　□ 需微調\n'
         '   受測者真實建議：「________________________________________________________________」'),
        ('AI 倫理查核與課後修正項',
         '• □ 確認分鏡呈現之數據與生活情境符合第 7 週倫理規範（無誇大漂綠、無不當偏誤刻板印象）\n'
         '• 依據同儕靜音盲測回饋，預計於課後微調之分鏡格號或動態裁剪區間：\n'
         '  __________________________________________________________________________________'),
        ('課堂即時諮詢與\n審查回饋欄\n（授課教師／助教專用）',
         '【劇本分鏡、Inpainting 修復與動態化審查判定】：\n'
         '□ 審核通過（三幕式具備黃金 3 秒鉤子、Ingredients 錨定紮實、Inpainting 無痕修復且產出 3–4 段穩定動態鏡頭）\n'
         '□ 建議微調（部分分鏡出現輕微角色漂移、或動態片段後半段閃爍需裁剪秒數，請於課後微調）\n'
         '□ 需重新產出（劇本未對齊企劃痛點與 CTA、或未先鎖定 Ingredients 導致嚴重跳戲，需重新生成）\n\n'
         '教師／助教指導意見：\n'
         '__________________________________________________________________________________\n\n'
         '查核簽章：______________________ ｜ 審核日期：2026 年 12 月 02 日')
    ]
    fill_two_col_table(t5, fields_t5, review_last_row=True)

    output_path = 'SDGs_專題劇本撰寫與一致性分鏡設計實作單.docx'
    doc.save(output_path)
    print(f"Successfully generated week 12 worksheet: {output_path}")


if __name__ == '__main__':
    create_document()
