import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation with 16:9 Widescreen (13.333 x 7.5 inches)
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Color Palette Definitions (Professional University Navy & Slate Blue)
NAVY_DARK = RGBColor(15, 37, 55)       # #0F2537 - Primary Headers & Titles
NAVY_CARD = RGBColor(24, 49, 83)       # #183153 - Dark Card Fill
BLUE_ACCENT = RGBColor(37, 99, 175)    # #2563AF - Key Highlights & Active Accents
BLUE_SLATE = RGBColor(74, 144, 226)    # #4A90E2 - Sub-headers & Secondary Accents
ICE_BG = RGBColor(244, 247, 251)       # #F4F7FB - Soft Background Card Fill
WHITE = RGBColor(255, 255, 255)        # Pure White
TEXT_DARK = RGBColor(33, 43, 54)       # #212B36 - Body Text
TEXT_MUTED = RGBColor(99, 115, 129)    # #637381 - Subtitles & Captions
BORDER_COLOR = RGBColor(218, 225, 233) # Subtle Card Outlines
GREEN_ACCENT = RGBColor(16, 149, 93)   # Status badges & Manager tier
AMBER_ACCENT = RGBColor(217, 119, 6)   # Warning badges & Problem alerts

FONT_HEADING = "Segoe UI"
FONT_BODY = "Segoe UI"

def set_slide_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, stage_badge, title_text, subtitle_text):
    # Badge (Top category)
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(3.2), Inches(0.3))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(235, 243, 250)
    badge.line.color.rgb = BLUE_ACCENT
    badge.line.width = Pt(1)
    tf_b = badge.text_frame
    tf_b.word_wrap = True
    tf_b.margin_left = tf_b.margin_right = tf_b.margin_top = tf_b.margin_bottom = 0
    p_b = tf_b.paragraphs[0]
    p_b.text = stage_badge.upper()
    p_b.font.name = FONT_HEADING
    p_b.font.size = Pt(9.5)
    p_b.font.bold = True
    p_b.font.color.rgb = BLUE_ACCENT
    p_b.alignment = PP_ALIGN.CENTER

    # Main Title
    tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.733), Inches(0.75))
    tf = tx_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title_text
    p1.font.name = FONT_HEADING
    p1.font.size = Pt(22)
    p1.font.bold = True
    p1.font.color.rgb = NAVY_DARK

    p2 = tf.add_paragraph()
    p2.text = subtitle_text
    p2.font.name = FONT_BODY
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_MUTED

def add_footer(slide, current_slide, total_slides=7):
    footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
    tf = footer_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = f"WorkforcePlan — Employee Leave & Workforce Availability Planning Platform  |  BE CSE Major Project  |  Slide {current_slide} of {total_slides}"
    p.font.name = FONT_BODY
    p.font.size = Pt(9)
    p.font.color.rgb = TEXT_MUTED

def create_card(slide, left, top, width, height, bg_color=WHITE, border_color=BORDER_COLOR, shape_type=MSO_SHAPE.ROUNDED_RECTANGLE):
    card = slide.shapes.add_shape(shape_type, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()
    return card

# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
slide1 = prs.slides.add_slide(blank_layout)
set_slide_background(slide1, WHITE)

# Decorative left accent strip
strip = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.4), Inches(7.5))
strip.fill.solid()
strip.fill.fore_color.rgb = BLUE_ACCENT
strip.line.fill.background()

# Title Card Container
t_card = create_card(slide1, Inches(0.8), Inches(0.6), Inches(11.733), Inches(3.2), bg_color=NAVY_DARK, border_color=None)

# Title Text Frame
tf1 = t_card.text_frame
tf1.word_wrap = True
tf1.margin_left = Inches(0.5)
tf1.margin_right = Inches(0.5)
tf1.margin_top = Inches(0.4)

p_deg = tf1.paragraphs[0]
p_deg.text = "BACHELOR OF ENGINEERING IN COMPUTER SCIENCE & ENGINEERING"
p_deg.font.name = FONT_HEADING
p_deg.font.size = Pt(11)
p_deg.font.bold = True
p_deg.font.color.rgb = BLUE_SLATE

p_proj = tf1.add_paragraph()
p_proj.text = "Employee Leave & Workforce Availability\nPlanning Platform"
p_proj.font.name = FONT_HEADING
p_proj.font.size = Pt(28)
p_proj.font.bold = True
p_proj.font.color.rgb = WHITE
p_proj.space_before = Pt(8)
p_proj.space_after = Pt(8)

p_sub = tf1.add_paragraph()
p_sub.text = "An Automated Operational Capacity, Conflict Detection & Concurrency-Serialized Leave Management System"
p_sub.font.name = FONT_BODY
p_sub.font.size = Pt(13)
p_sub.font.color.rgb = RGBColor(200, 215, 230)

# Lower Split Cards for Project Metadata
# Student Team Card (Left)
card_team = create_card(slide1, Inches(0.8), Inches(4.05), Inches(5.7), Inches(2.85), bg_color=ICE_BG, border_color=BORDER_COLOR)
tf_team = card_team.text_frame
tf_team.word_wrap = True
tf_team.margin_left = tf_team.margin_right = tf_team.margin_top = Inches(0.3)

p_th = tf_team.paragraphs[0]
p_th.text = "PROJECT TEAM (CANDIDATES)"
p_th.font.name = FONT_HEADING
p_th.font.size = Pt(11)
p_th.font.bold = True
p_th.font.color.rgb = BLUE_ACCENT
p_th.space_after = Pt(6)

team_members = [
    ("Student 1: [Student Name 1]", "USN: [1XX22CS001]"),
    ("Student 2: [Student Name 2]", "USN: [1XX22CS002]"),
    ("Student 3: [Student Name 3]", "USN: [1XX22CS003]"),
    ("Student 4: [Student Name 4]", "USN: [1XX22CS004]")
]
for name, usn in team_members:
    p = tf_team.add_paragraph()
    p.text = f"• {name}  |  {usn}"
    p.font.name = FONT_BODY
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_DARK
    p.space_after = Pt(3)

# Guidance & Department Card (Right)
card_guide = create_card(slide1, Inches(6.833), Inches(4.05), Inches(5.7), Inches(2.85), bg_color=ICE_BG, border_color=BORDER_COLOR)
tf_guide = card_guide.text_frame
tf_guide.word_wrap = True
tf_guide.margin_left = tf_guide.margin_right = tf_guide.margin_top = Inches(0.3)

p_gh = tf_guide.paragraphs[0]
p_gh.text = "PROJECT GUIDANCE & INSTITUTION"
p_gh.font.name = FONT_HEADING
p_gh.font.size = Pt(11)
p_gh.font.bold = True
p_gh.font.color.rgb = BLUE_ACCENT
p_gh.space_after = Pt(6)

guide_details = [
    ("Internal Project Guide:", "[Guide Name, M.Tech, Ph.D., Designation]"),
    ("Department:", "Department of Computer Science & Engineering"),
    ("Institution / College:", "[Engineering College / University Name]"),
    ("Academic Year:", "2025 – 2026  |  Final Year Major Project Phase II")
]
for label, val in guide_details:
    p = tf_guide.add_paragraph()
    p.text = f"{label} "
    p.font.name = FONT_HEADING
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = NAVY_DARK
    
    run = p.add_run()
    run.text = val
    run.font.name = FONT_BODY
    run.font.bold = False
    run.font.color.rgb = TEXT_DARK
    p.space_after = Pt(4)

slide1.notes_slide.notes_text_frame.text = (
    "Good morning respected evaluators, project coordinator, and internal guide. "
    "We are presenting our BE Computer Science Major Project titled 'Employee Leave & Workforce Availability Planning Platform'. "
    "In this presentation, we will walk you through the four core software engineering stages: "
    "Project Requirement Analysis, Database Design, Synopsis Preparation, and Project Development, followed by our verified test results and conclusions."
)

# ==============================================================================
# SLIDE 2: PROJECT OVERVIEW
# ==============================================================================
slide2 = prs.slides.add_slide(blank_layout)
set_slide_background(slide2, WHITE)
add_header(slide2, "Project Overview", "Problem Statement, Proposed Solution & User Ecosystem", 
           "Bridging administrative leave tracking with active operational headcount constraints")
add_footer(slide2, 2)

# Left Column: Problem & Proposed Solution (Width: 5.7 in)
p_box = create_card(slide2, Inches(0.8), Inches(1.6), Inches(5.7), Inches(2.55), bg_color=ICE_BG)
tf_p = p_box.text_frame
tf_p.word_wrap = True
tf_p.margin_left = tf_p.margin_right = tf_p.margin_top = Inches(0.25)
p = tf_p.paragraphs[0]
p.text = "THE PROBLEM: DECOUPLED LEAVE ACCOUNTING"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = AMBER_ACCENT
p.space_after = Pt(4)

bullets_p = [
    "Siloed Quota Management: Conventional systems only verify accrued balances without projecting shift coverage.",
    "Approval Race Conditions: Concurrent approvals across supervisors trigger sudden departmental understaffing.",
    "Working Calendar Inconsistencies: Inaccurate balance deductions caused by mismatched holidays and shift workweeks.",
    "Unmonitored Overrides: Lack of auditable frameworks for approving leaves during operational staffing deficits."
]
for b in bullets_p:
    bp = tf_p.add_paragraph()
    bp.text = f"• {b}"
    bp.font.size = Pt(9.5)
    bp.font.color.rgb = TEXT_DARK
    bp.space_after = Pt(2)

s_box = create_card(slide2, Inches(0.8), Inches(4.3), Inches(5.7), Inches(2.6), bg_color=ICE_BG)
tf_s = s_box.text_frame
tf_s.word_wrap = True
tf_s.margin_left = tf_s.margin_right = tf_s.margin_top = Inches(0.25)
p = tf_s.paragraphs[0]
p.text = "PROPOSED SOLUTION & OBJECTIVES"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = BLUE_ACCENT
p.space_after = Pt(4)

bullets_s = [
    "Automated Conflict Engine: Simulates daily department availability against headcount rules prior to approval.",
    "Concurrency Serialization: Pessimistic database locking (PESSIMISTIC_WRITE) serializes simultaneous approvals.",
    "Working-Day Math: Centralized resolver excludes holidays and custom weekends from duration deductions.",
    "Transactional Balance Ledger: Append-only transaction ledger with previous, changed, and resulting balances."
]
for b in bullets_s:
    bp = tf_s.add_paragraph()
    bp.text = f"• {b}"
    bp.font.size = Pt(9.5)
    bp.font.color.rgb = TEXT_DARK
    bp.space_after = Pt(2)

# Right Column: Intended Users & Responsibilities (Width: 5.7 in)
u_box = create_card(slide2, Inches(6.833), Inches(1.6), Inches(5.7), Inches(5.3), bg_color=WHITE, border_color=BORDER_COLOR)
tf_u = u_box.text_frame
tf_u.word_wrap = True
tf_u.margin_left = tf_u.margin_right = tf_u.margin_top = Inches(0.25)

p = tf_u.paragraphs[0]
p.text = "USER ROLES & OPERATIONAL RESPONSIBILITIES"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(8)

roles = [
    ("Employee (Self-Service)", BLUE_ACCENT, [
        "Submits multi-day and half-day leave applications with reasons.",
        "Transparently tracks annual quotas, carried-forward days, and history.",
        "Pre-validates balance sufficiency; cancels pending or approved leaves.",
        "Ownership Boundary: Access strictly restricted to personal records."
    ]),
    ("Department Manager (Supervisory)", GREEN_ACCENT, [
        "Inspects real-time team availability rosters and 14-day leave horizons.",
        "Evaluates simulated shortage conflicts (None, Warning, Critical).",
        "Approves or rejects direct reports' requests with mandatory comments.",
        "Applies advisory overrides with mandatory justification; no self-approval."
    ]),
    ("HR Administrator (Governance)", NAVY_DARK, [
        "Manages department master records, employee profiles, and roles.",
        "Defines leave types, annual policies, and organization holiday calendars.",
        "Configures department staffing rules (minimum headcount & percentages).",
        "Executes manual adjustments and audits system-wide transactional logs."
    ])
]

for title, color, items in roles:
    rp = tf_u.add_paragraph()
    rp.text = title
    rp.font.bold = True
    rp.font.size = Pt(10.5)
    rp.font.color.rgb = color
    rp.space_before = Pt(4)
    rp.space_after = Pt(2)
    for it in items:
        itp = tf_u.add_paragraph()
        itp.text = f"  • {it}"
        itp.font.size = Pt(9)
        itp.font.color.rgb = TEXT_DARK
        itp.space_after = Pt(1)

slide2.notes_slide.notes_text_frame.text = (
    "Slide 2 outlines the problem context and our core architectural response. "
    "Traditional enterprise leave portals suffer from disconnected administrative silos: an employee can easily obtain approval "
    "for leave simply because they have remaining vacation days, even if their entire department is already scheduled off on that same date. "
    "Furthermore, approval race conditions occur when two supervisors approve leaves concurrently without serialization. "
    "WorkforcePlan resolves this by integrating a conflict engine and pessimistic database locking directly into the approval lifecycle. "
    "We have clearly defined three distinct user tiers: regular employees, department managers, and HR administrators, each with rigid authorization boundaries."
)

# ==============================================================================
# SLIDE 3: PROJECT REQUIREMENT ANALYSIS (STAGE 1)
# ==============================================================================
slide3 = prs.slides.add_slide(blank_layout)
set_slide_background(slide3, WHITE)
add_header(slide3, "Stage 1: Requirement Analysis", "Functional & Non-Functional Specifications", 
           "Translating academic guidelines and operational constraints into verifiable software modules")
add_footer(slide3, 3)

# Top Banner: Purpose of Requirement Analysis
ra_banner = create_card(slide3, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.65), bg_color=ICE_BG, border_color=BORDER_COLOR)
tf_rab = ra_banner.text_frame
tf_rab.word_wrap = True
tf_rab.margin_left = Inches(0.2)
tf_rab.margin_top = Inches(0.1)
p = tf_rab.paragraphs[0]
p.text = "Role of Requirement Analysis: Formalizes functional features (12 modular domains) and non-functional guarantees: ACID transactional consistency, pessimistic locking for race-condition prevention, sub-second availability calculation, and RBAC data ownership."
p.font.size = Pt(9.5)
p.font.color.rgb = TEXT_DARK

# Left Box: 12 Functional Modules (Width: 6.0 in)
mod_box = create_card(slide3, Inches(0.8), Inches(2.3), Inches(6.0), Inches(4.6), bg_color=WHITE, border_color=BORDER_COLOR)
tf_mod = mod_box.text_frame
tf_mod.word_wrap = True
tf_mod.margin_left = tf_mod.margin_right = tf_mod.margin_top = Inches(0.2)
p = tf_mod.paragraphs[0]
p.text = "PROFESSOR'S 12 FUNCTIONAL MODULES (COVERAGE)"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

modules_list = [
    ("M1: Employee Management", "Directory, profiles, manager hierarchy & self-reporting guards."),
    ("M2: Leave Policy Management", "Quotas, carry-forward, specificity scoring (Policy approval rules: future)."),
    ("M3: Leave Type Management", "Paid/unpaid flags, max consecutive day caps, medical certificate flags."),
    ("M4: Leave Balance Management", "Idempotent annual grants (GRANT-*) & transactional balance ledger."),
    ("M5: Leave Request Management", "Multi/half-day requests, holiday duration math & deferred deductions."),
    ("M6: Approval Management", "Manager/HR routing, decisions, comments & rejection reasons preserved."),
    ("M7: Team Availability Management", "Daily active capacity snapshot, 1.0 / 0.5 absence weights."),
    ("M8: Conflict Detection Engine", "Pre-approval capacity simulation: None, Warning, Critical Shortage."),
    ("M9: Holiday Calendar Management", "Centralized company holidays excluded from duration deductions."),
    ("M10: Leave Adjustment Management", "Dedicated manual credits/debits tracked separately (ADJ-*)."),
    ("M11: Workforce Dashboard", "Shortage metrics, on-duty table, 14-day forward overlapping horizon."),
    ("M12: Audit History", "System-wide immutable audit trail recording actor, action, timestamp.")
]
for code, desc in modules_list:
    mp = tf_mod.add_paragraph()
    mp.text = f"• {code}: "
    mp.font.name = FONT_HEADING
    mp.font.bold = True
    mp.font.size = Pt(8.5)
    mp.font.color.rgb = BLUE_ACCENT
    r = mp.add_run()
    r.text = desc
    r.font.name = FONT_BODY
    r.font.bold = False
    r.font.color.rgb = TEXT_DARK
    mp.space_after = Pt(1)

# Right Box: Use Case Diagram Container (Width: 5.4 in)
uc_box = create_card(slide3, Inches(7.133), Inches(2.3), Inches(5.4), Inches(4.6), bg_color=ICE_BG, border_color=BORDER_COLOR)

# Distinct Title Textbox (No centered ghost text)
uc_title_box = slide3.shapes.add_textbox(Inches(7.3), Inches(2.38), Inches(5.0), Inches(0.3))
tf_uct = uc_title_box.text_frame
tf_uct.word_wrap = True
tf_uct.margin_left = tf_uct.margin_right = tf_uct.margin_top = tf_uct.margin_bottom = 0
p = tf_uct.paragraphs[0]
p.text = "EDITABLE USE-CASE & ACTOR INTERACTION MODEL"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY_DARK

# Actor 1: Employee
a1 = create_card(slide3, Inches(7.3), Inches(2.8), Inches(1.4), Inches(0.85), bg_color=WHITE, border_color=BLUE_ACCENT)
a1.text_frame.word_wrap = True
a1.text_frame.margin_top = Inches(0.12)
p = a1.text_frame.paragraphs[0]
p.text = "EMPLOYEE\n(Self-Service)"
p.font.size = Pt(8.5)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.font.color.rgb = NAVY_DARK

# Actor 2: Manager
a2 = create_card(slide3, Inches(7.3), Inches(4.05), Inches(1.4), Inches(0.85), bg_color=WHITE, border_color=GREEN_ACCENT)
a2.text_frame.word_wrap = True
a2.text_frame.margin_top = Inches(0.12)
p = a2.text_frame.paragraphs[0]
p.text = "DEPT MANAGER\n(Approval Tier)"
p.font.size = Pt(8.5)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.font.color.rgb = NAVY_DARK

# Actor 3: HR Admin
a3 = create_card(slide3, Inches(7.3), Inches(5.45), Inches(1.4), Inches(0.85), bg_color=WHITE, border_color=NAVY_DARK)
a3.text_frame.word_wrap = True
a3.text_frame.margin_top = Inches(0.12)
p = a3.text_frame.paragraphs[0]
p.text = "HR ADMIN\n(Governance)"
p.font.size = Pt(8.5)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.font.color.rgb = NAVY_DARK

# Directional Connector Arrows
def add_arrow(slide, left, top):
    arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left, top, Inches(0.28), Inches(0.18))
    arr.fill.solid()
    arr.fill.fore_color.rgb = BLUE_ACCENT
    arr.line.fill.background()
    return arr

add_arrow(slide3, Inches(8.8), Inches(3.13))
add_arrow(slide3, Inches(8.8), Inches(4.45))
add_arrow(slide3, Inches(8.8), Inches(5.82))

# Functional Blocks (Right)
f1 = create_card(slide3, Inches(9.18), Inches(2.75), Inches(3.2), Inches(0.95), bg_color=WHITE, border_color=BORDER_COLOR)
f1.text_frame.word_wrap = True
f1.text_frame.margin_left = Inches(0.12)
f1.text_frame.margin_top = Inches(0.08)
p = f1.text_frame.paragraphs[0]
p.text = "UC-1: Apply / Cancel Leave & Check Balances\n• Pre-checks balance, max duration & holiday math\n• Overlap collision detection against pending/approved"
p.font.size = Pt(7.8)
p.font.color.rgb = TEXT_DARK

f2 = create_card(slide3, Inches(9.18), Inches(3.95), Inches(3.2), Inches(1.2), bg_color=WHITE, border_color=BORDER_COLOR)
f2.text_frame.word_wrap = True
f2.text_frame.margin_left = Inches(0.12)
f2.text_frame.margin_top = Inches(0.08)
p = f2.text_frame.paragraphs[0]
p.text = "UC-2: Capacity Simulation & Serialized Approval\n• Evaluates daily headcount vs. staffing threshold\n• Acquires Pessimistic Lock on Department row\n• Mandatory written override justification"
p.font.size = Pt(7.8)
p.font.color.rgb = TEXT_DARK

f3 = create_card(slide3, Inches(9.18), Inches(5.35), Inches(3.2), Inches(1.2), bg_color=WHITE, border_color=BORDER_COLOR)
f3.text_frame.word_wrap = True
f3.text_frame.margin_left = Inches(0.12)
f3.text_frame.margin_top = Inches(0.08)
p = f3.text_frame.paragraphs[0]
p.text = "UC-3: Organization, Policy & Audit Governance\n• Configure department minimum staffing rules\n• Idempotent balance grants & manual adjustments\n• Inspect system-wide immutable audit trail"
p.font.size = Pt(7.8)
p.font.color.rgb = TEXT_DARK

slide3.notes_slide.notes_text_frame.text = (
    "Stage 1 covers Project Requirement Analysis. "
    "We analyzed the professor's 12 functional modules, systematically mapping each requirement to a domain service. "
    "Notice Module 2 (Leave Policy Management): the quota calculation, carry-forward rules, minimum service days, and specificity engine are fully complete; "
    "however, policy-level approval chains are handled globally via manager/HR workflow, keeping future customization explicitly open. "
    "On the right, our editable use-case diagram illustrates how the three actors interact with our core capabilities: "
    "employees submit requests with automated balance checks; managers evaluate simulated roster capacity under database lock; "
    "and HR administrators manage organization-wide staffing rules, balances, and audit logs."
)

# ==============================================================================
# SLIDE 4: DATABASE DESIGN (STAGE 2)
# ==============================================================================
slide4 = prs.slides.add_slide(blank_layout)
set_slide_background(slide4, WHITE)
add_header(slide4, "Stage 2: Database Design", "Relational Schema, Integrity Constraints & Entity-Relationship Model", 
           "Engineered in MySQL 8.0 ensuring 3NF normalization, transactional integrity, and pessimistic locking")
add_footer(slide4, 4)

# Top Banner: Purpose of Database Design
db_banner = create_card(slide4, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.65), bg_color=ICE_BG, border_color=BORDER_COLOR)
tf_dbb = db_banner.text_frame
tf_dbb.word_wrap = True
tf_dbb.margin_left = Inches(0.2)
tf_dbb.margin_top = Inches(0.1)
p = tf_dbb.paragraphs[0]
p.text = "Purpose of Database Design: Translates domain entities into a normalized 3NF relational schema in MySQL 8.0. Enforces primary/foreign keys, unique compound indexes (e.g. employee + type + year), idempotency keys, and explicit row-level locking capabilities."
p.font.size = Pt(9.5)
p.font.color.rgb = TEXT_DARK

# Left Summary Box: Schema Details (Width: 3.6 in)
sch_box = create_card(slide4, Inches(0.8), Inches(2.3), Inches(3.6), Inches(4.6), bg_color=WHITE, border_color=BORDER_COLOR)
tf_sch = sch_box.text_frame
tf_sch.word_wrap = True
tf_sch.margin_left = tf_sch.margin_right = tf_sch.margin_top = Inches(0.2)
p = tf_sch.paragraphs[0]
p.text = "VERIFIED ENTITIES & RELATIONS"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

schema_points = [
    ("Department (1:N) Employee", "Organizes workforce; targets of PESSIMISTIC_WRITE lock."),
    ("Department (1:1) StaffingRule", "Configures min headcount, min staff %, and strict mode."),
    ("Employee (Self-FK) Manager", "Reporting hierarchy; disallows self-reporting & circular loops."),
    ("Employee (1:1) UserAccount", "Stores BCrypt password, activation token, failed attempt count."),
    ("Employee (1:N) LeaveBalance", "Accumulates annual quotas, carry-forward, credits, debits."),
    ("LeaveBalance (1:N) LeaveTx", "Append-only transactional ledger with previous/resulting balances."),
    ("Employee (1:N) LeaveRequest", "Stores request dates, duration, approver, comments, override notes."),
    ("LeaveType (1:N) LeavePolicy", "Defines quotas & specificity (Dept > EmploymentType > Global)."),
    ("SystemAuditEvents", "Standalone immutable log: actor, action, entity, dept, timestamp.")
]
for title, desc in schema_points:
    sp = tf_sch.add_paragraph()
    sp.text = f"• {title}: "
    sp.font.bold = True
    sp.font.size = Pt(8.2)
    sp.font.color.rgb = BLUE_ACCENT
    r = sp.add_run()
    r.text = desc
    r.font.bold = False
    r.font.color.rgb = TEXT_DARK
    sp.space_after = Pt(1)

# Right Box: Editable ER Diagram Container (Width: 7.8 in)
er_box = create_card(slide4, Inches(4.733), Inches(2.3), Inches(7.8), Inches(4.6), bg_color=ICE_BG, border_color=BORDER_COLOR)

# Distinct Title Textbox (No ghost text)
er_title_box = slide4.shapes.add_textbox(Inches(4.9), Inches(2.38), Inches(7.4), Inches(0.3))
tf_ert = er_title_box.text_frame
tf_ert.word_wrap = True
tf_ert.margin_left = tf_ert.margin_right = tf_ert.margin_top = tf_ert.margin_bottom = 0
p = tf_ert.paragraphs[0]
p.text = "EDITABLE ENTITY-RELATIONSHIP (ER) RELATIONAL MODEL (MYSQL 8.0)"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY_DARK

# Helper to draw ER Entity Box
def draw_er_entity(slide, left, top, width, height, title, pk, fks, attrs):
    box = create_card(slide, left, top, width, height, bg_color=WHITE, border_color=NAVY_DARK)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.08)
    
    # Title
    p = tf.paragraphs[0]
    p.text = title.upper()
    p.font.bold = True
    p.font.size = Pt(8.5)
    p.font.color.rgb = BLUE_ACCENT
    p.space_after = Pt(2)
    
    # PK
    p_pk = tf.add_paragraph()
    p_pk.text = f"PK: {pk}"
    p_pk.font.bold = True
    p_pk.font.size = Pt(7.5)
    p_pk.font.color.rgb = NAVY_DARK
    
    # FKs
    if fks:
        p_fk = tf.add_paragraph()
        p_fk.text = f"FK: {fks}"
        p_fk.font.size = Pt(7.5)
        p_fk.font.color.rgb = BLUE_SLATE
        
    # Attrs
    if attrs:
        p_at = tf.add_paragraph()
        p_at.text = attrs
        p_at.font.size = Pt(7)
        p_at.font.color.rgb = TEXT_MUTED

# Row 1: DEPARTMENTS, STAFFING_RULES, USER_ACCOUNTS
draw_er_entity(slide4, Inches(4.9), Inches(2.75), Inches(2.2), Inches(1.15), 
               "departments", "id", None, "name [UK], description")

draw_er_entity(slide4, Inches(7.4), Inches(2.75), Inches(2.4), Inches(1.15), 
               "department_staffing_rules", "id", "department_id [1:1, UK]", "min_count, min_pct, strict, weekends")

draw_er_entity(slide4, Inches(10.1), Inches(2.75), Inches(2.2), Inches(1.15), 
               "user_accounts", "id", "employee_id [1:1, UK]", "username [UK], role, lockout, token")

# Row 2: EMPLOYEES, LEAVE_REQUESTS, LEAVE_TYPES
draw_er_entity(slide4, Inches(4.9), Inches(4.15), Inches(2.2), Inches(1.3), 
               "employees", "id", "dept_id, reporting_mgr_id", "emp_id [UK], email [UK], status, join_date")

draw_er_entity(slide4, Inches(7.4), Inches(4.15), Inches(2.4), Inches(1.3), 
               "leave_requests", "id", "emp_id, type_id, approver_id", "req_num [UK], dates, duration, status, comments, override")

draw_er_entity(slide4, Inches(10.1), Inches(4.15), Inches(2.2), Inches(1.3), 
               "leave_types", "id", None, "code [UK], name [UK], paid, max_consecutive, active")

# Row 3: LEAVE_BALANCES, LEAVE_TRANSACTIONS, LEAVE_POLICIES
draw_er_entity(slide4, Inches(4.9), Inches(5.65), Inches(2.2), Inches(1.15), 
               "leave_balances", "id", "emp_id, type_id, policy_id", "year, entitlement, carried, used, available [UK(e,t,y)]")

draw_er_entity(slide4, Inches(7.4), Inches(5.65), Inches(2.4), Inches(1.15), 
               "leave_transactions", "id", "balance_id, emp_id, type_id", "tx_type, amount, prev_bal, result_bal, idempotency [UK]")

draw_er_entity(slide4, Inches(10.1), Inches(5.65), Inches(2.2), Inches(1.15), 
               "leave_policies", "id", "leave_type_id, dept_id", "allocation, carry_fwd, min_service, specificity_score")

slide4.notes_slide.notes_text_frame.text = (
    "Stage 2 examines Database Design. "
    "All schema definitions are grounded directly in our Java JPA entity source code. "
    "Notice the referential constraints: Department has a 1-to-1 relationship with DepartmentStaffingRule and 1-to-N with Employee. "
    "Employee has a self-referencing foreign key for reporting manager hierarchy, enforced to prevent circular dependencies. "
    "LeaveBalance uses a compound unique constraint on (employee_id, leave_type_id, leave_year) to prevent duplicate allocations. "
    "LeaveTransaction acts as an immutable ledger with unique idempotency keys (such as GRANT-*, CF-*, ADJ-*). "
    "Importantly, during leave approval, a PESSIMISTIC_WRITE lock is acquired directly on the department row to serialize concurrent transactions."
)

# ==============================================================================
# SLIDE 5: SYNOPSIS PREPARATION (STAGE 3)
# ==============================================================================
slide5 = prs.slides.add_slide(blank_layout)
set_slide_background(slide5, WHITE)
add_header(slide5, "Stage 3: Synopsis Preparation", "Academic Proposal, Technical Feasibility & Project Scope", 
           "Establishing foundational boundaries, methodology, and expected software engineering outcomes")
add_footer(slide5, 5)

# 4 Quadrant Cards
# Panel 1: Abstract & Problem Definition (Top-Left)
p1_card = create_card(slide5, Inches(0.8), Inches(1.6), Inches(5.7), Inches(2.55), bg_color=ICE_BG)
tf_p1 = p1_card.text_frame
tf_p1.word_wrap = True
tf_p1.margin_left = tf_p1.margin_right = tf_p1.margin_top = Inches(0.2)
p = tf_p1.paragraphs[0]
p.text = "1. PROJECT ABSTRACT & PROBLEM STATEMENT"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

syn_p1 = [
    "Abstract: Proposes an automated operational leave management and workforce capacity planning system that unifies quota accounting with real-time department availability.",
    "Problem Statement: Organizational leaves approved in isolation frequently violate shift safety thresholds, cause managerial approval race conditions, and lack transparent override governance.",
    "Feasibility: Highly feasible using open-source, industry-standard Java 21, Spring Boot, and MySQL relational technologies."
]
for item in syn_p1:
    ip = tf_p1.add_paragraph()
    ip.text = f"• {item}"
    ip.font.size = Pt(8.8)
    ip.font.color.rgb = TEXT_DARK
    ip.space_after = Pt(2)

# Panel 2: Objectives & Scope Boundaries (Top-Right)
p2_card = create_card(slide5, Inches(6.833), Inches(1.6), Inches(5.7), Inches(2.55), bg_color=ICE_BG)
tf_p2 = p2_card.text_frame
tf_p2.word_wrap = True
tf_p2.margin_left = tf_p2.margin_right = tf_p2.margin_top = Inches(0.2)
p = tf_p2.paragraphs[0]
p.text = "2. OBJECTIVES & SCOPE BOUNDARIES"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

syn_p2 = [
    "Core Objectives: Develop a multi-tier policy specificity resolver, an automated working-day duration calculator, serialized approval concurrency, and an immutable balance ledger.",
    "In-Scope Deliverables: 12 functional academic modules, pessimistic locking, Spring Security RBAC, dashboard analytics, and audit logging.",
    "Explicit Scope Boundaries: Intraday shift-rotation scheduling, external SMS gateways, and cloud S3 attachment hosting are identified as future enhancements."
]
for item in syn_p2:
    ip = tf_p2.add_paragraph()
    ip.text = f"• {item}"
    ip.font.size = Pt(8.8)
    ip.font.color.rgb = TEXT_DARK
    ip.space_after = Pt(2)

# Panel 3: Engineering Methodology (Bottom-Left)
p3_card = create_card(slide5, Inches(0.8), Inches(4.3), Inches(5.7), Inches(2.6), bg_color=WHITE, border_color=BORDER_COLOR)
tf_p3 = p3_card.text_frame
tf_p3.word_wrap = True
tf_p3.margin_left = tf_p3.margin_right = tf_p3.margin_top = Inches(0.2)
p = tf_p3.paragraphs[0]
p.text = "3. ENGINEERING METHODOLOGY"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = BLUE_ACCENT
p.space_after = Pt(4)

syn_p3 = [
    "Domain-Driven Development: Iterative, multi-phase milestone execution spanning domain entities, services, controllers, and UI presentation layers.",
    "Test-Driven Verification: Continuous test execution ensuring every newly introduced business rule preserves existing regression baselines.",
    "Defensive Coding: Strict boundary validations, self-approval prevention, cryptographic account activation, and transactional rollbacks."
]
for item in syn_p3:
    ip = tf_p3.add_paragraph()
    ip.text = f"• {item}"
    ip.font.size = Pt(8.8)
    ip.font.color.rgb = TEXT_DARK
    ip.space_after = Pt(2)

# Panel 4: Technology & Expected Outcomes (Bottom-Right)
p4_card = create_card(slide5, Inches(6.833), Inches(4.3), Inches(5.7), Inches(2.6), bg_color=WHITE, border_color=BORDER_COLOR)
tf_p4 = p4_card.text_frame
tf_p4.word_wrap = True
tf_p4.margin_left = tf_p4.margin_right = tf_p4.margin_top = Inches(0.2)
p = tf_p4.paragraphs[0]
p.text = "4. TECHNOLOGY STACK & EXPECTED OUTCOMES"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = BLUE_ACCENT
p.space_after = Pt(4)

syn_p4 = [
    "Verified Technology Stack: Java 21 LTS, Spring Boot 4.0.8, Spring Security 7.0.7, Spring Data JPA / Hibernate 7, Thymeleaf 3, Bootstrap 5.3, MySQL 8.0.",
    "Operational Outcomes: Complete elimination of approval race conditions, sub-second roster conflict projection, and full auditability of managerial overrides.",
    "Academic Alignment: Satisfies BE Major Project requirements with robust engineering rigor, comprehensive documentation, and 100% test coverage."
]
for item in syn_p4:
    ip = tf_p4.add_paragraph()
    ip.text = f"• {item}"
    ip.font.size = Pt(8.8)
    ip.font.color.rgb = TEXT_DARK
    ip.space_after = Pt(2)

slide5.notes_slide.notes_text_frame.text = (
    "Stage 3 discusses Synopsis Preparation. "
    "In academic project engineering, the synopsis formalizes the project proposal before detailed coding begins. "
    "We documented the problem statement, established clear objectives, and explicitly defined the project scope: "
    "the core 12 modules, concurrency serialization, and RBAC security are strictly in scope, "
    "while external SMS gateways and shift-rotation rosters are properly classified as future architectural enhancements. "
    "We adopted an iterative domain-driven methodology backed by test-driven verification against a live MySQL database."
)

# ==============================================================================
# SLIDE 6: PROJECT DEVELOPMENT (STAGE 4)
# ==============================================================================
slide6 = prs.slides.add_slide(blank_layout)
set_slide_background(slide6, WHITE)
add_header(slide6, "Stage 4: Project Development", "Layered Architecture, Technology Stack & Implementation Phases", 
           "End-to-end implementation across presentation, security, business logic, and persistence tiers")
add_footer(slide6, 6)

# Left Column: Implementation Milestones & Tech Stack (Width: 5.6 in)
dev_box = create_card(slide6, Inches(0.8), Inches(1.55), Inches(5.6), Inches(5.35), bg_color=WHITE, border_color=BORDER_COLOR)
tf_dev = dev_box.text_frame
tf_dev.word_wrap = True
tf_dev.margin_left = tf_dev.margin_right = tf_dev.margin_top = Inches(0.2)
p = tf_dev.paragraphs[0]
p.text = "IMPLEMENTED PHASES & TECH STACK"
p.font.bold = True
p.font.size = Pt(10.5)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

phases = [
    ("Phases 1–2: Employee & Policy Foundation", "Departments, employee directory with reporting hierarchy, paid/unpaid leave types, and multi-tier policy specificity engine."),
    ("Phases 3–4: Calendar & Transactional Ledger", "WorkingCalendarService with holiday exclusions; idempotent annual quota initialization and transactional balance ledger."),
    ("Phases 5–6: Request Lifecycle & Conflict Engine", "Leave application validation, real-time availability calculation, pessimistic lock serialization (PESSIMISTIC_WRITE), advisory override."),
    ("Phase 7: Dashboard Analytics & Audit Trail", "Real-time dashboard metrics, 14-day forward overlapping leave horizon, policy exception reporting, and system-wide audit logging."),
    ("Phase 8: Security & Role-Based Access Control", "Spring Security 7, BCrypt hashing, single-use 64-char activation tokens, brute-force lockout, and method/URL authorization.")
]
for title, desc in phases:
    pp = tf_dev.add_paragraph()
    pp.text = f"• {title}: "
    pp.font.bold = True
    pp.font.size = Pt(8.5)
    pp.font.color.rgb = BLUE_ACCENT
    r = pp.add_run()
    r.text = desc
    r.font.bold = False
    r.font.color.rgb = TEXT_DARK
    pp.space_after = Pt(2)

p_tech = tf_dev.add_paragraph()
p_tech.text = "VERIFIED TECHNOLOGY STACK:"
p_tech.font.bold = True
p_tech.font.size = Pt(9.5)
p_tech.font.color.rgb = NAVY_DARK
p_tech.space_before = Pt(4)
p_tech.space_after = Pt(2)

tech_bullets = [
    "Language & Runtime: Java 21 LTS (Eclipse Adoptium Temurin 21.0.12)",
    "Backend Framework: Spring Boot 4.0.8, Spring MVC, Spring Data JPA",
    "Security: Spring Security 7.0.7 & thymeleaf-extras-springsecurity6",
    "Persistence: Hibernate 7, HikariCP Connection Pool, MySQL 8.0",
    "UI Layer: Thymeleaf 3, Bootstrap 5.3.3, Bootstrap Icons 1.11.3"
]
for tb in tech_bullets:
    tbp = tf_dev.add_paragraph()
    tbp.text = f"  - {tb}"
    tbp.font.size = Pt(8)
    tbp.font.color.rgb = TEXT_MUTED

# Right Column: Architecture Diagram Container (Width: 5.9 in)
arch_box = create_card(slide6, Inches(6.633), Inches(1.55), Inches(5.9), Inches(5.35), bg_color=ICE_BG, border_color=BORDER_COLOR)

# Distinct Title Textbox (No ghost text)
arch_title_box = slide6.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.5), Inches(0.3))
tf_at = arch_title_box.text_frame
tf_at.word_wrap = True
tf_at.margin_left = tf_at.margin_right = tf_at.margin_top = tf_at.margin_bottom = 0
p = tf_at.paragraphs[0]
p.text = "LAYERED DOMAIN ARCHITECTURE & REQUEST FLOW"
p.font.bold = True
p.font.size = Pt(10)
p.font.color.rgb = NAVY_DARK

# Draw Architecture Layer Boxes with down connector arrows
tiers = [
    ("PRESENTATION LAYER (Thymeleaf 3 + Bootstrap 5.3)", 
     "Workforce Dashboard | Leave Request & Approval Modals | Availability Calendars | Audit Trail Views", 
     Inches(2.05), Inches(0.72), WHITE, BLUE_ACCENT),
    ("SECURITY & ACCESS CONTROL TIER (Spring Security 7)", 
     "SecurityFilterChain | Form Login | BCrypt | Lockout Guard | LeaveSecurityService (@PreAuthorize)", 
     Inches(3.02), Inches(0.72), WHITE, NAVY_DARK),
    ("CORE BUSINESS SERVICES LAYER (Spring Domain Services)", 
     "LeaveRequestService | LeaveConflictEngineService | WorkforceAvailabilityService | LeaveBalanceService", 
     Inches(4.00), Inches(0.85), WHITE, BLUE_ACCENT),
    ("DATA ACCESS & PERSISTENCE TIER (Spring Data JPA / Hibernate 7)", 
     "LeaveRequestRepository (Pessimistic Locks) | LeaveBalanceRepository | DepartmentRepository | HikariCP", 
     Inches(5.08), Inches(0.75), WHITE, NAVY_DARK),
    ("RELATIONAL DATABASE ENGINE (MySQL 8.0)", 
     "employee_leave_db (Normalized Tables, Unique Constraints, Foreign Keys & Transaction Ledger)", 
     Inches(6.05), Inches(0.68), NAVY_DARK, WHITE)
]

def add_down_arrow(slide, left, top):
    arr = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, left, top, Inches(0.18), Inches(0.18))
    arr.fill.solid()
    arr.fill.fore_color.rgb = BLUE_ACCENT
    arr.line.fill.background()
    return arr

# Draw cards and connector arrows
for i, (title, desc, top_pos, h, bg_col, text_col) in enumerate(tiers):
    card = create_card(slide6, Inches(6.8), top_pos, Inches(5.5), h, bg_color=bg_col, border_color=BORDER_COLOR)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.06)
    p = tf.paragraphs[0]
    p.text = title
    p.font.bold = True
    p.font.size = Pt(8.2)
    p.font.color.rgb = text_col if bg_col == NAVY_DARK else NAVY_DARK
    p_d = tf.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(7.3)
    p_d.font.color.rgb = RGBColor(220, 230, 240) if bg_col == NAVY_DARK else TEXT_MUTED

# Add connecting down arrows between tiers
add_down_arrow(slide6, Inches(9.45), Inches(2.80))
add_down_arrow(slide6, Inches(9.45), Inches(3.77))
add_down_arrow(slide6, Inches(9.45), Inches(4.88))
add_down_arrow(slide6, Inches(9.45), Inches(5.85))

slide6.notes_slide.notes_text_frame.text = (
    "Stage 4 covers Project Development and implementation architecture. "
    "We adopted a clean, domain-driven layered architecture: "
    "The Presentation Layer uses Thymeleaf 3 and Bootstrap 5.3 with role-aware navigation. "
    "The Security Layer integrates Spring Security 7, enforcing URL rules, CSRF token validation, and method security. "
    "The Service Layer implements our core algorithms: duration math, policy scoring, and the leave conflict engine. "
    "At the Persistence Layer, Spring Data JPA executes pessimistic row locks on departments during approvals, "
    "ensuring that competing approval threads commit sequentially into MySQL 8.0 without race conditions."
)

# ==============================================================================
# SLIDE 7: TESTING, CURRENT STATUS & CONCLUSION
# ==============================================================================
slide7 = prs.slides.add_slide(blank_layout)
set_slide_background(slide7, WHITE)
add_header(slide7, "Testing, Current Status & Conclusion", "Verified Test Inventory, Release Readiness & Operational Value", 
           "Rigorous automated testing evidence, verified deliverable status, and academic project conclusions")
add_footer(slide7, 7)

# Left Column: Verified Testing Evidence (Width: 5.7 in)
t_box = create_card(slide7, Inches(0.8), Inches(1.55), Inches(5.7), Inches(5.35), bg_color=WHITE, border_color=BORDER_COLOR)
tf_t = t_box.text_frame
tf_t.word_wrap = True
tf_t.margin_left = tf_t.margin_right = tf_t.margin_top = Inches(0.25)

p = tf_t.paragraphs[0]
p.text = "VERIFIED AUTOMATED TEST INVENTORY"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = GREEN_ACCENT
p.space_after = Pt(4)

# Test Metric Badge
badge_metric = tf_t.add_paragraph()
badge_metric.text = "217 Automated Tests Executed  |  217 Passed (100%)  |  0 Failures  |  0 Errors"
badge_metric.font.bold = True
badge_metric.font.size = Pt(9.5)
badge_metric.font.color.rgb = NAVY_DARK
badge_metric.space_after = Pt(6)

test_breakdown = [
    ("35 Test Classes Across 2 Testing Layers:", "Verified using JUnit 5, AssertJ, Mockito, and Spring Test / MockMvc."),
    ("168 Unit & Slice Tests:", "Covers controllers (58), business services (89), and security services (17). Validates policy scoring, duration math, boundary constraints, and HTTP status codes."),
    ("49 Live MySQL Integration Tests:", "Executes real transactions against MySQL 8.0:"),
    ("  • LeaveRequestWorkflowIntegrationTest (13):", "Full request submission, atomic approval balance deduction, and cancellation reversal."),
    ("  • WorkforceAvailabilityConflictIntegrationTest (7):", "Pessimistic lock concurrency, threshold evaluation, and advisory override logic."),
    ("  • AuthenticationRbacIntegrationTest (11):", "Live security filter, brute-force lockout after 5 failures, CSRF protection, and role routes."),
    ("  • WebEndpoint & DashboardAudit Tests (17):", "14-day overlap queries, transactional audit recording, and role authorization.")
]
for title, desc in test_breakdown:
    tp = tf_t.add_paragraph()
    tp.text = f"• {title} "
    tp.font.bold = True
    tp.font.size = Pt(8.5)
    tp.font.color.rgb = BLUE_ACCENT
    r = tp.add_run()
    r.text = desc
    r.font.bold = False
    r.font.color.rgb = TEXT_DARK
    tp.space_after = Pt(2)

# Right Column: Release Status & Conclusion (Width: 5.7 in)
c_box = create_card(slide7, Inches(6.833), Inches(1.55), Inches(5.7), Inches(5.35), bg_color=ICE_BG)
tf_c = c_box.text_frame
tf_c.word_wrap = True
tf_c.margin_left = tf_c.margin_right = tf_c.margin_top = Inches(0.25)

p = tf_c.paragraphs[0]
p.text = "RELEASE READINESS & CONCLUSION"
p.font.bold = True
p.font.size = Pt(11)
p.font.color.rgb = NAVY_DARK
p.space_after = Pt(4)

rel_points = [
    ("Completed Implementation (Phases 1–8):", "All domain services, repositories, controllers, security features, and automated test suites are fully implemented and verified."),
    ("Module 2 Distinction:", "Quotas, carry-forward, service days, and specificity engine are fully complete; policy-level approval chains are handled globally via manager/HR workflow (policy-specific chains identified as future work)."),
    ("Phase 9 Outstanding Tasks:", "Manual interactive end-to-end browser walkthrough across all user roles, production containerization/packaging, and final academic defense sign-off.")
]
for title, desc in rel_points:
    cp = tf_c.add_paragraph()
    cp.text = f"• {title} "
    cp.font.bold = True
    cp.font.size = Pt(8.5)
    cp.font.color.rgb = BLUE_ACCENT
    r = cp.add_run()
    r.text = desc
    r.font.bold = False
    r.font.color.rgb = TEXT_DARK
    cp.space_after = Pt(3)

p_ben = tf_c.add_paragraph()
p_ben.text = "PROJECT BENEFITS & ACADEMIC CONCLUSION:"
p_ben.font.bold = True
p_ben.font.size = Pt(9.5)
p_ben.font.color.rgb = NAVY_DARK
p_ben.space_before = Pt(4)
p_ben.space_after = Pt(2)

benefits = [
    "Operational Reliability: Eliminates sudden department staffing deficits through real-time availability projections.",
    "Concurrency Safety: Pessimistic locking eliminates simultaneous approval race conditions.",
    "Financial-Grade Accountability: Transactional ledger and immutable audit trail ensure complete governance.",
    "Software Engineering Rigor: Demonstrates clean domain-driven architecture, robust security, and 100% test integrity."
]
for b in benefits:
    bp = tf_c.add_paragraph()
    bp.text = f"  - {b}"
    bp.font.size = Pt(8)
    bp.font.color.rgb = TEXT_DARK
    bp.space_after = Pt(1)

slide7.notes_slide.notes_text_frame.text = (
    "In our concluding slide, we present our verified testing evidence and release readiness status. "
    "Our test suite consists of 217 automated tests across 35 test classes with 100% passing results, zero failures, and zero errors. "
    "This includes 168 unit and slice tests and 49 live database integration tests executed against MySQL 8.0, "
    "specifically verifying pessimistic locking under simulated multi-threaded concurrent approvals. "
    "In terms of release readiness, Phases 1 through 8 are fully implemented and verified by automated tests; "
    "outstanding Phase 9 tasks comprise live interactive browser walkthroughs and final packaging. "
    "WorkforcePlan successfully bridges administrative time-off tracking with active operational capacity planning. "
    "Thank you. We are now open for questions from the examination committee."
)

# Save the presentation
output_dir = os.path.abspath("employee-leave/presentation")
os.makedirs(output_dir, exist_ok=True)
pptx_path = os.path.join(output_dir, "WorkforcePlan_BE_CSE_Major_Project.pptx")
prs.save(pptx_path)
print(f"Presentation saved successfully at: {pptx_path}")

