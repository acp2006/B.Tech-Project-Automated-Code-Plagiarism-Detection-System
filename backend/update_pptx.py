import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN

sys.stdout.reconfigure(encoding='utf-8')

prs = Presentation(r'C:\Users\avane\Downloads\BCSE497J_Project.pptx')

# Slide 11: Modules
for shape in prs.slides[10].shapes:
    if shape.has_text_frame and 'Module 1' in shape.text:
        tf = shape.text_frame
        tf.clear()
        
        p = tf.paragraphs[0]
        p.text = 'Module 1: Quick Plagiarism Dual-Comparator (Top-Nav)'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Focus: Fine-grained pairwise forensic comparison with live "Cheating Tricks" simulation.'
        p.font.size = Pt(14)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• UI Features: Synchronous dual Monaco diff viewer, modern visual radar banner, completely adaptive Dark/Light mode theme.'
        p.font.size = Pt(14)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = 'Module 2: Classroom Batch ZIP Scanner'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Focus: High-throughput automated batch evaluation of entire laboratory cohorts using JSZip.'
        p.font.size = Pt(14)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• UI Features: Ephemeral drag-and-drop zone, cohort ranking leaderboard, zero-disk security lock indicator.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'Module 3: Cheating Network Web & Radial Radar'
        p.font.bold = True
        p.font.size = Pt(16)

        p = tf.add_paragraph()
        p.text = '• Focus: Macroscopic cohort surveillance and academic collusion ring discovery via BFS Graphing.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'Module 4: Forensic Analytics & Reports Center'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Focus: Institutional auditing, evidence preservation, and disciplinary export.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = '• UI Features: Automated jsPDF Forensic Certificate generation, exportable CSV matrix, fully adaptive Light/Dark export cards.'
        p.font.size = Pt(14)
        p.level = 1

# Update Slide 12: System Walkthrough
for shape in prs.slides[11].shapes:
    if shape.has_text_frame and 'Feature 1' in shape.text:
        tf = shape.text_frame
        tf.clear()
        
        p = tf.paragraphs[0]
        p.text = 'Feature 1: Dual Monaco Code Comparator & UI Design'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Re-architected application into a modern Glassmorphic Top-Navigation layout.'
        p.font.size = Pt(14)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• WCAG-compliant Dark/Light mode theme switching instantaneously across all components.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'Feature 2: Bulk ZIP Classroom Batch Inspector'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Drag-and-drop batch extraction of 50+ student files in under 120 ms directly in browser RAM.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'Feature 3: Radial Collusion Radar & Syndicate Rings'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Concentric vector canvas showing students as nodes and similarity as edges.'
        p.font.size = Pt(14)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'Feature 4: Forensic Disciplinary Reports Center'
        p.font.bold = True
        p.font.size = Pt(16)
        
        p = tf.add_paragraph()
        p.text = '• Downloadable tamper-evident forensic certificates rendered autonomously via jsPDF.'
        p.font.size = Pt(14)
        p.level = 1

# Update Slide 14: Team Work Breakdown
for shape in prs.slides[13].shapes:
    if shape.has_text_frame and 'NILAY NISCHAL' in shape.text:
        tf = shape.text_frame
        tf.clear()
        
        p = tf.paragraphs[0]
        p.text = 'NILAY NISCHAL (23BCI0183) - Presentation Layer & UI Architecture'
        p.font.bold = True
        p.font.size = Pt(13)
        
        p = tf.add_paragraph()
        p.text = '• Re-architected the application into a modern, Glassmorphic Top-Navigation layout.'
        p.font.size = Pt(12)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• Built fully responsive UI with a flawless Light/Dark mode implementation.'
        p.font.size = Pt(12)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'AVANEESH CHANDRA PAWAR (23BCT0070) - Multi-Vector Algorithmic Core'
        p.font.bold = True
        p.font.size = Pt(13)
        
        p = tf.add_paragraph()
        p.text = '• Engineered AST Lexical Normalizer and Karp-Rabin Winnowing hash pipeline.'
        p.font.size = Pt(12)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• Built the interactive "Project Info" animated breakdown and documentation module.'
        p.font.size = Pt(12)
        p.level = 1

        p = tf.add_paragraph()
        p.text = 'EKANT AMAN (23BCT0180) - Graph Intelligence & In-Memory Engine'
        p.font.bold = True
        p.font.size = Pt(13)
        
        p = tf.add_paragraph()
        p.text = '• Designed Vector Radial Collusion Radar canvas with interactive node physics.'
        p.font.size = Pt(12)
        p.level = 1
        
        p = tf.add_paragraph()
        p.text = '• Implemented JSZip client-side streaming archive decompression pipeline.'
        p.font.size = Pt(12)
        p.level = 1

prs.save(r'C:\Users\avane\Downloads\Final_Veritas_Project_Presentation.pptx')
print('Done!')
