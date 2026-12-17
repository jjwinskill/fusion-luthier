# Request index

Match what Josh says, or means, to a procedure. Then read that procedure's file and follow it. If nothing matches, use **P32**, the learning loop.

| Josh says (or means) | Do | File |
|---|---|---|
| "Where are we?", "what's next?", or the start of any session | **P0** | `playbooks/session.md` |
| "Give me a tour", "walk me through where we are" | **P0** (a tour) | `playbooks/session.md` |
| "Start a new guitar" | **P1** | `playbooks/new-project.md` |
| "Set Fusion up", "connect Claude to Fusion" | **P2** | `playbooks/fusion/setup.md` |
| "Build the body", "rebuild it in Fusion", "start the rebuild" | **P34** | `playbooks/body/method-timeline.md` |
| Any change Claude makes in Fusion | **P3** | `playbooks/fusion/working-loop.md` |
| "Walk me through this dialog", "what should I pull?" | **P4** | `playbooks/fusion/working-loop.md` |
| "Tweak the dome", or after any Form edit | **P5** | `playbooks/body/dome-crease-edges.md` |
| "Rough in the dome", "you shape it from my description", "draw the dome" | **P5** (rough in by script, D-108) | `playbooks/body/dome-crease-edges.md`, "Rough in the dome by script" |
| "Show me in 3D", "I want to see it as a 3D model" | **P5** (rough in, step 2: the 3D viewer) | `playbooks/fusion/inspection.md`, "The 3D viewer" |
| "Change the crease or the scoop" | **P6** | `playbooks/body/dome-crease-edges.md` |
| "Move this line or point", "change the outline" | **P7** | `playbooks/body/changes.md` |
| "Is it strong enough?", "make the arm or horn thinner" | **P8** | `playbooks/body/checks.md` |
| "Add or remove a belly cut or forearm bevel" | **P9** | `playbooks/body/changes.md` |
| "Add or remove a pickup or a control" | **P10** | `playbooks/body/changes.md` |
| "Try a different bridge, pickups, jack or tuners" | **P11** | `playbooks/body/changes.md` |
| "Change the scale, thickness or wood" | **P12** | `playbooks/body/changes.md` |
| "Does this part fit?" | **P13** | `playbooks/body/checks.md` |
| "Run the checks", or before any export | **P14** | `playbooks/body/checks.md` |
| "What does it weigh?", "will it neck-dive?" | **P15** | `playbooks/body/checks.md` |
| "Show me", "compare with the Fly", "get fresh eyes" | **P16** | `playbooks/fusion/inspection.md` |
| "What would it look like in gold / sunburst / satin?", "compare finishes", "show me the hardware in black" | **P36** | `playbooks/fusion/finishes.md` |
| "Can I get X?", "is it in stock?", "choose a bridge or pickups", "what should I buy?" | **P35** | `playbooks/sourcing.md` |
| "The parts arrived", "I measured X" | **P17** | `playbooks/parts.md` |
| "Get the files ready for the shop" (before the rebuild, a first meeting: P19's "First conversation") | **P18** | `playbooks/shop/export-package.md` |
| "Export for a CNC", "files for my friend's machine" or a maker space, "hand them the files" | **P18** (ask what the files are for first, rule 22) | `playbooks/shop/export-package.md` |
| "What do we ask the shop?", "what do I bring to the shop meeting?" | **P19** | `playbooks/shop/questions.md` |
| "What do we ask about this machine?", a new CNC, a friend's machine, a maker space | **P19** ("A new machine") | `playbooks/shop/questions.md` |
| "Make the cutting program", "a roughing pass", "write the G-code", "post it for their machine" | **P37** | `playbooks/shop/export-package.md` |
| "the shop said…", "the shop came back" | **P20** | `playbooks/shop/after-feedback.md` |
| "Design the neck", "change the neck" | **P21** | `playbooks/neck/model.md` |
| "Neck files for the CNC" (optional: see `<project>/decisions/OPEN.md`) | **P22** | `playbooks/neck/cnc.md` |
| "Make templates", "print the neck template" | **P23** | `playbooks/neck/templates.md` |
| Shop day, "the body's off the machine" | **P24** | `playbooks/after-the-cut/README.md` |
| "How do I build the neck, finish, fret, wire or set it up?" | **P25** | `playbooks/after-the-cut/README.md` routes |
| "Build the neck by hand", "carve the neck", "fret it" | **P25** | `playbooks/after-the-cut/neck-build.md` |
| "Sand the body", "which finish?", "finish it" | **P25** | `playbooks/after-the-cut/body-prep-finish.md` |
| "Wire it", "solder the pickups", "shielding" | **P25** | `playbooks/after-the-cut/electronics.md` |
| "Set it up", "intonation", "the trem won't stay in tune" | **P25** | `playbooks/after-the-cut/assembly-setup.md` |
| "What tools do I need?", "what should I buy?" | **P25** | `playbooks/after-the-cut/tools.md` |
| "Fit the neck", "drill the neck holes" | **P26** | `playbooks/after-the-cut/assembly-setup.md` |
| "Drill the jack, wire channels or ground hole" | **P27** | `playbooks/after-the-cut/electronics.md` |
| "Stock and flip geometry" (pinned: only when Josh opens it) | **P28** | `playbooks/shop/export-package.md` |
| "The timeline's broken", "everything's red" | **P29** | `playbooks/fusion/recovery.md` |
| "Claude can't reach Fusion", "Fusion updated" | **P30** | `playbooks/fusion/recovery.md` |
| "Save a version", "go back to yesterday's" | **P31** | `playbooks/fusion/save-export.md` |
| Anything not in this table | **P32** | `playbooks/P32-learning-loop.md` |
| "Log that", "I've changed my mind" | **P33** | `playbooks/decisions.md` |

How the owner likes to work: the owner's preferences file, if the repo has one (`docs/working-with-josh.md` in fusion-luthier). How playbooks are written and numbered: `playbooks/README.md`.
