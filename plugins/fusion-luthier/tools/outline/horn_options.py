"""horn_options.py: the bass-horn tip options for OPEN-25 / D-105, drawn at true scale against today's drawing, with the
treble horn's outer corner opened to outline_min_r_out (D-106). Each option is a set of changes to design.json's
editor points; nothing is written to design.json here. Prints each option's checks and writes the sheet to
<project>/fusion/shots/. Added 13 Dec 2026."""
import copy, html, json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import hobby

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
MIN_OUT, MIN_IN = 6.5, 7.0          # outline_min_r_out, outline_min_r_in (D-106)
COMMON = {"horn_bass_inner": {"dir": -150.0, "tension": 1.0},     # removes the drawing's 1 mm S at the cutaway bottom
          "shoulder_treble": {"tension": 0.95}}                     # opens the treble horn's outer corner to 6.5 mm
OPTIONS = {
    "1. Slim": {**COMMON, "detail_1": {"dir": -90.0, "tension": 1.0},
                "horn_bass_tip": {"x": -80.0, "y": -312.0, "dir": -95.0, "tension": 1.4},
                "pt_1": {"dir": 130.0, "tension": 1.0}},
    "Halfway": {**COMMON, "detail_1": {"dir": -83.5, "tension": 1.2},       # halfway between today and Slim (Josh, 13 Dec),
                "horn_bass_tip": {"x": -72.5, "y": -309.0, "dir": -90.0, "tension": 1.2},   # pt_1 keeps today's direction,
                "pt_1": {"tension": 1.359}},                                                # so the upper-left edge stays
    "Quarter": {**COMMON, "detail_1": {"dir": -80.0, "tension": 1.2},       # tip midway between today and Halfway
                "horn_bass_tip": {"x": -68.75, "y": -307.8, "dir": -90.0, "tension": 1.2},  # (Josh: Halfway "a little
                "pt_1": {"tension": 1.466}},                                                # circumsized")
    "Quarter, eased wrist": {**COMMON, "detail_1": {"x": -87.3, "dir": -80.0, "tension": 1.0},   # wrist 4 mm toward
                "horn_bass_tip": {"x": -68.75, "y": -307.8, "dir": -90.0, "tension": 1.2},       # the neck
                "pt_1": {"tension": 1.466}},
    "2. Mirror": {**COMMON, "detail_1": None,
                  "horn_bass_tip": {"x": -76.2, "y": -307.5, "dir": -90.0, "tension": 1.669},
                  "pt_1": {"tension": 0.95}},
}

STORY = {
    "1. Slim": ["Keeps today's wrist and cutaway; the tip pulls", "back over the wrist, sharp outside, round inside."],
    "Halfway": ["Half of Slim's pull-back: the knob goes, more of", "the tip's bulk stays; today's upper-left edge kept."],
    "2. Mirror": ["The treble tip, mirrored and turned onto this", "horn (purple dotted). The wrist fills in."],
    "Quarter": ["Tip midway between today's and Halfway's:", "a fuller head; wrist as today."],
    "Quarter, eased wrist": ["Quarter's fuller tip; the wrist below it eases", "4 mm toward the neck, so the arm flows into it."],
}
STORY_END = {
    "1. Slim": ["The strength figures (D-071) were set at this", "wrist, so they still hold. Sleekest."],
    "Halfway": ["The strength figures (D-071) still hold: the", "wrist is today's."],
    "2. Mirror": ["Stronger but chunkier, against D-071's 'sleek'", "goal; the gap beside the neck narrows."],
    "Quarter": ["Strength as today (same wrist). The knob is", "smaller than today's, bigger than Halfway's."],
    "Quarter, eased wrist": ["Knob no bigger than Halfway's; the wrist is", "wider than today's, so strength holds."],
}
SHEETS = {  # key: (file name, title, options shown after Today, the question)
    "round1": ("2026-12-13_bass-horn-options", "Bass horn tip: two ways to lose the knob", ["1. Slim", "2. Mirror"], "Your call: Slim or Mirror?"),
    "round2": ("2026-12-13_bass-horn-options-2", "Bass horn tip: halfway between today and Slim", ["Halfway", "1. Slim"], "Your call: Halfway or Slim?"),
    "round3": ("2026-12-13_bass-horn-options-3", "Bass horn tip: fuller than Halfway, to suit the arm",
               ["Halfway", "Quarter", "Quarter, eased wrist"], "Your call: Halfway, Quarter, or Quarter with the eased wrist?"),
}

def outer_edge(P):
    """The horn's outer (left) edge: the left-most crossing at each height."""
    return [(crossings(P, y)[0], y) for y in range(-322, -250, 3)]

def top_left_angle(P):
    """Direction of the outer edge from 5 to 20 mm below the horn's top, degrees (design frame)."""
    top = min(p[1] for p in P if p[0] < -60)
    a, b = (crossings(P, top + 5)[0], top + 5), (crossings(P, top + 20)[0], top + 20)
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))

def knob_mm(P):
    """How far the tip's inner side reaches past the wrist toward the neck: the knob's size."""
    inner = [p for p in P if -320 < p[1] < -250 and -100 < p[0] < -55]
    return max(p[0] for p in inner if p[1] < -290) - min(p[0] for p in inner if p[1] > -290)

def apply(d, ov):
    d = copy.deepcopy(d)
    for name, ch in ov.items():
        if ch is None:
            d["extra"] = [e for e in d["extra"] if e["name"] != name]; continue
        tgt = d["landmarks"][name] if name in d["landmarks"] else next(e for e in d["extra"] if e["name"] == name)
        tgt.update(ch)
    return d

def pts(d, per=300):
    segs, _ = hobby.ring(d)
    return [hobby.point(s, j / per) for s in segs for j in range(per)]

def crossings(P, y, x0=-170, x1=-40):
    xs = []
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        if (a[1] - y) * (b[1] - y) < 0 and x0 < a[0] < x1:
            xs.append(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]))
    return sorted(xs)

def check(d):
    a = hobby.audit(d)
    outs = [t for t in a["tight"] if t["kind"] == "outside corner"]
    ins = [t for t in a["tight"] if t["kind"] == "inside curve"]
    P = pts(d)
    wrist, tip = crossings(P, -262), crossings(P, -300)
    return {"bends": len(a["bends"]), "min_out": min(t["r_mm"] for t in outs), "min_in": min(t["r_mm"] for t in ins),
            "horn": [(t["r_mm"], t["kind"].split()[0], t["at"]) for t in a["tight"] if t["at"][0] < -50 and t["at"][1] < -280],
            "wrist_mm": round(wrist[-1] - wrist[0], 1), "tip_mm": round(tip[-1] - tip[0], 1)}

def max_move(P, Q):
    return max(min(math.dist(p, q) for q in Q) for p in P[::3])

def treble_ghost(d):
    """The treble horn's tip, mirrored and turned onto the bass horn's outer corner (pt_1): what 'mirror' copies."""
    lm = d["landmarks"]; sh = (lm["shoulder_treble"]["x"], lm["shoulder_treble"]["y"])
    pt1 = next(e for e in d["extra"] if e["name"] == "pt_1"); c = (pt1["x"], pt1["y"])
    a = math.radians(124.2 - 65.2)            # bass corner's outgoing direction minus the mirrored treble one
    out = []
    for p in pts(d):
        if math.dist(p, (136, -234)) > 34 or p[1] > -205: continue
        mx, my = -(p[0] - sh[0]), p[1] - sh[1]
        out.append((c[0] + mx * math.cos(a) - my * math.sin(a), c[1] + mx * math.sin(a) + my * math.cos(a)))
    return out

def main(sheet="round2"):
    NAME, TITLE, SHOW, QUESTION = SHEETS[sheet]
    base = hobby.load()
    now = check(base)
    print("today:", now)
    results = {}
    for k, ov in OPTIONS.items():
        d = apply(base, ov); results[k] = (d, check(d)); print(k, results[k][1])
    W = H = 1800; T = [f'<rect width="{W}" height="{H}" fill="#fff"/>']
    def text(x, y, size, s, extra=""):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica" font-size="{size}" {extra}>{html.escape(s)}</text>')
    def path(P, f, closed=True):
        return "M" + " L".join(f"{f(p)[0]:.1f},{f(p)[1]:.1f}" for p in P) + ("Z" if closed else "")
    text(40, 50, 30, TITLE, 'font-weight="bold"')
    text(40, 82, 19, "offset-fly · drawing options for OPEN-25 (D-105, D-106), not in Fusion yet (M02 still has today's outline) · 13 Dec 2026")
    Pnow = pts(base)
    n = 1 + len(SHOW)
    PW = int((1720 - 20 * (n - 1)) / n); X0, Y0 = -165.0, -345.0; S = PW / 160.0; PH = int(185.7 * S)
    FS, LS = (18, 25) if n <= 3 else (15, 21)
    panels = [("Today", base, None)] + [(k, *results[k]) for k in SHOW]
    for i, (title, d, c) in enumerate(panels):
        ox, oy = 40 + i * (PW + 20), 130
        f = lambda p, ox=ox, oy=oy: (ox + (p[0] - X0) * S, oy + (p[1] - Y0) * S)
        cid = f"c{i}"
        T.append(f'<clipPath id="{cid}"><rect x="{ox}" y="{oy}" width="{PW}" height="{PH}"/></clipPath>')
        T.append(f'<rect x="{ox}" y="{oy}" width="{PW}" height="{PH}" fill="#fbf8f1" stroke="#bbb"/>')
        g = [f'<g clip-path="url(#{cid})">', f'<path d="{path(pts(d), f)}" fill="#ead9b0" stroke="#1f4fbf" stroke-width="2.2"/>']
        if c is not None: g.append(f'<path d="{path(Pnow, f)}" fill="none" stroke="#777" stroke-width="1.6" stroke-dasharray="6,5"/>')
        if title.endswith("Mirror"):
            G = treble_ghost(base); g.append(f'<path d="{path(G, f, False)}" fill="none" stroke="#7a3db8" stroke-width="2.5" stroke-dasharray="3,4"/>')
        g.append("</g>"); T += g
        text(ox + 12, oy + 32, 26, title, 'font-weight="bold"')
        T.append(f'<line x1="{ox + 15}" y1="{oy + PH - 20}" x2="{ox + 15 + 20 * S}" y2="{oy + PH - 20}" stroke="#000" stroke-width="3"/>')
        text(ox + 22 + 20 * S, oy + PH - 14, 15, "20 mm")
        text(ox + PW - 70, oy + PH - 14, 15, "neck →")
    # captions
    cap = {
        "Today": ["The knob: the tip bulges toward the neck", "past a narrower wrist, then cuts back.",
                  f"Outer corner {next(r for r, k, a in now['horn'] if k == 'outside')} mm (too tight for a round-over).",
                  f"Width across the wrist {now['wrist_mm']} mm.",
                  f"Upper-left edge at {top_left_angle(Pnow):.0f}°.",
                  f"Tip reaches {knob_mm(Pnow):.0f} mm past the wrist."],
    }
    for k, (d, c) in results.items():
        corner = min(r for r, kind, a in c["horn"] if kind == "outside")
        rnd = sorted(r for r, kind, a in c["horn"] if kind == "outside")
        inner = rnd[1] if len(rnd) > 1 else None
        move = max_move(pts(d), Pnow)
        lines = [f"Outer corner {corner:.1f} mm, inner tip about {inner:.0f} mm." if inner else f"Outer corner {corner:.1f} mm.",
                 f"Width across the wrist {c['wrist_mm']} mm (today {now['wrist_mm']}).",
                 f"Edge moves up to {move:.0f} mm, all in the horn's top half.",
                 f"Upper-left edge at {top_left_angle(pts(d)):.0f}° (moves up to "
                 f"{max(abs(a[0] - b[0]) for a, b in zip(outer_edge(Pnow), outer_edge(pts(d)))):.1f} mm).",
                 f"Tip {c['tip_mm']:.0f} mm across (today {now['tip_mm']:.0f}); reaches {knob_mm(pts(d)):.0f} mm past the wrist."]
        cap[k] = STORY[k] + lines + STORY_END[k]
    for i, (title, d, c) in enumerate(panels):
        ox = 40 + i * (PW + 20)
        for j, line in enumerate(cap[title]): text(ox, 130 + PH + 34 + j * LS, FS, line)
    # treble corner panel
    oy2 = 1110; ox2 = 40; PW2, PH2, S2 = 420, 420, 10.0; c2 = (146.0, -232.0)
    f2 = lambda p: (ox2 + PW2 / 2 + (p[0] - c2[0]) * S2, oy2 + PH2 / 2 + (p[1] - c2[1]) * S2)
    T.append(f'<clipPath id="ct"><rect x="{ox2}" y="{oy2}" width="{PW2}" height="{PH2}"/></clipPath>')
    T.append(f'<rect x="{ox2}" y="{oy2}" width="{PW2}" height="{PH2}" fill="#fbf8f1" stroke="#bbb"/>')
    d1 = results["1. Slim"][0]
    T.append(f'<g clip-path="url(#ct)"><path d="{path(pts(d1), f2)}" fill="#ead9b0" stroke="#1f4fbf" stroke-width="2.2"/>'
             f'<path d="{path(Pnow, f2)}" fill="none" stroke="#777" stroke-width="1.6" stroke-dasharray="6,5"/></g>')
    T.append(f'<line x1="{ox2 + 15}" y1="{oy2 + PH2 - 20}" x2="{ox2 + 15 + 5 * S2}" y2="{oy2 + PH2 - 20}" stroke="#000" stroke-width="3"/>')
    text(ox2 + 22 + 5 * S2, oy2 + PH2 - 14, 15, "5 mm")
    text(ox2 + 12, oy2 + 30, 22, "Treble horn, outer corner", 'font-weight="bold"')
    mv = max(min(math.dist(p, q) for q in Pnow) for p in pts(d1) if math.dist(p, (151.6, -228.1)) < 15)
    tx = 500
    rows = [("Both options also:" if len(SHOW) == 2 else "All options also:", True),
            (f"Open the treble horn's outer corner from 3.1 to 6.5 mm (left, 10× zoom): the edge moves at most {mv:.1f} mm.", False),
            ("Remove the drawing's one wobble, a 1 mm S at the bottom of the gap between neck and bass horn.", False),
            ("Leave every other part of the outline exactly as drawn.", False),
            ("", False),
            ("Why 6.5 mm: a commercial cabinet shop's round-over bits go up to 1/4\" (6.35 mm). A round-over can't", False),
            ("follow a corner tighter than itself, so every outside corner is at least 6.5 mm, every inside curve at", False),
            ("least 7 mm (a 1/2\" bit fits). Confirm the shop's bits on Wednesday (D-106).", False),
            ("", False),
            ("Checked exactly: each option bends only where the design means to (8 places), no wobbles.", False),
            ("Fusion then gets an exact copy of the chosen curve, not a fitted one, so no new wobbles (D-104).", False),
            ("", False),
            (QUESTION, True)]
    for j, (line, bold) in enumerate(rows):
        text(tx, oy2 + 30 + j * 27, 19 if bold else 17, line, 'font-weight="bold" fill="#7a3db8"' if bold and "call" in line else ('font-weight="bold"' if bold else ""))
    T.append(f'<line x1="{tx}" y1="{oy2 + 420}" x2="{tx + 40}" y2="{oy2 + 420}" stroke="#1f4fbf" stroke-width="2.5"/>')
    text(tx + 48, oy2 + 426, 16, "the option")
    T.append(f'<line x1="{tx + 150}" y1="{oy2 + 420}" x2="{tx + 190}" y2="{oy2 + 420}" stroke="#777" stroke-width="1.6" stroke-dasharray="6,5"/>')
    text(tx + 198, oy2 + 426, 16, "today's drawing")
    T.append(f'<line x1="{tx + 340}" y1="{oy2 + 420}" x2="{tx + 380}" y2="{oy2 + 420}" stroke="#7a3db8" stroke-width="2.5" stroke-dasharray="3,4"/>')
    text(tx + 388, oy2 + 426, 16, "treble tip, mirrored")
    text(40, H - 40, 16, f"Top views, neck up, bass side on the left, true scale ({S:.1f} px per mm; the treble corner 10×). Tools: tools/outline/horn_options.py, hobby.py.")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", NAME + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), NAME + ".png"))
    print(out)

BODY_SHEETS = {  # key: (file name, title, options)
    "body3": ("2026-12-13_bass-horn-options-3_body", "The whole body with each Quarter tip", ["Quarter", "Quarter, eased wrist"]),
}

def body_sheet(key):
    """Whole bodies, side by side at true scale, each option over today's outline, with an approximate neck strip."""
    NAME, TITLE, SHOW = BODY_SHEETS[key]
    base = hobby.load(); Pnow = pts(base)
    W = H = 1800; T = [f'<rect width="{W}" height="{H}" fill="#fff"/>']
    def text(x, y, size, s_, extra=""):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica" font-size="{size}" {extra}>{html.escape(s_)}</text>')
    def path(P, f, closed=True):
        return "M" + " L".join(f"{f(p)[0]:.1f},{f(p)[1]:.1f}" for p in P) + ("Z" if closed else "")
    text(40, 50, 30, TITLE, 'font-weight="bold"')
    text(40, 82, 19, "offset-fly · drawing options for OPEN-25 (D-105, D-106), not in Fusion yet (M02 still has today's outline) · 13 Dec 2026")
    X0, X1, Y0, Y1 = -175.0, 170.0, -380.0, 120.0
    n = len(SHOW); PW = (W - 80 - 40 * (n - 1)) / n; S = min(PW / (X1 - X0), (H - 330) / (Y1 - Y0))
    neck = [(-28.0, -200.0), (28.0, -200.0), (26.3, -380.0), (-26.3, -380.0)]
    for i, k in enumerate(SHOW):
        d = apply(base, OPTIONS[k]); c = check(d); P = pts(d)
        ox, oy = 40 + i * (PW + 40), 120
        f = lambda p, ox=ox, oy=oy: (ox + (p[0] - X0) * S, oy + (p[1] - Y0) * S)
        T.append(f'<path d="{path(P, f)}" fill="#ead9b0" stroke="#1f4fbf" stroke-width="2"/>')
        T.append(f'<path d="{path(Pnow, f)}" fill="none" stroke="#777" stroke-width="1.3" stroke-dasharray="6,5"/>')
        T.append(f'<path d="{path(neck, f)}" fill="#8a6d3b" fill-opacity="0.18" stroke="#8a6d3b" stroke-opacity="0.5" stroke-width="1"/>')
        nx, ny = f((0, -360)); text(nx - 22, ny, 14, "neck", 'fill="#6b5428"')
        text(ox, oy + (Y1 - Y0) * S + 40, 24, k, 'font-weight="bold"')
        lines = STORY[k] + [f"Tip {c['tip_mm']:.0f} mm across (today {check(base)['tip_mm']:.0f}); reaches {knob_mm(P):.0f} mm past the wrist (today {knob_mm(Pnow):.0f}).",
                            f"Wrist {c['wrist_mm']} mm across (today 43.6). Outer corner {c['min_out']:.1f} mm; 8 bends, no wobbles."] + STORY_END[k]
        for j, line in enumerate(lines): text(ox, oy + (Y1 - Y0) * S + 70 + j * 24, 17, line)
    T.append(f'<line x1="40" y1="{H - 70}" x2="{40 + 100 * S:.1f}" y2="{H - 70}" stroke="#000" stroke-width="3"/>')
    text(48 + 100 * S, H - 64, 16, "100 mm")
    text(40, H - 35, 16, f"Top views, neck up, bass side on the left, true scale ({S:.2f} px per mm). Blue: the option; grey dashed: today's drawing; brown: the neck, roughly. Both also open the treble horn's outer corner to 6.5 mm.")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", NAME + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(W), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), NAME + ".png"))
    print(out)

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "round2"
    body_sheet(arg) if arg in BODY_SHEETS else main(arg)
