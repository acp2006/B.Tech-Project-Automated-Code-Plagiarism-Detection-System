# build_master_deck.py
import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_PPT = r"FINAL REVIEW/BCSE497J_Review_3_Final_Project_Presentation_Master_46_Slides.pptx"
FIG_DIR = r"..\PROJECT\PROJECT DETAILS\report_figures"
EMAIL_IMG = r"FINAL REVIEW/guide_approval_email.png"

# Color Palette: Deep Academic Navy & Fintech Glow
BG_DARK = RGBColor(11, 17, 33)        # #0b1121 Deep Slate Navy
BG_CARD = RGBColor(19, 28, 54)        # #131c36 Card Surface
BG_CARD_LIGHT = RGBColor(28, 41, 77)  # #1c294d Highlight Card
ACCENT_BLUE = RGBColor(56, 189, 248)  # #38bdf8 Sky Cyan
ACCENT_RED = RGBColor(248, 113, 113)  # #f87171 Crimson Accent
ACCENT_GREEN = RGBColor(74, 222, 128) # #4ade80 Emerald Green
ACCENT_AMBER = RGBColor(251, 191, 36) # #fbbf24 Warm Amber
TEXT_WHITE = RGBColor(255, 255, 255)  # Crisp White
TEXT_LIGHT = RGBColor(226, 232, 240)  # #e2e8f0 Slate 200
TEXT_MUTED = RGBColor(148, 163, 184)  # #94a3b8 Slate 400
BORDER_COLOR = RGBColor(51, 65, 85)   # #334155 Slate 700

def create_deck():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_base_slide(title_text, subtitle_text="BCSE497J PROJECT-I | REVIEW 3 (FINAL REVIEW)"):
        slide = prs.slides.add_slide(blank_layout)
        # Background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()

        # Top Accent Line
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.03))
        bar.fill.solid()
        bar.fill.fore_color.rgb = ACCENT_BLUE
        bar.line.fill.background()

        # Subtitle / Category
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(11.733), Inches(0.3))
        tf_cat = cat_box.text_frame
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = subtitle_text.upper()
        p_cat.font.name = "Calibri"
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_BLUE

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(11.733), Inches(0.55))
        tf_title = title_box.text_frame
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Arial"
        p_title.font.size = Pt(20)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE

        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.1), Inches(11.733), Inches(0.3))
        tf_f = footer_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = "AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR  |  SCOPE, VIT VELLORE  |  REVIEW 3 (OCTOBER 2026)"
        p_f.font.name = "Calibri"
        p_f.font.size = Pt(9)
        p_f.font.color.rgb = TEXT_MUTED

        return slide

    def add_card(slide, left, top, width, height, title="", title_color=ACCENT_BLUE, border_color=BORDER_COLOR):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = BG_CARD
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.1), Inches(width - 0.3), Inches(0.35))
            p = tb.text_frame.paragraphs[0]
            p.text = title
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.bold = True
            p.font.color.rgb = title_color
        return card

    def add_bullet_list(slide, left, top, width, height, items, font_size=11, line_spacing=1.15):
        tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        for idx, (title, desc) in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = Pt(6)
            
            run_title = p.add_run()
            run_title.text = f"{title}: " if title else ""
            run_title.font.name = "Calibri"
            run_title.font.size = Pt(font_size)
            run_title.font.bold = True
            run_title.font.color.rgb = TEXT_WHITE

            run_desc = p.add_run()
            run_desc.text = desc
            run_desc.font.name = "Calibri"
            run_desc.font.size = Pt(font_size)
            run_desc.font.bold = False
            run_desc.font.color.rgb = TEXT_LIGHT
        return tb

    def add_image_safe(slide, img_path, left, top, width=None, height=None):
        if os.path.exists(img_path):
            if width and height:
                return slide.shapes.add_picture(img_path, Inches(left), Inches(top), width=Inches(width), height=Inches(height))
            elif width:
                return slide.shapes.add_picture(img_path, Inches(left), Inches(top), width=Inches(width))
            elif height:
                return slide.shapes.add_picture(img_path, Inches(left), Inches(top), height=Inches(height))
            else:
                return slide.shapes.add_picture(img_path, Inches(left), Inches(top))
        return None

    return prs, add_base_slide, add_card, add_bullet_list, add_image_safe

print("Master deck infrastructure ready.")
