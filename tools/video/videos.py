"""Scripts and scenes for the Unit 1 explainer videos. Each scene = (narration, draw function -> Cv)."""
from lib import *

UNIT = "Unit 1  |  Soil, Seeds & the Planting Calendar"


def rules_scene(k):
    items = ["Walk. Never run. Wet floors are slippery.", "Wash your hands before and after plant work.", "Never taste anything unless your teacher says it is food and approves it.", "Tell your teacher right away about spills, broken glass, or anything that looks wrong.", "Use tools only for their job. Carry them with the sharp end pointing down."]
    def f():
        cv = frame("Lesson 1.1", "Greenhouse safety rules", "warning" if k == 4 else "neutral")
        y = 270
        for i, it in enumerate(items[:k + 1]):
            cv.rect(110, y, 1480, 118, P["white"], r=18, outline=P["line"])
            cv.circle(180, y + 59, 36, P["green"]); cv.text(180, y + 28, str(i + 1), 46, "#fff", "bold", anchor="c")
            cv.text(250, y + 34, it, 38, P["ink"], maxw=1300)
            y += 138
        return cv
    return f


def notebook_scene(k):
    heads = [("Date", "The day you did the work."), ("Question", "What you are trying to find out."), ("What I did", "Your steps, in order."), ("What I saw", "Data: numbers with units, plus observations."), ("What I think", "Claim, evidence, reasoning.")]
    def f():
        cv = frame("Lesson 1.1", "Your field notebook headings", "tip" if k == 4 else "neutral")
        y = 270
        for i, (h, d) in enumerate(heads[:k + 1]):
            cv.rect(110, y, 1480, 118, P["pale"], r=18)
            cv.rect(110, y, 14, 118, P["amber"])
            cv.text(160, y + 30, h, 44, P["dark"], "head"); cv.text(660, y + 36, d, 36, P["ink"])
            y += 138
        return cv
    return f


def cer_scene(example=False):
    def f():
        cv = frame("Lesson 1.1", "Claim, evidence, reasoning", "thinking")
        rows = [("Claim", "The greenhouse is warmer than outside.", "A one-sentence answer."), ("Evidence", "The greenhouse read 78 degrees. Outside read 61 degrees.", "The data that supports it."), ("Reasoning", "Sunlight passes through the glass and heats the air inside.", "Connects the evidence to a science idea.")]
        y = 270
        for h, ex, d in rows:
            cv.rect(110, y, 1480, 210, P["white"], r=18, outline=P["line"])
            cv.text(150, y + 28, h.upper(), 30, P["green"], "bold")
            cv.text(150, y + 78, ex if example else d, 40, P["ink"], maxw=1380)
            y += 240
        return cv
    return f


def simple(kicker, title, lines, upto=None, pose=None, size=46):
    def f():
        cv = frame(kicker, title, pose)
        bullets_list(cv, 110, 290, lines, upto if upto is not None else len(lines), size=size)
        return cv
    return f


# ---------------------------------------------------------------- V1
V1 = dict(slug="greenhouse-safety-and-notebook", title="Greenhouse Safety and Your Field Notebook", lesson="1.1", scenes=[
    ("Welcome to the greenhouse. In this video you will learn the safety rules and how to keep your field notebook.", lambda: title_card(UNIT + "  |  Lesson 1.1", "Greenhouse Safety and Your Notebook", "Rules and routines for the whole semester")),
    ("First, safety. Rule one: walk, never run. Wet floors are slippery.", rules_scene(0)),
    ("Rule two: wash your hands before and after plant work.", rules_scene(1)),
    ("Rule three: never taste anything unless your teacher says it is food and approves it.", rules_scene(2)),
    ("Rule four: tell your teacher right away about spills, broken glass, or anything that looks wrong.", rules_scene(3)),
    ("Rule five: use tools only for their job, and carry them with the sharp end pointing down.", rules_scene(4)),
    ("Now your field notebook. Scientists keep notebooks, and every entry in this class has the same five headings.", notebook_scene(0)),
    ("Start with the date and your question. Then write what you did, step by step.", notebook_scene(2)),
    ("Under what I saw, write your data: numbers with units, and the things you observed. Under what I think, write your claim, evidence, and reasoning.", notebook_scene(4)),
    ("A claim is a one sentence answer. Evidence is the data that supports it. Reasoning connects the evidence to a science idea.", cer_scene(False)),
    ("For example. Claim: the greenhouse is warmer than outside. Evidence: the greenhouse read 78 degrees, and outside read 61 degrees. Reasoning: sunlight passes through the glass and heats the air inside.", cer_scene(True)),
    ("Safe hands, a good question, and evidence. You are ready to grow. See you in the greenhouse.", lambda: title_card(UNIT, "See you in the greenhouse", "Next: Lesson 1.2, What Is Soil?")),
])

# ---------------------------------------------------------------- V2 jar test
JX, JY, JW, JH = 1200, 300, 380, 640
SOILT = 0.33


def jar_scene(title, kicker="Lesson 1.3", pose=None, side=None, **kw):
    def f():
        cv = frame(kicker, title, pose)
        jar(cv, JX, JY, JW, JH, **kw)
        if side:
            side(cv)
        return cv
    return f


def side_text(lines, size=44):
    def g(cv):
        bullets_list(cv, 110, 290, lines, len(lines), size=size, maxw=900)
    return g


def label_layers(cv, labels, x=JX + JW + 30, tops=()):
    for tf in tops:
        cv.rect(JX - 22, JY + JH - tf * JH - 14, 70, 22, "#F2DE8C", outline="#B28704", width=2)
    for (txt, col, yfrac) in labels:
        cv.text(x, JY + JH - yfrac * JH - 18, txt, 34, col, "bold")


def measure_side(cv):
    jar(cv, 760, 300, 300, 640, sand=0.132 * 640 / 640 * 1.0, silt=0.132, clay=0.066)
    # ruler
    cv.rect(640, 300, 70, 640, "#FFF3C4", outline="#B28704", width=3)
    for mm in range(0, 51, 5):
        yy = 940 - (mm / 50) * (0.33 * 640)
        cv.line([(640, yy), (640 + (40 if mm % 10 == 0 else 24), yy)], P["ink"], 2)
        if mm % 10 == 0:
            cv.text(595, yy - 14, str(mm), 24, P["ink"], anchor="r")
    cv.text(640, 960, "mm", 26, P["mut"], "bold")
    for txt, col, yy in (("Clay 10 mm", P["clay"], 0.30), ("Silt 20 mm", P["silt"], 0.18), ("Sand 20 mm", "#B8893A", 0.06)):
        cv.text(1100, 940 - yy * 640 - 40, txt, 36, col, "bold")


def percent_panel(cv):
    rows = [("Sand", 20, "#D9B26F", 40), ("Silt", 20, "#A8845A", 40), ("Clay", 10, "#7A4E36", 20)]
    y = 290
    cv.text(110, y, "Layer height divided by total (50 mm), times 100", 36, P["mut"]); y += 80
    for n, mm, col, pct in rows:
        cv.text(110, y, f"{n}:  {mm} / 50 = {mm/50:.1f}  =", 42, P["ink"], "bold")
        cv.rect(880, y + 4, 520, 44, "#EEF3EF", r=22); cv.rect(880, y + 4, 520 * pct / 100, 44, col, r=22)
        cv.text(1430, y, f"{pct}%", 44, P["dark"], "bold")
        y += 130
    cv.rect(110, y + 20, 1360, 120, P["pale"], r=18)
    cv.text(150, y + 48, "Total of all layers: 20 + 20 + 10 = 50 mm", 40, P["dark"], "bold")


def loam_panel(cv):
    cv.text(110, 290, "Loam is the gardener's favorite:", 46, P["ink"], "bold")
    for i, (n, pct, col) in enumerate((("sand", 40, P["sand"]), ("silt", 40, P["silt"]), ("clay", 20, P["clay"]))):
        x = 110 + i * 470
        cv.rect(x, 400, 430, 260, P["white"], r=20, outline=P["line"])
        cv.rect(x + 30, 440, 370, 36, col, r=18)
        cv.text(x + 215, 500, f"{pct}%", 90, P["dark"], "head", anchor="c")
        cv.text(x + 215, 610, n, 38, P["mut"], "bold", anchor="c")
    pill(cv, 110, 740, "Open the Soil Jar Test tool and enter your layers", P["green"], size=36)
    cv.text(110, 850, "It names your soil texture for you.", 36, P["mut"])


V2 = dict(slug="how-to-run-a-jar-test", title="How to Run a Jar Test", lesson="1.3", scenes=[
    ("How to run a jar test. In about two days, you will measure the sand, silt, and clay in a soil sample.", lambda: title_card(UNIT + "  |  Lesson 1.3", "How to Run a Jar Test", "Measure the sand, silt, and clay in your soil")),
    ("You need a clear, straight sided jar with a lid, a ruler, masking tape, a drop of dish soap, a soil sample, and water.", simple("Lesson 1.3", "What you need", ["Clear straight-sided jar with a lid", "Ruler and masking tape", "One drop of dish soap", "Soil sample and water"], size=48)),
    ("Step one. Fill the jar about one third full with soil. Pick out any rocks and sticks.", jar_scene("Step 1: Add soil", soil_fill=SOILT, side=side_text(["Fill the jar about one third full.", "Remove rocks and sticks."]))),
    ("Step two. Add water until the jar is nearly full, plus one drop of dish soap to help the particles separate.", jar_scene("Step 2: Add water and soap", soil_fill=SOILT, side=side_text(["Fill with water to near the top.", "Add one drop of dish soap."]))),
    ("Step three. Put the lid on tight and shake hard for three minutes. The water turns muddy.", jar_scene("Step 3: Shake for 3 minutes", pose="celebration", cloudy=True, side=side_text(["Lid on tight.", "Shake hard for three minutes."]))),
    ("Step four. Set the jar on a flat table and do not move it. After one minute, mark the top of the sand layer with tape. Sand is heavy, so it settles first.", jar_scene("Step 4: After 1 minute, mark the sand", sand=0.132, haze=[(0.132, 0.33, "#CDB391")], side=lambda cv: (side_text(["Set it down. Do not move it.", "At 1 minute, mark the sand with tape."])(cv), label_layers(cv, [("Sand", "#B8893A", 0.07)], tops=(0.132,))))),
    ("Step five. After about two hours, mark the silt layer. Silt is smaller, so it settles next.", jar_scene("Step 5: After 2 hours, mark the silt", sand=0.132, silt=0.132, haze=[(0.264, 0.33, "#DCCBB0")], side=lambda cv: (side_text(["At about 2 hours, mark the silt with tape."])(cv), label_layers(cv, [("Silt", P["silt"], 0.2), ("Sand", "#B8893A", 0.07)], tops=(0.132, 0.264))))),
    ("Step six. After one to two days, the water clears and the clay settles on top. Mark that layer too.", jar_scene("Step 6: After 1 to 2 days, mark the clay", sand=0.132, silt=0.132, clay=0.066, side=lambda cv: (side_text(["The water clears.", "Mark the top of the clay."])(cv), label_layers(cv, [("Clay", P["clay"], 0.30), ("Silt", P["silt"], 0.2), ("Sand", "#B8893A", 0.07)], tops=(0.132, 0.264, 0.33))))),
    ("Now measure. Use your ruler to find the height of each layer in millimeters. Say the sand layer is 20 millimeters, the silt layer is 20, and the clay layer is 10.", lambda: (lambda cv: (measure_side(cv), cv)[1])(frame("Lesson 1.3", "Step 7: Measure each layer"))),
    ("To find the percent of each, divide the layer height by the total of all the layers, then multiply by 100. Twenty divided by fifty is point four, which is forty percent.", lambda: (lambda cv: (percent_panel(cv), cv)[1])(frame("Lesson 1.3", "Step 8: Calculate the percents"))),
    ("Loam has about forty percent sand, forty percent silt, and twenty percent clay. Enter your numbers in the Soil Jar Test tool to name your soil texture.", lambda: (lambda cv: (loam_panel(cv), cv)[1])(frame("Lesson 1.3", "What kind of soil is it?"))),
    ("A tip from Wren: do not bump the jar while it settles. Moving it mixes the layers and you have to start over.", lambda: (lambda cv: (cv.text(110, 300, "Do not bump the jar.", 80, P["dark"], "head"), cv.text(110, 420, "Moving it mixes the layers.", 50, P["ink"]), cv)[2])(frame("Lesson 1.3", "Wren's tip", "tip"))),
])

# ---------------------------------------------------------------- V3 seed
def bean(cv, k):
    cx, cy = 720, 640
    cv.ellipse(cx - 330, cy - 200, 660, 400, "#8D5A3A")               # seed coat
    if k >= 1:
        cv.ellipse(cx - 300, cy - 170, 600, 340, "#A06A45")
    cv.ellipse(cx - 285, cy - 155, 285, 310, "#F3E3B8")                # cotyledon L
    cv.ellipse(cx + 0, cy - 155, 285, 310, "#EFD9A3")                  # cotyledon R
    if k >= 3:
        cv.poly([(cx - 20, cy - 40), (cx + 20, cy - 40), (cx + 4, cy + 120)], "#7CB342")   # radicle
        cv.line([(cx, cy - 40), (cx - 6, cy - 110)], "#558B2F", 12)
        cv.poly([(cx - 6, cy - 110), (cx - 60, cy - 150), (cx - 24, cy - 96)], "#7CB342")
        cv.poly([(cx - 6, cy - 110), (cx + 50, cy - 160), (cx + 14, cy - 96)], "#558B2F")
    def lab(t, tx, ty, px, py, col):
        cv.line([(tx, ty), (px, py)], col, 4)
        pill(cv, tx - (0 if tx < cx else 0), ty - 30, t, col, size=32)
    if k >= 1:
        lab("Seed coat", 1100, 390, cx + 230, cy - 143, P["soil"])
    if k >= 2:
        lab("Cotyledons", 1100, 640, cx + 150, cy + 20, P["dark"])
    if k >= 3:
        lab("Radicle (tiny root)", 1100, 840, cx + 4, cy + 90, P["blue"])
        lab("Embryo shoot", 1100, 540, cx + 10, cy - 100, P["red"])


def seed_scene(k, title):
    def f():
        cv = frame("Lesson 1.5", title, "thinking" if k == 0 else None)
        bean(cv, k)
        return cv
    return f


def needs_scene():
    cv = frame("Lesson 1.5", "What a seed needs to germinate", "tip")
    for i, (t, d) in enumerate((("Water", "Softens the coat and starts growth"), ("Oxygen", "Lets the seed breathe"), ("Warmth", "The right temperature for the crop"))):
        x = 110 + i * 500
        cv.rect(x, 300, 460, 520, P["white"], r=24, outline=P["line"])
        cx = x + 230
        if i == 0:
            cv.poly([(cx, 340), (cx - 55, 450), (cx + 55, 450)], P["blue"]); cv.circle(cx, 470, 58, P["blue"])
        elif i == 1:
            cv.circle(cx, 430, 80, P["pale"], P["green"], 6); cv.text(cx, 395, "O2", 72, P["dark"], "bold", anchor="c")
        else:
            cv.rect(cx - 22, 340, 44, 150, "#EEEEEE", r=22, outline="#78909C", width=4); cv.circle(cx, 500, 50, P["red"]); cv.rect(cx - 12, 400, 24, 100, P["red"])
        cv.text(cx, 590, t, 54, P["dark"], "head", anchor="c")
        cv.text(cx, 670, d, 30, P["mut"], maxw=400, anchor="c")
    return cv


def bag_scene(k):
    def f():
        cv = frame("Lesson 1.6", "Germination test setup", "tip" if k == 0 else None)
        cv.rect(180, 300, 640, 620, "#F4FAFC", r=24, outline="#90A4AE", width=6)
        cv.rect(220, 380, 560, 480, "#EDE3CF", r=10)
        for i in range(10):
            cv.ellipse(280 + (i % 5) * 100, 480 + (i // 5) * 150, 56, 36, "#B0743E")
        cv.rect(560, 310, 220, 56, "#FFFFFF", r=8, outline=P["line"]); cv.text(670, 322, "Radish 9/12", 26, P["ink"], anchor="c")
        steps = ["Ten seeds on a damp paper towel", "Slide it into a zip bag", "Damp, not dripping", "Label seed, date, crew"]
        bullets_list(cv, 900, 320, steps, k + 1 if k < 4 else 4, 40, 30, 800)
        return cv
    return f


def count_panel():
    cv = frame("Lesson 1.6", "Count at each class meeting", "neutral")
    cv.rect(110, 300, 1400, 120, P["dark"], r=12)
    for i, h in enumerate(("Meeting", "Day 1", "Day 3", "Day 5", "Day 7")):
        cv.text(160 + i * 280, 335, h, 38, "#fff", "bold")
    for r, (lab, vals) in enumerate((("Seeds sprouted", ("0", "3", "6", "8")),)):
        y = 430 + r * 120
        cv.rect(110, y, 1400, 120, P["white"], r=12, outline=P["line"])
        cv.text(160, y + 34, "Sprouted", 38, P["ink"])
        for i, v in enumerate(vals):
            cv.text(440 + i * 280, y + 22, v, 60, P["green"], "head")
    cv.text(110, 640, "Write the number in your data table each time.", 44, P["ink"])
    return cv


def rate_panel():
    cv = frame("Lesson 1.6", "Calculate the germination rate", "celebration")
    cv.rect(110, 300, 1400, 380, P["white"], r=24, outline=P["line"])
    cv.text(810, 340, "sprouted  /  planted  x  100  =  rate", 54, P["mut"], "bold", anchor="c")
    cv.text(810, 470, "8 / 10 x 100 = 80%", 110, P["dark"], "head", anchor="c")
    cv.text(110, 740, "If 8 of 10 seeds sprout, the germination rate is 80 percent.", 44, P["ink"])
    return cv


def fair_panel():
    cv = frame("Lesson 1.6", "Make it a fair test", "thinking")
    for i, (t, c) in enumerate((("Fresh seed", P["green"]), ("Old seed", P["soil"]))):
        x = 110 + i * 720
        cv.rect(x, 300, 660, 260, P["white"], r=24, outline=c, width=6)
        cv.text(x + 330, 360, t, 64, c, "head", anchor="c")
        cv.text(x + 330, 460, "10 seeds, same towel, same water", 32, P["mut"], anchor="c")
    cv.text(110, 620, "Change only one variable.", 56, P["dark"], "head")
    cv.text(110, 710, "Keep the water, temperature, and number of seeds the same.", 42, P["ink"])
    return cv


V3 = dict(slug="inside-a-seed-and-germination-test", title="Inside a Seed and the Germination Test", lesson="1.5-1.6", scenes=[
    ("Inside a seed, and how to test whether it will sprout.", lambda: title_card(UNIT + "  |  Lessons 1.5 and 1.6", "Inside a Seed", "And how to test if it will sprout")),
    ("A seed is a plant waiting for the right conditions. Let us look inside a bean.", seed_scene(0, "A seed is a plant waiting")),
    ("The seed coat is the tough outer layer. It protects everything inside.", seed_scene(1, "The seed coat")),
    ("Inside are two cotyledons, the seed leaves. They store food so the baby plant can grow before it has leaves of its own.", seed_scene(2, "The cotyledons store food")),
    ("Tucked between them is the embryo, the tiny baby plant. It has a small root called the radicle, and a small shoot.", seed_scene(3, "The embryo is the baby plant")),
    ("To germinate, a seed needs three things: water, oxygen, and a suitable temperature. Peas and lettuce sprout in cool soil. Peppers and tomatoes need warmth.", needs_scene),
    ("Growers test seeds before planting. Here is a germination test. Place ten seeds on a damp paper towel and slide it into a zip bag. Damp, not dripping. Label the bag with the seed, the date, and your crew.", bag_scene(3)),
    ("Keep the bag somewhere warm, out of direct sun. At each class meeting, count how many seeds have sprouted and write it down.", count_panel),
    ("To find the germination rate, divide the number sprouted by the number you started with, and multiply by one hundred. If eight of ten seeds sprout, that is eighty percent.", rate_panel),
    ("For a fair test, change only one variable, like old seed versus new seed. Keep the water, temperature, and number of seeds the same.", fair_panel),
    ("Now you can open a seed and test one. Next, learn to read a seed packet.", lambda: title_card(UNIT, "Now test a seed", "Next: Lesson 1.7, Reading a Seed Packet")),
])

# ---------------------------------------------------------------- V4 frost calendar
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MSTART = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
X0, X1, TY = 140, 1780, 470


def dx(doy):
    return X0 + (doy / 365) * (X1 - X0)


def timeline(cv, last=True, first=True, pepper=False, plant_out=False, radish=False):
    LF, FF = 134, 277     # May 15, Oct 5
    cv.rect(dx(0), TY, dx(LF) - dx(0), 120, "#DCEBF7"); cv.rect(dx(FF), TY, dx(365) - dx(FF), 120, "#DCEBF7")
    cv.rect(dx(LF), TY, dx(FF) - dx(LF), 120, "#CFE8D0")
    cv.text((dx(LF) + dx(FF)) / 2, TY + 38, "Frost-free season: about 150 days", 38, P["dark"], "bold", anchor="c")
    for m, s in zip(MONTHS, MSTART):
        cv.line([(dx(s), TY + 120), (dx(s), TY + 140)], P["mut"], 2)
        cv.text(dx(s) + 40, TY + 148, m, 26, P["mut"], anchor="c")
    def flag(doy, t, col, up=True):
        x = dx(doy)
        cv.line([(x, TY - 102), (x, TY + 120)], col, 6)
        cv.rect(x - 200, TY - 170, 400, 68, col, r=12); cv.text(x, TY - 156, t, 30, "#fff", "bold", anchor="c")
    if last:
        flag(LF, "Last spring frost  May 15", P["blue"])
    if first:
        flag(FF, "First fall frost  Oct 5", P["blue"])
    def arrow(d0, d1, y, t, col):
        cv.line([(dx(d0), y), (dx(d1), y)], col, 8)
        cv.poly([(dx(d1), y), (dx(d1) - 22, y - 16), (dx(d1) - 22, y + 16)], col)
        cv.circle(dx(d0), y, 13, col)
        cv.text((dx(d0) + dx(d1)) / 2, y + 26, t, 32, col, "bold", anchor="c")
    if pepper:
        arrow(72, LF, TY + 230, "Peppers: sow Mar 13, 9 weeks before the last frost", P["red"])
    if plant_out:
        cv.circle(dx(141), TY + 340, 18, P["leaf"]); cv.text(dx(141) + 36, TY + 322, "Plant out  May 22", 32, P["dark"], "bold")
    if radish:
        arrow(235, FF, TY + 440, "Radish: sow by Aug 24 (28 days + 14 extra)", P["soil"])


def tl_scene(title, **kw):
    def f():
        cv = frame("Lesson 1.8", title, kw.pop("pose", None) if False else None)
        timeline(cv, **kw)
        return cv
    return f


def hardy_panel():
    cv = frame("Lesson 1.8", "Frost-hardy or frost-tender?", "warning")
    for i, (t, items, col) in enumerate((("Frost-hardy", ["Spinach", "Kale", "Peas", "Radish", "Lettuce"], P["blue"]), ("Frost-tender", ["Tomato", "Pepper", "Basil", "Beans"], P["red"]))):
        x = 110 + i * 760
        cv.rect(x, 300, 700, 560, P["white"], r=24, outline=col, width=6)
        cv.text(x + 350, 330, t, 56, col, "head", anchor="c")
        cv.text(x + 350, 410, "survives a light frost" if i == 0 else "killed by frost", 32, P["mut"], anchor="c")
        for j, it in enumerate(items):
            pill(cv, x + 120 + (j % 2) * 260, 490 + (j // 2) * 110, it, col, size=34)
    return cv


def tool_panel():
    cv = frame("Lesson 1.8", "Use the Planting Calendar tool", "tip")
    bullets_list(cv, 110, 300, ["Enter your last spring and first fall frost dates.", "Read the sow, plant-out, and harvest dates for twelve crops.", "Check one result by hand on a paper calendar."], 3, 46)
    return cv


V4 = dict(slug="count-back-from-frost", title="Count Back from Frost: Building a Planting Calendar", lesson="1.8", scenes=[
    ("How do growers decide when to plant in Minnesota? They count backward from a frost date.", lambda: title_card(UNIT + "  |  Lesson 1.8", "Count Back from Frost", "Build a planting calendar")),
    ("Minnesota has a short growing season. In the Twin Cities, the last spring frost is usually around mid May, and the first fall frost around early to mid October. That leaves roughly one hundred fifty frost free days.", tl_scene("A short growing season")),
    ("Frost dates are averages, not promises. Check your local dates, and keep row cover handy for a late cold snap.", simple("Lesson 1.8", "Frost dates are averages", ["Check your local frost dates.", "A cold snap in May can still happen.", "Keep row cover handy."], pose="warning", size=50)),
    ("Some crops are frost hardy. Spinach, kale, peas, radish, and lettuce can handle a light frost. Others are frost tender. Tomatoes, peppers, basil, and beans are killed by it.", hardy_panel),
    ("Growers plan backward from a frost date. Take peppers. They are started indoors about eight to ten weeks before the last frost.", tl_scene("Plan backward", pepper=False)),
    ("Count back nine weeks from May fifteenth. That puts the sow date in the middle of March, on March thirteenth.", tl_scene("Peppers: count back 9 weeks", pepper=True)),
    ("Tender plants go outside about a week after the last frost, so the plant out date is around May twenty second.", tl_scene("Tender plants go out after frost", pepper=True, plant_out=True)),
    ("For fall crops, count back from the first frost. Radish needs about twenty eight days. Add two extra weeks, because plants grow slowly as days get shorter. From October fifth, count back forty two days. The latest sow date is August twenty fourth.", tl_scene("Fall crops: count back from first frost", pepper=True, plant_out=True, radish=True)),
    ("The Planting Calendar tool does this counting for twelve crops. Enter your frost dates, and check one result by hand.", tool_panel),
    ("Now you can plan a season. Next is Planting Day, when we sow seeds on your crew's calendar.", lambda: title_card(UNIT, "Plan a season", "Next: Lesson 1.9, Planting Day")),
])

VIDEOS = [V1, V2, V3, V4]
