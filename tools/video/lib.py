"""Drawing helpers for narrated explainer videos (Pillow, 2x supersampled)."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H, S = 1920, 1080, 2
P = dict(green="#2E7D32", dark="#1B5E20", pale="#E8F5E9", amber="#F9A825", ink="#1F2A24", mut="#5B6B62", soil="#6D4C41", line="#D5E0D8", cream="#F7FAF6", white="#FFFFFF", sand="#D9B26F", silt="#A8845A", clay="#7A4E36", water="#DCEFF8", body="#E57F6C", bodydk="#C75F4D", leaf="#43A047", leafdk="#2E7D32", red="#C62828", blue="#0277BD")
FONTS = {"head": "/System/Library/Fonts/Supplemental/Georgia Bold.ttf", "body": "/System/Library/Fonts/Supplemental/Arial.ttf", "bold": "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "round": "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"}
_fc = {}


def font(kind, size):
    k = (kind, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[kind], int(size * S))
    return _fc[k]


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


class Cv:
    def __init__(self, bg=P["cream"]):
        self.img = Image.new("RGB", (W * S, H * S), bg)
        self.d = ImageDraw.Draw(self.img)

    def _s(self, v):
        return [(x * S, y * S) for x, y in v] if isinstance(v[0], (tuple, list)) else [c * S for c in v]

    def rect(self, x, y, w, h, fill=None, r=0, outline=None, width=2):
        box = [x * S, y * S, (x + w) * S, (y + h) * S]
        if r:
            self.d.rounded_rectangle(box, r * S, fill=fill, outline=outline, width=int(round(width * S)))
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=int(round(width * S)))

    def ellipse(self, x, y, w, h, fill=None, outline=None, width=2):
        self.d.ellipse([x * S, y * S, (x + w) * S, (y + h) * S], fill=fill, outline=outline, width=int(round(width * S)))

    def circle(self, cx, cy, r, fill=None, outline=None, width=2):
        self.ellipse(cx - r, cy - r, 2 * r, 2 * r, fill, outline, width)

    def line(self, pts, fill=P["ink"], width=3):
        self.d.line(self._s(pts), fill=fill, width=int(width * S), joint="curve")
        for p in (pts[0], pts[-1]):  # round caps
            self.circle(p[0], p[1], width / 2, fill)

    def poly(self, pts, fill):
        self.d.polygon(self._s(pts), fill=fill)

    def text(self, x, y, t, size=36, fill=P["ink"], kind="body", maxw=None, lh=1.28, anchor="l"):
        f = font(kind, size)
        lines = []
        for para in t.split("\n"):
            if maxw is None:
                lines.append(para); continue
            cur = ""
            for w in para.split(" "):
                trial = (cur + " " + w).strip()
                if self.d.textlength(trial, font=f) / S > maxw and cur:
                    lines.append(cur); cur = w
                else:
                    cur = trial
            lines.append(cur)
        yy = y
        for ln in lines:
            wpx = self.d.textlength(ln, font=f) / S
            xx = x if anchor == "l" else (x - wpx / 2 if anchor == "c" else x - wpx)
            self.d.text((xx * S, yy * S), ln, font=f, fill=fill)
            yy += size * lh
        return yy

    def save(self, path):
        self.img.resize((W, H), Image.LANCZOS).save(path)


def wren(cv, x, y, size, pose="neutral"):
    """Draw Wren in a size x size box at (x, y); mirrors the SVG mascot."""
    k = size / 200.0
    T = lambda px, py: (x + px * k, y + py * k)
    pts = [T(*p) for p in bez((72, 188), (150, 190), (156, 150), (112, 138)) + bez((112, 138), (84, 131), (84, 118), (100, 110))]
    for px, py in bez((72, 188), (150, 190), (156, 150), (112, 138), 80) + bez((112, 138), (84, 131), (84, 118), (100, 110), 60):
        cv.circle(*T(px, py), 20 * k, P["body"])
    cv.circle(*T(101, 84), 46 * k, P["body"])
    cv.ellipse(*T(83, 112), 36 * k, 12 * k, P["bodydk"])
    stem = [T(*p) for p in bez((101, 40), (101, 30), (99, 20), (96, 14), 12)]
    cv.line(stem, P["leafdk"], 4 * k)
    for col, tip, ctrl in ((P["leaf"], (66, 24), (74, 6)), (P["leafdk"], (128, 18), (118, 2))):
        a = bez((96, 16), ctrl, (ctrl[0] + (tip[0] - ctrl[0]) * .2, ctrl[1] + 22), tip, 16)
        b = bez(tip, ((tip[0] + 96) / 2, tip[1] + 14), (96, 30), (96, 16), 16)
        cv.poly([T(*p) for p in a + b], col)
    ink = P["ink"]
    for ex in (86, 116):
        cv.circle(*T(ex, 78), 15 * k, None, ink, max(2, 3 * k))
        cv.circle(*T(ex, 78), 6 * k, ink)
        cv.circle(*T(ex + 2, 76), 2 * k, "#fff")
    if pose == "celebration":
        cv.poly([T(90, 94), T(101, 112), T(112, 94)], ink)
    elif pose in ("thinking",):
        cv.line([T(94, 100), T(108, 101)], ink, 3 * k)
    elif pose == "warning":
        cv.line([T(92, 104), T(101, 96), T(110, 104)], ink, 3 * k)
    else:
        cv.line(bez(T(92, 98), T(96, 108), T(106, 108), T(110, 98), 10), ink, 3 * k)
    if pose == "tip":
        cv.circle(*T(156, 44), 13 * k, "#FFD54F"); cv.rect(*T(151, 56), 10 * k, 7 * k, "#B0BEC5")
    if pose == "warning":
        cv.poly([T(156, 28), T(172, 58), T(140, 58)], "#FFC107")
        cv.text(*T(151, 38), "!", int(22 * k), ink, "bold")
    if pose == "celebration":
        for (cx, cy, col) in ((34, 34, "#FFC107"), (154, 30, "#42A5F5"), (173, 73, "#EF5350"), (27, 83, "#AB47BC")):
            cv.rect(*T(cx, cy), 8 * k, 8 * k, col)


def frame(kicker, title, pose=None, bg=P["cream"]):
    cv = Cv(bg)
    cv.rect(0, 0, W, 14, P["green"])
    cv.text(110, 58, kicker.upper(), 26, P["mut"], "bold")
    cv.text(110, 98, title, 66, P["dark"], "head", maxw=1500, lh=1.1)
    cv.rect(112, 190, 120, 8, P["amber"])
    cv.text(110, 1030, "Growing Minnesota  |  Agriculture & Sustainability", 22, P["mut"])
    if pose:
        wren(cv, 1640, 800, 230, pose)
    return cv


def title_card(unit_line, title, sub):
    cv = Cv(P["dark"])
    cv.rect(0, 0, 36, H, P["amber"])
    cv.text(150, 250, "GROWING MINNESOTA", 30, P["amber"], "bold")
    cv.text(150, 310, title, 110, "#FFFFFF", "head", maxw=1300, lh=1.08)
    cv.text(150, 700, sub, 40, "#C8E6C9")
    cv.text(150, 960, unit_line, 28, "#A5D6A7")
    wren(cv, 1450, 560, 380, "neutral")
    return cv


def bullets_list(cv, x, y, items, upto, size=44, gap=36, maxw=1300):
    yy = y
    for i, it in enumerate(items):
        col = P["ink"] if i < upto else P["line"]
        if i >= upto:
            continue
        cv.circle(x + 16, yy + size * 0.55, 11, P["green"])
        yy = cv.text(x + 50, yy, it, size, col, "body", maxw=maxw) + gap
    return yy


def pill(cv, x, y, t, fill=P["green"], fg="#fff", size=30):
    w = cv.d.textlength(t, font=font("bold", size)) / S + 44
    cv.rect(x, y, w, size + 26, fill, r=(size + 26) / 2)
    cv.text(x + 22, y + 10, t, size, fg, "bold")
    return w


def jar(cv, x, y, w, h, sand=0.0, silt=0.0, clay=0.0, cloudy=False, soil_fill=0.0, haze=None):
    """Glass jar. Layer args are fractions of the jar height (bottom-up)."""
    cv.rect(x, y, w, h, P["water"] if not soil_fill else "#EAF4F8", r=26)
    inner = h - 6
    yb = y + h
    if cloudy:
        cv.rect(x + 4, y + h * 0.12, w - 8, h * 0.86, "#B79C7C", r=20)
        for i in range(70):
            px = x + 14 + (i * 7919) % (w - 28); py = y + h * 0.15 + (i * 6007) % int(h * 0.8)
            cv.circle(px, py, 3 + i % 4, ["#8D6E4F", "#C9A878", "#6D4C41"][i % 3])
    else:
        for frac, col in ((sand, P["sand"]), (silt, P["silt"]), (clay, P["clay"])):
            hh = frac * h
            if hh > 0:
                cv.rect(x + 4, yb - hh - 3, w - 8, hh, col)
                yb -= hh
    for b, t, col in (haze or []):
        cv.rect(x + 4, y + h - t * h - 3, w - 8, (t - b) * h, col)
    if soil_fill:
        cv.rect(x + 4, y + h - soil_fill * h - 3, w - 8, soil_fill * h, P["silt"], r=10)
    cv.rect(x, y, w, h, None, r=26, outline="#78909C", width=6)
    cv.rect(x - 8, y - 26, w + 16, 30, "#90A4AE", r=8)
