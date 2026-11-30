"""
HireSmart Task 2 — Generate .doc (Word) Research Report
Produces: 04_Reports/HireSmart_Task2_Candidate_Employee_Research_Report_v2.doc
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# ── Helpers ──────────────────────────────────────────────────────────────────

def set_cell_bg(cell, hex_color: str):
    """Fill table cell background with a hex colour (e.g. '1F4E79')."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        if side in kwargs:
            border = OxmlElement(f"w:{side}")
            border.set(qn("w:val"), kwargs[side].get("val", "single"))
            border.set(qn("w:sz"), str(kwargs[side].get("sz", 6)))
            border.set(qn("w:space"), "0")
            border.set(qn("w:color"), kwargs[side].get("color", "000000"))
            tcBorders.append(border)
    tcPr.append(tcBorders)

def heading(doc, text, level=1, color="1F4E79"):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.color.rgb = RGBColor.from_string(color)
    return p

def body(doc, text, bold=False, italic=False, size=10):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0x20, 0x20, 0x20)
    return p

def bullet(doc, text, level=0):
    p = doc.add_paragraph(text, style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
    for run in p.runs:
        run.font.size = Pt(10)
    return p

def add_kv(doc, label, value):
    p = doc.add_paragraph()
    r1 = p.add_run(f"{label}: ")
    r1.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    r2 = p.add_run(value)
    r2.font.size = Pt(10)

def divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F4E79")
    pBdr.append(bottom)
    pPr.append(pBdr)

def add_table(doc, headers, rows, header_bg="1F4E79", alt_bg="D6E4F0"):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_bg(cell, header_bg)
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.size = Pt(9)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Data rows
    for ri, row_data in enumerate(rows):
        row = table.rows[ri + 1]
        bg = alt_bg if ri % 2 == 0 else "FFFFFF"
        for ci, cell_text in enumerate(row_data):
            cell = row.cells[ci]
            set_cell_bg(cell, bg)
            p = cell.paragraphs[0]
            run = p.add_run(str(cell_text))
            run.font.size = Pt(9)
    return table


# ── Build Document ────────────────────────────────────────────────────────────

doc = Document()

# Page margins
section = doc.sections[0]
section.top_margin    = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin   = Cm(2.5)
section.right_margin  = Cm(2.5)

# ── Cover / Title Block ──────────────────────────────────────────────────────
doc.add_paragraph()
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
tr = title.add_run("HireSmart Task 2")
tr.bold = True
tr.font.size = Pt(26)
tr.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sr = sub.add_run("Candidate & Employee Research Report")
sr.font.size = Pt(16)
sr.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)

doc.add_paragraph()
divider(doc)

meta = [
    ("Client",         "TalentBridge Technologies"),
    ("Project",        "HireSmart Recruitment Modernization & Intelligence Initiative"),
    ("Deliverable",    "Task 2 — Candidate & Employee Research: Survey Analysis, Pain Points, Personas & Journey Mapping"),
    ("Prepared by",    "David Chen (People Data Analyst) & Sophia Rodriguez (Candidate Experience Lead)"),
    ("Executive Sign-Off", "Elena Vance — HR Project Lead"),
    ("Status",         "Approved for Task 3 Handoff"),
    ("Date",           "November 2026"),
]
for label, val in meta:
    add_kv(doc, label, val)

divider(doc)
doc.add_paragraph()

# ── Report Description ───────────────────────────────────────────────────────
heading(doc, "Report Description", level=1)

desc_text = (
    "This report presents the findings of Task 2 of the HireSmart Recruitment Modernization & Intelligence "
    "Initiative, commissioned by TalentBridge Technologies. Building directly on the operational diagnostics "
    "established in Task 1 — which identified critical systemic failures across a 12-month hiring cycle "
    "encompassing 14,450 applications, 388 hires, a 48.0-day average time-to-hire, and 76 early exits costing "
    "over $1.4 million — Task 2 deepens that analysis through two purpose-built empirical datasets: a stratified "
    "candidate and employee survey register (Data Set 3, N=820) and a multi-stakeholder qualitative verbatim "
    "feedback log (Data Set 4, N=250).\n\n"

    "The research is organized around six interlocking deliverables. First, a rigorous data hygiene audit "
    "that resolved de-duplication issues, normalized categorical fields, and clamped out-of-boundary numeric "
    "scores. Second, a quantitative thematic analysis that computed stage-by-stage Likert satisfaction means "
    "and Net Promoter Scores across five distinct candidate cohorts — rejected applicants, interview "
    "eliminations, finalists who declined offers, retained hires, and 90-day early exits. Third, a qualitative "
    "sentiment analysis that classified 250 verbatim feedback records into seven standardized operational "
    "themes, revealing a 63.2% negative sentiment ratio. Fourth, three empirically grounded behavioral "
    "personas: Maya Lin (the ghosted senior engineering finalist), Marcus Vance (the disillusioned 90-day "
    "early exit), and Priya Sharma (the overburdened internal recruiter). Fifth, a complete six-stage hiring "
    "and onboarding journey map tracking emotional valence, friction drivers, SLA benchmarks, and targeted "
    "remediation steps from initial job discovery through the 90-day integration window. Sixth, a governance "
    "and security layer enforcing automated PII redaction, k-anonymity (k≥5), and role-based access control "
    "in compliance with ISO/IEC 27001 and GDPR Article 32.\n\n"

    "The headline finding is a Candidate Net Promoter Score of −75.6 — 100 points below industry benchmark "
    "— fueled by three primary failure vectors: a 16.5-day resume screening blackout causing pervasive "
    "candidate ghosting (27.2% of all qualitative complaints), a catastrophic 9-to-11-day executive offer "
    "approval lag that caused every single finalist who declined an offer to register as a formal Detractor "
    "(NPS: −100.0), and a 2.07-point onboarding satisfaction collapse between retained hires (4.25/5.0) and "
    "employees who exited within 90 days (2.18/5.0). These findings are translated into four ranked strategic "
    "interventions — AI-assisted resume triage, recruiter capacity ceilings, Day −7 IT provisioning SLAs, "
    "and delegated offer sign-off authority — that are projected to restore offer acceptance rates above 80%, "
    "reduce 90-day early exits below 8%, and recover over $900,000 in annual replacement costs. The empirical "
    "baseline established here feeds directly into Task 3 benchmark comparisons, SMART HR objective "
    "formulation, and employer SWOT construction."
)

for para_text in desc_text.split("\n\n"):
    p = doc.add_paragraph()
    run = p.add_run(para_text.strip())
    run.font.size = Pt(10.5)
    run.font.color.rgb = RGBColor(0x20, 0x20, 0x20)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = Pt(14)

divider(doc)
doc.add_paragraph()

# ── Section 1: Executive Summary ─────────────────────────────────────────────
heading(doc, "1. Executive Summary", level=1)
heading(doc, "1.1 Headline Finding", level=2, color="2E74B5")
body(doc,
     "TalentBridge's recruitment ecosystem suffers from an acute Candidate NPS of −75.6, driven by an "
     "unsustainable 16.5-day resume screening lag, pervasive candidate ghosting (27.2% of all qualitative "
     "complaints), and a catastrophic 2.07-point collapse in onboarding enablement for new hires who exit "
     "within 90 days.", size=10.5)

heading(doc, "1.2 Key Quantitative Diagnostics", level=2, color="2E74B5")
bullet(doc, "Ghosting Epidemic: Feedback Timeliness is the lowest-rated touchpoint (2.28 / 5.0); rejected applicants rate it at 1.41 / 5.0; 68 submissions (27.2%) cite total silence.")
bullet(doc, "100% Detractor Drop-Off: Every finalist who declined an offer (n=120) is a Detractor (NPS: −100.0). Average offer cycle was 52 days vs a competitor's 10-day turnaround.")
bullet(doc, "Onboarding Churn Divide: Retained employees rate onboarding at 4.25 / 5.0; early exits rate it at 2.18 / 5.0 — a 2.07-point divide driving 19.6% 90-day churn (>$1.4M/year).")

doc.add_paragraph()
heading(doc, "1.3 Diagnostic Scorecard", level=2, color="2E74B5")
add_table(doc,
    ["Metric / Touchpoint", "Audited Value", "Benchmark", "Status"],
    [
        ["Overall Candidate NPS (cNPS)",          "−75.6",       "+25 to +40",   "Critical — Severe Detractor Skew"],
        ["Screening Responsiveness Rating",        "2.42 / 5.0",  "> 4.0 / 5.0", "Severe — 16.5-day lag"],
        ["Feedback Timeliness Score",              "2.28 / 5.0",  "> 4.2 / 5.0", "Lowest scored — widespread ghosting"],
        ["Job Description Clarity",                "2.95 / 5.0",  "> 4.0 / 5.0", "Expectation Gap — scope creep"],
        ["Interview Experience Rating",            "3.26 / 5.0",  "> 4.3 / 5.0", "Mixed — lag undermines respect"],
        ["Retained Hires Onboarding Score",        "4.25 / 5.0",  "> 4.5 / 5.0", "Strong — when structured"],
        ["Early Exit (<90d) Onboarding Score",     "2.18 / 5.0",  "> 4.5 / 5.0", "Severe Failure — 2.07-pt collapse"],
        ["Qualitative Negative Sentiment Ratio",   "63.2%",       "< 20.0%",      "Friction Dominance — 158 / 250 negative"],
    ]
)
doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 2: Objectives ────────────────────────────────────────────────────
heading(doc, "2. Objectives and How Each Was Met", level=1)
add_table(doc,
    ["#", "Objective", "Deliverable & Execution"],
    [
        ["1", "Analyze candidate & employee survey data (Data Set 3).",
              "Cleaned and synthesized N=820 records; computed stage-by-stage Likert means & NPS. Output: thematic_analysis_summary.xlsx"],
        ["2", "Analyze candidate, recruiter & new-joiner feedback (Data Set 4).",
              "Evaluated N=250 verbatim records; mapped sentiment valence & severity. Output: cleaned_dataset4_qualitative_feedback.csv"],
        ["3", "Group feedback into major positive and negative themes.",
              "7 standardized themes (5 negative, 2 positive) with mention counts, % shares & severity ratios."],
        ["4", "Identify key candidate and employee pain points.",
              "Top 3: Delayed Feedback/Ghosting (27.2%), Weak Onboarding (20.8%), Unclear JDs (14.0%)."],
        ["5", "Create three candidate / new-joiner personas.",
              "Maya Lin (ghosted finalist), Marcus Vance (90-day early exit), Priya Sharma (overburdened recruiter). Output: personas_definition.json"],
        ["6", "Create a complete hiring & onboarding journey map.",
              "6-stage lifecycle with emotional valence, SLAs, friction drivers & remediation steps. Output: hiring_journey_map.json"],
    ]
)
doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 3: Methodology ───────────────────────────────────────────────────
heading(doc, "3. Methodology and Data Used", level=1)
heading(doc, "3.1 Data Lineage & Sampling Design", level=2, color="2E74B5")

body(doc, "Data Set 3 — Candidate & Employee Survey Telemetry (N = 820):", bold=True)
cohorts = [
    ("Rejected at Screening", "n=300 (36.6%)"),
    ("Rejected at Interview",  "n=180 (22.0%)"),
    ("Offer Declined",         "n=120 (14.6%)"),
    ("Retained Hires (>90d)", "n=160 (19.5%)"),
    ("Early Exits (<90d)",    "n=60  (7.3%)"),
]
for label, val in cohorts:
    bullet(doc, f"{label}: {val}")

doc.add_paragraph()
body(doc, "Data Set 4 — Qualitative Verbatim Feedback Register (N = 250):", bold=True)
bullet(doc, "Candidates: n=180 (72%)")
bullet(doc, "New-Joiners: n=50 (20%)")
bullet(doc, "Internal Recruiters: n=20 (8%)")
bullet(doc, "Tags: Hiring_Stage, Sentiment_Label, Primary_Theme, Severity_Rating (Critical / High / Medium / Low)")

heading(doc, "3.2 Data Hygiene & Audit Trail", level=2, color="2E74B5")
bullet(doc, "De-duplication: Eliminated 4 duplicate survey rows and 2 duplicate feedback records.")
bullet(doc, "String Normalization: Stripped trailing whitespace and standardized categorical casing.")
bullet(doc, "Boundary Clamping: Coerced scores to integer boundaries (Likert [1,5]; NPS [0,10]).")
bullet(doc, "Fully documented in Data_Dictionary_and_Cleaning_Log.md.")

doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 4: Key Findings ──────────────────────────────────────────────────
heading(doc, "4. Key Findings with Root Causes", level=1)

findings = [
    (
        "Finding 1 — Feedback Timeliness: Pipeline's Single Weakest Touchpoint (2.28 / 5.0)",
        "Feedback Timeliness received the lowest average score (2.28 / 5.0) across all 820 respondents. "
        "Rejected applicants rated it at 1.41 / 5.0. 68 qualitative entries (27.2%) cite total silence; "
        "47.1% are classified Critical severity.",
        "Recruiter capacity exhaustion starves applicant communication. With 38–42 active requisitions per recruiter "
        "and no ATS automation, only finalists receive timely updates.",
        "Deploy AI-assisted semantic screening (<48h triage); implement automated ATS status emails at Days 3, 7, 14."
    ),
    (
        "Finding 2 — 100% of Finalists Who Declined Offers Are Brand Detractors (NPS = −100.0)",
        "All 120 offer-declined respondents rate TalentBridge as a Detractor (average rating 3.1/10). "
        "Offer transparency scored 2.38 / 5.0. 31 qualitative entries cite 'Excessive Time-to-Hire & Competing Offers' (48.4% Critical).",
        "Multi-tiered executive approval adds 9–11 days after final interviews. Agile competitors extend 48-hour offers while TalentBridge routes paperwork through finance and directors.",
        "Pre-approved compensation bands with delegated TA sign-off authority for <48-hour offer turnaround."
    ),
    (
        "Finding 3 — Onboarding Failure is the Primary Determinant of 90-Day Churn",
        "Retained employees rate Day 1–30 onboarding at 4.25 / 5.0; early-exit employees at 2.18 / 5.0 — a "
        "2.07-point divide. 52 qualitative entries cite 'Weak Onboarding' with 71.2% Critical severity.",
        "Passive, fragmented onboarding: laptops arrive Day 8–14; managers absent on Day 1; no buddy assigned; "
        "creating acute disorientation and buyer's remorse during the critical first 30 days.",
        "Mandate Day −7 IT Provisioning SLA; institute 30-Day Onboarding Buddy program with Day 14/30/60 check-ins."
    ),
    (
        "Finding 4 — Uncalibrated Job Descriptions Cause Screening Failure & Post-Hire Disillusionment",
        "JD Clarity scored 2.95 / 5.0 overall; early-exit employees rated it 2.38 / 5.0. 35 qualitative "
        "submissions cite 'Unclear JDs & Scope Creep' (28.6% Critical).",
        "Hiring managers copy-paste legacy JDs without calibrating to actual workflows. Candidates prepare for "
        "advertised tech (Python, React) but are tested on unlisted infrastructure (Kafka, Go concurrency).",
        "Mandatory 30-minute structured role-intake calibration sessions before every job posting."
    ),
    (
        "Finding 5 — Generic Job Portals Flood the Pipeline with Mismatched Candidates",
        "Job Portal candidates rated JD clarity at 2.76 / 5.0 and NPS at −77.7. Portals generated 42.8% of "
        "applications but converted at only 1.9% and drove 40.8% of all 90-day early exits.",
        "Aggregator algorithms prioritize volume over calibration, encouraging one-click applications from "
        "unqualified candidates and creating cultural and technical expectation gaps for the rare ones hired.",
        "Shift sourcing spend to employee referral bonuses and curated technical talent networks; add automated pre-screening qualification questions."
    ),
]

for title_txt, fact, root, action in findings:
    heading(doc, title_txt, level=2, color="C00000")
    body(doc, "Fact (Data):", bold=True)
    body(doc, fact)
    body(doc, "Root Cause Hypothesis:", bold=True)
    body(doc, root)
    body(doc, "Recommended Action:", bold=True)
    body(doc, action)
    doc.add_paragraph()

divider(doc)
doc.add_paragraph()

# ── Section 5: Personas ──────────────────────────────────────────────────────
heading(doc, "5. Candidate & Employee Research Personas", level=1)

personas = [
    {
        "name": "Persona 1: Maya Lin — \"The Ghosted High-Impact Senior Engineer\"",
        "archetype": "Candidate Finalist / Drop-Off Risk",
        "demo": "Age 29, 6 years experience | Lead Backend Software Engineer | Source: Job Portals / LinkedIn",
        "outcome": "Offer Declined (accepted competitor offer) | cNPS: 2/10 (Detractor)",
        "scores": "Feedback Timeliness: 1.8/5.0 | Offer Transparency: 2.3/5.0",
        "frustrations": [
            "Waited 18 days after applying before receiving initial screening email.",
            "JD listed Python/React; technical interview grilled her on distributed systems concurrency (not in posting).",
            "Passed 3 technical rounds; waited 21 days for executive offer approval. Competitor closed in 10 days.",
        ],
        "quote": "\"The engineering team who interviewed me was sharp and respectful, but waiting 52 days for an offer letter while being left in total silence for weeks is unacceptable. A competitor gave me an offer in 10 days.\"",
        "interventions": "AI resume triage (<48h screening); pre-approved salary bands (<48h offer turnaround)."
    },
    {
        "name": "Persona 2: Marcus Vance — \"The Disillusioned Early-Exit Specialist\"",
        "archetype": "New-Joiner / 90-Day Retention Churn",
        "demo": "Age 26, 3 years experience | Product Data Analyst | Source: Job Portals (Monster/Indeed)",
        "outcome": "Resigned on Day 42 | cNPS: 1/10 (Detractor)",
        "scores": "Onboarding Score: 2.1/5.0 | JD Clarity: 2.2/5.0",
        "frustrations": [
            "JD advertised strategic product experimentation; reality was manual data entry and spreadsheet cleansing.",
            "Laptop arrived Day 8; IT credentials and database permissions took 5 additional business days.",
            "Hiring manager on PTO during his first week; no onboarding schedule or documentation existed.",
            "Zero formal onboarding curriculum or peer buddy; questions were treated as an imposition.",
        ],
        "quote": "\"On paper, TalentBridge looked fantastic. In reality, my first two weeks were spent begging for software access while my manager was away. The job wasn't what was sold to me in the interview.\"",
        "interventions": "Day −7 hardware dispatch SLA; mandatory 30-Day Onboarding Buddy; 30-day role alignment audit."
    },
    {
        "name": "Persona 3: Priya Sharma — \"The Overburdened Recruiter Advocate\"",
        "archetype": "Internal Stakeholder / Operational Burnout",
        "demo": "Age 33, 7 years tech recruiting | Senior Technical Recruiter | 42 Active Requisitions",
        "outcome": "Severity: Critical (100% Criticality)",
        "scores": "Screening Hours: 21.2 hrs/week | Time-to-Hire: 56.5 Days | Offer Acceptance: 56.3%",
        "frustrations": [
            "Severely overloaded with 42 open requisitions; 20+ hrs/week triaging non-standardized resumes at 4.5 apps/hr.",
            "No automated tools for batch status updates — causing unintended ghosting and hostile Glassdoor reviews.",
            "Hiring managers take 7–10 days to review shortlists and shift criteria mid-funnel.",
            "Pressured to shorten cycle times while carrying double the sustainable requisition capacity.",
        ],
        "quote": "\"I want to give every candidate thoughtful, timely feedback, but I am managing 42 requisitions and spending 20 hours a week manually vetting resumes on job portals. The system is designed to fail us.\"",
        "interventions": "Hard capacity ceiling of 25 active requisitions per recruiter; AI resume screening triage; 24-hour hiring manager scorecard SLA."
    },
]

for p in personas:
    heading(doc, p["name"], level=2, color="1F4E79")
    add_kv(doc, "Archetype", p["archetype"])
    add_kv(doc, "Demographics", p["demo"])
    add_kv(doc, "Outcome", p["outcome"])
    add_kv(doc, "Scores", p["scores"])
    body(doc, "Key Frustrations:", bold=True)
    for f in p["frustrations"]:
        bullet(doc, f)
    body(doc, "Verbatim Voice:", bold=True)
    q = doc.add_paragraph()
    qr = q.add_run(p["quote"])
    qr.italic = True
    qr.font.size = Pt(10)
    qr.font.color.rgb = RGBColor(0x2E, 0x74, 0xB5)
    body(doc, "Targeted Interventions:", bold=True)
    body(doc, p["interventions"])
    doc.add_paragraph()

divider(doc)
doc.add_paragraph()

# ── Section 6: Journey Map ───────────────────────────────────────────────────
heading(doc, "6. Complete Hiring & Onboarding Journey Map", level=1)
add_table(doc,
    ["Stage", "Duration", "Sentiment", "Key Pain Points", "Drop-Off Risk", "Targeted Remedy"],
    [
        ["1. Sourcing & Application",    "1.5 Days",  "+2.0 Optimistic",        "Vague JDs; no salary range; high applicant noise.",              "Low",          "Structured JD template with mandatory salary bands."],
        ["2. Resume Screening",          "16.5 Days", "−4.0 Severe Frustration","Candidate 'Black Hole'; ghosting; 4.5 apps/hr manual triage.",   "Critical",     "AI screening triage (<48h); recruiter cap at 25 reqs."],
        ["3. Technical Interview",       "14.0 Days", "−1.0 Mixed",             "Scope creep on unlisted skills; 7–10d scorecard lag.",           "Moderate",     "Standardized rubrics tied to JD; 24h HM scorecard SLA."],
        ["4. Offer & Close",             "9.5 Days",  "−3.0 High Anxiety",      "9–11d exec approval; candidates accept 48h competing offers.",   "Catastrophic", "Pre-approved salary bands; <48h delegated sign-off."],
        ["5. Pre-board & Day 1",         "14.0 Days", "−3.0 Disorientation",    "Laptop arrives 8d late; IT access 2wk delay; manager absent.",   "Moderate",     "Day −7 IT delivery SLA; automated SSO; Day 1 welcome call."],
        ["6. 30–90 Day Integration",     "90.0 Days", "−2.0 Churn Risk",        "No onboarding buddy; job reality mismatch; 19.6% early exits.", "Critical",     "30-Day Buddy program; 30-day role calibration check-in."],
    ],
    header_bg="1F4E79"
)
doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 7: Strategic Implications ───────────────────────────────────────
heading(doc, "7. Strategic Implications for Leadership", level=1)
add_table(doc,
    ["Rank", "Decision", "Operational Impact", "Risk & Mitigation"],
    [
        ["1 — Critical", "Deploy Automated AI Resume Screening",
         "Reclaims 15+ hrs/week per recruiter; compresses screening from 16.5d to <48h; +15pp offer acceptance.",
         "Algorithmic bias risk — mitigate with human-in-the-loop audit protocol."],
        ["2 — Critical", "Institute Recruiter Capacity Ceiling (≤25 reqs)",
         "Eliminates burnout; restores communication SLAs; raises feedback timeliness from 2.28 to >4.0.",
         "HM pushback on delayed launches — mitigate with executive role tiering."],
        ["3 — High",     "Pre-boarding IT SLA & 30-Day Onboarding Buddy",
         "Reduces 90-day exits from 19.6% to <8%; saves >$900K annually in replacement costs.",
         "Inconsistent adoption — mitigate by tracking as HR compliance KPI."],
        ["4 — High",     "Delegated Offer Sign-Off & Pre-Approved Salary Bands",
         "Compresses offer approval from 9.5d to <48h; protects finalist talent from counter-offers.",
         "Budget drift — mitigate with strict compensation parity audits."],
    ],
    header_bg="C00000"
)
doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 8: Security & Test Results ───────────────────────────────────────
heading(doc, "8. Security Approach & Test Verification Results", level=1)
heading(doc, "8.1 Data Privacy & Security Controls", level=2, color="2E74B5")
bullet(doc, "Automated PII Redaction: Emails, phones, and employee IDs scrubbed to [REDACTED_EMAIL], [REDACTED_PHONE], [REDACTED_ID].")
bullet(doc, "k-Anonymity Enforcement (k ≥ 5): All cross-tabulation clusters enforce a minimum of 5 respondents.")
bullet(doc, "Role-Based Access Control (RBAC): HR Project Lead (sign-off) > Data Analyst (ingestion) > CX Lead (personas).")
bullet(doc, "Zero-Secret Commitment: Verified .gitignore ensures zero credentials or sensitive files are committed.")

heading(doc, "8.2 Master Test Suite Results", level=2, color="2E74B5")
add_table(doc,
    ["Test Module", "Tests", "Failures", "Errors", "Result"],
    [
        ["test_phase1_brief_and_debate",   "3", "0", "0", "PASS"],
        ["test_phase2_data_hygiene",       "4", "0", "0", "PASS"],
        ["test_phase3_thematic_analysis",  "3", "0", "0", "PASS"],
        ["test_phase4_personas_and_journey","2", "0", "0", "PASS"],
        ["test_phase5_security_and_redaction","6","0","0","PASS"],
        ["test_phase6_reports_and_artifacts","3","0","0","PASS"],
        ["TOTAL",                          "21","0", "0", "ALL PASSED"],
    ],
    header_bg="1F4E79"
)
doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 9: Decision Log ───────────────────────────────────────────────────
heading(doc, "9. Decision Log — Two-Persona Architectural Debate", level=1)
body(doc, "Debate Structure:", bold=True)
bullet(doc, "Persona A (\"The Builder\"): Advocated aggressive automation, real-time pulse survey telemetry, and interactive persona simulation tools.")
bullet(doc, "Persona B (\"The Skeptic\"): Advocated strict data privacy vaults, k-anonymity enforcement, and recruiter capacity quotas.")

body(doc, "Key Trade-Off Rounds:", bold=True)
bullet(doc, "Round 1 (Overload vs Speed): Skeptic argued micro-surveys trigger fatigue. Builder countered that passive vaults fail to stop candidate loss during the 16.5-day screening lag.")
bullet(doc, "Round 2 (Tooling vs Hygiene): Skeptic rejected high-cost simulation tools (budget = $0). Builder conceded statistical sampling must be sanitized but emphasized journey mapping over static checklists.")

body(doc, "Winning Solution — Hybrid Evidence-Driven Intelligence Framework (HEDIF):", bold=True)
bullet(doc, "Fuses high-impact journey mapping & empirical persona modeling (Builder) with PII scrubbing, k-anonymity governance & recruiter capacity caps (Skeptic).")
bullet(doc, "Rejected: mass automated pulse surveys (survey fatigue), paid SaaS simulation tools (budget), and policy-only manual checklists (no measurable accountability).")

doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Section 10: Limitations & Next Steps ─────────────────────────────────────
heading(doc, "10. Limitations and Next Steps", level=1)
heading(doc, "10.1 Analytical Limitations", level=2, color="2E74B5")
bullet(doc, "Self-Selection Bias: Rejected candidates with extreme negative experiences are over-represented in verbatim feedback. Mitigated by analyzing balanced cohorts.")
bullet(doc, "Tenure Blind Spot: Research isolates the first 90 days. Longitudinal retention beyond 6–12 months requires additional institutional exit interview data.")
bullet(doc, "Hiring Manager Perspective: HM sentiment inferred through recruiter workload logs and intake notes rather than direct survey participation.")

heading(doc, "10.2 Actionable Handoff to Task 3", level=2, color="2E74B5")
bullet(doc, "Benchmark Comparison: Benchmark TalentBridge's 48-day TTH, −75.6 cNPS, and 19.6% early exit rate against 3 fictional benchmark tech employers.")
bullet(doc, "SMART HR Objectives: Convert Task 2 pain points into measurable SMART targets (e.g., screening lag <48h, offer acceptance >80%, 90-day exits <8%).")
bullet(doc, "Employer SWOT & Metrics Architecture: Construct data-backed SWOT analysis and master HR telemetry scorecard.")

doc.add_paragraph()
divider(doc)
doc.add_paragraph()

# ── Sign-Off ──────────────────────────────────────────────────────────────────
sign = doc.add_paragraph()
sign.alignment = WD_ALIGN_PARAGRAPH.CENTER
sr1 = sign.add_run("Sign-Off Certification\n")
sr1.bold = True
sr1.font.size = Pt(11)
sr1.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
sr2 = sign.add_run("Elena Vance, HR Project Lead — Approved for Official Task 2 Submission & Task 3 Handoff")
sr2.font.size = Pt(10)
sr2.italic = True

# ── Save ──────────────────────────────────────────────────────────────────────
OUT_PATH = os.path.join(
    os.path.dirname(__file__), "..", "04_Reports",
    "HireSmart_Task2_Candidate_Employee_Research_Report_v2.doc"
)
OUT_PATH = os.path.normpath(OUT_PATH)
doc.save(OUT_PATH)
print(f"Saved: {OUT_PATH}")
