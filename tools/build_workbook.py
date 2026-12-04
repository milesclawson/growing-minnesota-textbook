"""Build the student workbook (.docx) for a unit. Usage: python tools/build_workbook.py unit1"""
import importlib, os, sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "units"))
ROOT = os.path.join(os.path.dirname(__file__), "..")
GREEN, DARK, PALE, AMBER, INK, MUT = "2E7D32", "1B5E20", "E8F5E9", "F9A825", "1F2A24", "5B6B62"
HEAD, BODY = "Georgia", "Calibri"


def rgb(h):
    return RGBColor.from_string(h)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def borders(table, color="B7C9BC", sz=6):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def row_height(row, inches):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight"); h.set(qn("w:val"), str(int(inches * 1440))); h.set(qn("w:hRule"), "atLeast")
    trPr.append(h)


def para(doc, text="", size=11, bold=False, color=INK, font=BODY, after=6, before=0, align=None, italic=False, keep=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if keep:
        p.paragraph_format.keep_with_next = True
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text); r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic; r.font.name = font; r.font.color.rgb = rgb(color)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    return p


def heading(doc, text, level=1):
    size = {1: 22, 2: 15, 3: 12}[level]
    p = para(doc, text, size, True, DARK if level < 3 else GREEN, HEAD if level < 3 else BODY, after=6, before=10 if level > 1 else 0, keep=True)
    p.style = doc.styles[f"Heading {level}"]
    for r in p.runs:
        r.font.size = Pt(size); r.font.bold = True; r.font.name = HEAD if level < 3 else BODY; r.font.color.rgb = rgb(DARK if level < 3 else GREEN)
    return p


def callout(doc, label, text, fill=PALE):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0); shade(c, fill)
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
    r = p.add_run(label.upper()); r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = rgb(GREEN); r.font.name = BODY
    p2 = c.add_paragraph(); p2.paragraph_format.space_after = Pt(2)
    r2 = p2.add_run(text); r2.font.size = Pt(11); r2.font.name = BODY; r2.font.color.rgb = rgb(INK)
    para(doc, "", after=4)


def grid(doc, headers, rows, widths=None, row_h=0.4, header_fill=DARK):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders(t)
    for j, h in enumerate(headers):
        c = t.rows[0].cells[j]; shade(c, header_fill)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h); r.font.bold = True; r.font.size = Pt(10); r.font.color.rgb = rgb("FFFFFF"); r.font.name = BODY
    for i, row in enumerate(rows, 1):
        row_height(t.rows[i], row_h)
        for j, v in enumerate(row):
            c = t.rows[i].cells[j]
            if i % 2 == 0:
                shade(c, "F7FAF6")
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            if v:
                r = p.add_run(v); r.font.size = Pt(10); r.font.name = BODY; r.font.color.rgb = rgb(INK)
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Inches(w)
    para(doc, "", after=4)
    return t


def lines(doc, n, label=None):
    if label:
        para(doc, label, 10, True, MUT, after=2, keep=True)
    for _ in range(n):
        p = para(doc, "", after=0)
        pPr = p._p.get_or_add_pPr()
        pb = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
        bt.set(qn("w:val"), "single"); bt.set(qn("w:sz"), "4"); bt.set(qn("w:color"), "B7C9BC"); bt.set(qn("w:space"), "1")
        pb.append(bt); pPr.append(pb)
        p.paragraph_format.space_after = Pt(10)
        p.add_run(" ").font.size = Pt(12)


def footer(section, text):
    p = section.footer.paragraphs[0]; p.text = ""
    r = p.add_run(text + "   |   Page "); r.font.size = Pt(9); r.font.color.rgb = rgb(MUT); r.font.name = BODY
    for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        r2 = p.add_run(); r2.font.size = Pt(9); r2.font.color.rgb = rgb(MUT)
        if kind:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r2._r.append(fc)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r2._r.append(it)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def build(name):
    m = importlib.import_module(name)
    U, LS = m.UNIT, m.LESSONS
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = BODY; st.font.size = Pt(11)
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Inches(0.9); sec.top_margin = Inches(0.8); sec.bottom_margin = Inches(0.8)
    footer(sec, f'Growing Minnesota  |  Unit {U["number"]} Student Workbook')

    # Cover
    para(doc, "", after=60)
    para(doc, "GROWING MINNESOTA", 13, True, GREEN, after=4)
    para(doc, "Agriculture & Sustainability", 12, False, MUT, after=30)
    para(doc, f'Unit {U["number"]}', 34, True, DARK, HEAD, after=0)
    para(doc, U["title"], 30, True, DARK, HEAD, after=18)
    para(doc, "Student Workbook", 18, False, GREEN, after=60)
    for label in ("Name", "Class period", "Crew", "Semester (fall or spring)"):
        para(doc, f"{label}: ______________________________________", 13, after=14)
    doc.add_page_break()

    # How to use
    heading(doc, "How to Use This Workbook")
    para(doc, "This workbook goes with the lessons on the course website. Use it to record data, write answers, and keep your thinking in one place. Bring it to every class.")
    heading(doc, "Field notebook headings", 2)
    grid(doc, ["Heading", "What goes here"], [["Date", "The day you did the work."], ["Question", "What you are trying to find out."], ["What I did", "Steps, in your own words."], ["What I saw", "Data: numbers with units, and observations."], ["What I think", "Claim, evidence, reasoning."]], [1.6, 5.1], 0.3)
    heading(doc, "CER sentence frames", 2)
    callout(doc, "Claim", "I think ____ because ____.")
    callout(doc, "Evidence", "The data show ____ (include numbers and units).")
    callout(doc, "Reasoning", "This matters because ____.")
    heading(doc, "Safety reminders", 2)
    para(doc, "Walk. Wash your hands before and after plant work. Do not taste anything unless your teacher says it is food. Tell your teacher right away about spills or broken glass.")
    doc.add_page_break()

    # Unit overview
    heading(doc, f'Unit {U["number"]} Overview')
    para(doc, U["summary"])
    heading(doc, "Essential questions", 2)
    for q in U["essential_questions"]:
        para(doc, "•  " + q, after=3)
    doc.add_page_break()

    # Lessons
    for L in LS:
        a = L["activity"]
        heading(doc, f'Lesson {L["id"]}: {L["title"]}')
        callout(doc, "Goal", L["goal"])
        heading(doc, "Learning targets", 3)
        for t in L["targets"]:
            para(doc, "☐  " + t, after=2)
        if L["vocab"]:
            heading(doc, "Vocabulary", 3)
            grid(doc, ["Word", "Definition", "In my own words"], [[w, d, ""] for w, d in L["vocab"]], [1.3, 3.0, 2.4], 0.5)
        heading(doc, f'Launch: {L["launch"]["title"]}', 3)
        para(doc, L["launch"]["prompt"], italic=True, after=4)
        lines(doc, 3)
        heading(doc, f'Do: {a["title"]}', 3)
        para(doc, "Materials: " + ", ".join(a["materials"]), 10, color=MUT, after=4)
        for i, s_ in enumerate(a["steps"], 1):
            para(doc, f"{i}.  {s_}", after=3)
        if a.get("frames"):
            for f_ in a["frames"]:
                para(doc, "     " + f_, 10.5, color=GREEN, after=1)
        if a.get("table"):
            para(doc, "Record your data", 10, True, MUT, after=3, before=6, keep=True)
            grid(doc, a["table"], [[""] * len(a["table"]) for _ in range(a["rows"])], None, 0.38)
        heading(doc, "My notes and sketches", 3)
        lines(doc, 4)
        heading(doc, "Exit ticket", 3)
        for i, q in enumerate(L["check"], 1):
            para(doc, f"{i}.  {q}", after=2)
            lines(doc, 2)
        doc.add_page_break()

    # Performance task
    pt = U["performance_task"]
    heading(doc, "Performance Task")
    para(doc, pt["title"], 14, True, GREEN, after=4)
    para(doc, pt["prompt"])
    lines(doc, 10, "Claim, evidence, reasoning")
    para(doc, "Data table or graph", 10, True, MUT, before=8, after=4)
    grid(doc, ["", "", "", ""], [[""] * 4 for _ in range(5)], None, 0.4, "5B6B62")
    heading(doc, "Rubric", 2)
    grid(doc, ["Criterion", "What it looks like", "My score (1-4)"], [[a, b, ""] for a, b in pt["rubric"]], [1.3, 4.2, 1.2], 0.55)
    doc.add_page_break()

    # Self-check
    heading(doc, "Unit Self-Check")
    para(doc, "Mark each target red (not yet), yellow (almost), or green (got it). Circle one for each.")
    grid(doc, ["I can...", "Red", "Yellow", "Green"], [[c.replace("I can ", "", 1), "○", "○", "○"] for c in U["checklist"]], [4.6, 0.7, 0.7, 0.7], 0.45)
    lines(doc, 3, "One thing I want to practice more")

    out = os.path.join(ROOT, "docs", "downloads", f'unit-{U["number"]}-student-workbook.docx')
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    build(sys.argv[1])
