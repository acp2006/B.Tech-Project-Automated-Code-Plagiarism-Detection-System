# build_report_doc.py
import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from report_content import (
    TITLE, STUDENTS, GUIDE_NAME, GUIDE_DESIGNATION, GUIDE_DEPT,
    INSTITUTION, DEAN_NAME, DATE_STR, COURSE_STR,
    ABSTRACT_TEXT, ABBREVIATIONS, SYMBOLS, TOC_ITEMS, FIGURES_LIST, TABLES_LIST
)
from report_chapters import (
    CH1_TEXT, CH2_TEXT, CH3_TEXT, CH4_TEXT, CH5_TEXT,
    CH6_TEXT, CH7_TEXT, CH8_TEXT, REFERENCES_LIST, SAMPLE_CODE_TEXT
)
from report_tables import (
    TABLE_2_1, TABLE_3_1, TABLE_3_2, TABLE_5_1,
    TABLE_7_1, TABLE_7_2, TABLE_7_3
)

FIG_DIR = r"..\PROJECT\PROJECT DETAILS\report_figures"
TEMPLATE_PATH = r"FINAL REVIEW/BCSE497J Project I Report - Template FINAlL Updated  (2).docx"
OUTPUT_PATH = r"FINAL REVIEW/BCSE497J_Final_Project_Report_Veritas_Plagiarism_Detector.docx"

def set_run_font(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=(0,0,0)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

def set_p_spacing(p, before_pt=0, after_pt=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p.paragraph_format.space_before = Pt(before_pt)
    p.paragraph_format.space_after = Pt(after_pt)
    p.paragraph_format.line_spacing = line_spacing
    p.alignment = align

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

def set_cell_border(cell, **kwargs):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = f'w:{edge}'
            element = OxmlElement(tag)
            element.set(qn('w:val'), edge_data.get('val', 'single'))
            element.set(qn('w:sz'), str(edge_data.get('sz', 4)))
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), edge_data.get('color', 'CCCCCC'))
            tcBorders.append(element)
    tcPr.append(tcBorders)

def add_chapter_heading(doc, num_str, title_str):
    p1 = doc.add_paragraph()
    set_p_spacing(p1, before_pt=18, after_pt=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r1 = p1.add_run(f"CHAPTER {num_str}")
    set_run_font(r1, "Times New Roman", 16, bold=True)

    p2 = doc.add_paragraph()
    set_p_spacing(p2, before_pt=0, after_pt=14, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r2 = p2.add_run(title_str.upper())
    set_run_font(r2, "Times New Roman", 16, bold=True)

def add_section_heading(doc, sec_num, sec_title):
    p = doc.add_paragraph()
    set_p_spacing(p, before_pt=12, after_pt=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(f"{sec_num} {sec_title}")
    set_run_font(r, "Times New Roman", 14, bold=True)

def add_subsection_heading(doc, subsec_num, subsec_title):
    p = doc.add_paragraph()
    set_p_spacing(p, before_pt=10, after_pt=3, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(f"{subsec_num} {subsec_title}")
    set_run_font(r, "Times New Roman", 12, bold=True)

def add_body_paragraph(doc, text):
    paragraphs = text.split("\n\n")
    for para in paragraphs:
        if para.strip():
            p = doc.add_paragraph()
            set_p_spacing(p, before_pt=0, after_pt=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            r = p.add_run(para.strip())
            set_run_font(r, "Times New Roman", 12, bold=False)

def add_table_data(doc, table_def):
    caption = table_def["caption"]
    headers = table_def["headers"]
    rows = table_def["rows"]
    widths = table_def.get("widths", None)

    # Caption above table
    p_cap = doc.add_paragraph()
    set_p_spacing(p_cap, before_pt=8, after_pt=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_cap = p_cap.add_run(caption)
    set_run_font(r_cap, "Times New Roman", 10, bold=True)

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Format Header Row
    hdr_cells = table.rows[0].cells
    for i, h_text in enumerate(headers):
        hdr_cells[i].text = h_text
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        set_cell_shading(hdr_cells[i], "EBF1F5")
        set_cell_border(hdr_cells[i], top=dict(sz=6, color="8FAADC"), bottom=dict(sz=6, color="8FAADC"),
                        left=dict(sz=4, color="D9D9D9"), right=dict(sz=4, color="D9D9D9"))
        p = hdr_cells[i].paragraphs[0]
        set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.CENTER)
        if p.runs:
            set_run_font(p.runs[0], "Times New Roman", 10, bold=True)

    # Format Data Rows
    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F9FBFC"
        for c_idx, cell_value in enumerate(row_data):
            row_cells[c_idx].text = str(cell_value)
            set_cell_margins(row_cells[c_idx], top=90, bottom=90, left=140, right=140)
            set_cell_shading(row_cells[c_idx], bg_col)
            set_cell_border(row_cells[c_idx], top=dict(sz=4, color="E0E0E0"), bottom=dict(sz=4, color="E0E0E0"),
                            left=dict(sz=4, color="E0E0E0"), right=dict(sz=4, color="E0E0E0"))
            p = row_cells[c_idx].paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if len(str(cell_value)) < 15 or "%" in str(cell_value) else WD_ALIGN_PARAGRAPH.LEFT
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.0, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 10, bold=False)

    if widths:
        for row in table.rows:
            for idx, w in enumerate(widths):
                row.cells[idx].width = Inches(w)

    p_post = doc.add_paragraph()
    set_p_spacing(p_post, before_pt=0, after_pt=8, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT)

def add_figure(doc, fig_filename, caption_text, width_inches=5.8):
    fig_path = os.path.join(FIG_DIR, fig_filename)
    if os.path.exists(fig_path):
        p_img = doc.add_paragraph()
        set_p_spacing(p_img, before_pt=8, after_pt=4, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.CENTER)
        p_img.add_run().add_picture(fig_path, width=Inches(width_inches))

        p_cap = doc.add_paragraph()
        set_p_spacing(p_cap, before_pt=4, after_pt=12, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
        r_cap = p_cap.add_run(caption_text)
        set_run_font(r_cap, "Times New Roman", 10, bold=True)
    else:
        print(f"Warning: Figure {fig_filename} not found at {fig_path}")

def build_full_report():
    print(f"Loading template from {TEMPLATE_PATH}...")
    doc = docx.Document(TEMPLATE_PATH)

    # 1. Update Title Page
    print("Updating Title Page...")
    p2 = doc.paragraphs[2]
    p2.text = TITLE
    set_p_spacing(p2, before_pt=12, after_pt=8, line_spacing=1.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    if p2.runs:
        set_run_font(p2.runs[0], "Times New Roman", 18, bold=True)

    doc.paragraphs[3].text = ""  # Remove instruction
    doc.paragraphs[12].text = "Computer Science and Engineering"
    doc.paragraphs[16].text = ""  # Remove instruction

    # Table 0: Candidates
    t0 = doc.tables[0]
    for idx, stu in enumerate(STUDENTS):
        row = t0.rows[idx]
        row.cells[0].text = stu["reg"]
        row.cells[1].text = stu["name"]
        for c in row.cells:
            p = c.paragraphs[0]
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 12, bold=True)

    # Table 1: Guide
    t1 = doc.tables[1]
    t1.rows[0].cells[0].text = GUIDE_NAME
    t1.rows[1].cells[0].text = GUIDE_DESIGNATION
    t1.rows[2].cells[0].text = f"{GUIDE_DEPT}, VIT Vellore"
    for r in t1.rows:
        p = r.cells[0].paragraphs[0]
        set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
        if p.runs:
            set_run_font(p.runs[0], "Times New Roman", 12, bold=True)

    doc.paragraphs[23].text = DATE_STR

    # 2. Update Declaration Page
    print("Updating Declaration Page...")
    p27 = doc.paragraphs[27]
    p27.text = (
        f'We hereby declare that the project entitled "{TITLE}" submitted by us, for the award of '
        f'the degree of Bachelor of Technology in Computer Science and Engineering to VIT is a record of '
        f'bonafide work carried out by us under the supervision of {GUIDE_NAME}, {GUIDE_DESIGNATION}, '
        f'{GUIDE_DEPT}, VIT, Vellore.'
    )
    set_p_spacing(p27, before_pt=10, after_pt=8, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    if p27.runs:
        set_run_font(p27.runs[0], "Times New Roman", 12, bold=False)

    p28 = doc.paragraphs[28]
    p28.text = (
        "We further declare that the work reported in this project has not been submitted and will not be "
        "submitted, either in part or in full, for the award of any other degree or diploma in this institute "
        "or any other institute or university."
    )
    set_p_spacing(p28, before_pt=4, after_pt=14, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    if p28.runs:
        set_run_font(p28.runs[0], "Times New Roman", 12, bold=False)

    doc.paragraphs[36].text = "Place : Vellore\nDate  : 28-10-2026"
    doc.paragraphs[37].text = (
        f"1. {STUDENTS[0]['name']} ({STUDENTS[0]['reg']})\n"
        f"2. {STUDENTS[1]['name']} ({STUDENTS[1]['reg']})\n"
        f"3. {STUDENTS[2]['name']} ({STUDENTS[2]['reg']})\n"
        "(Signatures of the Candidates)"
    )
    doc.paragraphs[43].text = ""  # Remove note

    # 3. Update Certificate Page
    print("Updating Certificate Page...")
    p47 = doc.paragraphs[47]
    student_list_str = f"{STUDENTS[0]['name']} ({STUDENTS[0]['reg']}), {STUDENTS[1]['name']} ({STUDENTS[1]['reg']}), and {STUDENTS[2]['name']} ({STUDENTS[2]['reg']})"
    p47.text = (
        f'This is to certify that the project entitled "{TITLE}" submitted by {student_list_str}, '
        f'{GUIDE_DEPT}, VIT, for the award of the degree of Bachelor of Technology in Computer Science and Engineering, '
        f'is a record of bonafide work carried out by them under my supervision during Fall Semester 2026-2027, as per the '
        f'VIT code of academic and research ethics.'
    )
    set_p_spacing(p47, before_pt=10, after_pt=8, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    if p47.runs:
        set_run_font(p47.runs[0], "Times New Roman", 12, bold=False)

    p49 = doc.paragraphs[49]
    p49.text = (
        "The contents of this report have not been submitted and will not be submitted either in part or in full, "
        "for the award of any other degree or diploma in this institute or any other institute or university. "
        "The project fulfills the requirements and regulations of the University and in my opinion meets the necessary "
        "standards for submission."
    )
    set_p_spacing(p49, before_pt=4, after_pt=14, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    if p49.runs:
        set_run_font(p49.runs[0], "Times New Roman", 12, bold=False)

    doc.paragraphs[55].text = "Place : Vellore\nDate  : 28-10-2026"
    doc.paragraphs[58].text = f"{GUIDE_NAME}\n{GUIDE_DESIGNATION}\n(Project Guide)"
    doc.paragraphs[73].text = f"{DEAN_NAME}\nDean, {GUIDE_DEPT}"
    doc.paragraphs[74].text = "Vellore Institute of Technology, Vellore"
    doc.paragraphs[69].text = ""  # Remove note

    # 4. Update Acknowledgements Page
    print("Updating Acknowledgements Page...")
    doc.paragraphs[79].text = (
        "We are deeply grateful to the management of Vellore Institute of Technology (VIT) for providing us with the "
        "opportunity and resources to undertake this project. Their commitment to fostering a conducive learning environment "
        "has been instrumental in our academic journey. The support and infrastructure provided by VIT have enabled us to "
        "explore and develop our ideas to their fullest potential."
    )
    doc.paragraphs[81].text = (
        f"Our sincere thanks to {DEAN_NAME}, the Dean of the {GUIDE_DEPT}, for his unwavering support and encouragement. "
        "His leadership and vision have greatly inspired us to strive for excellence. The Dean's dedication to academic excellence "
        "and innovation has been a constant source of motivation for us. We appreciate his efforts in creating an environment "
        "that nurtures creativity and critical thinking."
    )
    doc.paragraphs[83].text = (
        "We express our profound appreciation to the Head of the Department, Department of Computer Science and Engineering, "
        "for insightful guidance and continuous support. The expertise and advice provided have been crucial in shaping the "
        "direction of our project. The Department's commitment to fostering a collaborative and supportive atmosphere has greatly "
        "enhanced our learning experience. Constructive feedback and encouragement have been invaluable in overcoming challenges."
    )
    doc.paragraphs[85].text = (
        f"We are immensely thankful to our project guide, {GUIDE_NAME}, {GUIDE_DESIGNATION}, {GUIDE_DEPT}, for her dedicated "
        "mentorship, continuous technical advice, and invaluable feedback. Her patience, deep domain knowledge, and encouragement "
        "have been pivotal in the successful completion of this project. Her willingness to share expertise and provide thoughtful "
        "guidance has been instrumental in refining our methodologies and algorithmic models. Her support has enriched our overall "
        "academic experience."
    )
    doc.paragraphs[87].text = "Thank you all for your contributions and support."
    doc.paragraphs[91].text = (
        f"1. {STUDENTS[0]['name']} ({STUDENTS[0]['reg']})\n"
        f"2. {STUDENTS[1]['name']} ({STUDENTS[1]['reg']})\n"
        f"3. {STUDENTS[2]['name']} ({STUDENTS[2]['reg']})\n"
        "(Candidates)"
    )

    # 5. Update Table of Contents (Table 2)
    print("Updating Table of Contents (Table 2)...")
    doc.paragraphs[94].text = ""  # Remove instruction
    t_toc = doc.tables[2]
    # Keep header row, clear remaining rows
    for _ in range(len(t_toc.rows) - 1):
        tr = t_toc.rows[1]._tr
        tr.getparent().remove(tr)

    for item in TOC_ITEMS:
        title, pno, is_major = item
        row = t_toc.add_row()
        cells = row.cells
        cells[0].text = "" if not is_major else title.split(".")[0] + "."
        cells[1].text = title
        cells[2].text = pno
        for idx_c, cell in enumerate(cells):
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            set_cell_shading(cell, "F2F5F8" if is_major else "FFFFFF")
            set_cell_border(cell, top=dict(sz=2, color="EAEAEA"), bottom=dict(sz=2, color="EAEAEA"),
                            left=dict(sz=2, color="EAEAEA"), right=dict(sz=2, color="EAEAEA"))
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.RIGHT if idx_c == 2 else (WD_ALIGN_PARAGRAPH.CENTER if idx_c == 0 else WD_ALIGN_PARAGRAPH.LEFT)
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 11, bold=is_major)

    # 6. Update List of Figures (Table 3)
    print("Updating List of Figures (Table 3)...")
    doc.paragraphs[105].text = ""  # Remove instruction
    t_fig = doc.tables[3]
    for _ in range(len(t_fig.rows) - 1):
        tr = t_fig.rows[1]._tr
        tr.getparent().remove(tr)

    for f_no, f_title, f_page in FIGURES_LIST:
        row = t_fig.add_row()
        row.cells[0].text = f_no
        row.cells[1].text = f_title
        row.cells[2].text = f_page
        for idx_c, cell in enumerate(row.cells):
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            set_cell_border(cell, top=dict(sz=2, color="EAEAEA"), bottom=dict(sz=2, color="EAEAEA"),
                            left=dict(sz=2, color="EAEAEA"), right=dict(sz=2, color="EAEAEA"))
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.RIGHT if idx_c == 2 else (WD_ALIGN_PARAGRAPH.CENTER if idx_c == 0 else WD_ALIGN_PARAGRAPH.LEFT)
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 11, bold=False)

    # 7. Update List of Tables
    print("Updating List of Tables...")
    doc.paragraphs[109].text = ""  # Remove old text
    doc.paragraphs[110].text = ""  # Remove old text

    # Insert List of Tables right after Paragraph 107
    p107 = doc.paragraphs[107]
    # We will format List of Tables cleanly
    table_lt = doc.add_table(rows=len(TABLES_LIST) + 1, cols=3)
    table_lt.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Move table XML right after paragraph 107
    p107._p.addnext(table_lt._tbl)

    # Header
    hdr = table_lt.rows[0].cells
    hdr[0].text = "Table No."
    hdr[1].text = "Title"
    hdr[2].text = "Page No."
    for idx_c, cell in enumerate(hdr):
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        set_cell_shading(cell, "EBF1F5")
        set_cell_border(cell, top=dict(sz=4, color="8FAADC"), bottom=dict(sz=4, color="8FAADC"),
                        left=dict(sz=2, color="D9D9D9"), right=dict(sz=2, color="D9D9D9"))
        p = cell.paragraphs[0]
        set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
        if p.runs:
            set_run_font(p.runs[0], "Times New Roman", 11, bold=True)

    for idx_t, (t_no, t_title, t_page) in enumerate(TABLES_LIST):
        r = table_lt.rows[idx_t + 1].cells
        r[0].text = t_no
        r[1].text = t_title
        r[2].text = t_page
        for idx_c, cell in enumerate(r):
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            set_cell_border(cell, top=dict(sz=2, color="EAEAEA"), bottom=dict(sz=2, color="EAEAEA"),
                            left=dict(sz=2, color="EAEAEA"), right=dict(sz=2, color="EAEAEA"))
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.RIGHT if idx_c == 2 else (WD_ALIGN_PARAGRAPH.CENTER if idx_c == 0 else WD_ALIGN_PARAGRAPH.LEFT)
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 11, bold=False)

    # 8. Update List of Abbreviations
    print("Updating List of Abbreviations...")
    doc.paragraphs[128].text = ""  # Remove note
    # Clear placeholder paragraphs 114 to 127
    for p_idx in range(114, 128):
        doc.paragraphs[p_idx].text = ""

    p112 = doc.paragraphs[112]
    # Add clean table for abbreviations
    table_abbr = doc.add_table(rows=len(ABBREVIATIONS) + 1, cols=2)
    table_abbr.alignment = WD_TABLE_ALIGNMENT.CENTER
    p112._p.addnext(table_abbr._tbl)

    table_abbr.rows[0].cells[0].text = "Abbreviation"
    table_abbr.rows[0].cells[1].text = "Full Description (Alphabetical Order)"
    for cell in table_abbr.rows[0].cells:
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        set_cell_shading(cell, "EBF1F5")
        set_cell_border(cell, top=dict(sz=4, color="8FAADC"), bottom=dict(sz=4, color="8FAADC"),
                        left=dict(sz=2, color="D9D9D9"), right=dict(sz=2, color="D9D9D9"))
        p = cell.paragraphs[0]
        set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
        if p.runs:
            set_run_font(p.runs[0], "Times New Roman", 11, bold=True)

    for idx_a, (abbr, desc) in enumerate(ABBREVIATIONS):
        r = table_abbr.rows[idx_a + 1].cells
        r[0].text = abbr
        r[1].text = desc
        for idx_c, cell in enumerate(r):
            set_cell_margins(cell, top=50, bottom=50, left=100, right=100)
            set_cell_border(cell, top=dict(sz=2, color="EAEAEA"), bottom=dict(sz=2, color="EAEAEA"),
                            left=dict(sz=2, color="EAEAEA"), right=dict(sz=2, color="EAEAEA"))
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if idx_c == 0 else WD_ALIGN_PARAGRAPH.LEFT
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 10.5, bold=(idx_c == 0))

    # 9. Update Symbols and Notations
    print("Updating Symbols and Notations...")
    # Clear placeholder paragraphs 132 to 183
    for p_idx in range(132, 184):
        doc.paragraphs[p_idx].text = ""

    p130 = doc.paragraphs[130]
    table_sym = doc.add_table(rows=len(SYMBOLS) + 1, cols=3)
    table_sym.alignment = WD_TABLE_ALIGNMENT.CENTER
    p130._p.addnext(table_sym._tbl)

    table_sym.rows[0].cells[0].text = "Symbol / Notation"
    table_sym.rows[0].cells[1].text = "Mathematical & Operational Description"
    table_sym.rows[0].cells[2].text = "Algorithmic Domain"
    for cell in table_sym.rows[0].cells:
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        set_cell_shading(cell, "EBF1F5")
        set_cell_border(cell, top=dict(sz=4, color="8FAADC"), bottom=dict(sz=4, color="8FAADC"),
                        left=dict(sz=2, color="D9D9D9"), right=dict(sz=2, color="D9D9D9"))
        p = cell.paragraphs[0]
        set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
        if p.runs:
            set_run_font(p.runs[0], "Times New Roman", 11, bold=True)

    for idx_s, (sym, desc, dom) in enumerate(SYMBOLS):
        r = table_sym.rows[idx_s + 1].cells
        r[0].text = sym
        r[1].text = desc
        r[2].text = dom
        for idx_c, cell in enumerate(r):
            set_cell_margins(cell, top=50, bottom=50, left=100, right=100)
            set_cell_border(cell, top=dict(sz=2, color="EAEAEA"), bottom=dict(sz=2, color="EAEAEA"),
                            left=dict(sz=2, color="EAEAEA"), right=dict(sz=2, color="EAEAEA"))
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if idx_c != 1 else WD_ALIGN_PARAGRAPH.LEFT
            set_p_spacing(p, before_pt=0, after_pt=0, line_spacing=1.15, align=align)
            if p.runs:
                set_run_font(p.runs[0], "Times New Roman", 10.5, bold=(idx_c == 0))

    # 10. Update Abstract Page
    print("Updating Abstract Page...")
    doc.paragraphs[184].text = "ABSTRACT"
    set_p_spacing(doc.paragraphs[184], before_pt=18, after_pt=12, line_spacing=1.5, align=WD_ALIGN_PARAGRAPH.CENTER)
    if doc.paragraphs[184].runs:
        set_run_font(doc.paragraphs[184].runs[0], "Times New Roman", 16, bold=True)

    doc.paragraphs[186].text = ""  # Remove instruction
    doc.paragraphs[187].text = ""  # Remove instruction
    doc.paragraphs[188].text = ""  # Remove instruction

    # Clear any extra blank paragraphs up to 226
    for p_idx in range(189, 226):
        doc.paragraphs[p_idx].text = ""

    # Insert Abstract content
    p_abs_target = doc.paragraphs[184]
    p_abs = doc.add_paragraph()
    set_p_spacing(p_abs, before_pt=10, after_pt=8, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    p_abs_target._p.addnext(p_abs._p)

    for para in ABSTRACT_TEXT.split("\n\n"):
        p_sub = doc.add_paragraph()
        set_p_spacing(p_sub, before_pt=0, after_pt=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        r = p_sub.add_run(para)
        set_run_font(r, "Times New Roman", 12, bold=False)
        p_abs._p.addnext(p_sub._p)
        p_abs = p_sub

    # 11. Clear all old skeleton paragraphs from 226 onwards
    print("Clearing skeleton paragraphs from 226 onwards...")
    # Find the paragraph for CHAPTER 1
    ch1_idx = None
    for idx_p, p in enumerate(doc.paragraphs):
        if p.text.strip() == "CHAPTER 1":
            ch1_idx = idx_p
            break

    if ch1_idx is not None:
        while len(doc.paragraphs) > ch1_idx:
            p_to_remove = doc.paragraphs[-1]
            p_to_remove._element.getparent().remove(p_to_remove._element)

    # 12. Append All Complete Chapters
    print("Appending Chapters...")

    # ========================== CHAPTER 1 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "1", CH1_TEXT["title"])
    add_section_heading(doc, "1.1", "Background")
    add_body_paragraph(doc, CH1_TEXT["1.1"])
    add_section_heading(doc, "1.2", "Motivations")
    add_body_paragraph(doc, CH1_TEXT["1.2"])
    add_section_heading(doc, "1.3", "Scope of the Project")
    add_body_paragraph(doc, CH1_TEXT["1.3"])

    # ========================== CHAPTER 2 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "2", CH2_TEXT["title"])
    add_section_heading(doc, "2.1", "Literature Review")
    add_body_paragraph(doc, CH2_TEXT["2.1"])
    add_table_data(doc, TABLE_2_1)
    add_section_heading(doc, "2.2", "Research Gap")
    add_body_paragraph(doc, CH2_TEXT["2.2"])
    add_section_heading(doc, "2.3", "Objectives")
    add_body_paragraph(doc, CH2_TEXT["2.3"])
    add_section_heading(doc, "2.4", "Problem Statement")
    add_body_paragraph(doc, CH2_TEXT["2.4"])
    add_section_heading(doc, "2.5", "Project Plan")
    add_body_paragraph(doc, CH2_TEXT["2.5"])
    add_figure(doc, "fig1_gantt.png", "Figure 1.1: Project Plan and Gantt Chart Execution Schedule Across 14 Academic Weeks")

    # ========================== CHAPTER 3 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "3", CH3_TEXT["title"])
    add_section_heading(doc, "3.1", "Requirements")
    add_body_paragraph(doc, CH3_TEXT["3.1"])
    add_subsection_heading(doc, "3.1.1", "Functional Requirements")
    add_body_paragraph(doc, CH3_TEXT["3.1.1"])
    add_subsection_heading(doc, "3.1.2", "Non-Functional Requirements")
    add_body_paragraph(doc, CH3_TEXT["3.1.2"])
    add_section_heading(doc, "3.2", "Feasibility Study")
    add_body_paragraph(doc, CH3_TEXT["3.2"])
    add_subsection_heading(doc, "3.2.1", "Technical Feasibility")
    add_body_paragraph(doc, CH3_TEXT["3.2.1"])
    add_subsection_heading(doc, "3.2.2", "Economic Feasibility")
    add_body_paragraph(doc, CH3_TEXT["3.2.2"])
    add_subsection_heading(doc, "3.2.3", "Social and Ethical Feasibility")
    add_body_paragraph(doc, CH3_TEXT["3.2.3"])
    add_section_heading(doc, "3.3", "System Specification")
    add_body_paragraph(doc, CH3_TEXT["3.3"])
    add_subsection_heading(doc, "3.3.1", "Hardware Specification")
    add_body_paragraph(doc, CH3_TEXT["3.3.1"])
    add_table_data(doc, TABLE_3_1)
    add_subsection_heading(doc, "3.3.2", "Software Specification")
    add_body_paragraph(doc, CH3_TEXT["3.3.2"])
    add_table_data(doc, TABLE_3_2)

    # ========================== CHAPTER 4 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "4", CH4_TEXT["title"])
    add_section_heading(doc, "4.1", "System Architecture")
    add_body_paragraph(doc, CH4_TEXT["4.1"])
    add_figure(doc, "fig2_architecture.png", "Figure 4.1: High-Level System Architecture and Multi-Screen Static Analysis Pipeline")
    add_section_heading(doc, "4.2", "Design")
    add_body_paragraph(doc, CH4_TEXT["4.2"])
    add_subsection_heading(doc, "4.2.1", "Data Flow Diagram")
    add_body_paragraph(doc, CH4_TEXT["4.2.1"])
    add_figure(doc, "fig3_dfd.png", "Figure 4.2: Data Flow Diagram (DFD Level 0 Context and Level 1 Processing Stages)")
    add_subsection_heading(doc, "4.2.2", "Use Case Diagram")
    add_body_paragraph(doc, CH4_TEXT["4.2.2"])
    add_figure(doc, "fig4_usecase.png", "Figure 4.3: Comprehensive System Use Case Diagram for Faculty and Evaluators")
    add_subsection_heading(doc, "4.2.3", "Class Diagram")
    add_body_paragraph(doc, CH4_TEXT["4.2.3"])
    add_figure(doc, "fig5_class.png", "Figure 4.4: Core Static Analysis Engine Object-Oriented Class Diagram")
    add_subsection_heading(doc, "4.2.4", "Sequence Diagram")
    add_body_paragraph(doc, CH4_TEXT["4.2.4"])
    add_figure(doc, "fig6_sequence.png", "Figure 4.5: End-to-End Pairwise Processing and Collusion Analysis Sequence Diagram")

    # ========================== CHAPTER 5 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "5", CH5_TEXT["title"])
    add_section_heading(doc, "5.1", "Module Description")
    add_body_paragraph(doc, CH5_TEXT["5.1"])
    add_body_paragraph(doc, CH5_TEXT["5.1.1"])
    add_body_paragraph(doc, CH5_TEXT["5.1.2"])
    add_body_paragraph(doc, CH5_TEXT["5.1.3"])
    add_body_paragraph(doc, CH5_TEXT["5.1.4"])
    add_body_paragraph(doc, CH5_TEXT["5.1.5"])
    add_section_heading(doc, "5.2", "Testing")
    add_body_paragraph(doc, CH5_TEXT["5.2"])
    add_subsection_heading(doc, "5.2.1", "Unit Testing and Correctness Verification")
    add_body_paragraph(doc, CH5_TEXT["5.2.1"])
    add_subsection_heading(doc, "5.2.2", "Integration Testing Pipeline")
    add_body_paragraph(doc, CH5_TEXT["5.2.2"])
    add_subsection_heading(doc, "5.2.3", "Obfuscation Resistance Testing")
    add_body_paragraph(doc, CH5_TEXT["5.2.3"])
    add_table_data(doc, TABLE_5_1)

    # ========================== CHAPTER 6 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "6", CH6_TEXT["title"])
    add_section_heading(doc, "6.1", "End-to-End Operational Walkthrough")
    add_body_paragraph(doc, CH6_TEXT["6.1"])
    add_section_heading(doc, "6.2", "Visual Exploration, Diff Inspection, and Evidence Export")
    add_body_paragraph(doc, CH6_TEXT["6.2"])

    # ========================== CHAPTER 7 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "7", CH7_TEXT["title"])
    add_section_heading(doc, "7.1", "Experimental Setup and Benchmark Dataset")
    add_body_paragraph(doc, CH7_TEXT["7.1"])
    add_section_heading(doc, "7.2", "Detection Accuracy and Obfuscation Resistance Benchmarks")
    add_body_paragraph(doc, CH7_TEXT["7.2"])
    add_table_data(doc, TABLE_7_1)
    add_figure(doc, "fig8_obfuscation.png", "Figure 7.2: Obfuscation Resistance Accuracy Comparison Across Plagiarism Detectors")
    add_section_heading(doc, "7.3", "Processing Latency and Scalability Evaluation")
    add_body_paragraph(doc, CH7_TEXT["7.3"])
    add_table_data(doc, TABLE_7_2)
    add_figure(doc, "fig7_latency.png", "Figure 7.1: Batch Processing Latency Benchmark Across Varying Submission Counts")
    add_section_heading(doc, "7.4", "Comparative Analysis with Existing Academic Tools")
    add_body_paragraph(doc, CH7_TEXT["7.4"])
    add_section_heading(doc, "7.5", "Comprehensive Project Development and Institutional Cost Analysis")
    add_body_paragraph(doc, CH7_TEXT["7.5"])
    add_table_data(doc, TABLE_7_3)

    # ========================== CHAPTER 8 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "8", CH8_TEXT["title"])
    add_section_heading(doc, "8.1", "Summary of Technical Contributions")
    add_body_paragraph(doc, CH8_TEXT["8.1"])
    add_section_heading(doc, "8.2", "Practical Impact on Academic Integrity")
    add_body_paragraph(doc, CH8_TEXT["8.2"])
    add_section_heading(doc, "8.3", "Limitations and Future Enhancements")
    add_body_paragraph(doc, CH8_TEXT["8.3"])

    # ========================== CHAPTER 9 ==========================
    doc.add_page_break()
    add_chapter_heading(doc, "9", "REFERENCES")
    p_ref_note = doc.add_paragraph()
    set_p_spacing(p_ref_note, before_pt=4, after_pt=10, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT)
    r_rn = p_ref_note.add_run("The following references follow the standard IEEE citation format:")
    set_run_font(r_rn, "Times New Roman", 12, italic=True)

    for ref in REFERENCES_LIST:
        p_ref = doc.add_paragraph()
        set_p_spacing(p_ref, before_pt=2, after_pt=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        r = p_ref.add_run(ref)
        set_run_font(r, "Times New Roman", 11, bold=False)

    # ========================== APPENDIX A ==========================
    doc.add_page_break()
    p_app = doc.add_paragraph()
    set_p_spacing(p_app, before_pt=18, after_pt=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
    r_app = p_app.add_run("APPENDIX A – SAMPLE CODE")
    set_run_font(r_app, "Times New Roman", 16, bold=True)

    p_app_desc = doc.add_paragraph()
    set_p_spacing(p_app_desc, before_pt=4, after_pt=10, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    r_ad = p_app_desc.add_run(
        "This appendix contains the core Python source code implementation for the Veritas static analysis engine, "
        "comprising the AST Invariant Normalizer, the Karp-Rabin Winnowing Fingerprinting Engine, and the Bellman-Ford "
        "Negative Cycle Collusion Detector."
    )
    set_run_font(r_ad, "Times New Roman", 12, bold=False)

    # Code block
    code_lines = SAMPLE_CODE_TEXT.strip().split("\n")
    for line in code_lines:
        p_code = doc.add_paragraph()
        set_p_spacing(p_code, before_pt=0, after_pt=1, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT)
        r_c = p_code.add_run(line if line else " ")
        set_run_font(r_c, "Consolas", 9.5, bold=False)

    # 13. Save output
    print(f"Saving final project report to {OUTPUT_PATH}...")
    doc.save(OUTPUT_PATH)
    file_size = os.path.getsize(OUTPUT_PATH)
    print(f"Report generated successfully! File size: {file_size} bytes ({round(file_size / (1024*1024), 2)} MB)")

if __name__ == "__main__":
    build_full_report()
