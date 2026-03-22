from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, black, white
from reportlab.pdfgen import canvas
import textwrap

W, H = letter

BG_NEAR_BLACK = HexColor("#1a1a1a")
DARK_FILL     = HexColor("#2e2e2e")
MID_DARK_FILL = HexColor("#505050")
MID_FILL      = HexColor("#767676")
LIGHT_FILL    = HexColor("#9e9e9e")
ROW_ALT       = HexColor("#f2f2f2")
RULE_COLOR    = HexColor("#bbbbbb")
BORDER_COLOR  = HexColor("#888888")
DARK_TEXT     = HexColor("#1a1a1a")
GRAY_TEXT     = HexColor("#555555")
LIGHT_TEXT    = HexColor("#cccccc")

SEC_FILLS = {
    "cardio":   DARK_FILL,
    "strength": MID_DARK_FILL,
    "sleep":    MID_FILL,
    "notes":    LIGHT_FILL,
    "results":  DARK_FILL,
}


def draw_header(c, page_title, subtitle=None):
    c.setFillColor(BG_NEAR_BLACK)
    c.rect(0, H - 62, W, 62, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, H - 40, page_title)
    if subtitle:
        c.setFont("Helvetica", 9)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(50, H - 54, subtitle)
    c.setStrokeColor(white)
    c.setLineWidth(1.5)
    c.line(50, H - 63, W - 50, H - 63)
    c.setLineWidth(0.4)
    c.line(50, H - 66, W - 50, H - 66)


def draw_footer(c, page_num, total):
    c.setStrokeColor(RULE_COLOR)
    c.setLineWidth(0.5)
    c.line(50, 36, W - 50, 36)
    c.setFont("Helvetica", 7)
    c.setFillColor(GRAY_TEXT)
    c.drawCentredString(W / 2, 24, f"12-Week Fitness Challenge  |  Page {page_num} of {total}")


def draw_checkbox(c, x, y, size=8):
    c.setStrokeColor(BORDER_COLOR)
    c.setLineWidth(0.5)
    c.rect(x, y, size, size, fill=0, stroke=1)


def draw_line_field(c, x, y, width):
    c.setStrokeColor(RULE_COLOR)
    c.setLineWidth(0.5)
    c.line(x, y, x + width, y)


def section_bar(c, y, kind, text, note=""):
    fill = SEC_FILLS.get(kind, DARK_FILL)
    c.setFillColor(fill)
    c.rect(50, y - 4, W - 100, 18, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(58, y, text)
    if note:
        c.setFont("Helvetica", 8)
        nw = c.stringWidth(text, "Helvetica-Bold", 10)
        c.drawString(58 + nw + 6, y, note)


def wrapped_text(c, text, x, y, max_width, font, size, color=None, line_height=None):
    """Draw wrapped text; returns new y after last line."""
    if color:
        c.setFillColor(color)
    c.setFont(font, size)
    if line_height is None:
        line_height = size + 2
    words = text.split()
    line = ""
    for word in words:
        test = (line + " " + word).strip()
        if c.stringWidth(test, font, size) <= max_width:
            line = test
        else:
            c.drawString(x, y, line)
            y -= line_height
            line = word
    if line:
        c.drawString(x, y, line)
        y -= line_height
    return y


# ==================== CANVAS ====================
c = canvas.Canvas("12_week_fitness_tracker.pdf", pagesize=letter)

# ==================== PAGE 1: COVER ====================
c.setFillColor(BG_NEAR_BLACK)
c.rect(0, 0, W, H, fill=1, stroke=0)

c.setFillColor(white)
c.setFont("Helvetica-Bold", 36)
c.drawCentredString(W / 2, H - 200, "12-WEEK")
c.drawCentredString(W / 2, H - 245, "FITNESS CHALLENGE")

c.setStrokeColor(white)
c.setLineWidth(3)
c.line(W / 2 - 120, H - 263, W / 2 + 120, H - 263)
c.setLineWidth(0.8)
c.line(W / 2 - 120, H - 268, W / 2 + 120, H - 268)

c.setFont("Helvetica", 14)
c.setFillColor(LIGHT_TEXT)
c.drawCentredString(W / 2, H - 295, "Fitness Goal Setting for Young Men")

pillar_fills  = [DARK_FILL, MID_DARK_FILL, MID_FILL]
pillar_labels = ["CARDIO", "STRENGTH", "SLEEP"]
pillar_y = H - 400
for i, (label, fill) in enumerate(zip(pillar_labels, pillar_fills)):
    px = 130 + i * 150
    c.setFillColor(fill)
    c.circle(px, pillar_y, 28, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    tw = c.stringWidth(label, "Helvetica-Bold", 8)
    c.drawString(px - tw / 2, pillar_y - 3, label)

name_y = 185
c.setFillColor(white)
c.roundRect(118, name_y - 55, 440, 70, 6, fill=1, stroke=0)
c.setStrokeColor(BORDER_COLOR); c.setLineWidth(0.5)
c.roundRect(118, name_y - 55, 440, 70, 6, fill=0, stroke=1)

c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 11)
c.drawString(130, name_y, "Name:")
c.setStrokeColor(BORDER_COLOR); c.setLineWidth(1)
c.line(185, name_y - 2, 530, name_y - 2)
c.drawString(130, name_y - 35, "Start Date:")
c.line(215, name_y - 37, 340, name_y - 37)
c.drawString(360, name_y - 35, "End Date:")
c.line(430, name_y - 37, 530, name_y - 37)

c.setFont("Helvetica", 9)
c.setFillColor(LIGHT_TEXT)
c.drawCentredString(W / 2, 80, "")
c.drawCentredString(W / 2, 68, "")
c.showPage()

# ==================== PAGE 2: GOAL SETTING ====================
draw_header(c, "SET YOUR GOALS", "Week 1: Baseline & Target Setting")
draw_footer(c, 2, 7)

y = H - 82
c.setFont("Helvetica", 9); c.setFillColor(GRAY_TEXT)
c.drawString(50, y, "Test yourself on each benchmark in Week 1. Then set a realistic 12-week target.")
y -= 18

section_bar(c, y, "cardio", "CARDIOVASCULAR FITNESS",
            "  — vigorous activity 3+ days/week produces the strongest benefits")
y -= 26
for label, fw in [
    ("My benchmark (mile time, laps, sustained run, etc.):", 220),
    ("Week 1 Baseline:", 160), ("12-Week Target:", 160),
    ("Days per week I'll do cardio:", 80), ("Activities I'll do:", 300),
]:
    c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
    c.drawString(58, y, label)
    draw_line_field(c, 58 + c.stringWidth(label, "Helvetica", 9) + 4, y - 2, fw)
    y -= 18
y -= 8

section_bar(c, y, "strength", "MUSCULAR STRENGTH",
            "  — 2-3 sessions/week, 8-15 reps, form over max weight, no maximal lifts")
y -= 26
headers  = ["Benchmark (you choose)", "Week 1 Baseline", "12-Week Target"]
col_xs   = [58, 280, 400]; col_ws = [215, 115, 110]
for hi, h in enumerate(headers):
    c.setFont("Helvetica-Bold", 8); c.setFillColor(GRAY_TEXT)
    c.drawString(col_xs[hi], y, h)
y -= 4; c.setStrokeColor(RULE_COLOR); c.line(58, y, W - 58, y); y -= 14
for row_num in range(3):
    c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
    c.drawString(58, y, f"{row_num + 1}.")
    for ci in range(3):
        draw_line_field(c, col_xs[ci] + (15 if ci == 0 else 0), y - 2,
                        col_ws[ci] - (15 if ci == 0 else 5))
    y -= 18
c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
c.drawString(58, y, "Days per week I'll strength train:")
draw_line_field(c, 58 + c.stringWidth("Days per week I'll strength train:", "Helvetica", 9) + 4, y - 2, 80)
y -= 22

section_bar(c, y, "sleep", "SLEEP & RECOVERY",
            "  — teens 14-18 need 8-10 hrs/night; exercise improves sleep, sleep improves everything")
y -= 26
for label, fw in [
    ("How many hours do I usually sleep on school nights?", 80),
    ("My sleep target (hours/night):", 80), ("Target bedtime:", 100),
    ("Target wake time:", 100), ("One thing I'll change to protect my sleep:", 250),
]:
    c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
    c.drawString(58, y, label)
    draw_line_field(c, 58 + c.stringWidth(label, "Helvetica", 9) + 4, y - 2, fw)
    y -= 18
y -= 8

section_bar(c, y, "notes", "WHY THIS MATTERS TO ME",
            "  — come back and re-read this when motivation drops")
y -= 24
for _ in range(3):
    draw_line_field(c, 58, y, W - 160); y -= 16
c.showPage()

# ==================== PAGES 3–4: WEEKLY LOG ====================
def draw_compact_week(c, week_num, y_top):
    y = y_top
    LEFT, RIGHT = 50, W - 50; TW = RIGHT - LEFT
    c.setFillColor(BG_NEAR_BLACK)
    c.rect(LEFT, y - 3, TW, 15, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(LEFT + 5, y, f"WEEK {week_num}")
    c.setFont("Helvetica", 7)
    c.drawString(LEFT + 65, y, "Dates: ____ / ____ to ____ / ____")
    c.setFillColor(LIGHT_TEXT)
    c.drawString(RIGHT - 235, y, "Cardio days: ___   Strength days: ___   Avg sleep: ___")
    y -= 16

    days = ["M", "T", "W", "Th", "F", "Sa", "Su"]
    label_w, notes_w = 52, 100
    day_w = (TW - label_w - notes_w) / 7

    c.setFillColor(ROW_ALT)
    c.rect(LEFT, y - 3, TW, 12, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 7); c.setFillColor(DARK_TEXT)
    for di, d in enumerate(days):
        dx = LEFT + label_w + di * day_w
        c.drawCentredString(dx + day_w / 2, y, d)
    c.drawString(LEFT + label_w + 7 * day_w + 6, y, "Notes")
    y -= 3
    c.setStrokeColor(RULE_COLOR); c.setLineWidth(0.3); c.line(LEFT, y, RIGHT, y)
    y -= 11

    for ri, (rlabel, rtype) in enumerate([("Cardio","checkbox"),("Strength","checkbox"),("Sleep hrs","field")]):
        if ri % 2 == 1:
            c.setFillColor(ROW_ALT); c.rect(LEFT, y - 3, TW, 13, fill=1, stroke=0)
        c.setFillColor(DARK_TEXT); c.circle(LEFT + 7, y + 2, 3, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 5)
        c.drawCentredString(LEFT + 7, y + 0.5, {"Cardio":"C","Strength":"S","Sleep hrs":"Z"}[rlabel])
        c.setFillColor(DARK_TEXT); c.setFont("Helvetica", 7)
        c.drawString(LEFT + 13, y, rlabel)
        for di in range(7):
            dx = LEFT + label_w + di * day_w
            if rtype == "checkbox":
                draw_checkbox(c, dx + day_w / 2 - 4, y - 2, 7)
            else:
                draw_line_field(c, dx + 3, y - 2, day_w - 10)
        draw_line_field(c, LEFT + label_w + 7 * day_w + 4, y - 2, notes_w - 10)
        y -= 13
    y -= 3
    c.setStrokeColor(BORDER_COLOR); c.setLineWidth(0.4); c.line(LEFT, y, RIGHT, y)
    return y - 6

for page_idx in range(2):
    ws = page_idx * 6 + 1; we = min(ws + 5, 12)
    draw_header(c, f"WEEKLY LOG — Weeks {ws}–{we}",
                "C = Cardio  |  S = Strength  |  Z = Sleep hrs  |  Consistency beats perfection.")
    draw_footer(c, page_idx + 3, 7)
    y = H - 78
    for w_offset in range(6):
        wn = ws + w_offset
        if wn > 12: break
        y = draw_compact_week(c, wn, y)
    c.showPage()

# ==================== PAGE 5: MID-POINT CHECK-IN ====================
draw_header(c, "MID-POINT CHECK-IN", "Week 6 — Halfway There")
draw_footer(c, 5, 7)
y = H - 82
c.setFont("Helvetica", 9); c.setFillColor(GRAY_TEXT)
c.drawString(50, y, "Re-test your benchmarks. Adjusting targets isn't failure.")
y -= 22
for sec_title, kind, fields in [
    ("CARDIO RE-TEST", "cardio", [
        ("Current benchmark result:", 230),
        ("On track?  (circle)    YES  /  AHEAD  /  BEHIND", 0),
        ("Adjusted target (if needed):", 230),
    ]),
    ("STRENGTH RE-TEST", "strength", [
        ("Benchmark 1 result:", 150),("  Benchmark 2 result:", 150),("  Benchmark 3 result:", 150),
        ("On track?  (circle)    YES  /  AHEAD  /  BEHIND", 0),
        ("Adjusted targets:", 230),
    ]),
    ("SLEEP CHECK", "sleep", [
        ("Average hours this past week:", 150),
        ("Hitting bedtime target?  (circle)    MOSTLY  /  SOMETIMES  /  RARELY", 0),
        ("What's getting in the way?", 270),
    ]),
]:
    section_bar(c, y, kind, sec_title); y -= 24
    for label, fw in fields:
        c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
        c.drawString(66, y, label)
        if fw > 0:
            draw_line_field(c, 66 + c.stringWidth(label, "Helvetica", 9) + 4, y - 2, fw)
        y -= 18
    y -= 8

section_bar(c, y, "notes", "REFLECTION"); y -= 26
for q in ["What's working well?","What's been hardest?","One thing I'll change for the next 6 weeks:"]:
    c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
    c.drawString(66, y, q); y -= 14
    draw_line_field(c, 66, y, W - 175); y -= 6
    draw_line_field(c, 66, y, W - 175); y -= 20
c.showPage()

# ==================== PAGE 6: FINAL RESULTS ====================
draw_header(c, "FINAL RESULTS", "Week 12 — See How Far You Came")
draw_footer(c, 6, 7)
y = H - 82
c.setFont("Helvetica", 9); c.setFillColor(GRAY_TEXT)
c.drawString(50, y, "Re-test everything. Write your final numbers next to your baseline. The gap is what you built.")
y -= 22
for sec_title, kind, fields in [
    ("CARDIO", "results", [
        ("Benchmark:", 200),("Week 1 Baseline:", 140),
        ("Week 12 Result:", 140),("Change:", 200),
    ]),
    ("STRENGTH", "strength", [
        ("Benchmark 1 — Baseline:", 80),("  Result:", 80),("  Change:", 80),
        ("Benchmark 2 — Baseline:", 80),("  Result:", 80),("  Change:", 80),
        ("Benchmark 3 — Baseline:", 80),("  Result:", 80),("  Change:", 80),
    ]),
    ("SLEEP", "sleep", [
        ("Avg hours/night over last 2 weeks:", 120),
        ("Compared to Week 1 average:", 170),
        ("Did sleep improve?  (circle)    YES  /  NO  /  ABOUT THE SAME", 0),
    ]),
]:
    section_bar(c, y, kind, sec_title); y -= 24
    for label, fw in fields:
        c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
        c.drawString(66, y, label)
        if fw > 0:
            draw_line_field(c, 66 + c.stringWidth(label, "Helvetica", 9) + 4, y - 2, fw)
        y -= 17
    y -= 8

section_bar(c, y, "notes", "LOOKING BACK"); y -= 26
for q in [
    "What am I most proud of from these 12 weeks?",
    "What surprised me?",
    "What will I keep doing after this challenge ends?",
    "Re-read your 'Why This Matters' from page 2. Was it worth it?",
]:
    c.setFont("Helvetica", 9); c.setFillColor(DARK_TEXT)
    c.drawString(66, y, q); y -= 14
    draw_line_field(c, 66, y, W - 175); y -= 6
    draw_line_field(c, 66, y, W - 175); y -= 17
c.showPage()

# ==================== PAGE 7: REFERENCES ====================
draw_header(c, "OFFICIAL GUIDELINES & SOURCES",
            "The evidence behind every recommendation in this program")
draw_footer(c, 7, 7)

# Reference entries — each is (org_label, fill, title, recommendation_text, url)
refs = [
    (
        "CDC",
        DARK_FILL,
        "Physical Activity Guidelines for Children & Adolescents",
        "Children and adolescents ages 6-17 need at least 60 minutes of moderate-to-vigorous "
        "physical activity daily. This should include aerobic activity most days, plus "
        "muscle-strengthening and bone-strengthening activities at least 3 days per week. "
        "Vigorous-intensity aerobic activity at least 3 days per week produces the strongest "
        "fitness benefits.",
        "cdc.gov/physical-activity-basics/guidelines/children.html",
        "https://www.cdc.gov/physical-activity-basics/guidelines/children.html",
    ),
    (
        "WHO",
        MID_DARK_FILL,
        "Global Guidelines on Physical Activity and Sedentary Behaviour (2020)",
        "Children and adolescents ages 5-17 should accumulate at least 60 minutes per day of "
        "moderate-to-vigorous intensity physical activity. Muscle- and bone-strengthening "
        "activities should be incorporated at least 3 times per week. More than 60 minutes "
        "of daily activity provides additional health benefits. Limiting sedentary time is "
        "separately recommended.",
        "who.int/publications/i/item/9789240015128",
        "https://www.who.int/publications/i/item/9789240015128",
    ),
    (
        "WHO",
        MID_DARK_FILL,
        "Physical Activity Fact Sheet",
        "Insufficient physical activity is a leading risk factor for noncommunicable disease. "
        "In children and adolescents, physical activity promotes bone health, encourages "
        "healthy growth and development of muscle, and improves motor and cognitive "
        "development. 80% of adolescents worldwide do not meet recommended activity levels.",
        "who.int/news-room/fact-sheets/detail/physical-activity",
        "https://www.who.int/news-room/fact-sheets/detail/physical-activity",
    ),
    (
        "AAP",
        MID_FILL,
        "Resistance Training for Children and Adolescents — Pediatrics (2020; reaffirmed Nov. 2024)",
        "Resistance training is safe and beneficial for youth when performed with proper "
        "technique and supervision. Programs should use 1-2 sets of 8-15 repetitions, "
        "prioritizing form over load. Preadolescents and adolescents should avoid power "
        "lifting, bodybuilding, and maximal lifts until physical and skeletal maturity. "
        "Starting with 2-3 sessions per week is appropriate for beginners.",
        "publications.aap.org/pediatrics/article/145/6/e20201011",
        "https://publications.aap.org/pediatrics/article/145/6/e20201011/76942/Resistance-Training-for-Children-and-Adolescents",
    ),
    (
        "AASM",
        LIGHT_FILL,
        "Teen Sleep Duration Health Advisory",
        "The AASM recommends teenagers ages 13-18 sleep 8-10 hours per 24 hours regularly "
        "to promote optimal health and daytime alertness during the critical transition from "
        "childhood to adulthood. Insufficient sleep in teenagers is specifically associated "
        "with increased risk of self-harm, suicidal thoughts, and poor academic performance.",
        "aasm.org/advocacy/position-statements/teen-sleep-duration-health-advisory",
        "https://aasm.org/advocacy/position-statements/teen-sleep-duration-health-advisory/",
    ),
]

LEFT   = 50
RIGHT  = W - 50
TW     = RIGHT - LEFT
y      = H - 80

for org, fill, title, rec, short_url, full_url in refs:
    # Estimate block height: title line + rec lines + url line + padding
    # Measure rec text lines at 8pt, max width TW-20
    words = rec.split()
    lines_count = 1; test_line = ""
    for w in words:
        test = (test_line + " " + w).strip()
        if c.stringWidth(test, "Helvetica", 8) <= TW - 20:
            test_line = test
        else:
            lines_count += 1; test_line = w
    block_h = 14 + lines_count * 10 + 14 + 10  # header + rec + url + gap

    if y - block_h < 44:
        c.showPage()
        draw_header(c, "OFFICIAL GUIDELINES & SOURCES (cont.)", "")
        draw_footer(c, 7, 7)
        y = H - 80

    # Header bar
    c.setFillColor(fill)
    c.rect(LEFT, y - 2, TW, 16, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    # Org badge inside bar
    badge = f"[{org}]"
    c.drawString(LEFT + 4, y + 1, badge)
    bw = c.stringWidth(badge, "Helvetica-Bold", 8)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(LEFT + bw + 10, y + 1, title)
    y -= 18

    # Recommendation body — indented block
    c.setFillColor(ROW_ALT)
    # Draw a left accent bar
    c.setFillColor(fill)
    c.rect(LEFT, y - (lines_count * 10) - 2, 3, lines_count * 10 + 4, fill=1, stroke=0)

    y = wrapped_text(c, rec,
                     LEFT + 10, y,
                     TW - 14,
                     "Helvetica", 8,
                     color=DARK_TEXT,
                     line_height=10)

    # URL line
    y -= 2
    c.setFont("Helvetica-Oblique", 7)
    c.setFillColor(GRAY_TEXT)
    c.drawString(LEFT + 10, y, short_url)
    url_w = c.stringWidth(short_url, "Helvetica-Oblique", 7)
    c.setStrokeColor(GRAY_TEXT); c.setLineWidth(0.3)
    c.line(LEFT + 10, y - 1, LEFT + 10 + url_w, y - 1)
    c.linkURL(full_url, (LEFT + 10, y - 2, LEFT + 10 + url_w, y + 7), relative=0)

    y -= 14

c.save()
print("Done — 7 pages.")