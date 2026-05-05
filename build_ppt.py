"""
Builds the PowerPoint presentation for Assignment No. 07 — RPA Governance Assessment Tool
Run once: python3 build_ppt.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import os

# ── Color palette ──────────────────────────────────────────────
NAVY        = RGBColor(0x0D, 0x1B, 0x4B)   # deep navy blue
GOLD        = RGBColor(0xD4, 0xAF, 0x37)   # gold accent
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY  = RGBColor(0xF5, 0xF5, 0xF5)
DARK_GRAY   = RGBColor(0x33, 0x33, 0x33)
TEAL        = RGBColor(0x00, 0x87, 0x8A)

GITHUB_URL = "https://github.com/omais-eng/assignment-no-07-rpa"

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]   # completely blank layout


# ── Helper: add solid background ───────────────────────────────
def set_bg(slide, color):
    from pptx.oxml.ns import qn
    from lxml import etree
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


# ── Helper: add text box ───────────────────────────────────────
def add_text(slide, text, left, top, width, height,
             font_size=24, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, italic=False, wrap=True):
    txBox = slide.shapes.add_textbox(
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    txBox.word_wrap = wrap
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox


# ── Helper: accent bar ─────────────────────────────────────────
def add_bar(slide, left, top, width, height, color=GOLD):
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


# ── Helper: speaker notes ──────────────────────────────────────
def add_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text


# ══════════════════════════════════════════════════════════════
# SLIDE 1 — Title Slide
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, NAVY)

add_bar(slide, 0, 0, 13.33, 0.08, GOLD)
add_bar(slide, 0, 7.42, 13.33, 0.08, GOLD)

add_text(slide, "ASSIGNMENT NO. 07",
         1, 1.2, 11, 0.6, font_size=14, bold=False, color=GOLD, align=PP_ALIGN.CENTER)

add_text(slide, "RPA Governance\nAssessment Tool",
         1, 1.9, 11, 2.0, font_size=46, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

add_bar(slide, 4.5, 4.0, 4.33, 0.05, GOLD)

add_text(slide, "A Python CLI Tool to Evaluate Automation Maturity",
         1, 4.2, 11, 0.6, font_size=18, italic=True, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

add_text(slide, "Omais Siddiqui  |  Robotic Process Automation",
         1, 5.1, 11, 0.5, font_size=14, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

add_text(slide, GITHUB_URL,
         1, 5.8, 11, 0.4, font_size=12, color=GOLD, align=PP_ALIGN.CENTER)

add_notes(slide,
    "Welcome everyone. Today I'm presenting Assignment 07 — the RPA Governance Assessment Tool. "
    "This is a Python command-line application I built to simulate the kind of maturity assessment "
    "that real RPA consulting firms use when they walk into a new client engagement. "
    "The idea is simple: ask the right 20 questions, score the answers, and tell the organization "
    "exactly where they stand and what they need to fix. "
    "The full source code is available on GitHub at the link shown here."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 2 — Agenda
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, LIGHT_GRAY)

add_bar(slide, 0, 0, 0.5, 7.5, NAVY)
add_bar(slide, 0, 0, 13.33, 0.08, NAVY)

add_text(slide, "AGENDA",
         0.8, 0.2, 4, 0.7, font_size=28, bold=True, color=NAVY)
add_bar(slide, 0.8, 1.0, 3.5, 0.05, GOLD)

items = [
    "01  What is RPA Governance?",
    "02  The 5 Assessment Categories",
    "03  How the Tool Works",
    "04  Maturity Model & Scoring",
    "05  Recommendations Engine",
    "06  Live Demo / Code Walk",
    "07  GitHub Repository",
]
for i, item in enumerate(items):
    add_text(slide, item, 0.9, 1.3 + i * 0.72, 11, 0.6,
             font_size=18, color=DARK_GRAY if i % 2 == 0 else NAVY, bold=(i % 2 == 0))

add_notes(slide,
    "Here's what we'll cover today. We start with a quick framing of RPA governance — "
    "why it matters and what goes wrong without it. "
    "Then I'll walk through the 5 categories the tool assesses, explain the scoring logic, "
    "show you how the recommendation engine works, and wrap up with a live look at the code "
    "and the GitHub repo. It should be pretty practical and to the point."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 3 — What is RPA Governance?
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, NAVY)

add_bar(slide, 0, 0, 13.33, 0.08, GOLD)

add_text(slide, "What is RPA Governance?",
         0.6, 0.3, 12, 0.8, font_size=32, bold=True, color=WHITE)
add_bar(slide, 0.6, 1.15, 5, 0.06, GOLD)

add_text(slide,
    "RPA Governance is the set of policies, processes, roles, and controls "
    "that ensure RPA bots are built, deployed, and maintained in a secure, "
    "compliant, and strategically aligned way.",
    0.6, 1.4, 12, 1.2, font_size=19, color=LIGHT_GRAY, italic=True)

problems = [
    "🔴  Bots break and no one knows who owns them",
    "🔴  Credentials hardcoded in scripts — major security risk",
    "🔴  No ROI tracking — leadership loses confidence in RPA",
    "🔴  Process changes break bots silently in production",
    "🔴  Employees fearful and resistant — adoption stalls",
]
for i, prob in enumerate(problems):
    add_text(slide, prob, 0.7, 2.9 + i * 0.65, 12, 0.55, font_size=16, color=WHITE)

add_text(slide, "Without governance, RPA scales chaos — not efficiency.",
         0.6, 6.2, 12, 0.6, font_size=17, bold=True, color=GOLD, align=PP_ALIGN.CENTER)

add_notes(slide,
    "So what exactly is RPA governance? Think of it as the rulebook for your bots. "
    "Without it, organizations run into the same problems repeatedly. "
    "Bots break and nobody knows who's responsible. Credentials get hardcoded — which is a serious "
    "security and compliance risk. There's no measurement of value, so leadership starts questioning "
    "the whole RPA program. "
    "Process changes in the upstream system silently break bots in production. "
    "And employees feel threatened rather than supported, so adoption never takes off. "
    "The bottom line: without governance, RPA doesn't scale efficiency — it scales chaos."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 4 — The 5 Assessment Categories
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, LIGHT_GRAY)

add_bar(slide, 0, 0, 13.33, 0.08, NAVY)
add_bar(slide, 0, 0, 0.5, 7.5, NAVY)

add_text(slide, "The 5 Assessment Categories",
         0.8, 0.2, 12, 0.7, font_size=30, bold=True, color=NAVY)
add_bar(slide, 0.8, 1.0, 7, 0.05, GOLD)

cats = [
    ("01", "Governance Structure",    "CoE, ownership, strategy, intake process"),
    ("02", "Security & Compliance",   "Credentials, audit trails, RBAC, regulations"),
    ("03", "Bot Lifecycle Mgmt",      "Standards, testing, exception handling, retirement"),
    ("04", "Change Management",       "Communication, training, resistance, dependencies"),
    ("05", "Future Readiness",        "AI/ML integration, ROI tracking, scalability, culture"),
]
for i, (num, name, desc) in enumerate(cats):
    y = 1.3 + i * 1.1
    add_bar(slide, 0.8, y, 0.5, 0.75, NAVY)
    add_text(slide, num, 0.82, y + 0.12, 0.45, 0.5, font_size=18, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
    add_text(slide, name, 1.45, y + 0.02, 5, 0.4, font_size=17, bold=True, color=NAVY)
    add_text(slide, desc, 1.45, y + 0.38, 11, 0.4, font_size=13, color=DARK_GRAY, italic=True)

add_text(slide, "4 questions per category  ·  5 scored options each  ·  20 questions total",
         0.8, 6.9, 12, 0.4, font_size=13, color=NAVY, align=PP_ALIGN.CENTER, italic=True)

add_notes(slide,
    "The assessment covers 5 categories — each representing a distinct pillar of RPA governance maturity. "
    "Governance Structure looks at whether there's a real CoE and formal strategy. "
    "Security and Compliance checks how bots handle credentials, logging, and regulatory requirements. "
    "Bot Lifecycle Management evaluates how bots are built, tested, maintained, and eventually retired. "
    "Change Management measures how the organization handles the human side of automation. "
    "And Future Readiness asks whether the organization is preparing for intelligent automation, measuring ROI, "
    "and building a scalable infrastructure. "
    "Each category has 4 questions with 5 answer options scored from 1 to 5 — giving us 20 questions total."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 5 — How the Tool Works
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, NAVY)

add_bar(slide, 0, 0, 13.33, 0.08, GOLD)

add_text(slide, "How the Tool Works",
         0.6, 0.25, 12, 0.7, font_size=32, bold=True, color=WHITE)
add_bar(slide, 0.6, 1.1, 5, 0.06, GOLD)

steps = [
    ("1", "User runs:  python3 rpa_governance_tool.py"),
    ("2", "Tool presents 20 questions interactively, one by one"),
    ("3", "User enters a score 1–5 per question (validated live)"),
    ("4", "Tool calculates average per category + overall score"),
    ("5", "Maturity level assigned to each category and overall"),
    ("6", "Bottom 2 categories identified → 3 recommendations each"),
    ("7", "Clean formatted report printed to terminal"),
]
for i, (step, text) in enumerate(steps):
    y = 1.4 + i * 0.72
    add_bar(slide, 0.6, y + 0.06, 0.38, 0.38, GOLD)
    add_text(slide, step, 0.62, y + 0.04, 0.35, 0.38, font_size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
    add_text(slide, text, 1.1, y + 0.04, 11.5, 0.45, font_size=16, color=WHITE)

add_notes(slide,
    "The tool flow is straightforward. You run it from the terminal with one command. "
    "It walks you through all 20 questions interactively — no setup, no config files, no database. "
    "If you type something that's not a number between 1 and 5, it catches it and asks again. "
    "Once all answers are in, it calculates the average score for each of the 5 categories "
    "and an overall score across all 20 questions. "
    "It maps those scores to maturity levels, identifies your two weakest areas, "
    "and generates 3 specific recommendations for each. "
    "Everything prints to the terminal in a clean, readable report."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 6 — Maturity Model & Scoring
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, LIGHT_GRAY)

add_bar(slide, 0, 0, 13.33, 0.08, NAVY)
add_bar(slide, 0, 0, 0.5, 7.5, NAVY)

add_text(slide, "Maturity Model & Scoring",
         0.8, 0.2, 12, 0.7, font_size=30, bold=True, color=NAVY)
add_bar(slide, 0.8, 1.0, 7, 0.05, GOLD)

levels = [
    ("1.0 – 1.5", "INITIAL",      "Ad hoc, reactive, no controls in place",              NAVY,   0.12),
    ("1.6 – 2.5", "DEVELOPING",   "Awareness exists but practice is inconsistent",        TEAL,   0.26),
    ("2.6 – 3.5", "DEFINED",      "Standards documented, partially adopted",              GOLD,   0.52),
    ("3.6 – 4.5", "MANAGED",      "Measured, enforced, proactive governance",             RGBColor(0x2E,0x86,0x48), 0.78),
    ("4.6 – 5.0", "OPTIMIZING",   "Continuous improvement, industry-leading maturity",    RGBColor(0x8B,0x00,0x8B), 1.0),
]

for i, (score_range, level, desc, bar_color, _) in enumerate(levels):
    y = 1.3 + i * 1.1
    add_bar(slide, 0.8, y, 2.0, 0.7, bar_color)
    add_text(slide, f"{score_range}\n{level}", 0.82, y + 0.05, 1.95, 0.65,
             font_size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(slide, desc, 3.0, y + 0.2, 9.5, 0.4, font_size=15, color=DARK_GRAY)

add_notes(slide,
    "The maturity model maps numeric scores to five levels. "
    "Initial means automation is completely uncontrolled and reactive. "
    "Developing means someone is aware of the problem but practices are inconsistent. "
    "Defined means the organization has documented standards but adoption is partial. "
    "Managed means governance is measured, enforced, and proactive. "
    "And Optimizing is the gold standard — continuous improvement, full automation lifecycle visibility, "
    "and industry-leading practices. "
    "Most organizations that haven't run a formal RPA program land somewhere between Developing and Defined. "
    "The goal of this tool is to show them exactly where the gaps are."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 7 — Recommendations Engine
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, NAVY)

add_bar(slide, 0, 0, 13.33, 0.08, GOLD)

add_text(slide, "Dynamic Recommendations Engine",
         0.6, 0.25, 12, 0.7, font_size=30, bold=True, color=WHITE)
add_bar(slide, 0.6, 1.1, 6, 0.06, GOLD)

add_text(slide,
    "The tool identifies the 2 lowest-scoring categories after assessment,\n"
    "then selects 3 pre-built, specific recommendations tailored to each.\n"
    "Recommendations change dynamically based on actual user answers.",
    0.6, 1.35, 12, 1.1, font_size=17, color=LIGHT_GRAY)

examples = [
    ("Governance Structure",  "Establish a formal CoE with governance charter and defined RACI."),
    ("Security & Compliance", "Migrate credentials to CyberArk Vault with auto-rotation policies."),
    ("Bot Lifecycle Mgmt",    "Build a CI/CD pipeline with automated regression test gates."),
    ("Change Management",     "Launch a change champions network across all business units."),
    ("Future Readiness",      "Pilot 2 Intelligent Automation use cases with AI/NLP integration."),
]
add_text(slide, "Sample recommendations per category:", 0.6, 2.65, 12, 0.45, font_size=15, bold=True, color=GOLD)
for i, (cat, rec) in enumerate(examples):
    y = 3.1 + i * 0.72
    add_bar(slide, 0.6, y + 0.12, 0.08, 0.25, GOLD)
    add_text(slide, f"{cat}:", 0.85, y, 3.3, 0.4, font_size=13, bold=True, color=GOLD)
    add_text(slide, rec, 4.3, y, 8.5, 0.4, font_size=13, color=WHITE, italic=True)

add_notes(slide,
    "The recommendations engine is what makes this tool genuinely useful rather than just a scorecard. "
    "After calculating all the averages, the code sorts the categories by score in ascending order "
    "and picks the bottom two. It then pulls from a pre-built recommendation bank — 3 specific, "
    "actionable recommendations per category. "
    "These aren't generic tips. They're the kind of advice an RPA consultant would give on day one "
    "of an engagement. If your weakest areas are Governance Structure and Security, "
    "you get targeted governance and security recommendations — not a generic 'improve your processes' message. "
    "The recommendations change completely depending on what the user actually scores."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 8 — Code Architecture
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, LIGHT_GRAY)

add_bar(slide, 0, 0, 13.33, 0.08, NAVY)
add_bar(slide, 0, 0, 0.5, 7.5, NAVY)

add_text(slide, "Code Architecture",
         0.8, 0.2, 12, 0.7, font_size=30, bold=True, color=NAVY)
add_bar(slide, 0.8, 1.0, 5, 0.05, GOLD)

functions = [
    ("main()",                     "Entry point — orchestrates the full assessment flow"),
    ("run_assessment()",           "Loops all 5 categories × 4 questions, collects scores"),
    ("ask_question()",             "Displays one question, validates input is 1–5"),
    ("calculate_scores()",         "Averages scores per category + computes overall"),
    ("assign_maturity_level()",    "Maps numeric score to maturity label string"),
    ("generate_recommendations()", "Sorts categories, picks bottom 2, returns 3 recs each"),
    ("print_report()",             "Formats and prints the full report to terminal"),
]
for i, (func, desc) in enumerate(functions):
    y = 1.25 + i * 0.82
    add_bar(slide, 0.8, y, 3.8, 0.55, NAVY)
    add_text(slide, func, 0.9, y + 0.08, 3.7, 0.4, font_size=13, bold=True, color=GOLD)
    add_text(slide, desc, 4.8, y + 0.1, 8.0, 0.4, font_size=14, color=DARK_GRAY)

add_text(slide, "Single file · No external libraries · Runs with Python 3.7+",
         0.8, 7.0, 12, 0.35, font_size=12, italic=True, color=NAVY, align=PP_ALIGN.CENTER)

add_notes(slide,
    "The code is structured around 7 focused functions — each does one thing clearly. "
    "This is intentional modular design. main() just calls the others in sequence. "
    "run_assessment collects all 20 answers. ask_question handles the display and validation "
    "for a single question. calculate_scores does the math. assign_maturity_level is a pure "
    "lookup function. generate_recommendations identifies the weakest categories. "
    "And print_report formats and outputs everything. "
    "The entire tool is a single Python file with no external dependencies — "
    "just Python 3.7 or higher and it runs immediately."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 9 — Sample Report Output
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, NAVY)

add_bar(slide, 0, 0, 13.33, 0.08, GOLD)

add_text(slide, "Sample Report Output",
         0.6, 0.25, 12, 0.7, font_size=30, bold=True, color=WHITE)
add_bar(slide, 0.6, 1.1, 5, 0.06, GOLD)

code_text = (
    "================================================================\n"
    "   RPA GOVERNANCE MATURITY REPORT\n"
    "================================================================\n"
    "\n"
    "  CATEGORY SCORES\n"
    "  ────────────────────────────────────────────────────────────\n"
    "  Category                   Score   Maturity Level\n"
    "  ────────────────────────────────────────────────────────────\n"
    "  Governance Structure        2.25   Developing   ████\n"
    "  Security & Compliance       1.75   Developing   ███\n"
    "  Bot Lifecycle Management    3.00   Defined      ██████\n"
    "  Change Management           2.50   Developing   █████\n"
    "  Future Readiness            2.00   Developing   ████\n"
    "\n"
    "  OVERALL SCORE: 2.30 / 5.00   |   LEVEL: DEVELOPING\n"
    "\n"
    "  ► SECURITY & COMPLIANCE  (Score: 1.75 — Developing)\n"
    "    1. Migrate credentials to CyberArk Vault with rotation.\n"
    "    2. Integrate SIEM for real-time bot audit logging.\n"
    "    3. Map processes to GDPR/HIPAA and embed controls.\n"
    "================================================================"
)

txBox = slide.shapes.add_textbox(Inches(0.6), Inches(1.4), Inches(12.1), Inches(5.7))
txBox.word_wrap = False
tf = txBox.text_frame
tf.word_wrap = False
p = tf.paragraphs[0]
run = p.add_run()
run.text = code_text
run.font.size = Pt(11)
run.font.name = "Courier New"
run.font.color.rgb = GOLD

add_notes(slide,
    "This is what the actual terminal output looks like for a mid-maturity organization. "
    "You can see the category scores laid out with a simple visual bar made of block characters, "
    "the maturity level for each category, the overall score and level, "
    "and then the specific recommendations for the two weakest areas. "
    "For this example, Security and Compliance scored lowest at 1.75, "
    "so the user gets three targeted security recommendations right there in the output. "
    "No extra tools, no separate report — everything is in one clean terminal output."
)


# ══════════════════════════════════════════════════════════════
# SLIDE 10 — GitHub & Conclusion
# ══════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK)
set_bg(slide, LIGHT_GRAY)

add_bar(slide, 0, 0, 13.33, 0.08, NAVY)
add_bar(slide, 0, 0, 0.5, 7.5, NAVY)

add_text(slide, "GitHub Repository & Conclusion",
         0.8, 0.2, 12, 0.7, font_size=28, bold=True, color=NAVY)
add_bar(slide, 0.8, 1.0, 7, 0.05, GOLD)

# GitHub box
add_bar(slide, 0.8, 1.3, 11.7, 1.5, NAVY)
add_text(slide, "GitHub Repository", 1.0, 1.4, 5, 0.45, font_size=16, bold=True, color=GOLD)
add_text(slide, GITHUB_URL, 1.0, 1.85, 11, 0.55, font_size=20, bold=True, color=WHITE)

summary_points = [
    "Built a complete 20-question RPA governance maturity assessment CLI",
    "Covers 5 key governance dimensions with structured scoring (1–5)",
    "Implements dynamic recommendations based on actual user responses",
    "Clean modular Python code — no dependencies, runs immediately",
    "Validates input gracefully and produces a fully formatted terminal report",
    "Simulates a real-world RPA consulting engagement deliverable",
]
for i, pt in enumerate(summary_points):
    y = 3.1 + i * 0.6
    add_bar(slide, 0.8, y + 0.14, 0.25, 0.25, GOLD)
    add_text(slide, pt, 1.2, y, 11.3, 0.5, font_size=15, color=DARK_GRAY)

add_bar(slide, 0.8, 7.0, 11.7, 0.08, GOLD)
add_text(slide, "Thank you  |  Questions?",
         0.8, 7.05, 11.7, 0.38, font_size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

add_notes(slide,
    "To wrap up — the GitHub link is right there. You can clone the repo and run the tool "
    "with one command: python3 rpa_governance_tool.py. "
    "What I've built here is a practical, real-world simulation of an RPA governance assessment. "
    "It covers all five governance dimensions that matter most, scores answers on a 1-to-5 scale, "
    "applies an industry-standard maturity model, and gives you specific, actionable recommendations "
    "based on your actual weakest areas. "
    "The code is clean, modular, and well-commented. No third-party libraries needed. "
    "It runs directly with Python. I hope this demonstrates both the technical implementation "
    "and the real consulting value this kind of tool provides. Happy to take any questions."
)


# ── Save ───────────────────────────────────────────────────────
output_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "RPA_Governance_Assessment_Tool_Presentation.pptx"
)
prs.save(output_path)
print(f"Presentation saved: {output_path}")
