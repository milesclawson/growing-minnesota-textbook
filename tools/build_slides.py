"""Build the teacher slide deck (.pptx) for a unit. Usage: python tools/build_slides.py unit1"""
import importlib, math, os, re, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "units"))
ROOT = os.path.join(os.path.dirname(__file__), "..")

C = dict(green="2E7D32", dark="1B5E20", pale="E8F5E9", amber="F9A825", ink="1F2A24", mut="5B6B62", soil="6D4C41", white="FFFFFF", line="D5E0D8", cream="F7FAF6")
rgb = lambda k: RGBColor.from_string(C[k])
HEAD, BODY = "Georgia", "Calibri"
W, H = 13.333, 7.5
warnings = []


def est_lines(text, size_pt, width_in):
    cpl = max(1, int(width_in * 72 / (size_pt * 0.52)))
    return sum(max(1, math.ceil(len(p) / cpl)) for p in text.split("\n"))


def check_fit(label, text, size, width, height):
    need = est_lines(text, size, width) * size * 1.25 / 72
    if need > height:
        warnings.append(f"{label}: needs {need:.1f}in of {height:.1f}in")


def rect(slide, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line); s.line.width = Pt(1)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    return s


def text(slide, x, y, w, h, t, size=20, color="ink", bold=False, font=BODY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, label=None, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    for i, line in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic; r.font.name = font; r.font.color.rgb = rgb(color)
    check_fit(label or t[:30], t, size, w - 0.1, h)
    return box


def bullets(slide, x, y, w, h, items, size=22, numbered=False, gap=10, label=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    total = ""
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        prefix = f"{i + 1}.  " if numbered else "•  "
        r = p.add_run(); r.text = prefix + it
        r.font.size = Pt(size); r.font.name = BODY; r.font.color.rgb = rgb("ink")
        total += prefix + it + "\n"
    need = est_lines(total.strip(), size, w - 0.1) * size * 1.25 / 72 + len(items) * gap / 72
    if need > h:
        warnings.append(f"{label or items[0][:30]}: needs {need:.1f}in of {h:.1f}in")
    return box


def base(prs, bg="white"):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(bg)
    return s


def header(s, title, kicker, n_total):
    rect(s, 0, 0, W, 0.14, "green")
    text(s, 0.6, 0.32, 9.5, 0.3, kicker.upper(), 12, "mut", True)
    text(s, 0.6, 0.62, 12, 0.85, title, 34, "dark", True, HEAD, label="title " + title)
    rect(s, 0.65, 1.5, 0.9, 0.06, "amber")


def footer(s, left, num):
    text(s, 0.6, 7.05, 8, 0.3, left, 10, "mut")
    text(s, 11.9, 7.05, 0.9, 0.3, str(num), 10, "mut", align=PP_ALIGN.RIGHT)


def notes(s, body):
    s.notes_slide.notes_text_frame.text = body


def first_sentence(p, limit=170):
    m = re.match(r"(.+?[.!?])(\s|$)", p)
    t = m.group(1) if m else p
    return t if len(t) <= limit else t[: limit - 1].rsplit(" ", 1)[0] + "."


def build(name):
    m = importlib.import_module(name)
    U, LS = m.UNIT, m.LESSONS
    prs = Presentation(); prs.slide_width = Inches(W); prs.slide_height = Inches(H)
    foot = f'Growing Minnesota | Unit {U["number"]}: {U["title"]}'
    n = 0

    # Title slide
    s = base(prs, "dark"); n += 1
    rect(s, 0, 0, 0.5, H, "amber")
    text(s, 1.2, 1.7, 10.5, 0.4, "GROWING MINNESOTA  |  TEACHER SLIDES", 14, "amber", True)
    text(s, 1.2, 2.2, 10.8, 2.2, f'Unit {U["number"]}\n{U["title"]}', 40, "white", True, HEAD, label="title slide")
    text(s, 1.2, 4.7, 10, 0.8, f'{U["weeks"]}  |  {U["meetings"]} class meetings', 20, "pale")
    text(s, 1.2, 6.5, 10, 0.4, "Agriculture & Sustainability, Grades 7-8", 14, "pale")
    notes(s, "Unit opener. Preview the essential questions, then move to the unit map.")

    # Unit overview
    s = base(prs, "cream"); n += 1
    header(s, "Unit Overview", f"Unit {U['number']}", len(LS))
    text(s, 0.6, 1.8, 5.8, 0.4, "Essential questions", 16, "green", True)
    bullets(s, 0.6, 2.2, 5.8, 3.6, U["essential_questions"], 20, label="EQs")
    text(s, 6.9, 1.8, 5.8, 0.4, "Lessons", 16, "green", True)
    bullets(s, 6.9, 2.2, 5.8, 4.6, [f'{l["id"]}  {l["title"]}' for l in LS], 17, gap=4, label="lesson list")
    footer(s, foot, n)
    notes(s, U["summary"])

    for L in LS:
        t, a = L["teacher"], L["activity"]
        # Lesson title
        s = base(prs, "white"); n += 1
        rect(s, 0, 0, 4.6, H, "dark")
        text(s, 0.5, 2.3, 3.8, 1.3, L["id"], 72, "amber", True, HEAD, label="lesson id")
        text(s, 0.5, 3.8, 3.8, 1.8, L["title"], 24, "white", True, HEAD, label="lesson title " + L["id"])
        text(s, 5.1, 1.0, 7.6, 0.4, "GOAL", 12, "mut", True)
        text(s, 5.1, 1.35, 7.6, 1.4, L["goal"], 26, "dark", True, HEAD, label="goal " + L["id"])
        text(s, 5.1, 3.2, 7.6, 0.4, "LEARNING TARGETS", 12, "mut", True)
        bullets(s, 5.1, 3.6, 7.6, 3.0, L["targets"], 20, label="targets " + L["id"])
        notes(s, f'Prep:\n- ' + "\n- ".join(t["prep"]) + f'\n\nMaterials: ' + ", ".join(t["materials"]))

        # Bell ringer
        s = base(prs, "cream"); n += 1
        header(s, f'Launch: {L["launch"]["title"]}', f'Lesson {L["id"]}  |  Bell ringer  |  5 min', len(LS))
        rect(s, 0.6, 1.9, 12.1, 3.2, "white", MSO_SHAPE.ROUNDED_RECTANGLE, "line")
        text(s, 1.0, 2.2, 11.3, 2.6, L["launch"]["prompt"], 28, "ink", False, label="bellringer " + L["id"], anchor=MSO_ANCHOR.MIDDLE)
        text(s, 0.6, 5.5, 12, 0.5, "Share: " + L["launch"]["share"], 18, "mut", italic=True)
        footer(s, foot, n)
        notes(s, "Give students 3 to 5 minutes to write silently. Then share as indicated.")

        # Vocabulary
        if L["vocab"]:
            s = base(prs, "white"); n += 1
            header(s, "Vocabulary", f'Lesson {L["id"]}', len(LS))
            cols = 2; cw = 5.9; ch = 1.28
            for i, (w, d) in enumerate(L["vocab"]):
                cx = 0.6 + (i % cols) * (cw + 0.3); cy = 1.9 + (i // cols) * (ch + 0.15)
                rect(s, cx, cy, cw, ch, "pale", MSO_SHAPE.ROUNDED_RECTANGLE)
                text(s, cx + 0.2, cy + 0.08, cw - 0.4, 0.4, w, 20, "dark", True, HEAD)
                text(s, cx + 0.2, cy + 0.5, cw - 0.4, 0.75, d, 14, "ink", label=f"vocab {w}")
            footer(s, foot, n)
            notes(s, "Say each word aloud and have students repeat. Ask for an example before showing the definition when possible.")

        # Learn
        s = base(prs, "white"); n += 1
        header(s, "Learn", f'Lesson {L["id"]}  |  Key ideas', len(LS))
        pts = [first_sentence(p) for p in L["learn"]][:3]
        bullets(s, 0.6, 1.9, 7.6, 4.8, pts, 22, gap=14, label="learn " + L["id"])
        rect(s, 8.7, 1.9, 4.0, 3.6, "pale", MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s, 8.7, 1.9, 0.12, 3.6, "amber")
        text(s, 9.05, 2.05, 3.5, 0.4, "KEY IDEA", 12, "green", True)
        text(s, 9.05, 2.45, 3.5, 2.9, L["key_idea"], 20, "dark", True, HEAD, label="key idea " + L["id"])
        footer(s, foot, n)
        notes(s, "Full text for this section is on the student lesson page.\n\n" + "\n\n".join(L["learn"]))

        # Activity
        s = base(prs, "cream"); n += 1
        header(s, f'Do: {a["title"]}', f'Lesson {L["id"]}  |  Activity', len(LS))
        steps = a["steps"]
        half = math.ceil(len(steps) / 2) if len(steps) > 4 else len(steps)
        if len(steps) > 4:
            bullets(s, 0.6, 1.8, 6.0, 4.5, [f"{x}" for x in steps[:half]], 16, numbered=True, gap=8, label="steps A " + L["id"])
            box2 = bullets(s, 6.9, 1.8, 5.9, 4.5, steps[half:], 16, numbered=True, gap=8, label="steps B " + L["id"])
            for i, p in enumerate(box2.text_frame.paragraphs):
                for r in p.runs:
                    r.text = re.sub(r"^\d+\.", f"{half + i + 1}.", r.text)
        else:
            bullets(s, 0.6, 1.8, 12, 4.5, steps, 22, numbered=True, gap=12, label="steps " + L["id"])
        rect(s, 0.6, 6.25, 12.1, 0.65, "white", MSO_SHAPE.ROUNDED_RECTANGLE, "line")
        text(s, 0.8, 6.3, 11.7, 0.55, "Materials: " + ", ".join(a["materials"]), 13, "mut", anchor=MSO_ANCHOR.MIDDLE, label="materials " + L["id"])
        footer(s, foot, n)
        notes(s, "Teaching moves:\n- " + "\n- ".join(t["moves"]) + f'\n\nSupport: {t["support"]}\nExtension: {t["extension"]}\n\nLook for:\n- ' + "\n- ".join(t["look_fors"]))

        # Exit ticket
        s = base(prs, "dark"); n += 1
        rect(s, 0, 0, 0.5, H, "amber")
        text(s, 1.2, 0.9, 10, 0.4, f'EXIT TICKET  |  LESSON {L["id"]}', 14, "amber", True)
        text(s, 1.2, 1.5, 11, 0.9, "Check", 40, "white", True, HEAD)
        bullets(s, 1.2, 2.6, 11, 3.8, L["check"], 26, numbered=True, gap=18, label="exit " + L["id"])
        for p in s.shapes[-1].text_frame.paragraphs:
            for r in p.runs:
                r.font.color.rgb = rgb("white")
        notes(s, "Answer key:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(t["answers"], 1)))

    # Closing
    pt = U["performance_task"]
    s = base(prs, "cream"); n += 1
    header(s, "Performance Task", f"Unit {U['number']}", len(LS))
    text(s, 0.6, 1.8, 12, 0.5, pt["title"], 26, "dark", True, HEAD, label="pt title")
    text(s, 0.6, 2.5, 12, 1.2, pt["prompt"], 18, label="pt prompt")
    rows = len(pt["rubric"]) + 1
    tbl = s.shapes.add_table(rows, 2, Inches(0.6), Inches(3.9), Inches(12.1), Inches(0.5 * rows)).table
    tbl.columns[0].width = Inches(2.2); tbl.columns[1].width = Inches(9.9)
    for j, htxt in enumerate(["Criterion", "What it looks like"]):
        c = tbl.cell(0, j); c.text = htxt
        c.fill.solid(); c.fill.fore_color.rgb = rgb("dark")
        for p in c.text_frame.paragraphs:
            for r in p.runs: r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = rgb("white"); r.font.name = BODY
    for i, (a_, b_) in enumerate(pt["rubric"], 1):
        for j, v in enumerate([a_, b_]):
            c = tbl.cell(i, j); c.text = v
            c.fill.solid(); c.fill.fore_color.rgb = rgb("white" if i % 2 else "pale")
            for p in c.text_frame.paragraphs:
                for r in p.runs: r.font.size = Pt(13); r.font.bold = (j == 0); r.font.color.rgb = rgb("ink"); r.font.name = BODY
    footer(s, foot, n)
    notes(s, "Hand out the rubric. Students may use data tables from Lessons 1.2 and 1.3.")

    out = os.path.join(ROOT, "docs", "downloads", f'unit-{U["number"]}-teacher-slides.pptx')
    prs.save(out)
    print("saved", out, "slides:", len(prs.slides))
    for w in warnings:
        print("FIT WARNING:", w)


if __name__ == "__main__":
    build(sys.argv[1])
