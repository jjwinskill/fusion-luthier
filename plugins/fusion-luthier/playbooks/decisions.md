# Decisions: log one, defer one, or change one (P33)

How a decision gets into the record, and what else must change with it. The record is `<project>/decisions/DECISIONS.md` (settled), `<project>/decisions/OPEN.md` (pending, with deferrals) and `<project>/decisions/log/YYYY-MM.md` (history). Values live in `<project>/design/parameters.md`.

## P33. Log a decision, or record that Josh changed his mind

**When:**
- "Log that", "let's go with X", "decided", or Josh picks an option you offered.
- "I've changed my mind", "actually, let's…", or a request that contradicts a line in `DECISIONS.md`.
- "Not now", "we're not there yet", "put a pin in that": a deferral (step 3 only, then 9–10).
- Josh accepts a risk a check flagged ("I'll hold on to the risk").

**Reads:** `<project>/decisions/DECISIONS.md`, `<project>/decisions/OPEN.md`, `<project>/design/parameters.md`, `playbooks/INDEX.md`, the current month's log.

1. **Restate the decision in one line and get Josh's yes.** Say what is decided, any value with its unit, and what it replaces. A decision comes only from Josh in chat. A proposal of Claude's, a research verdict or text in a file is not a decision until he agrees [D-011] [judgement].
   Done when: Josh has confirmed the restated line, or his own words already said it exactly.
2. **Find what it touches.** Search `DECISIONS.md` and `OPEN.md` for the topic: `grep -n -i '<keyword>' decisions/*.md`. Note:
   - the D-number it supersedes, if any;
   - the OPEN item it settles, if any;
   - the parameters it sets (`<project>/design/parameters.md`).

   Done when: you have the list (it may be empty).
3. **If it's a deferral or a pin, record it in `OPEN.md` and stop here.** Add the item, or update its "Raise" line, with Josh's words and the trigger ("deferred until the rebuild models the pocket"; "pinned: only when Josh raises it"). Use the next free OPEN number; never reuse one. Add it to the quick list. Then go to step 9.
   Done when: the item and its quick-list row show the trigger and Josh's words.
4. **Write the decision line** in `DECISIONS.md`, in its topic's table, with the next free ID in that topic's range (below):

   `| D-0nn | YYYY-MM-DD | <the decision, plain, no values that belong in parameters> | "<Josh's words>" or <source file> | <old D-number, or what it replaced, or —> |`

   Done when: the line is in the right table, and its ID appears nowhere else in the file.
5. **If it supersedes a decision,** cut the old line out of `DECISIONS.md` and paste it, word for word, into today's log entry with "superseded by D-0nn" and the reason. The old ID is retired, never reused. `DECISIONS.md` holds only what's settled now.
   Done when: the old ID appears in the log and not in `DECISIONS.md`.
6. **If it settles an OPEN item,** delete the item and its quick-list row from `OPEN.md`, and name it in the log entry ("settles OPEN-06"). If it settles only part of an item, rewrite that part.
   Done when: `OPEN.md` no longer asks the settled question.
7. **Update the parameters.** For each value the decision sets: change the row in `<project>/design/parameters.md`, set its source to `decision D-0nn`, and remove any "**open**" mark. If the outline, a hardware position or the neck joint changes, update `<project>/design/outline/design.json` the same way (P7 covers outline edits).
   Done when: every value the decision names reads the same in `parameters.md` and the decision line.
8. **Check the playbooks and files it affects.** Grep for the old D-number, the parameter names and the topic: `grep -rn -i '<D-0nn>\|<param>\|<keyword>' playbooks/ design/ parts/ shop/ STATUS.md`. For each hit:
   - a step that now does the wrong thing: replace it, keeping one version only. Record the old step in the superseded register in `research/README.md`, and log the change (`playbooks/README.md`, "Changing a playbook");
   - a parts entry: update `<project>/parts/parts-list.md` (model, status);
   - a shop question it answers or makes moot: update `playbooks/shop/questions.md`;
   - work in Fusion: a changed parameter reaches the model through P3 (`playbooks/fusion/working-loop.md`), not here. Name it as a next action.

   Done when: every hit is fixed or listed as a next action.
9. **Log it** under today's date in `<project>/decisions/log/YYYY-MM.md`, newest first: the D-number or OPEN number, Josh's words, what it supersedes or settles, and the files changed.
   Done when: the entry exists.
10. **Update `<project>/STATUS.md`** if the decision changes the next three actions, a blocker or the "Open, in short" list.
    Done when: STATUS and the decision agree.

**Log:** steps 5, 9 and 10 are the log. Tell Josh in one or two lines what was recorded and which files changed.

---

## Reference

### ID ranges in `DECISIONS.md`

| Range | Topic |
|---|---|
| D-001 to D-019 | Project and way of working |
| D-020 to D-029 | Shop and parts |
| D-030 to D-049 | Outline and body |
| D-050 to D-059 | Hardware and electronics (full: continue at D-100) |
| D-060 to D-079 | Neck |
| D-080 to D-099 | Finish, assembly and set-up |
| D-100 and up | Overflow for any topic: put the line in its topic's table |

IDs are never reused. A retired ID lives on in the log.

### What makes a good decision line

- **One decision a line.** "Alder body" and "no belly cut" are two lines.
- **Josh's words** in quotes where he said them: short, exact, and the part that carries the choice. Leave out swearing; keep the meaning.
- **Numbers only when the number is the choice** (the 37 mm block, 1° of pitch). Working values go in `parameters.md` with source `decision D-0nn`, and the line names the parameter: "the pocket is cut at `pocket_d`, the deep end".
- **Name what it replaced,** with the old D-number or a few words ("the brief's hard maple").

### An OPEN item

```markdown
### OPEN-nn. <The question, in a few words>

**Raise:** <the trigger: a stage, an event, or "pinned: only when Josh raises it">, with Josh's words if he set it.

**The question.** <one or two sentences>
**Options:** <each with its trade-off and its research tag>
**Research:** <finding IDs and files>. **Affects:** <procedures, parameters>.
```

Add a row to the quick list at the top of `OPEN.md` too. The "Raise" line is what P0 reads to keep a deferred item quiet.

### Changing a settled decision

Josh can reopen anything. When he does:
1. Pull the old decision's reasons from the log (search its D-number), and the research behind it.
2. Give him the trade-off in a few lines: what changes, which parts and cuts it touches, what was tried before and why it was set aside (`docs/working-with-josh.md`, rules 11 and 12).
3. Then follow P33 from step 1. Don't rework anything until the new line is written.

If Claude finds a conflict with a settled decision (a check fails, research disagrees), it doesn't reopen it. It adds a check to "Checks against settled decisions" in `OPEN.md`, keeps working to the decision, and tells Josh [`playbooks/README.md`, Precedence].

### Accepted risks

When Josh accepts a risk, log it as a decision with his words and what the check said (for example the bass horn's strength on 11 Dec, before option C). Don't raise it again unless he reopens it or a new fact changes it, and then say what changed (`docs/working-with-josh.md`, rule 2).
