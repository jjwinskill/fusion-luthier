# Sourcing parts (P35)

Every part goes through this procedure before the design depends on it. A part that can't be bought can't be built [D-081]. The rule exists because the offset fly's first bridge was locked in on fit alone, from the maker's drawing. Nobody checked whether a US buyer could get it, and it turned out to be sold only by Thomann, with up to 17 weeks' lead time [OPEN-27, F1-1].

## Part classes

Source each part according to its class [D-084]:

| Class | Examples | What sourcing means |
|---|---|---|
| **Fitted** | bridge or vibrato, pickups, nut, tuners, truss rod, pre-slotted fretboard, neck screws and ferrules, side jack, switch, pots | Full P35 before the design depends on its size. Name a backup (below) |
| **Commodity** | strings, fret wire (to its spec), screws, hook-up wire, solder, finishing supplies, sandpaper | Only check the spec. Any well-reviewed product to that spec will do |
| **Later** | tuners before the headstock is designed; knobs | A feasibility check now ("buyable, several options"). Full P35 at their stage |

## Tiers

Rate every candidate [D-082]:

| Tier | Meaning | Can the design depend on it? |
|---|---|---|
| **1** | In stock at 2 or more independent sellers in the buyer's country, at least one of them major; ships within about 2 weeks; in the maker's current catalogue; about 3 years or more with a good stock history | Yes |
| **2** | In stock, with a good stock history, but misses one or two Tier 1 criteria: a newer product, or one sold only through a boutique or maker's own store | Yes |
| **3** | One seller only, a long lead time (over about 4 weeks), or otherwise hard to get | Only with the owner's explicit OK, recorded as a decision |
| **4** | A one-off: a used or eBay listing, or new-old stock | Only with the owner's explicit OK, and never for a part whose loss would strand the build |

## P35. Source a part

**When:** a fitted part needs choosing or changing; the owner asks "can I get X?", "what should I buy?" or "is this in stock?"; or before an order wave or a cut-file package.
**Reads:**
- `<project>/PROJECT.md`, for the buyer settings;
- `<project>/parts/parts-list.md`;
- `playbooks/sourcing-sites.md`;
- the parameters the part sets.

1. **Know the buyer's location.** Read the buyer settings in `<project>/PROJECT.md`. If there's no location there, ask the owner (country, and region if shipping matters), and record it there. Keep anything more precise than a state or province in `private/`.
   Done when: the location is recorded.
2. **List candidates.** Training data and the playbooks may suggest them, but a candidate is never chosen from memory [D-081]. Include parts that fit with small design changes, not only drop-ins.
   Done when: you have 3–6 candidates, or fewer with the reason.
3. **Check fit from the maker's drawing:** the dimensions that set routes and geometry, such as block height, stud spacing, plate size, saddle height range and pole spacing. Note what would change in the design for each candidate.
   Done when: each candidate has a fit note and its design changes.
4. **Check live stock** at the sellers listed for the buyer's country in `playbooks/sourcing-sites.md`, using each site's recorded access method. For each seller, record the URL, price, stock state, lead time and **today's date** in the parts list. A page that won't load is "unknown", never "in stock".
   Done when: every candidate has dated evidence from at least two sellers, or the reason it can't.
5. **Check stock history:** years in production, past backorders or discontinuation notices, forum reports of shortages, and whether the maker still lists it.
   Done when: each candidate has a history note.
6. **Rate the tier** from steps 4–5, using the table above.
   Done when: each candidate has a tier.
7. **Present 2–3 options** to the owner [D-086]. For each, give its fit and design changes, tier, price, review reputation (mention where reviews disagree) and the backup. Recommend one, and don't default to the cheapest. Flag any Tier 3–4 option as needing an explicit OK.
   Done when: the owner has chosen, recorded through P33.
8. **Name the backup** for a fitted part: a qualified second option, and what would change in the design if we switched [D-083]. A bespoke build may waive this with the owner's OK.
   Done when: the backup is in the parts list, or the waiver is in DECISIONS.
9. **Re-check before buying and before cut files go out.** Stock changes. Repeat step 4 for every fitted part in the wave or package.
   Done when: every row's stock note is from the last 7 days.

**Log:** the choice, its tier and the backup, through P33. Stock notes go in `<project>/parts/parts-list.md`; anything new learned about a site goes in `playbooks/sourcing-sites.md`.

## Order waves

The owner buys; Claude never orders [D-085]. For each wave (see `playbooks/parts.md`, "What to order next"):
1. Re-check stock (step 9).
2. Group the parts by seller.
3. Give live prices, shipping and the total.
4. Name the part with the longest lead time.
5. Flag fragile stock, so the owner can buy it first.
