"""pickup_side.py: a true-scale side view of each soapbar P-90 sitting in its route on a carved top, to show the
cover-rim limit (C2-P4, D-112): the cover's bottom edge has to stay hidden inside the route, at least
`pu_rim_below_top` under the wood, or you see under the cover into the hole.

The slice runs along each pickup's length (across the strings) through its centre. Cover 85.6 x 34.8 x 16.5 mm
[C2, Lollar]; cover-top and rim heights with today's stack (pocket 15.9, OPEN-01) from C2's table; route floors from
`pu_d_bridge` / `pu_d_neck` below the 44 mm blank top. The wood is read from a grid in `top_grid.py`'s format.

Usage: python3 pickup_side.py <name> "<label>" <grid json>  ->  <project>/fusion/shots/<name>.svg and .png
"""
import html, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections_sheet import load, sample

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")
K = 4.0                                             # px per mm, both ways: true proportions, magnified
INK, MUTED, WOOD, POCKET, COVER, CORAL = "#1f2328", "#59636e", "#e8d3b0", "#3b2a1a", "#1c1c1c", "#ec4647"
PICKUPS = [("Bridge pickup", -44.0, 42.9 + 12.9, 25.0), ("Neck pickup", -140.0, 42.5 + 10.2, 23.0)]   # y, cover top, floor
COVER_L, COVER_H, ROUTE_HALF, RIM_MIN = 85.6, 16.5, 43.6, 2.0

def main():
    name, label, grid = sys.argv[1], sys.argv[2], sys.argv[3]
    g = load(grid)
    W, panel_h = 1200, 210
    S = W
    T = [f'<rect width="{S}" height="{S}" fill="white"/>']
    def text(x, y, size, s, fill=INK, anchor="start", weight="normal"):
        T.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Helvetica, Arial" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{html.escape(s)}</text>')
    text(40, 46, 26, "How a P-90 sits in its pocket on the carved top", weight="bold")
    text(40, 76, 16, label)
    for i, line in enumerate([
            "Side view along each pickup, across the strings, cut through its middle. True proportions, drawn 4x life size.",
            "The black cover drops into a pocket routed straight down. Screws and springs under it set its height, close to the strings.",
            "The cover's bottom edge must stay hidden inside the pocket, below the wood, or you would see under the cover into the hole.",
            "So the wood can fall across the pickup only until it is about 2 mm above that bottom edge (red dashed line)."]):
        text(40, 104 + 20 * i, 15, line, fill=MUTED)
    for n, (title, y, ctop, floor) in enumerate(PICKUPS):
        oy = 220 + n * (panel_h + 90)
        x0 = -70.0
        X = lambda x: 70 + (x - x0) * K
        Z = lambda z: oy + panel_h - (z - 15.0) * K          # 15 mm above the back at the panel's foot
        rim = ctop - COVER_H
        prof = []
        x = x0
        while x <= 70.0001:
            prof.append((x, sample(g, x, -y))); x += 1.0      # grids are in Fusion's frame: Y = -y
        T.append(f'<text x="40" y="{oy - 14}" font-family="Helvetica, Arial" font-size="19" font-weight="bold" fill="{INK}">{html.escape(title)}</text>')
        # wood, with the pocket cut out
        top = [(x, h) for x, h in prof if h is not None]
        d = f"M{X(top[0][0]):.1f},{Z(15):.1f} " + " ".join(f"L{X(x):.1f},{Z(h):.1f}" for x, h in top if x <= -ROUTE_HALF)
        hl = sample(g, -ROUTE_HALF, -y); hr = sample(g, ROUTE_HALF, -y)
        d += f" L{X(-ROUTE_HALF):.1f},{Z(hl):.1f} L{X(-ROUTE_HALF):.1f},{Z(floor):.1f} L{X(ROUTE_HALF):.1f},{Z(floor):.1f} L{X(ROUTE_HALF):.1f},{Z(hr):.1f} "
        d += " ".join(f"L{X(x):.1f},{Z(h):.1f}" for x, h in top if x >= ROUTE_HALF) + f" L{X(top[-1][0]):.1f},{Z(15):.1f} Z"
        T.append(f'<path d="{d}" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
        # the wood surface that was cut away over the pocket, dotted
        T.append('<polyline points="' + " ".join(f"{X(x):.1f},{Z(h):.1f}" for x, h in top if -ROUTE_HALF <= x <= ROUTE_HALF) +
                 f'" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 4"/>')
        # inside the pocket: the pickup's base and springs (dark), then the cover
        T.append(f'<rect x="{X(-COVER_L / 2 + 3):.1f}" y="{Z(rim + 0.5):.1f}" width="{(COVER_L - 6) * K:.1f}" height="{3 * K:.1f}" fill="#5a5a5a"/>')
        for sx in (-10.0, 10.0):
            zz = " ".join(f"L{X(sx + (2 if k % 2 else -2)):.1f},{Z(floor + (rim - 2.5 - floor) * k / 8):.1f}" for k in range(1, 9))
            T.append(f'<path d="M{X(sx):.1f},{Z(floor):.1f} {zz}" fill="none" stroke="#8a8a8a" stroke-width="2"/>')
        T.append(f'<rect x="{X(-COVER_L / 2):.1f}" y="{Z(ctop):.1f}" width="{COVER_L * K:.1f}" height="{COVER_H * K:.1f}" rx="{4 * K:.1f}" fill="{COVER}"/>')
        T.append(f'<rect x="{X(-COVER_L / 2):.1f}" y="{Z(rim + 4):.1f}" width="{COVER_L * K:.1f}" height="{4 * K:.1f}" fill="{COVER}"/>')
        # the limit line: rim + 2 mm
        T.append(f'<line x1="{X(-62):.1f}" y1="{Z(rim + RIM_MIN):.1f}" x2="{X(62):.1f}" y2="{Z(rim + RIM_MIN):.1f}" stroke="{CORAL}" stroke-width="2" stroke-dasharray="8 5"/>')
        low = min(hl, hr)
        rows = [(f"Cover top: {ctop:.1f} mm above the back ({ctop - max(hl, hr):.1f} mm above the wood)", INK),
                (f"Wood at the pocket's ends: {hl:.1f} (bass side), {hr:.1f} (treble side)", INK),
                (f"Cover's bottom edge: {rim:.1f}, so {low - rim:.1f} mm under the wood at the lower end", INK),
                (f"Lowest the wood may go at the pocket: {rim + RIM_MIN:.1f} (red dashes)", CORAL),
                (f"Pocket floor: flat, {floor:.0f} mm above the back", MUTED)]
        for k, (t_, c_) in enumerate(rows):
            text(X(70) + 18, Z(ctop) + 8 + 24 * k, 14, t_, fill=c_)
        text(X(-70), Z(15) + 20, 13, "bass side", fill=MUTED); text(X(70), Z(15) + 20, 13, "treble side", fill=MUTED, anchor="end")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">' + "\n".join(T) + "</svg>"
    out = os.path.join(PROJECT, "fusion", "shots", name + ".svg")
    open(out, "w").write(svg)
    subprocess.run(["qlmanage", "-t", "-s", str(S), "-o", os.path.dirname(out), out], capture_output=True)
    if os.path.exists(out + ".png"): os.replace(out + ".png", os.path.join(os.path.dirname(out), name + ".png"))
    print(out)

if __name__ == "__main__":
    main()
