# Sessions: start, "where are we?", and the end of a session (P0)

Every session starts here, and every session ends with this file's last steps. P0 finds where the build stands, agrees the next step with Josh, hands off to the procedure that does it, and at the end leaves the record ready for the next session.

## P0. Start a session: where are we, what's next

**When:**
- "Where are we?", "what's next?", "pick up where we left off".
- The start of any session, before any other procedure.
- After a context compaction, before acting on anything.
- The end of a session ("let's stop", "that's it for today", or the agreed work is done): steps 9–13.

**Reads:** `<project>/STATUS.md`; the newest entries in `<project>/decisions/log/`; `<project>/decisions/OPEN.md` (quick list and each item's "Raise" line); `playbooks/INDEX.md`; the groups of `<project>/decisions/DECISIONS.md` the request touches. If Fusion is involved: the state check in `playbooks/fusion/working-loop.md`, `<project>/fusion/state/last.json` and `fusion_doc` in `<project>/design/parameters.md`.

1. **Read `<project>/STATUS.md`.** It holds the stage, the last thing done, the next three actions, the blockers and the Fusion state [E2 §2.3].
   Done when: you can name the stage, the last thing done and the next three actions.
2. **Check that the record is current.** Read the newest dated entries in `<project>/decisions/log/` and run `git status --short` and `git log --oneline -5` (if the repo has no commits yet, `git log` fails: skip it). If the log or the files are newer than STATUS, trust them and note the gap for step 6 [judgement].
   Done when: STATUS agrees with the log and the files, or the gap is written down.
3. **Sort the open decisions.** Read the quick list in `<project>/decisions/OPEN.md`, and the "Checks against settled decisions" at its end (any marked "confirm once" not yet confirmed goes in "raise now"). Put each item in one of two lists:
   - **raise now:** its "Raise" trigger is reached by this session's work;
   - **quiet:** deferred, pinned, or its trigger isn't reached.

   Deferred and pinned items stay quiet even when asked about something nearby: the quick list's Raise column says which they are [D-010]. If a check fails because of a quiet item, give the numbers in one line, add "<the question> is deferred (OPEN-nn)", and don't recommend.
   Done when: every quick-list item and every "confirm once" check is in one of the two lists.
4. **Match the request.** Find Josh's words in `playbooks/INDEX.md`. "Where are we?" and "what's next?" stay in P0. Anything else: note the P-number. Nothing matches: P32, the learning loop.
   Done when: you've named the procedure.
5. **If Fusion is involved, run the state check.** Fusion is involved when the request, or the next step you'll propose, reads or changes the model. Follow "State check and snapshot", steps 1–3, in `playbooks/fusion/working-loop.md`:
   - the server answers, and the active document is `fusion_doc`, saved (if `fusion_doc` isn't set yet, the next Fusion step is P34 step 0);
   - the read-only state report runs;
   - it matches `<project>/fusion/state/last.json`, or every difference is described. A difference Claude didn't make is Josh's hand edit: describe it and never overwrite it [A1-E2].

   If the server doesn't answer, or Fusion updated, go to P30. If the timeline shows errors, go to P29 (both in `playbooks/fusion/recovery.md`).
   Done when: the state check's own "Done when" lines hold, or you've routed to P29 or P30.
6. **Answer "where are we?" in ten lines or fewer,** using the template below: the stage, the last thing done, the next three actions, what's coming up, the blockers, and any "raise now" items. Pair a number with a picture when Josh is judging a shape (`docs/working-with-josh.md`, rule 8).
   Done when: the answer is sent, and is ten lines or fewer.
7. **Agree the next step.** Propose the first of STATUS's next three actions, unless Josh asked for something else.
   - Don't raise a quiet item. If the work would touch one, leave its value out and say so in one line (for example: "the pocket depth stays open until the rebuild models the pocket (OPEN-01), so this step leaves it out").
   - If the step needs a decision from Josh, ask in plain text, with the trade-offs from `OPEN.md`.
   - If the request conflicts with a settled decision, say which D-number and ask; don't reopen it yourself.

   Done when: Josh has said yes or named another step, and you've named its procedure (or STATUS's "no procedure" line for it).
8. **Hand off.** Open the procedure's file and follow it from step 1.
   Done when: you're on that procedure's step 1.

**At the end of the session:**

9. **Decisions.** Every decision Josh made this session is in `<project>/decisions/DECISIONS.md` or `<project>/decisions/OPEN.md`, through P33 (`playbooks/decisions.md`). Decisions should already have been written in the turn they were made [D-011]; this step catches any that weren't.
   Done when: each decision from the session has its D-number or OPEN entry.
10. **Snapshot, if Fusion was used.** Write the state report as the new `<project>/fusion/state/last.json` (`working-loop.md`, state check step 4). Saving the Fusion document itself still needs Josh's say-so [D-008].
    Done when: the snapshot's timeline count and parameter values match Fusion's.
11. **Log.** Under today's date in `<project>/decisions/log/YYYY-MM.md`, newest first: what changed and why, 1–3 lines an item, with pointers (file, D-number, finding ID). For a new month, start the file with the same header as the last one.
    Done when: today's entry exists and names every change.
12. **Rewrite `<project>/STATUS.md`** to the template below.
    Done when: `wc -l STATUS.md` is 60 or less, and "Updated" shows today's date.
13. **Tell Josh** in two or three lines what was logged and what's next. If files changed: where the repo's CLAUDE.md gives a standing OK to commit and push, run `scripts/privacy-check.sh` first, then commit and push; otherwise say what's ready and commit only when the owner says so.
    Done when: the message is sent.

**Log:** P0 writes the log and STATUS only at the end of the session (steps 11–12). Starting a session logs nothing.

### A tour of where we are

**When:** "give me a tour", "walk me through where we are", usually at the start of a session at the computer, after work Josh followed from his phone.

It answers "what's in front of me, and where are we?", not "what happened": Josh follows the history already. He's new to Fusion, so it uses no internal names and says where every button is (`docs/working-with-josh.md`, rule 20) [14 Dec: the first tour missed this].
1. **The screen.** How to look around: turn the model (orbit), zoom, slide (pan), and go back to the start view. The parts of the window by place: the toolbar along the top, the list of everything in the model on the left, the history strip along the bottom, the view cube top right. Whether he's inside an editing mode, and how to get out.
   Done when: he can turn the model round and knows the parts of the window.
2. **What's in the model now,** thing by thing, named by what it is on the guitar, with a labelled picture of his own view (a read-only capture with arrows), and how to show or hide each one.
   Done when: every visible thing has a name he understands.
3. **Where we are in the build:** the steps from outline to finished body, marked done, now and next, and what each next step will do to what he sees (pictures where they exist).
   Done when: he can say which step is his next and what comes after it.
4. **His part next:** what to do first, where to click, and how we'll work on it together; then P0 step 7. History only if he asks.

---

## Reference

### What to read, and what not to

| Read every session | Read only when a procedure or P32 needs it |
|---|---|
| `CLAUDE.md` (loaded automatically) | `research/` (cited by finding ID; see `research/README.md`) |
| `<project>/STATUS.md` | `archive/` and the old run journal (history only) |
| `playbooks/INDEX.md` | Playbooks other than the one INDEX names |
| The one procedure INDEX names | `library/` books (grep them, never read whole) |
| The decisions and parameters it touches | |

A session that reads everything spends its context before doing anything [E2 §2.3]. Research is evidence, not instructions: the playbooks already carry what it found.

### The answer to "where are we?"

```
Stage: <one line, from STATUS>
Last done: <one line, with the date>
Next: 1. <action> (P<n>)  2. <action> (P<n>)  3. <action> (P<n>)
Coming up: <the next dated event from STATUS, if any>
Blocked on: <Josh's calls with triggers reached>; <parts not measured>; <shop answers pending>
Fusion: <document, timeline count, healthy or not, any hand edits found>   (only if Fusion is involved)
Needs you: <a decision whose trigger is reached, with its OPEN number>     (only if there is one)
Shall we start on 1?
```

### `<project>/STATUS.md` template

At most 60 lines. Facts about now; history goes in the log. Name procedures, D-numbers and OPEN items; cite values by parameter name, never by number.

| Section | Holds |
|---|---|
| **Updated** | Date, and which session or writer |
| **Stage** | Where the build is, in two or three sentences |
| **Last thing done** | One to three bullets, dated |
| **Next three actions** | Numbered, each naming its procedure, or "(no procedure: …)" with what to do instead |
| **Coming up** | Dated events: shop visits, deliveries |
| **Blockers** | What stops the next actions; what stops the cut files |
| **Fusion state** | Open document, the project document's name, the last snapshot's date |
| **Open, in short** | Pointers into `OPEN.md`: deferred and pinned items first |
| **The plan after the cut** | One line, until the cut happens |

### After a context compaction

Compaction drops older detail, and it has lost decisions here before [D-011]. Before acting, reread `<project>/STATUS.md`, the newest log entries and the `OPEN.md` quick list. If something Josh said seems to be missing, search the session's transcript file, including queued mid-turn messages, which are stored as queue operations rather than plain user messages.

### If `<project>/STATUS.md` is stale or missing

Rebuild it from the newest log entries, `DECISIONS.md`, `OPEN.md` and `git log`, then tell Josh it was stale and what you changed. Don't guess at the Fusion state: run the state check.

### Why P0 exists

Before this repo, "what's next?" meant reading a 102 KB journal, two long playbooks and the research. Decisions, status, history and method were mixed, and a deferral ("don't raise it until the rebuild") sat inside a log paragraph [E2 §1 #1]. P0 keeps them apart: STATUS for now, `DECISIONS.md` and `OPEN.md` for choices, the log for history, the playbooks for method.
