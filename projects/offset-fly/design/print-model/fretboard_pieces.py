"""The 80% fretboard as separate pieces to glue: slotted board, 22 frets, nut, 10 dots, and a fit-test block.

Sizes come from source/fretboard.part.txt, frets.part.txt and nut.part.txt (full size, mm) times 0.8.
Frame: x along the neck (nut at +x), y across (bass side +y), z up from the glue face.
Needs OCP, numpy, trimesh. Import it, or run it to print the checks. write_3mf() in fretboard_plates.py lays out the plates.
"""
import math, os, tempfile
import numpy as np, trimesh
from OCP.gp import gp_Pnt, gp_Vec, gp_Dir, gp_Ax1, gp_Ax2, gp_Trsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon as Poly, BRepBuilderAPI_MakeFace as Face, BRepBuilderAPI_Transform as Xf
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism as Prism, BRepPrimAPI_MakeRevol as Revol, BRepPrimAPI_MakeCylinder as Cyl, BRepPrimAPI_MakeBox as Box, BRepPrimAPI_MakeCone as Cone
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut as Cut, BRepAlgoAPI_Common as Common, BRepAlgoAPI_Fuse as Fuse
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp

S = 0.8
R, T = 241.3 * S, 5.95 * S                       # board radius, thickness in the middle
NUT_Y, NUT_W, HEEL_W = (647.7 - 176 - 7.4 * math.sin(math.radians(1))) / math.cos(math.radians(1)), 43.0, 56.0
FRET_X = [-647.7 * (1 - 2 ** (-n / 12)) * S for n in range(1, 23)]
DOT_X = [-y * S for y in (86.9, 148, 202.6, 251.1, 314.2, 367.3, 397.9, 425.1, 449.4)]
DOTS = [(x, y) for i, x in enumerate(DOT_X) for y in ((-8.0, 8.0) if i == 4 else (0.0,))]
X_NUT, X_BODY = 7 * S, -472 * S                  # the board's two ends; x = 0 is the nut's playing face

# --- the pieces. Widths are whole layers (0.2 first, then 0.08 or 0.12), because the frets and nut print lying down.
FRET_W, FRET_H, FLAT = 2.20, 1.45 * S, 0.15       # crown width and height; FLAT is shaved off the side that lies on the plate, for grip
TONGUE_W, TONGUE_D = 1.64, 1.30                  # the part that goes in the slot: flush with one side of the crown;
                                                 # on the other side the crown reaches 0.56 past it and hides the gap
SLOT_D, END_STOP, END_GAP = 1.50, 1.6, 0.35      # slot depth; how far slots stop short of the board's edges; room past the tongue
NUT_T, NUT_BASE = 2.48, 2.9 * S                  # nut thickness; how high its slot's floor is
DOT_D, DOT_TAPER, DOT_T, DOT_POCKET = 4.8, 0.3, 1.04, 1.00
LEAD = 0.25                                      # small bevels where pieces enter their slots


def _taper(y): a = min(max(y - 36, 0), 32); return a * a / 64 + max(y - 68, 0)
def half(x): return S * (HEEL_W / 2 + (NUT_W - HEEL_W) / 2 * _taper(NUT_Y + min(x / S, 0)) / _taper(NUT_Y))
def surf(y): return T - R + math.sqrt(R * R - y * y)


def face(pts):
    p = Poly(); [p.Add(gp_Pnt(*map(float, q))) for q in pts]; p.Close(); return Face(p.Wire()).Face()
def prism(pts, v): return Prism(face(pts), gp_Vec(*map(float, v))).Shape()
def box(a, b): return Box(gp_Pnt(*map(float, a)), gp_Pnt(*map(float, b))).Shape()
def cut(a, *bs):
    for b in bs: a = Cut(a, b).Shape()
    return a
def fuse(a, *bs):
    for b in bs: a = Fuse(a, b).Shape()
    return a
def common(a, b): return Common(a, b).Shape()
def move(s, x=0, y=0, z=0): t = gp_Trsf(); t.SetTranslation(gp_Vec(x, y, z)); return Xf(s, t, True).Shape()
def turn(s, axis, deg, at=(0, 0, 0)): t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(*at), gp_Dir(*axis)), math.radians(deg)); return Xf(s, t, True).Shape()
def volume(s): g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()
def rod(r, x0, x1): return Cyl(gp_Ax2(gp_Pnt(x0, 0, T - R), gp_Dir(1, 0, 0)), r, x1 - x0).Shape()   # about the board's radius axis
def ring(prof, h):  # profile (x, height above the playing face) swept round the board's radius, cut square at y = +-h
    a = math.degrees(math.asin((h + 2) / R)); f = face([(x, 0, T + z) for x, z in prof])
    s = Revol(turn(f, (1, 0, 0), -a, (0, 0, T - R)), gp_Ax1(gp_Pnt(0, 0, T - R), gp_Dir(1, 0, 0)), math.radians(2 * a)).Shape()
    return common(s, box((-1e3, -h, -20), (1e3, h, 20)))


def fret(h):
    """One fret at x = 0. Crown runs to y = +-h; the tongue stops short, so no slot shows at the board's edges."""
    w, s = FRET_W + FLAT, .2 * S; r = ((w / 2) ** 2 + (FRET_H - s) ** 2) / (2 * (FRET_H - s)); a = math.asin(min(1, w / 2 / r)); q = np.linspace(-a, a, 33)
    crown = [(-w / 2, 0)] + [(r * math.sin(t), FRET_H - r + r * math.cos(t)) for t in q] + [(w / 2, 0)]; crown = [(x - FLAT / 2, z) for x, z in crown]
    x0 = -FRET_W / 2; x1 = x0 + TONGUE_W
    tongue = [(x0, .3), (x0, -TONGUE_D), (x1 - LEAD, -TONGUE_D), (x1, -TONGUE_D + LEAD), (x1, .3)]
    return fuse(common(ring(crown, h), box((x0, -99, -20), (9, 99, 20))), ring(tongue, h + .24 - END_STOP - END_GAP))


def fret_slot(h, gap):
    """Slot for a fret at x = 0 on a board whose edge is at y = +-h. gap = slot width minus tongue width."""
    x0 = -FRET_W / 2 - gap / 2; return ring([(x0, -SLOT_D), (x0 + TONGUE_W + gap, -SLOT_D), (x0 + TONGUE_W + gap, 3), (x0, 3)], h - END_STOP)


def nut():
    h = NUT_W * S / 2 - .08; rt = R + 2.45 * S; zc = T - R; ys = np.linspace(-h, h, 41); b = NUT_BASE
    s = prism([(0, -h, b), (0, h, b)] + [(0, y, zc + math.sqrt(rt * rt - y * y)) for y in ys[::-1]], (NUT_T, 0, 0))
    for i in range(6):
        y = (18 - 7.2 * i) * S; z = zc + math.sqrt((rt - .75 * S) ** 2 - y * y)
        s = cut(s, prism([(-1, y - .2, z), (-1, y + .2, z), (-1, y + .64, z + 2.4), (-1, y - .64, z + 2.4)], (NUT_T + 2, 0, 0)))
    for x in (0, NUT_T):
        d = LEAD if x == 0 else -LEAD; s = cut(s, prism([(x, -40, b), (x + d, -40, b), (x, -40, b + LEAD)], (0, 80, 0)))
    return s


def nut_slot(gap, x=0.0): return box((x - gap / 2, -40, NUT_BASE), (x + NUT_T + gap / 2, 40, 20))
def dot(): return Cone(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(0, 0, 1)), DOT_D / 2, DOT_D / 2 - DOT_TAPER / 2, DOT_T).Shape()   # good face down
def dot_hole(x, y, gap):
    a = math.degrees(math.asin(y / R)); s = Cyl(gp_Ax2(gp_Pnt(0, 0, T - DOT_POCKET), gp_Dir(0, 0, 1)), (DOT_D + gap) / 2, 5).Shape()
    return move(turn(s, (1, 0, 0), -a, (0, 0, T - R)), x=x)


def board(gap, nut_gap, dot_gap):
    xs = [X_BODY] + [(-NUT_Y + d) * S for d in np.linspace(36, 68, 17)] + [0, X_NUT]
    s = prism([(x, half(x), 0) for x in xs] + [(x, -half(x), 0) for x in xs[::-1]], (0, 0, 8)); s = common(s, rod(R, X_BODY - 1, X_NUT + 1))
    for x in FRET_X: s = cut(s, move(fret_slot(half(x), gap), x=x))
    return cut(s, nut_slot(nut_gap), *[dot_hole(x, y, dot_gap) for x, y in DOTS])


SEG = {1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc'}
def digit(n, x, y, h=4.6, w=2.6, k=.7, deep=.5):
    """Engraved number on the playing face, read with the nut end to the right and the bass side up."""
    b = {'a': (0, h - k, w, h), 'g': (0, h / 2 - k / 2, w, h / 2 + k / 2), 'd': (0, 0, w, k), 'b': (w - k, h / 2 - k / 2, w, h), 'c': (w - k, 0, w, h / 2 + k / 2), 'f': (0, h / 2 - k / 2, k, h), 'e': (0, 0, k, h / 2 + k / 2)}
    z = surf(abs(y) + h) - deep; r = [box((x - w / 2 + b[c][0], y + b[c][1], z), (x - w / 2 + b[c][2], y + b[c][3], z + 4)) for c in SEG[n]]
    return fuse(r[0], *r[1:]) if len(r) > 1 else r[0]


FRET_GAPS, NUT_GAPS, DOT_GAPS = (.20, .30, .40, .50), (.20, .35, .50), (.20, .40, .60)   # total, so half on each side
H1 = half(FRET_X[0])                             # the block is made for fret 1
def test_block():
    """Playing-face block with every gap: nut slots 1-3, fret slots 1-4, dot pockets 1-3, numbered along the bass side."""
    lo, hi = -H1, H1 + 8; L = 75.0; s = common(box((0, lo, 0), (L, hi, 8)), rod(R, -1, L + 1)); lab = H1 + 1.6; xs = {}
    for i, g in enumerate(NUT_GAPS):
        x = 4 + i * 8.5; xs['nut', i] = x; s = cut(s, common(nut_slot(g, x), box((-1, lo - 1, -1), (L + 1, H1 + .3, 30))), digit(i + 1, x + NUT_T / 2, lab))
    for i, g in enumerate(FRET_GAPS):
        x = 31.5 + i * 8.0; xs['fret', i] = x; s = cut(s, move(fret_slot(H1, g), x=x), digit(i + 1, x, lab))
    for i, g in enumerate(DOT_GAPS):
        y = -10 + i * 10; xs['dot', i] = (66.0, y); s = cut(s, dot_hole(66.0, y, g), digit(i + 1, 71.6, y - 2.3))
    return s, xs


def mesh(s, tol=.004, ang=.08):
    BRepMesh_IncrementalMesh(s, tol, False, ang, True); f = tempfile.mktemp(suffix='.stl'); w = StlAPI_Writer(); w.ASCIIMode = False; w.Write(s, f)
    m = trimesh.load(f); os.remove(f); m.merge_vertices(); assert m.is_watertight and m.volume > 0, 'mesh is not closed'; return m


if __name__ == '__main__':
    b = board(.4, .35, .4); m = mesh(b); print('board %.1f x %.2f x %.2f mm, %.2f cm3' % (*m.extents, volume(b) / 1e3))
    t, _ = test_block(); print('test block', mesh(t).extents.round(2)); print('fret 1', mesh(fret(H1 - .24)).extents.round(2), 'fret 22', mesh(fret(half(FRET_X[21]) - .24)).extents.round(2))
    print('nut', mesh(nut()).extents.round(2), 'dot', mesh(dot()).extents.round(2))
