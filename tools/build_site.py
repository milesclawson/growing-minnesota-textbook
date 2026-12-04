"""Render a unit data module into MkDocs pages.

Usage: python tools/build_site.py unit1
Writes:
  docs/units/<slug>/index.md           unit overview (student)
  docs/units/<slug>/lesson-N-M.md      one page per lesson (student)
  docs/units/<slug>/quiz.md            unit quiz with answers
  docs/teacher/unit-N.md               teacher guide for the unit
"""
import importlib, os, sys, textwrap

ROOT = os.path.join(os.path.dirname(__file__), "..")
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "units"))


def lid(l):
    return "lesson-" + l["id"].replace(".", "-")


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


def mascot(pose, text, depth, title=None):
    names = {"welcome": "Welcome", "thinking": "Think about it", "tip": "Tip", "warning": "Careful", "encouraging": "You've got this", "celebration": "Nice work", "neutral": "Wren says"}
    kind = {"encouraging": "mascot-encourage"}.get(pose, f"mascot-{pose}")
    up = "../" * depth
    return (f'!!! {kind} "{title or names[pose]}"\n'
            f'    ![Wren the worm, {pose} pose]({up}img/mascot/{pose}.svg){{ class="mascot-admonition-img" }}\n'
            f'    {text}\n')


VIDEOS = {
    "1.1": ("greenhouse-safety-and-notebook", "Greenhouse Safety and Your Field Notebook"),
    "1.3": ("how-to-run-a-jar-test", "How to Run a Jar Test"),
    "1.5": ("inside-a-seed-and-germination-test", "Inside a Seed and the Germination Test"),
    "1.6": ("inside-a-seed-and-germination-test", "Inside a Seed and the Germination Test"),
    "1.8": ("count-back-from-frost", "Count Back from Frost: Building a Planting Calendar"),
}


def video_block(slug, title, depth=3):
    up = "../" * depth
    return (f'<video controls preload="metadata" width="100%" poster="{up}videos/{slug}-poster.png" title="{title}">\n'
            f'  <source src="{up}videos/{slug}.mp4" type="video/mp4">\n'
            f'  <track kind="captions" src="{up}videos/{slug}.vtt" srclang="en" label="English" default>\n'
            f'  Your browser does not support video.\n</video>\n')


def lesson_page(U, L, idx, lessons):
    d = 3  # units/<slug>/<lesson>/
    prev_l = lessons[idx - 1] if idx > 0 else None
    next_l = lessons[idx + 1] if idx + 1 < len(lessons) else None
    a = L["activity"]
    s = []
    s.append(f'---\ntitle: "Lesson {L["id"]}: {L["title"]}"\ndescription: "{L["goal"]}"\n---\n')
    s.append(f'# Lesson {L["id"]}: {L["title"]}\n')
    s.append(f'<p class="lesson-goal"><strong>Goal.</strong> {L["goal"]}</p>\n')
    s.append(mascot(*L["mascot"], depth=2))
    s.append("## Learning Targets\n")
    s.append("\n".join(f"- {t}" for t in L["targets"]) + "\n")
    if L["vocab"]:
        s.append("## Vocabulary\n")
        s.append(md_table(["Word", "Meaning"], [[f"**{w}**", m] for w, m in L["vocab"]]) + "\n")
    s.append(f'## Launch: {L["launch"]["title"]}\n')
    s.append(f'!!! question "Bell ringer"\n    {L["launch"]["prompt"]}\n\n    *Share:* {L["launch"]["share"]}\n')
    s.append("## Learn\n")
    s.append("\n\n".join(L["learn"]) + "\n")
    s.append(f'!!! abstract "Key idea"\n    {L["key_idea"]}\n')
    if L["id"] in VIDEOS:
        slug, vt = VIDEOS[L["id"]]
        s.append(f"## Watch: {vt}\n")
        s.append(video_block(slug, vt))
    if L.get("sim"):
        s.append("## Try the Tool\n")
        s.append(f'<iframe class="sim-frame" src="{"../" * d}sims/{L["sim"]}/main.html" title="{L["sim"].replace("-", " ").title()}" height="{ {"soil-jar-test": 420, "planting-calendar": 680}[L["sim"]] }" loading="lazy"></iframe>\n')
    if L.get("season"):
        s.append("## This Semester\n")
        s.append(f'=== "Fall version"\n\n    {L["season"]["fall"]}\n\n=== "Spring version"\n\n    {L["season"]["spring"]}\n')
    s.append(f'## Do: {a["title"]}\n')
    s.append("**Materials:** " + ", ".join(a["materials"]) + "\n")
    s.append("\n".join(f"{i}. {t}" for i, t in enumerate(a["steps"], 1)) + "\n")
    if a.get("frames"):
        s.append('!!! note "CER sentence frames"\n' + "\n".join(f"    {f}\n" for f in a["frames"]))
    if a.get("table"):
        s.append("**Record your data**\n")
        s.append(md_table(a["table"], [[" "] * len(a["table"]) for _ in range(a["rows"])]) + "\n")
    s.append("## Check: Exit Ticket\n")
    s.append("\n".join(f"{i}. {q}" for i, q in enumerate(L["check"], 1)) + "\n")
    s.append("## Where This Leads\n")
    s.append(f'!!! info "Pathway"\n    {L["pathway"]}\n')
    nav = []
    if prev_l:
        nav.append(f'[Previous: {prev_l["id"]} {prev_l["title"]}]({lid(prev_l)}.md)')
    if next_l:
        nav.append(f'[Next: {next_l["id"]} {next_l["title"]}]({lid(next_l)}.md)')
    else:
        nav.append("[Take the Unit 1 quiz](quiz.md)")
    s.append("---\n\n" + " | ".join(nav) + "\n")
    return "\n".join(s)


def unit_index(U, lessons):
    s = [f'---\ntitle: "Unit {U["number"]}: {U["title"]}"\ndescription: "{U["summary"]}"\n---\n',
         f'# Unit {U["number"]}: {U["title"]}\n',
         f'**{U["weeks"]}** | **{U["meetings"]} class meetings**\n',
         mascot("welcome", "Welcome to Unit 1. Every garden starts underground, so we start there too.", 2),
         "## Overview\n", U["summary"] + "\n",
         "## Essential Questions\n", "\n".join(f"- {q}" for q in U["essential_questions"]) + "\n",
         "## Lessons\n"]
    rows = [[f'[{l["id"]} {l["title"]}]({lid(l)}.md)', l["goal"]] for l in lessons]
    s.append(md_table(["Lesson", "What you will do"], rows) + "\n")
    s.append("## Performance Task\n")
    pt = U["performance_task"]
    s.append(f'**{pt["title"]}**\n\n{pt["prompt"]}\n')
    s.append(md_table(["Criterion", "What it looks like"], [[f"**{a}**", b] for a, b in pt["rubric"]]) + "\n")
    s.append("## Unit Self-Check\n")
    s.append("Rate yourself red (not yet), yellow (almost), or green (got it).\n")
    s.append("\n".join(f"- [ ] {c}" for c in U["checklist"]) + "\n")
    s.append("## Where This Leads\n")
    s.append(md_table(["Course", "How Unit 1 prepares you"], [[a, b] for a, b in U["pathway"]]) + "\n")
    s.append("## Unit Resources\n")
    s.append("- [Unit 1 quiz](quiz.md)\n- [Downloads](../../downloads/index.md): student workbook, teacher slides, and Canvas quiz\n- [Planting Calendar tool](../../sims/planting-calendar/index.md)\n- [Soil Jar Test tool](../../sims/soil-jar-test/index.md)\n")
    return "\n".join(s)


def quiz_page(U, quiz):
    s = [f'---\ntitle: "Unit {U["number"]} Quiz"\n---\n', f'# Unit {U["number"]} Quiz: {U["title"]}\n',
         "Answer each question, then open the answer to check yourself.\n", "---\n"]
    for i, (q, choices, ans, concept, why) in enumerate(quiz, 1):
        s.append(f"#### {i}. {q}\n")
        s.append('<div class="upper-alpha" markdown>\n' + "\n".join(f"1. {c}" for c in choices) + "\n</div>\n")
        letter = "ABCD"[ans]
        s.append(f'??? question "Show Answer"\n    The correct answer is **{letter}**. {why}\n\n    **Concept tested:** {concept}\n\n---\n')
    return "\n".join(s)


def teacher_page(U, lessons):
    s = [f'---\ntitle: "Teacher Guide: Unit {U["number"]}"\ndescription: "Meeting-by-meeting plan, prep, materials, differentiation, and answer keys."\n---\n',
         f'# Teacher Guide: Unit {U["number"]}, {U["title"]}\n',
         f'**{U["weeks"]}** | **{U["meetings"]} meetings** | Student pages: [Unit {U["number"]} overview](../units/{U["slug"]}/index.md)\n',
         "## At a Glance\n", U["summary"] + "\n"]
    s.append(md_table(["Meeting", "Lesson", "Type", "Main output"],
                      [[l["id"], l["title"], "Work day" if l["id"] in ("1.4", "1.6", "1.9") else "Lesson", l["activity"]["title"]] for l in lessons]) + "\n")
    s.append('!!! info "Timing"\n    Lessons are written for a 50-minute class. For an 80 to 90 minute block, double the Do portion and add the extension. Launch is 5 minutes, Learn is 10 to 15, Do is 20 to 25, and Check is 5.\n')
    s.append('!!! warning "Every-other-day schedule"\n    Jars, germination bags, and worm bins keep going between meetings. Plan caretakers for the off days and check the worm bin moisture on every meeting.\n')
    s.append("## Fall and Spring Differences\n")
    s.append(md_table(["Meeting", "Fall version", "Spring version"],
                      [[l["id"], l["season"]["fall"], l["season"]["spring"]] for l in lessons if l.get("season")]) + "\n")
    s.append("## Meeting-by-Meeting Plan\n")
    for l in lessons:
        t = l["teacher"]
        s.append(f'### {l["id"]} {l["title"]}\n')
        s.append(f'**Student page:** [Lesson {l["id"]}](../units/{U["slug"]}/{lid(l)}.md)\n')
        s.append("**Prep**\n\n" + "\n".join(f"- {x}" for x in t["prep"]) + "\n")
        s.append("**Materials:** " + ", ".join(t["materials"]) + "\n")
        s.append("**Teaching moves**\n\n" + "\n".join(f"- {x}" for x in t["moves"]) + "\n")
        s.append(f'**Differentiation**\n\n- Support: {t["support"]}\n- Extension (grade 8 or returning students): {t["extension"]}\n')
        s.append("**Look for**\n\n" + "\n".join(f"- {x}" for x in t["look_fors"]) + "\n")
        s.append("**Answer key (exit ticket)**\n\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(t["answers"], 1)) + "\n")
    s.append("## Performance Task Rubric\n")
    pt = U["performance_task"]
    s.append(f'**{pt["title"]}**\n')
    s.append(md_table(["Criterion", "4 (Exceeds)", "3 (Meets)", "2 (Approaching)", "1 (Beginning)"],
                      [[f"**{a}**", f"{b} and goes beyond with an extra comparison or insight.", b, "Partly meets the description; one part is missing or unclear.", "Attempted but incomplete."] for a, b in pt["rubric"]]) + "\n")
    s.append("## Common Misconceptions\n")
    s.append("- Dirt and soil are the same thing. Soil is a living mixture with organic matter and air.\n- Clay is bad soil. Clay holds water and nutrients; the problem is too much of it.\n- Seeds are dead until planted. Seeds are alive and waiting.\n- Frost dates are guarantees. They are averages.\n")
    s.append("## Materials Checklist for the Unit\n")
    mats = sorted({m for l in lessons for m in l["teacher"]["materials"]})
    s.append("\n".join(f"- [ ] {m}" for m in mats) + "\n")
    return "\n".join(s)


def write(path, content):
    path = os.path.join(DOCS, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def main(name):
    m = importlib.import_module(name)
    U, lessons, quiz = m.UNIT, m.LESSONS, m.QUIZ
    base = f'units/{U["slug"]}'
    write(f"{base}/index.md", unit_index(U, lessons))
    for i, L in enumerate(lessons):
        write(f"{base}/{lid(L)}.md", lesson_page(U, L, i, lessons))
    write(f"{base}/quiz.md", quiz_page(U, quiz))
    write(f'teacher/unit-{U["number"]}.md', teacher_page(U, lessons))
    print("wrote", len(lessons), "lessons")


if __name__ == "__main__":
    main(sys.argv[1])
