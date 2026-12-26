import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, 'screenshots')
OUTPUT_DIR = os.path.join(BASE_DIR, 'presentation')
OUTPUT_PPTX = os.path.join(OUTPUT_DIR, 'Library_Book_Searching_and_Sorting_System.pptx')

# Curated High-End Dark Theme Palette
COLOR_BG = RGBColor(10, 14, 26)           # Deep midnight navy
COLOR_CARD = RGBColor(19, 27, 46)         # Elevated dark card
COLOR_CARD_ALT = RGBColor(14, 21, 37)     # Deeper contrast card
COLOR_BORDER = RGBColor(34, 48, 77)       # Subtle card border
COLOR_BORDER_CYAN = RGBColor(6, 182, 212) # Vibrant cyan border
COLOR_BORDER_INDIGO = RGBColor(99, 102, 241) # Indigo border

COLOR_CYAN = RGBColor(6, 182, 212)        # Cyber Cyan
COLOR_CYAN_LIGHT = RGBColor(56, 189, 248) # Light Cyan
COLOR_INDIGO = RGBColor(99, 102, 241)     # Electric Indigo
COLOR_INDIGO_LIGHT = RGBColor(165, 180, 252) # Soft Lavender
COLOR_EMERALD = RGBColor(16, 185, 129)    # Emerald Green
COLOR_AMBER = RGBColor(245, 158, 11)      # Amber Gold
COLOR_ROSE = RGBColor(244, 63, 94)        # Modern Rose

COLOR_WHITE = RGBColor(248, 250, 252)     # Crisp White
COLOR_MUTED = RGBColor(148, 163, 184)     # Secondary Slate
COLOR_DIM = RGBColor(100, 116, 139)       # Tertiary Dim

def set_slide_background(slide):
    """Set slide background to midnight navy."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = COLOR_BG

def add_header(slide, title_text, category="DAA MICROPROJECT • NYAI501", slide_num=None):
    """Draw a modern top header with glowing accent strip and badges."""
    set_slide_background(slide)
    
    # Top neon accent line
    neon_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    neon_line.fill.solid()
    neon_line.fill.fore_color.rgb = COLOR_CYAN
    neon_line.line.fill.background()
    
    # Category tag
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(8.5), Inches(0.3))
    tf_c = cat_box.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = category.upper()
    p_c.font.size = Pt(10)
    p_c.font.bold = True
    p_c.font.color.rgb = COLOR_CYAN
    p_c.font.name = "Calibri"

    # Slide number badge (if provided)
    if slide_num:
        num_box = slide.shapes.add_textbox(Inches(11.2), Inches(0.35), Inches(1.3), Inches(0.3))
        tf_n = num_box.text_frame
        p_n = tf_n.paragraphs[0]
        p_n.alignment = PP_ALIGN.RIGHT
        p_n.text = f"{slide_num:02d} / 13"
        p_n.font.size = Pt(10)
        p_n.font.bold = True
        p_n.font.color.rgb = COLOR_DIM
        p_n.font.name = "Calibri"

    # Main Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.7), Inches(0.65))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE
    p_t.font.name = "Calibri"

def add_card(slide, left, top, width, height, bg_color=COLOR_CARD, border_color=COLOR_BORDER, border_width=1):
    """Draw a stylish rounded rectangle card container."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_width)
    else:
        shape.line.fill.background()
    return shape

def add_image_card(slide, image_path, left, top, width, height, caption=""):
    """Display screenshot inside a clean elevated card frame with caption."""
    if os.path.exists(image_path):
        card_h = height + (Inches(0.4) if caption else Inches(0.1))
        # Card container
        add_card(slide, left, top, width, card_h, bg_color=COLOR_CARD_ALT, border_color=COLOR_BORDER)
        # Picture
        slide.shapes.add_picture(
            image_path,
            left + Inches(0.08),
            top + Inches(0.08),
            width - Inches(0.16),
            height - Inches(0.08)
        )
        if caption:
            tb = slide.shapes.add_textbox(left, top + height, width, Inches(0.35))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.text = caption
            p.font.size = Pt(9.5)
            p.font.italic = True
            p.font.color.rgb = COLOR_MUTED
            p.font.name = "Calibri"

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    print("[PPTX] Generating redesign: 13 slides with concise content and modern aesthetics...")

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (ONLY THE TOPIC NAME, CLEAN & HIGH IMPACT)
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1)

    # Ambient decorative geometric cards in background
    add_card(slide1, Inches(2.0), Inches(1.5), Inches(9.333), Inches(4.5), bg_color=COLOR_CARD, border_color=COLOR_BORDER_CYAN, border_width=1.5)
    
    # Top subtle glowing accent strip on card
    accent_bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.0), Inches(1.5), Inches(9.333), Inches(0.08))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = COLOR_CYAN
    accent_bar.line.fill.background()

    # Pure, prominent Topic Title Box
    title_box = slide1.shapes.add_textbox(Inches(2.4), Inches(2.3), Inches(8.533), Inches(2.8))
    tf1 = title_box.text_frame
    tf1.word_wrap = True

    # Category Pill Tag inside card
    p_tag = tf1.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    p_tag.text = "COLLEGE MICROPROJECT • DAA NYAI501"
    p_tag.font.size = Pt(13)
    p_tag.font.bold = True
    p_tag.font.color.rgb = COLOR_CYAN
    p_tag.font.name = "Calibri"

    # The Topic Name (Dominant, clean, bold)
    p_title = tf1.add_paragraph()
    p_title.alignment = PP_ALIGN.CENTER
    p_title.text = "Library Book Searching and Sorting System"
    p_title.font.size = Pt(38)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE
    p_title.font.name = "Calibri"
    p_title.space_before = Pt(16)
    p_title.space_after = Pt(16)

    # Sleek Subtitle Tag
    p_sub = tf1.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.text = "Interactive Algorithm Laboratory & Relational Management"
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = COLOR_MUTED
    p_sub.font.name = "Calibri"

    # Bottom Pill indicator
    add_card(slide1, Inches(5.3), Inches(5.0), Inches(2.733), Inches(0.45), bg_color=RGBColor(21, 31, 50), border_color=COLOR_BORDER)
    pill_box = slide1.shapes.add_textbox(Inches(5.3), Inches(5.02), Inches(2.733), Inches(0.4))
    tf_p = pill_box.text_frame
    p_p = tf_p.paragraphs[0]
    p_p.alignment = PP_ALIGN.CENTER
    p_p.text = "⚡ Binary Search & 5 Sorting Algorithms"
    p_p.font.size = Pt(10)
    p_p.font.bold = True
    p_p.font.color.rgb = COLOR_CYAN_LIGHT

    # =========================================================================
    # SLIDE 2: INTRODUCTION
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Introduction: Digital Library Automation", slide_num=2)

    # Left Column: 3 Clean Highlight Cards
    card_items = [
        ("Digital Library System", "Replaces manual paper ledgers with instant cataloging, atomic persistence, and search.", COLOR_CYAN),
        ("Why Organization Matters", "Without structured indexing, book lookups degrade to linear O(n) delay and inventory confusion.", COLOR_INDIGO),
        ("The Role of DAA", "Searching and sorting algorithms enable logarithmic O(log n) bisection and optimal catalog ordering.", COLOR_EMERALD)
    ]
    for i, (heading, text, col) in enumerate(card_items):
        y = Inches(1.5 + i * 1.7)
        add_card(slide2, Inches(0.8), y, Inches(5.8), Inches(1.5), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Color bar on card left
        cbar = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y, Inches(0.12), Inches(1.5))
        cbar.fill.solid()
        cbar.fill.fore_color.rgb = col
        cbar.line.fill.background()

        tb = slide2.shapes.add_textbox(Inches(1.1), y + Inches(0.15), Inches(5.3), Inches(1.2))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = heading
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        
        p2 = tf.add_paragraph()
        p2.text = text
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_WHITE
        p2.space_before = Pt(4)

    # Right Column: Screenshot of Book Catalog
    add_image_card(
        slide2,
        os.path.join(SCREENSHOTS_DIR, "02_book_catalog.png"),
        Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.5),
        "Figure 2.1: Live Book Catalog with Dynamic Sorting & Category Filtering"
    )

    # =========================================================================
    # SLIDE 3: PROBLEM STATEMENT
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Problem Statement: Retrieval & Management Inefficiencies", slide_num=3)

    challenges = [
        ("01", "Linear Search Degradation", "Unindexed collections require examining every book sequentially, causing O(n) worst-case delays.", COLOR_AMBER),
        ("02", "Manual Ledger Errors", "Paper registers suffer from duplicate entries, lost records, and zero input validation.", COLOR_ROSE),
        ("03", "Unsorted Repositories", "Unordered data prevents the use of Binary Search, forfeiting divide-and-conquer efficiency.", COLOR_INDIGO),
        ("04", "Lack of Algorithm Visibility", "Existing software functions as a black box with zero educational insight into algorithm steps.", COLOR_CYAN)
    ]

    coords_3 = [
        (Inches(0.8), Inches(1.6)),
        (Inches(6.8), Inches(1.6)),
        (Inches(0.8), Inches(4.3)),
        (Inches(6.8), Inches(4.3))
    ]

    for i, (num, title, desc, col) in enumerate(challenges):
        x, y = coords_3[i]
        add_card(slide3, x, y, Inches(5.7), Inches(2.3), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Badge circle for number
        badge = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x + Inches(0.25), y + Inches(0.25), Inches(0.7), Inches(0.4))
        badge.fill.solid()
        badge.fill.fore_color.rgb = col
        badge.line.fill.background()
        tf_b = badge.text_frame
        p_b = tf_b.paragraphs[0]
        p_b.alignment = PP_ALIGN.CENTER
        p_b.text = num
        p_b.font.size = Pt(12)
        p_b.font.bold = True
        p_b.font.color.rgb = COLOR_BG

        tb = slide3.shapes.add_textbox(x + Inches(1.15), y + Inches(0.2), Inches(4.3), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 4: OBJECTIVES AND SCOPE
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Project Objectives & Technical Scope", slide_num=4)

    objectives = [
        ("Multi-Field Search", "Search books by ID, Title, and Author using Linear and Binary Search.", "O(log n) Goal", COLOR_CYAN),
        ("5 Sorting Algorithms", "Real implementations of Bubble, Selection, Insertion, Merge, and Quick Sort.", "No Shortcuts", COLOR_INDIGO),
        ("Persistent SQLite CRUD", "Add, edit, view, delete, and reseed books with ACID guarantees.", "Relational DB", COLOR_EMERALD),
        ("Step-by-Step Visualizer", "Visualize comparisons, midpoint probes, range pruning, and element swaps.", "Educational", COLOR_AMBER),
        ("Empirical Benchmarking", "High-resolution CPU timers measuring operations across n = 100 to 2000.", "perf_counter_ns", COLOR_ROSE)
    ]

    for i, (title, desc, badge_txt, col) in enumerate(objectives):
        y = Inches(1.5 + i * 1.05)
        add_card(slide4, Inches(0.8), y, Inches(11.7), Inches(0.92), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Left colored indicator bar
        bar = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y, Inches(0.1), Inches(0.92))
        bar.fill.solid()
        bar.fill.fore_color.rgb = col
        bar.line.fill.background()

        tb = slide4.shapes.add_textbox(Inches(1.1), y + Inches(0.12), Inches(8.5), Inches(0.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(2)

        # Right badge chip
        badge = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.0), y + Inches(0.25), Inches(2.2), Inches(0.4))
        badge.fill.solid()
        badge.fill.fore_color.rgb = RGBColor(14, 21, 37)
        badge.line.color.rgb = col
        badge.line.width = Pt(1)
        tf_bg = badge.text_frame
        p_bg = tf_bg.paragraphs[0]
        p_bg.alignment = PP_ALIGN.CENTER
        p_bg.text = badge_txt
        p_bg.font.size = Pt(9.5)
        p_bg.font.bold = True
        p_bg.font.color.rgb = col

    # =========================================================================
    # SLIDE 5: TECHNOLOGIES USED
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Technology Stack & Core Libraries", slide_num=5)

    tech_cards = [
        ("Python 3.12+", "Backend Core & Algorithms", "Custom sorting/searching routines & high-res performance timers.", COLOR_CYAN),
        ("Flask 3.1", "Web Application Framework", "REST API routing, server-side validation, and Jinja2 rendering.", COLOR_INDIGO),
        ("SQLite 3", "Relational Database", "Zero-config persistent SQL storage with parameterized queries.", COLOR_EMERALD),
        ("Bootstrap 5 + CSS", "Modern Glassmorphism UI", "Responsive layout, 3D card tilts, and CSS keyframe animations.", COLOR_CYAN_LIGHT),
        ("Chart.js 4.4", "Dynamic Visual Graphs", "Interactive line & bar graphs for runtime and comparison scaling.", COLOR_AMBER),
        ("python-pptx", "Automated Slide Generator", "13-slide widescreen deck generator with embedded screenshots.", COLOR_ROSE)
    ]

    for i, (name, role, desc, col) in enumerate(tech_cards):
        col_idx = i % 3
        row_idx = i // 3
        x = Inches(0.8 + col_idx * 3.95)
        y = Inches(1.6 + row_idx * 2.6)

        add_card(slide5, x, y, Inches(3.8), Inches(2.35), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Top color accent on card
        top_bar = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(3.8), Inches(0.06))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = col
        top_bar.line.fill.background()

        tb = slide5.shapes.add_textbox(x + Inches(0.2), y + Inches(0.2), Inches(3.4), Inches(2.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        
        p2 = tf.add_paragraph()
        p2.text = role
        p2.font.size = Pt(10)
        p2.font.bold = True
        p2.font.color.rgb = col
        p2.space_before = Pt(2)
        
        p3 = tf.add_paragraph()
        p3.text = desc
        p3.font.size = Pt(10)
        p3.font.color.rgb = COLOR_MUTED
        p3.space_before = Pt(6)

    # =========================================================================
    # SLIDE 6: SYSTEM ARCHITECTURE AND WORKFLOW
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "System Architecture & Request Pipeline", slide_num=6)

    # Connected Flowchart Diagram Cards
    flow_steps = [
        ("1. User Client", "Web Browser\nUI Controls", COLOR_CYAN),
        ("2. Web Interface", "Bootstrap 5\nCSS Glass UI", COLOR_CYAN_LIGHT),
        ("3. Flask API", "Route Handlers\nValidation", COLOR_INDIGO),
        ("4. DAA Engines", "Searching &\nSorting Logic", COLOR_EMERALD),
        ("5. SQLite DB", "Persistent Tables\nActivity Logs", COLOR_AMBER),
        ("6. Visuals & PPT", "Chart.js Graphs\n13-Slide Deck", COLOR_WHITE)
    ]

    for i, (title, sub, col) in enumerate(flow_steps):
        x = Inches(0.8 + i * 1.95)
        y = Inches(1.8)
        add_card(slide6, x, y, Inches(1.8), Inches(1.8), bg_color=COLOR_CARD, border_color=col, border_width=1.2)

        tb = slide6.shapes.add_textbox(x + Inches(0.1), y + Inches(0.2), Inches(1.6), Inches(1.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p.alignment = PP_ALIGN.CENTER

        p2 = tf.add_paragraph()
        p2.text = sub
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = COLOR_MUTED
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(8)

        if i < len(flow_steps) - 1:
            arr_box = slide6.shapes.add_textbox(x + Inches(1.72), y + Inches(0.65), Inches(0.35), Inches(0.5))
            tf_a = arr_box.text_frame
            p_a = tf_a.paragraphs[0]
            p_a.text = "➔"
            p_a.font.size = Pt(14)
            p_a.font.color.rgb = COLOR_CYAN

    # Architecture Breakdown in 3 Clean Highlight Cards below
    arch_highlights = [
        ("Decoupled MVC Pattern", "Frontend templates, backend Flask controllers, and algorithm modules remain strictly separated.", COLOR_CYAN),
        ("Telemetry Tracking", "Every comparison and swap is captured in real-time step objects for dynamic visual playback.", COLOR_INDIGO),
        ("Safe Execution Limits", "Large benchmark arrays handle O(n²) sorting safely to ensure immediate server response.", COLOR_EMERALD)
    ]

    for i, (heading, text, col) in enumerate(arch_highlights):
        x = Inches(0.8 + i * 3.95)
        y = Inches(4.2)
        add_card(slide6, x, y, Inches(3.8), Inches(2.4), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        top_b = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(3.8), Inches(0.06))
        top_b.fill.solid()
        top_b.fill.fore_color.rgb = col
        top_b.line.fill.background()

        tb = slide6.shapes.add_textbox(x + Inches(0.2), y + Inches(0.25), Inches(3.4), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = heading
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        
        p2 = tf.add_paragraph()
        p2.text = text
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = COLOR_WHITE
        p2.space_before = Pt(6)

    # =========================================================================
    # SLIDE 7: SEARCHING ALGORITHMS
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Searching Algorithms: Linear vs Binary Search", slide_num=7)

    # Left Column: 2 Concise Comparison Cards
    add_card(slide7, Inches(0.8), Inches(1.5), Inches(5.8), Inches(2.55), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
    tb_ls = slide7.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.4), Inches(2.2))
    tf_ls = tb_ls.text_frame
    tf_ls.word_wrap = True
    p = tf_ls.paragraphs[0]
    p.text = "Linear Search (Sequential Scan)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER
    
    pts_ls = [
        "• Best: O(1)  |  Average: O(n)  |  Worst: O(n)",
        "• Inspects elements one by one from index 0 to n-1",
        "• Works on unsorted data; scans entire array for duplicates"
    ]
    for pt in pts_ls:
        p_pt = tf_ls.add_paragraph()
        p_pt.text = pt
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = COLOR_WHITE
        p_pt.space_before = Pt(4)

    add_card(slide7, Inches(0.8), Inches(4.3), Inches(5.8), Inches(2.55), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
    tb_bs = slide7.shapes.add_textbox(Inches(1.0), Inches(4.45), Inches(5.4), Inches(2.2))
    tf_bs = tb_bs.text_frame
    tf_bs.word_wrap = True
    p = tf_bs.paragraphs[0]
    p.text = "Binary Search (Interval Bisection)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    pts_bs = [
        "• Best: O(1)  |  Average: O(log n)  |  Worst: O(log n)",
        "• Requires sorted input (Order Axiom)",
        "• Evaluates midpoint mid = (low + high) // 2 and prunes half",
        "• Symmetric scans collect duplicate matches around mid"
    ]
    for pt in pts_bs:
        p_pt = tf_bs.add_paragraph()
        p_pt.text = pt
        p_pt.font.size = Pt(11)
        p_pt.font.color.rgb = COLOR_WHITE
        p_pt.space_before = Pt(3)

    # Right Column: Screenshot of Binary Search Visualization
    add_image_card(
        slide7,
        os.path.join(SCREENSHOTS_DIR, "05_binary_search_steps.png"),
        Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.7),
        "Figure 7.1: Live Binary Search Visualization with Midpoint Probe & Discarded Range"
    )

    # =========================================================================
    # SLIDE 8: SORTING ALGORITHMS
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Sorting Algorithms: 5 Custom Implementations", slide_num=8)

    # Left Column: Concise Algorithm Chips
    sort_summary = [
        ("Bubble Sort (Optimized)", "O(n) Best • O(n²) Worst", "Early-exit flag terminates when zero swaps occur.", COLOR_ROSE),
        ("Selection Sort", "O(n²) All Cases", "Repeatedly locates minimum in unsorted suffix.", COLOR_AMBER),
        ("Insertion Sort", "O(n) Best • O(n²) Worst", "Maintains sorted prefix; excellent on small lists.", COLOR_INDIGO_LIGHT),
        ("Merge Sort", "O(n log n) Guaranteed", "Divide-and-conquer; O(n) auxiliary space.", COLOR_EMERALD),
        ("Quick Sort", "O(n log n) Avg", "Median-of-three pivot avoids quadratic worst case.", COLOR_CYAN)
    ]

    for i, (s_name, s_comp, s_desc, col) in enumerate(sort_summary):
        y = Inches(1.5 + i * 1.05)
        add_card(slide8, Inches(0.8), y, Inches(5.8), Inches(0.92), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Color bar
        cbar = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y, Inches(0.08), Inches(0.92))
        cbar.fill.solid()
        cbar.fill.fore_color.rgb = col
        cbar.line.fill.background()

        tb = slide8.shapes.add_textbox(Inches(1.0), y + Inches(0.1), Inches(5.5), Inches(0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"{s_name} — "
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE
        
        run_comp = p.add_run()
        run_comp.text = s_comp
        run_comp.font.bold = True
        run_comp.font.color.rgb = col

        p2 = tf.add_paragraph()
        p2.text = s_desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(2)

    # Right Column: Screenshot of Sorting Lab
    add_image_card(
        slide8,
        os.path.join(SCREENSHOTS_DIR, "07_sorting_lab.png"),
        Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.7),
        "Figure 8.1: Sorting Laboratory Visualizer with Array Bars & Metrics"
    )

    # =========================================================================
    # SLIDE 9: DATABASE DESIGN AND BOOK MANAGEMENT
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Database Schema & CRUD Durability", slide_num=9)

    # Left Column: Concise Schema & CRUD Highlights
    add_card(slide9, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.2), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
    tb_db = slide9.shapes.add_textbox(Inches(1.1), Inches(1.7), Inches(5.2), Inches(4.8))
    tf_db = tb_db.text_frame
    tf_db.word_wrap = True
    
    p = tf_db.paragraphs[0]
    p.text = "Relational SQLite Storage"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    db_points = [
        ("Indexed Primary Keys:", "book_id, title, author, and category are indexed for fast retrieval."),
        ("Normalized Fields:", "Stores Book ID, Title, Author, Category, Year, ISBN, and Status."),
        ("Unique Constraints:", "Duplicate Book IDs are rejected with clean UI feedback."),
        ("Audit Logging:", "Table activity_logs tracks all Add, Edit, Delete, Search, and Sort events."),
        ("Demonstration Seeding:", "Pre-seeded with 24 realistic academic books; reseedable on demand.")
    ]
    for h, txt in db_points:
        p_pt = tf_db.add_paragraph()
        p_pt.text = f"{h} {txt}"
        p_pt.font.size = Pt(10.5)
        p_pt.font.color.rgb = COLOR_WHITE
        p_pt.space_before = Pt(8)

    # Right Column: Screenshot of Add Book Form
    add_image_card(
        slide9,
        os.path.join(SCREENSHOTS_DIR, "03_add_book.png"),
        Inches(7.0), Inches(1.5), Inches(5.5), Inches(4.7),
        "Figure 9.1: Validated Book Creation Interface with Unique ID Enforcement"
    )

    # =========================================================================
    # SLIDE 10: IMPLEMENTATION AND LIVE DEMONSTRATION
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Live Demonstration: Search & Sort Results", slide_num=10)

    # Side-by-Side Screenshots with compact callout
    add_image_card(
        slide10,
        os.path.join(SCREENSHOTS_DIR, "06_search_result.png"),
        Inches(0.8), Inches(1.5), Inches(5.7), Inches(3.8),
        "Figure 10.1: Search Output Card with Matched Metadata & Comparison Count"
    )

    add_image_card(
        slide10,
        os.path.join(SCREENSHOTS_DIR, "08_sorting_result.png"),
        Inches(6.8), Inches(1.5), Inches(5.7), Inches(3.8),
        "Figure 10.2: Sorted Array Output with Green Wave & Pre/Post Tables"
    )

    # Bottom Highlight Banner
    add_card(slide10, Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.3), bg_color=COLOR_CARD, border_color=COLOR_BORDER_CYAN)
    tb_demo = slide10.shapes.add_textbox(Inches(1.1), Inches(5.8), Inches(11.1), Inches(1.1))
    tf_demo = tb_demo.text_frame
    tf_demo.word_wrap = True
    p = tf_demo.paragraphs[0]
    p.text = "Key Live Demonstration Observations:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    p2 = tf_demo.add_paragraph()
    p2.text = "• Binary Search completed in 4 comparisons on 24 books vs up to 24 comparisons for Linear Search.\n• Quick Sort achieved minimal swaps via median-of-three, and Bubble Sort demonstrated early exit on sorted data."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = COLOR_WHITE
    p2.space_before = Pt(3)

    # =========================================================================
    # SLIDE 11: TESTING AND PERFORMANCE ANALYSIS
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Empirical Benchmarking & Test Validation", slide_num=11)

    # Left Column: Concise Metrics Card
    add_card(slide11, Inches(0.8), Inches(1.5), Inches(5.4), Inches(5.2), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
    tb_t = slide11.shapes.add_textbox(Inches(1.1), Inches(1.7), Inches(4.8), Inches(4.8))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True

    p = tf_t.paragraphs[0]
    p.text = "91 / 91 Unit Tests Passed"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLOR_EMERALD

    test_bullets = [
        ("Ground-Truth Correctness:", "All 5 sorting algorithms verified against Python's sorted() across random, sorted, and reverse inputs."),
        ("Edge Case Safety:", "Empty datasets, duplicate keys, negative IDs, and single elements pass cleanly."),
        ("Nanosecond Timer:", "Benchmarking engine uses time.perf_counter_ns() across n = 100 to 2,000."),
        ("Theory vs Reality:", "Measured runtimes closely mirror theoretical curves: O(log n) stays flat, O(n²) rises quadratically.")
    ]
    for b_title, b_desc in test_bullets:
        p_b = tf_t.add_paragraph()
        p_b.text = f"{b_title} {b_desc}"
        p_b.font.size = Pt(10.5)
        p_b.font.color.rgb = COLOR_WHITE
        p_b.space_before = Pt(7)

    # Right Column: Performance Analytics Screenshot
    add_image_card(
        slide11,
        os.path.join(SCREENSHOTS_DIR, "10_performance_analytics.png"),
        Inches(6.6), Inches(1.5), Inches(5.9), Inches(4.7),
        "Figure 11.1: Empirical Benchmark Graphs Comparing Real Runtimes & Comparisons"
    )

    # =========================================================================
    # SLIDE 12: RESULTS, LIMITATIONS, AND FUTURE SCOPE
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Verified Results, Constraints & Future Scope", slide_num=12)

    summary_columns = [
        ("Verified Results", [
            "• Full working Flask & SQLite app",
            "• 7 custom DAA algorithms implemented",
            "• Dynamic visualizers with speed slider",
            "• 91/91 passing automated pytest cases",
            "• Auto-generated 13-slide PowerPoint"
        ], COLOR_CYAN),
        ("Current Limitations", [
            "• Local SQLite single-user concurrency",
            "• In-browser animation capped at 150 steps",
            "• Single administrator role without RBAC",
            "• Wall-clock timing subject to OS jitter"
        ], COLOR_AMBER),
        ("Future Scope", [
            "• Role-Based Access (Admin / Student)",
            "• Barcode & RFID scanner hardware",
            "• Cloud migration (PostgreSQL + Redis)",
            "• Book reservation & automatic fines",
            "• AVL Tree & Trie prefix search"
        ], COLOR_EMERALD)
    ]

    for i, (col_title, items, col) in enumerate(summary_columns):
        x = Inches(0.8 + i * 3.95)
        y = Inches(1.6)
        add_card(slide12, x, y, Inches(3.8), Inches(5.1), bg_color=COLOR_CARD, border_color=COLOR_BORDER)
        
        # Top Accent Strip
        tbar = slide12.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(3.8), Inches(0.06))
        tbar.fill.solid()
        tbar.fill.fore_color.rgb = col
        tbar.line.fill.background()

        tb = slide12.shapes.add_textbox(x + Inches(0.2), y + Inches(0.25), Inches(3.4), Inches(4.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = col_title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = col

        for item in items:
            p_i = tf.add_paragraph()
            p_i.text = item
            p_i.font.size = Pt(11)
            p_i.font.color.rgb = COLOR_WHITE
            p_i.space_before = Pt(8)

    # =========================================================================
    # SLIDE 13: CONCLUSION & TEAM MEMBERS (THANK YOU)
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide13)

    # Central Hero Thank You Card
    add_card(slide13, Inches(1.2), Inches(0.8), Inches(10.933), Inches(5.9), bg_color=COLOR_CARD, border_color=COLOR_BORDER_CYAN, border_width=1.5)

    # Top accent bar
    top_bar = slide13.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(0.8), Inches(10.933), Inches(0.08))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_CYAN
    top_bar.line.fill.background()

    tb13 = slide13.shapes.add_textbox(Inches(1.5), Inches(1.1), Inches(10.333), Inches(5.3))
    tf13 = tb13.text_frame
    tf13.word_wrap = True

    p = tf13.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = "Thank You!"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = COLOR_CYAN

    p_t = tf13.add_paragraph()
    p_t.alignment = PP_ALIGN.CENTER
    p_t.text = "Library Book Searching and Sorting System"
    p_t.font.size = Pt(20)
    p_t.font.bold = True
    p_t.font.color.rgb = COLOR_WHITE
    p_t.space_before = Pt(6)
    p_t.space_after = Pt(10)

    # Key Takeaways Box
    p_k = tf13.add_paragraph()
    p_k.alignment = PP_ALIGN.CENTER
    p_k.text = "Key Takeaways: Theoretical DAA principles (bisection, divide-and-conquer, Big-O) translate directly\ninto massive real-world performance gains in database and inventory engineering."
    p_k.font.size = Pt(11.5)
    p_k.font.color.rgb = COLOR_MUTED
    p_k.space_after = Pt(16)

    # Team Members Block
    p_grp = tf13.add_paragraph()
    p_grp.alignment = PP_ALIGN.CENTER
    p_grp.text = "PROJECT TEAM (DIVISION D • GROUP 5):"
    p_grp.font.size = Pt(12)
    p_grp.font.bold = True
    p_grp.font.color.rgb = COLOR_CYAN
    p_grp.space_after = Pt(6)

    team_members = [
        "1. S. V. P. K. H. Rama Chandra Varma",
        "2. S. SHASHU",
        "3. A. PRANIL",
        "4. N. SAI MOHAN REDDY"
    ]
    p_team = tf13.add_paragraph()
    p_team.alignment = PP_ALIGN.CENTER
    p_team.text = "   •   ".join(team_members[:2]) + "\n" + "   •   ".join(team_members[2:])
    p_team.font.size = Pt(12)
    p_team.font.bold = True
    p_team.font.color.rgb = COLOR_WHITE
    p_team.space_after = Pt(14)

    p_uni = tf13.add_paragraph()
    p_uni.alignment = PP_ALIGN.CENTER
    p_uni.text = "Sandip University • School of Computer Sciences and Engineering\nDepartment of Artificial Intelligence and Machine Learning"
    p_uni.font.size = Pt(11)
    p_uni.font.italic = True
    p_uni.font.color.rgb = COLOR_DIM

    prs.save(OUTPUT_PPTX)
    print(f"[PPTX] Saved redesigned presentation to: {OUTPUT_PPTX}")
    print(f"[PPTX] Verified total slide count: {len(prs.slides)}")
    return len(prs.slides)

if __name__ == '__main__':
    count = build_presentation()
    assert count == 13, f"Expected 13 slides, found {count}"
    print(f"[PPTX] Successfully verified exactly {count} slides!")
