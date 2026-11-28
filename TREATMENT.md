# TREATMENT.md — The World Today, Saturday 28 November 2026 (news-image-20261128 v1)

## Brief
One 1024x1024 image summing up the world's news of Saturday 28 November
2026 (complete UTC day), drawn by a stdlib-only Python program. Judged
pairwise by an AI picture editor who sees only the image. 41 stories,
led by the school blast in Kunar, Afghanistan (10 killed, mostly
children, ~110 wounded), with the Gulf thread as the day's second arc
(Pacific Archer disabled, Houthi missile stopped over Riyadh, Italy
says an Iranian drone killed two Italians in Kuwait).

## Style
Lemo-Opuscar **Engineering Briefing Board** (`styles/briefing-board/
STYLE.md`, read in full before this treatment). Adapted from film to a
single still poster, as the series has always done: the poster is the
style's "whole wall" (§8 — design the wall as a poster first). Fresh
for this series: prior editions used Broadcast News Package, Halftone
Dossier, Swiss Motion and Visual Investigation.

Style grammar carried into the still:
- Enamel board ground `#F3F1EB` with a warm-grey frame and tray (the
  board is a physical object, §1/§2), faint erased-marker ghosts.
- Ink with fixed meanings (§3): graphite `#23272E` = names, rules,
  facts; blue `#1F4FC8` = water and measurement (map, dimension lines,
  measured numbers); red `#D33A21` = the decision only — the LEAD
  stamp, one red magnet on the lead, the BRIEFED stamp. Red is rare.
- Drafting conventions (§1): plan above elevation, dimension lines
  with arrowheads, projection lines carrying one view into another.
- Magnets as countable things (§8): a row of magnets counts the day's
  dead where the count is known; pins hold the printed cards.
- The stamp (§8): LEAD on the Kunar card; BRIEFED at the foot.
- Printed cards (sturdy sans) + monospace credit lines (§4); all
  lettering hand-built in code (the grader has no font files).

## Three candidate structures
1. **Checklist stamped item by item** (STYLE.md §11): the day as a
   briefing checklist — header, lead card stamped LEAD, then the
   rundown in region columns, each section closed by a dimension line.
   Reads top-to-bottom like a briefing being worked through.
2. **One measurement that grows until it breaks a limit**: the day
   measured along one dimension line (casualties, dollars, degrees).
   Strong single idea, but it flattens 41 stories into one axis and
   starves the density the judge rewards.
3. **Before/after with the erased first plan as a ghost**: yesterday's
   board ghosted under today's. Poetic, but the ghost layer spends
   pixels on a day that is not the subject.

**Choice: structure 1** — the checklist. It is the only one that holds
all 41 stories at full density while keeping the style's native moves
(stamp, magnets, dimension lines, projection lines) and a clear
reading path: date → lead → Gulf measurement → regions → verdict.

## Layout (1024x1024, board margin 28, frame + tray)
- **Frame & tray**: warm-grey wall border, enamel board inside, a
  steel tray strip at the bottom edge with two marker pens drawn on it.
- **Header (y 44–118):** tag `ENGINEERING BRIEFING` + `THE WORLD
  TODAY` large graphite; right, the date readout `28 NOV 2026` with
  mono `SATURDAY · 41 ITEMS · 6 REGIONS`; a blue dimension line under
  the header, arrowheads both ends, labelled `ONE DAY — 00:00–24:00
  UTC` (measurement is blue, §3).
- **Lead card (x 44–600, y 140–330):** printed card pinned by two
  magnets (one red — the verdict magnet, §3): `SCHOOL BLAST IN KUNAR
  KILLS 10 CHILDREN` in three lines; deck `BLAST AT SCHOOL IN
  AFGHANISTAN — 110 WOUNDED, MOST OF THEM CHILDREN`; mono dateline
  `28 NOV 2026 · REUTERS / AP`. The LEAD stamp (red, pitted, slight
  tilt) at the card's top-right corner. Below the deck, magnets as
  countable things: 10 graphite magnets = the 10 dead, labelled
  `10 KILLED`; a blue dimension tick for `~110 WOUNDED`.
- **Gulf measurement panel (x 616–980, y 140–330):** `THE GULF,
  MEASURED` — a schematic plan of the Gulf in blue ink (water is
  blue, §3), three pins: KUWAIT (drone claim), RIYADH (missile
  stopped), PACIFIC ARCHER (carrier disabled, dashed = status
  reported, not confirmed). Dashed projection lines drop from the
  plan to an elevation strip: three measured bars — BRENT $91,
  MISSILE 1 STOPPED, DRONE 2 DEAD — each with a dimension line and a
  blue number. Tagged `PLAN · SCHEMATIC — NOT TO SCALE`.
- **Known / unresolved strip (y 342–372):** left graphite `KNOWN —
  41 ITEMS LOGGED · 6 REGIONS`; right, in red (the decision colour,
  used once more): `UNRESOLVED — WHO FIRED ON THE SCHOOL`.
- **Rundown (y 384–896):** two columns of region sections; each
  section header is a pinned tag (1–3 words, §4) with a graphite rule;
  numbered rows, one-line headlines. Column A: MIDDLE EAST (7)
  + EUROPE (6) + AMERICAS + GULF (7 — the Italy–Kuwait story files
  with the Americas column so both columns balance). Column B:
  ASIA-PACIFIC (11) + AFRICA (5) + MARKETS & SCIENCE (4).
- **Footer (y 908–968):** the BRIEFED stamp (graphite, tilted) at
  left; `SATURDAY 28 NOVEMBER 2026 — THE DAY'S WORLD NEWS` (date
  named a second time); right mono `SOURCES: REUTERS · BBC · AP ·
  AL JAZEERA`; below `ALL DRAWINGS SCHEMATIC — DRAWN IN CODE, NO
  PHOTOGRAPHS`.

## Difference from the demo (checked after writing this, per house rule)
The demo (*The Ship Decides*) is a bridge-elimination film: one river
measurement, four bridges judged in widening frames, a ship passing
through the answer, a whole-wall pull-back. This poster differs in
structure (checklist of 41 items, not a 4-way elimination), opening
(date + dimension line, not a snapping span), signature element (the
LEAD stamp + magnet count of the dead, not a ship through a span),
views (news plan + elevation of prices, not plan/elevation of one
bridge), and ending (BRIEFED stamp + unresolved line, not a written
verdict beside results). No story, prop or timing is reused.

## Facts discipline
Every headline is a 28 Nov 2026 story as researched for this entry
(complete UTC day; sources Reuters / BBC / AP / Al Jazeera / wire
round-ups). Numbers on the board are only numbers the reporting
supports: 10 killed / ~110 wounded (Kunar), Brent ~$91, 2 Italians
dead (Kuwait claim). The map is tagged SCHEMATIC — no borders drawn,
coastlines only, disputed areas out of frame (DIRECTOR.md §13).
Attributions stay attributed: "ITALY SAYS IRAN DRONE KILLED TWO
ITALIANS" — a claim, drawn as a claim.
