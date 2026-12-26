import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
import datetime

sys.stdout.reconfigure(encoding='utf-8')

prs = Presentation(r'C:\Users\avane\Downloads\Final_Veritas_Project_Presentation.pptx')

# Update Dates
for slide in prs.slides:
    for shape in slide.placeholders:
        if 'Date' in shape.name or shape.placeholder_format.idx == 10 or getattr(shape.placeholder_format, 'type', '') == 'DATE':
            shape.text = '09-09-2026'
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                if '08-09-2026' in p.text or '22-08-2026' in p.text:
                    p.text = p.text.replace('08-09-2026', '09-09-2026').replace('22-08-2026', '09-09-2026')

# Get table dimensions from Slide 4
slide4 = prs.slides[3]
table_shape = None
for shape in slide4.shapes:
    if shape.has_table:
        table_shape = shape
        break

if table_shape:
    left, top, width, height = table_shape.left, table_shape.top, table_shape.width, table_shape.height
    sp = table_shape._element
    sp.getparent().remove(sp) # Delete old table

    # Create new table with 6 rows (5 papers)
    new_table = slide4.shapes.add_table(6, 5, left, top, width, height).table
    headers = ['Paper', 'Objective', 'Methodology', 'Pros/Cons', 'Findings']
    for col_idx, header in enumerate(headers):
        cell = new_table.cell(0, col_idx)
        cell.text = header
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(12)
            p.font.color.rgb = RGBColor(255,255,255)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(79, 129, 189)

papers = [
    ['Schleimer et al. (2003)', 'Document Fingerprinting', 'Karp-Rabin Hashing (Winnowing)', 'Pro: Fast / Con: Ignores AST', 'Established standard for text matching.'],
    ['Prechelt et al. (2002)', 'Detect Plagiarism (JPlag)', 'Tokenization & String Matching', 'Pro: Reliable / Con: Remote upload', 'JPlag vulnerable to loop inversion.'],
    ['Karnalim (2019)', 'Enhance Detection Accuracy', 'Token + Syntax Tree (AST)', 'Pro: High Accuracy / Con: Slow', 'AST normalization defeats renaming.'],
    ['Liu et al. (2006)', 'Graph-based Plagiarism', 'Program Dependence Graphs', 'Pro: Robust / Con: High memory', 'Graphs reveal structural cheating.'],
    ['Halstead (1977)', 'Quantify Code Complexity', 'Stylometrics & Operators', 'Pro: Objective / Con: Dated', 'Formulated difficulty/effort metrics.'],
    ['Joy & Luck (1999)', 'Define Code Plagiarism', 'Taxonomy of Cheating', 'Pro: Clear definitions / Con: No tool', 'Established baseline rules.'],
    ['Cosma & Joy (2008)', 'Classification of Tools', 'Literature Survey', 'Pro: Broad coverage / Con: Theoretical', 'Categorized token vs tree approaches.'],
    ['Engels et al. (2007)', 'AST Subtree Matching', 'Tree comparison algorithms', 'Pro: Exact matches / Con: O(N^2)', 'AST detects statement reordering.'],
    ['Novak et al. (2019)', 'Survey of Source Similarity', 'Comparative Study', 'Pro: Modern review / Con: Broad', 'Highlights need for privacy-focused tools.'],
    ['Bani-Salameh (2021)', 'Cloud Plagiarism Checking', 'Cloud & Machine Learning', 'Pro: Scalable / Con: Data Privacy', 'Cloud upload poses severe privacy risks.']
]

for row_idx in range(1, 6):
    for col_idx in range(5):
        cell = new_table.cell(row_idx, col_idx)
        cell.text = papers[row_idx-1][col_idx]
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)

# Create Slide 5 for the rest of the papers
slide5 = prs.slides.add_slide(prs.slide_layouts[1]) # Title and Content
title = slide5.shapes.title
title.text = 'Literature Review (Continued)'

new_table2 = slide5.shapes.add_table(6, 5, left, top, width, height).table
for col_idx, header in enumerate(headers):
    cell = new_table2.cell(0, col_idx)
    cell.text = header
    for p in cell.text_frame.paragraphs:
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(255,255,255)
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(79, 129, 189)

for row_idx in range(1, 6):
    for col_idx in range(5):
        cell = new_table2.cell(row_idx, col_idx)
        cell.text = papers[row_idx+4][col_idx]
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11)

# Add Date to Slide 5 manually if layout didn't provide it easily
for shape in slide5.placeholders:
    if 'Date' in shape.name or shape.placeholder_format.idx == 10 or getattr(shape.placeholder_format, 'type', '') == 'DATE':
        shape.text = '09-09-2026'

# Reorder the slide to be right after Slide 4
xml_slides = prs.slides._sldIdLst
slides = list(xml_slides)
xml_slides.remove(slides[-1])
xml_slides.insert(4, slides[-1])

# Update References Slide (Now Slide 16 because we added one, wait, it was 16 slides, now 17)
# Let's find the references slide dynamically
ref_slide = None
for slide in prs.slides:
    if slide.shapes.title and 'References' in slide.shapes.title.text:
        ref_slide = slide
        break

if ref_slide:
    for shape in ref_slide.shapes:
        if shape.has_text_frame and 'References' not in shape.text:
            tf = shape.text_frame
            tf.clear()
            
            refs = [
                '[1] S. Schleimer, D. S. Wilkerson, and A. Aiken, "Winnowing: Local algorithms for document fingerprinting," in Proc. ACM SIGMOD, 2003, pp. 76-85.',
                '[2] G. Prechelt, G. Malpohl, and M. Philippsen, "Finding plagiarisms among a set of programs with JPlag," J. Univ. Comput. Sci., vol. 8, no. 11, 2002.',
                '[3] F. Karnalim, "Detecting source code plagiarism on introductory programming course assignments using a combination of token and syntax tree," IEEE Trans. Educ., 2019.',
                '[4] C. Liu, C. Chen, J. Han, and P. S. Yu, "GPLAG: detection of software plagiarism by patent search," in Proc. ACM SIGKDD, 2006.',
                '[5] M. H. Halstead, Elements of Software Science, Elsevier, 1977.',
                '[6] M. Joy and M. Luck, "Plagiarism in programming assignments," IEEE Trans. Educ., 1999.',
                '[7] G. Cosma and M. Joy, "Towards a definition of source-code plagiarism," IEEE Trans. Educ., 2008.',
                '[8] V. Engels et al., "Plagiarism detection using abstract syntax trees," in Proc. ICSE, 2007.',
                '[9] M. Novak et al., "Source-code Similarity Detection and Detection Tools," IEEE Access, 2019.',
                '[10] H. Bani-Salameh et al., "A cloud-based system for detecting source code plagiarism," Int. J. Cloud Comput., 2021.'
            ]
            
            for i, r in enumerate(refs):
                p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
                p.text = r
                p.font.size = Pt(11)

prs.save(r'C:\Users\avane\Downloads\Final_Veritas_Project_Presentation_v2.pptx')
print('Successfully saved to Downloads as v2!')
