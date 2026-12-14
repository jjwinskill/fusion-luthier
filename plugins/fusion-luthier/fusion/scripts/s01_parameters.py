"""s01_parameters.py: load the Fusion "yes" rows of <project>/design/parameters.md as user parameters.
Standalone (MCP or Scripts and Add-ins). Report: <project>/fusion/state/s01.json

An upsert, safe to re-run after P33 or P17 changes a value: it adds new names and updates changed
expressions and comments. It never deletes. parameters.md stays the one place a value lives: this
script reads it at run time, so nothing here repeats a number. The Neck section is P21's (skipped).
Each comment reads "src: <source>; status: <decision|drawing|measured|estimate|research>[, note]"."""
import adsk.core, adsk.fusion, json, math, os, re

PROJECT = os.path.expanduser("~/Documents/dev/fusion-luthier/projects/offset-fly")  # Fusion's Python doesn't know the repo
DOC_NAME = "offset-fly"                         # fusion_doc (D-019); never "Untitled"
STAGE, COMP = "s01 parameters", None            # root stage
SKIP_SECTIONS = ("Neck",)                       # P21 loads the neck block
UNITS = {"mm": "mm", "°": "deg", "—": "", "": ""}
FRET_ROW = ("f1", "f12", "f22")                 # "fN at N = 1, 12, 22": fN = scale - scale / 2 ^ (N / 12)
NUM = re.compile(r"^-?\d+(\.\d+)?$")
NAME = re.compile(r"`([A-Za-z_][A-Za-z0-9_]*)`")
def V(expr): return adsk.core.ValueInput.createByString(expr)
H = adsk.fusion.FeatureHealthStates

def features(tl):  # every feature, inside groups too: a collapsed group hides its features from tl.item(i) [A3]
    for i in range(tl.count):
        it = tl.item(i)
        if it.isGroup:  # groups can't nest, so one level is enough
            g = adsk.fusion.TimelineGroup.cast(it)
            for j in range(g.count): yield g.item(j)
        else:
            yield it

def unhealthy(tl):  # errors AND warnings fail; a group's own state is always Unknown (5), so test its features
    return [(f.name, int(f.healthState), f.errorOrWarningMessage) for f in features(tl)
            if f.healthState in (H.ErrorFeatureHealthState, H.WarningFeatureHealthState)]

def cells(line): return [c.strip() for c in line.strip().strip("|").split("|")]

def status_of(src, raw):
    s = src.lower()
    st = next((w for w in ("decision", "drawing", "measured", "estimate") if s.startswith(w)), "research")
    if "(start)" in raw: st += ", start value"
    elif raw.lower().startswith("about"): st += ", approximate"
    if "measure" in raw: st += ", measure the part"
    return st

def parse(path):
    """The Fusion "yes" rows as (name, expression, unit, comment, expected number or None), in file order."""
    out, section = [], None
    for line in open(path, encoding="utf-8"):
        if line.startswith("| **"):
            section = cells(line)[0].replace("**", "").split("(")[0].strip()
            continue
        if not line.startswith("| `"):
            continue
        c = cells(line)
        if len(c) < 6 or not c[3].lower().startswith("yes") or section in SKIP_SECTIONS:
            continue
        name_cell, raw, unit_cell, src = c[0], c[1].replace("−", "-"), c[2], c[4]
        names = NAME.findall(name_cell)
        if unit_cell not in UNITS:
            raise RuntimeError(f"unknown unit {unit_cell!r} in row {name_cell}")
        unit = UNITS[unit_cell]
        overrides = dict(re.findall(r"`(\w+)`:\s*(\w+)", src))      # "(`pu_r_bridge`: estimate)"
        src_clean = re.sub(r"\s*\(`\w+`:\s*\w+\)", "", src).replace("`", "")
        if names == ["fN"]:
            continue                                                # the formula itself, not a parameter
        if tuple(names) == FRET_ROW:
            for n in names:
                k = int(n[1:])
                out.append((n, f"scale - scale / 2 ^ ({k} / 12)", unit,
                            f"src: {src_clean}; status: research, derived from scale", None))
            continue
        val = re.sub(r"\s*\([^)]*\)", "", raw).strip()             # drop "(start)", "(54 E to E)", ...
        val = re.sub(r"^about\s+", "", val, flags=re.I)
        parts = [p.strip() for p in re.split(r"\s*(?:/|×|,)\s*", val)]
        if len(parts) != len(names):
            raise RuntimeError(f"row {name_cell}: {len(names)} names but {len(parts)} values in {raw!r}")
        for n, p in zip(names, parts):
            p = re.sub(r"^r\s+", "", p)                             # "r 16"
            st = overrides.get(n) or status_of(src, raw)
            comment = f"src: {src_clean}; status: {st}"
            if NUM.match(p):
                out.append((n, f"{p} {unit}".strip(), unit, comment, float(p)))
            elif NAME.fullmatch(p):
                out.append((n, NAME.fullmatch(p).group(1), unit, comment, None))
            else:
                raise RuntimeError(f"row {name_cell}: can't read value {p!r}")
    return out

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None: raise RuntimeError("no active design")
    doc = app.activeDocument                    # the document guard: saved, and named fusion_doc
    if DOC_NAME in ("", "Untitled") or not doc.isSaved or doc.dataFile.name != DOC_NAME:
        raise RuntimeError(f"wrong document {doc.name!r} (saved: {doc.isSaved}): see P34 step 0")
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType: raise RuntimeError("not parametric")
    tl = design.timeline
    if tl.markerPosition != tl.count: raise RuntimeError(f"rolled back {tl.markerPosition}/{tl.count}")
    if unhealthy(tl): raise RuntimeError(f"fix the timeline first (P29): {unhealthy(tl)}")
    start, out = tl.count, {"stage": STAGE}

    rows = parse(os.path.join(PROJECT, "design", "parameters.md"))
    names = [r[0] for r in rows]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes: raise RuntimeError(f"names listed twice in parameters.md: {dupes}")
    um, ups = design.unitsManager, design.userParameters
    added, updated, same, mismatched = [], [], [], []
    for name, expr, unit, comment, expected in rows:
        if not um.isValidExpression(expr, unit if unit else ""):
            raise RuntimeError(f"{name}: Fusion rejects {expr!r} in {unit or 'no unit'}")
        p = ups.itemByName(name)
        if p is None:
            ups.add(name, V(expr), unit, comment)
            added.append(name)
        else:
            if (p.unit or "") != unit: raise RuntimeError(f"{name}: Fusion has unit {p.unit!r}, file says {unit!r}")
            changed = False
            if re.sub(r"\s+", "", p.expression) != re.sub(r"\s+", "", expr):  # Fusion re-spaces expressions
                p.expression = expr; changed = True
            if p.comment != comment: p.comment = comment; changed = True
            (updated if changed else same).append(name)
        p = ups.itemByName(name)
        if expected is not None:                                  # literal: check the stored value
            got = p.value * 10.0 if unit == "mm" else math.degrees(p.value) if unit == "deg" else p.value
            if abs(got - expected) > 1e-6: mismatched.append((name, expected, round(got, 6)))
    if mismatched: raise RuntimeError(f"values don't match the file: {mismatched}")
    loaded = set(names)
    extra = [(p.name, p.expression, p.comment) for p in ups if p.name not in loaded]
    out.update(rows=len(rows), added=len(added), updated=updated, unchanged=len(same), extra=extra,
               derived={n: round(ups.itemByName(n).value * 10.0, 3) for n in ("f1", "f12", "f22", "heel_end_y", "pu_l_neck")
                        if ups.itemByName(n)},
               items=[start, tl.count - 1], unhealthy=unhealthy(tl))
    txt = json.dumps(out)
    with open(os.path.join(PROJECT, "fusion", "state", STAGE.split()[0] + ".json"), "w") as f: f.write(txt)
    print(txt)
