"""Lay the fretboard pieces out as Bambu Studio projects for the H2S and write them.

python fretboard_plates.py <settings.3mf> <out folder> [fret_gap nut_gap dot_gap]
<settings.3mf> is any project with the cold-garage settings (the all-plates v5 file). Gaps are total, in mm: take them from the fit test.
"""
import json, sys, uuid, zipfile
from fretboard_pieces import *

def rx(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def put(m, A=np.eye(3), at=None):               # turn, then rest on the plate, centred on `at`
    v = m.vertices @ A.T; lo, hi = v.min(0), v.max(0); v = v - [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]
    return trimesh.Trimesh(v + [*(at or (0, 0)), 0], m.faces, process=False)
ON_SIDE = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])   # x (along the neck) becomes up: the flush side goes on the plate

def on_edge(m, slope=0.0): return m.copy() if m is None else trimesh.Trimesh(m.vertices @ (rx(-90) @ rz(-math.degrees(math.atan(slope)))).T, m.faces, process=False)

def filler(b):
    """Fills under the body end of the standing board, where its edge rises off the plate (up to about 0.7 mm)."""
    x0, g, lo = b.vertices[:, 0].min(), b.vertices[:, 1].min(), b.vertices[:, 2].min(); xs = np.linspace(x0 + .05, x0 + 75, 31); P = b.vertices[b.faces]; und = []
    for q in xs:
        zs = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            A, B = P[:, i], P[:, j]; k = (A[:, 0] - q) * (B[:, 0] - q) < 0; t = (q - A[k, 0]) / (B[k, 0] - A[k, 0]); zs.append(A[k, 2] + t * (B[k, 2] - A[k, 2]))
        und.append(max(0, np.concatenate(zs).min() - lo))
    y0, y1 = g + .05, g + 3.4; v = []; f = []
    for q, h in zip(xs, und): v += [[q, y0, lo], [q, y1, lo], [q, y1, lo + h + .1], [q, y0, lo + h + .1]]
    for i in range(len(xs) - 1):
        for p, r in ((0, 1), (1, 2), (2, 3), (3, 0)): a = 4 * i; f += [[a + p, a + 4 + p, a + 4 + r], [a + p, a + 4 + r, a + r]]
    e = 4 * (len(xs) - 1); f += [[0, 1, 2], [0, 2, 3], [e, e + 2, e + 1], [e, e + 3, e + 2]]
    w = trimesh.Trimesh(v, f, process=False); w.fix_normals(); assert w.is_watertight; return w, max(und)

BASE = dict(wall_loops=3, sparse_infill_density='25%', sparse_infill_pattern='zig-zag')
EDGE = dict(BASE, layer_height='0.16', brim_type='outer_only', brim_width=8, outer_wall_speed=100, inner_wall_speed=200, sparse_infill_speed=250, internal_solid_infill_speed=175, seam_position='back')
FRETS = dict(BASE, layer_height='0.08', brim_type='no_brim', wall_generator='arachne', outer_wall_speed=60, inner_wall_speed=100, seam_position='aligned')
SMALL = dict(BASE, layer_height='0.12', brim_type='no_brim', wall_loops=6, outer_wall_speed=60, inner_wall_speed=100, wall_generator='arachne')
SLOW = dict(enable_height_slowdown='1', slowdown_start_height='10', slowdown_start_speed='200', slowdown_start_acc='8000', slowdown_end_height='45', slowdown_end_speed='80', slowdown_end_acc='2500')

def write(out, settings, plates, colours, title):
    """plates: [(name, [(object name, [(part name, mesh)], filament slot, settings)])], meshes placed around (0, 0) = plate centre."""
    src = zipfile.ZipFile(settings); u = lambda: str(uuid.uuid4()); F = {n: src.read(n) for n in ('_rels/.rels', '[Content_Types].xml')}
    H = '<?xml version="1.0" encoding="UTF-8"?>\n'; NS = 'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"'
    I = '1 0 0 0 1 0 0 0 1 0 0 0'; md = lambda k, v: f'<metadata key="{k}" value="{v}"/>'
    cols = math.ceil(math.sqrt(len(plates))) if len(plates) != 2 else 2; meshes = []; objs = []; items = []; cfg = []; plcfg = []; oid = 0; ident = 100
    n_parts = sum(len(o[1]) for _, os_ in plates for o in os_); nid = n_parts
    for pi, (pname, os_) in enumerate(plates):
        cx, cy = 170 + 408 * (pi % cols), 160 - 384 * (pi // cols); inst = ''
        for name, parts, slot, own in os_:
            ids = []; allv = np.vstack([m.vertices for _, m in parts]); c = (allv.min(0) + allv.max(0)) / 2; nid += 1; ident += 1; comp = ''; pc = ''
            for pn, m in parts:
                oid += 1; v = m.vertices - c
                meshes.append(f'<object id="{oid}" p:UUID="{u()}" type="model"><mesh><vertices>' + ''.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>' % tuple(q) for q in v) + '</vertices><triangles>' + ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(q) for q in m.faces) + '</triangles></mesh></object>')
                comp += f'<component p:path="/3D/Objects/object_1.model" objectid="{oid}" p:UUID="{u()}" transform="{I}"/>'
                pc += f'<part id="{oid}" subtype="normal_part">{md("name", pn)}{md("matrix", "1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1")}</part>'
            objs.append(f'<object id="{nid}" p:UUID="{u()}" type="model"><components>{comp}</components></object>')
            items.append(f'<item objectid="{nid}" p:UUID="{u()}" transform="1 0 0 0 1 0 0 0 1 {cx + c[0]:.5f} {cy + c[1]:.5f} {c[2]:.5f}" printable="1"/>')
            cfg.append(f'<object id="{nid}">{md("name", name)}{md("extruder", slot)}' + ''.join(md(k, q) for k, q in own.items()) + pc + '</object>')
            inst += f'<model_instance>{md("object_id", nid)}{md("instance_id", 0)}{md("identify_id", ident)}</model_instance>'
        plcfg.append(f'<plate>{md("plater_id", pi + 1)}{md("plater_name", pname)}{md("locked", "true")}{inst}</plate>')
    F['3D/Objects/object_1.model'] = (H + f'<model unit="millimeter" xml:lang="en-US" {NS}><metadata name="BambuStudio:3mfVersion">1</metadata><resources>' + ''.join(meshes) + '</resources><build/></model>').encode()
    F['3D/3dmodel.model'] = (H + f'<model unit="millimeter" xml:lang="en-US" {NS}><metadata name="Application">BambuStudio-02.09.02.65</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">{title}</metadata><resources>' + ''.join(objs) + f'</resources><build p:UUID="{u()}">' + ''.join(items) + '</build></model>').encode()
    F['3D/_rels/3dmodel.model.rels'] = (H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/Objects/object_1.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>').encode()
    F['Metadata/model_settings.config'] = (H + '<config>' + ''.join(cfg) + ''.join(plcfg) + '</config>').encode()
    P = json.loads(src.read('Metadata/project_settings.config')); assert 'M400 S600' in P['machine_start_gcode'], 'not a cold-garage project'
    P.update({k: [v] * 3 for k, v in SLOW.items()}); P['different_settings_to_system'][0] += ';' + ';'.join(SLOW)
    if colours: P['filament_colour'] = colours
    P['wipe_tower_x'] = ['15'] * len(plates); P['wipe_tower_y'] = ['250'] * len(plates); F['Metadata/project_settings.config'] = json.dumps(P, indent=4)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
        for n in ['[Content_Types].xml'] + [q for q in F if q[0] != '[']: o.writestr(n, F[n])
    print('wrote', out)

def small_dots(n, x, y): return [('dot %d' % (i + 1), put(D, at=(x + i % 7 * 8, y + i // 7 * 8))) for i in range(n)]

if __name__ == '__main__':
    settings, out = sys.argv[1:3]; gaps = [float(q) for q in sys.argv[3:6]] or [.4, .35, .4]
    N, D = mesh(nut()), mesh(dot()); fr = [mesh(fret(half(x) - .24)) for x in FRET_X]
    blk = put(on_edge(mesh(test_block()[0])), rz(180), (0, -12))   # same way round as the board
    write(out + '/3c_fretboard_fit-test.3mf', settings, [('Fit test', [('test block', [('test block', blk)], 4, EDGE),
        ('two test frets', [('fret %d' % i, put(fr[0], ON_SIDE, (-20, 8 + 8 * i))) for i in (1, 2)], 4, FRETS),
        ('test nut', [('nut', put(N, ON_SIDE, (22, 20)))], 4, SMALL), ('test dots', [(n, m) for n, m in small_dots(3, 14, 32)], 4, SMALL)])], None, 'Offset fly 80% fretboard: fit test')
    b = on_edge(mesh(board(*gaps)), (half(-100) - half(-200)) / 100); w, gap = filler(b); print('filler up to %.2f mm' % gap)
    # Turned so the glue face is toward the back, where Bambu Studio starts each layer: the start marks stay off the playing face.
    v = np.vstack([b.vertices, w.vertices]); room = lambda d: min((340 - np.ptp((v @ rz(d).T)[:, 0])) / 2, (320 - np.ptp((v @ rz(d).T)[:, 1])) / 2); a = max(range(180), key=room); q = v @ rz(a).T; c = (q.min(0) + q.max(0)) / 2; c[2] = q[:, 2].min()
    both = [trimesh.Trimesh(m.vertices @ rz(a).T - c, m.faces, process=False) for m in (b, w)]; print('board turned %d, room at the plate edge %.1f mm' % (a, room(a)))
    frets = [('fret %d' % (i + 1), put(m, ON_SIDE, (-55 + 55 * (i % 3), 32 - 9 * (i // 3)))) for i, m in enumerate(fr)] + [('spare fret %d' % n, put(fr[n - 1], ON_SIDE, (-55 + 55 * k, 32 - 9 * j))) for n, k, j in ((1, 1, 7), (22, 2, 7))]
    write(out + '/3d_fretboard_pieces.3mf', settings, [('Frets', [('frets 1 to 22, two spares', frets, 1, FRETS)]),
        ('Nut and dots', [('nut and a spare', [('nut', put(N, ON_SIDE, (0, 24))), ('spare nut', put(N, ON_SIDE, (0, 14)))], 2, SMALL), ('10 dots, four spares', small_dots(14, -24, -8), 2, SMALL)]),
        ('Board (after the fit test)', [('slotted board', [('board', both[0]), ('filler under the body end', both[1])], 4, EDGE)])], ['#AF7933', '#EFE6CF', '#0086D6', '#5B4031'], 'Offset fly 80% fretboard: separate pieces')
