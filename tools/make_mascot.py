"""Generate the seven Wren the Red Wiggler poses as flat vector SVGs."""
import os
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "img", "mascot")
BODY, BODY_DK, LEAF, LEAF_DK, SOIL, INK = "#E57F6C", "#C75F4D", "#43A047", "#2E7D32", "#6D4C41", "#2B2B2B"

def face(pose):
    eyes = f'<circle cx="86" cy="78" r="6" fill="{INK}"/><circle cx="116" cy="78" r="6" fill="{INK}"/>'
    glint = '<circle cx="88" cy="76" r="2" fill="#fff"/><circle cx="118" cy="76" r="2" fill="#fff"/>'
    mouth = f'<path d="M92 98 Q101 108 110 98" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    extra = ""
    if pose == "thinking":
        mouth = f'<path d="M94 100 Q101 98 108 101" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        extra = f'<path d="M104 62 Q116 54 128 62" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="150" cy="40" r="4" fill="#90A4AE"/><circle cx="162" cy="28" r="6" fill="#90A4AE"/>'
    elif pose == "tip":
        extra = '<g transform="translate(142 30)"><circle cx="14" cy="14" r="13" fill="#FFD54F"/><rect x="9" y="26" width="10" height="7" rx="2" fill="#B0BEC5"/><path d="M14 -6 V-14 M-6 14 H-14 M34 14 H42 M0 0 L-6 -6 M28 0 L34 -6" stroke="#FFB300" stroke-width="3" stroke-linecap="round"/></g>'
    elif pose == "warning":
        mouth = f'<path d="M92 104 Q101 95 110 104" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        extra = f'<path d="M80 66 L92 70 M122 66 L110 70" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><g transform="translate(140 28)"><path d="M16 0 L32 30 H0 Z" fill="#FFC107" stroke="#B28704" stroke-width="2" stroke-linejoin="round"/><rect x="14.5" y="10" width="3" height="10" rx="1.5" fill="{INK}"/><circle cx="16" cy="25" r="2" fill="{INK}"/></g>'
    elif pose == "encouraging":
        mouth = f'<path d="M92 97 Q101 106 110 97" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        extra = '<path d="M150 50 c-6 -10 -20 -2 -10 10 l10 9 l10 -9 c10 -12 -4 -20 -10 -10z" fill="#EF5350"/>'
    elif pose == "celebration":
        mouth = f'<path d="M90 94 Q101 118 112 94 Z" fill="{INK}"/><path d="M95 103 Q101 110 107 103" fill="#EF9A9A"/>'
        extra = '<g><rect x="30" y="30" width="8" height="8" fill="#FFC107" transform="rotate(20 34 34)"/><rect x="150" y="26" width="8" height="8" fill="#42A5F5" transform="rotate(-25 154 30)"/><rect x="170" y="70" width="7" height="7" fill="#EF5350" transform="rotate(30 173 73)"/><rect x="24" y="80" width="7" height="7" fill="#AB47BC" transform="rotate(-15 27 83)"/><circle cx="160" cy="48" r="4" fill="#66BB6A"/><circle cx="44" cy="58" r="4" fill="#FFA726"/></g>'
    elif pose == "welcome":
        extra = f'<path d="M150 120 q14 -18 24 -4" stroke="{BODY_DK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    glasses = f'<g fill="none" stroke="{INK}" stroke-width="3"><circle cx="86" cy="78" r="15"/><circle cx="116" cy="78" r="15"/><path d="M101 78 h0"/></g>'
    return eyes + glint + glasses + mouth + extra

def svg(pose):
    body = f'''<path d="M72 188 C150 190 156 150 112 138 C84 131 84 118 100 110" stroke="{BODY}" stroke-width="40" fill="none" stroke-linecap="round"/>
<path d="M90 176 q6 -8 0 -16 M112 178 q6 -8 0 -16 M132 170 q6 -8 0 -16 M120 142 q-8 -2 -12 4" stroke="{BODY_DK}" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="101" cy="84" r="46" fill="{BODY}"/>
<ellipse cx="101" cy="118" rx="18" ry="6" fill="{BODY_DK}" opacity=".35"/>
<path d="M62 92 q-4 -10 2 -18 M140 92 q4 -10 -2 -18" stroke="{BODY_DK}" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M101 40 Q101 22 96 14" stroke="{LEAF_DK}" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M96 16 Q74 6 66 24 Q88 32 96 16Z" fill="{LEAF}"/><path d="M96 16 Q118 2 128 18 Q106 30 96 16Z" fill="{LEAF_DK}"/>
<ellipse cx="100" cy="194" rx="70" ry="6" fill="{SOIL}" opacity=".25"/>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200" role="img" aria-label="Wren the red wiggler worm, {pose} pose">{body}{face(pose)}</svg>'

for p in ["neutral","welcome","thinking","tip","warning","encouraging","celebration"]:
    open(os.path.join(OUT, f"{p}.svg"), "w").write(svg(p))
print("ok")
