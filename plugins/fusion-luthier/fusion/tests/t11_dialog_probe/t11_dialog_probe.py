"""First-session test T11 (playbooks/fusion/recovery.md): can a script packaged like Fusion's own template
(a folder holding <name>.py and <name>.manifest) run from the Scripts and Add-ins dialog, and where does
its output go? Read-only: it changes nothing in the design. It prints, logs, and writes report.json beside itself."""
import json, os, datetime
import adsk.core


def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    report = {
        "test": "T11",
        "time": datetime.datetime.now().isoformat(timespec="seconds"),
        "doc": doc.name if doc else None,
        "saved": doc.isSaved if doc else None,
        "script_file": os.path.abspath(__file__),
        "context": _context,
    }
    line = json.dumps(report)
    print("T11 print: " + line)
    app.log("T11 app.log: " + line)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "report.json"), "w") as f:
        f.write(line + "\n")
