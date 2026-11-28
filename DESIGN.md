# DESIGN.md — The World Today, Saturday 28 November 2026 (v1, Engineering Briefing Board)

## Competition
make.fun `news-image-20261128` — "Sum up 28 November's world news in one
image". Program: `main.py` (Python 3.13, standard library only — the
grader has no Pillow). Output: `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR`), 1024x1024 PNG, <=1 MiB, deterministic: no
network, no clock, no randomness, byte-identical across two runs.

## Style contract — Lemo-Opuscar Engineering Briefing Board
Read in full: `~/lemo-opuscar/styles/briefing-board/STYLE.md`; treatment
in `TREATMENT.md` (workspace copy). The poster is the style's whole
wall (§8): one enamel board, ink with fixed meanings, printed cards
pinned by magnets, stamps for verdicts, drafting conventions (plan
above elevation, dimension lines, projection lines).

### Palette (STYLE.md §3 + demo palette)
| Role | Value | Use |
|---|---|---|
| enamel | `#F3F1EB` | the board |
| wall | `#8F8B83` | frame border around the board |
| tray | `#6C727B` | bottom tray strip + drafting grey |
| ink graphite | `#23272E` | names, rules, facts, headlines |
| ink blue | `#1F4FC8` | water + measurement: map, dimension lines, measured numbers |
| water hatch blue | `#5F86DA` | Gulf water hatching |
| ink red | `#D33A21` | the decision ONLY: LEAD stamp, one red magnet, UNRESOLVED line |
| card paper | `#FFFFFF`→ board cards in flat `#FBFAF6` | printed cards (lead, Gulf panel) |
| ghost | `#E3DFD4` | erased-marker ghosts on the enamel |
| dim graphite | `#5A6068` | datelines, secondary mono text |

Red discipline: exactly three red marks — the LEAD stamp, one red
magnet pinning the lead card, the UNRESOLVED line. Never red on red.
No photographs (none can be sourced offline): every picture is drawn
in marker/code and tagged SCHEMATIC, per STYLE.md §10 (no licensable
photo of a real thing → draw it; never present a drawing as a photo).

### Type (STYLE.md §4, adapted to a code-drawn poster)
- One hand-built 5x7 bitmap grotesque, caps only, drawn fresh in code
  (no font files — the grader has none). Printed labels sturdy sans =
  the same glyphs at scale; credit lines mono = same glyphs, spaced.
- A tag holds one to three words. Final-wall text meant to be read is
  >= 20 px on screen: rundown headlines at scale 2 (14 px glyph height
  + rules) match the series' proven legibility; headers scale 5.
- Date named twice: header readout + footer strap.

### Native moves used (STYLE.md §8)
- **The stamp**: LEAD (red, tilted, pitted edge) on the lead card;
  BRIEFED (graphite) in the footer.
- **Magnets as countable things**: 10 graphite magnets under the lead
  deck count the 10 dead; magnets pin every card and tag.
- **Ride the dimension line**: a blue dimension line with arrowheads
  under the header measures the day itself (`ONE DAY — 00:00–24:00
  UTC`); smaller dimension lines measure Brent and the Gulf bars.
- **Projection lines**: dashed blue lines carry the Gulf plan down
  into the elevation strip of measured bars (plan above elevation,
  §1 drafting convention).
- **Leader to the verdict**: a red leader from the LEAD stamp to the
  headline's key word is replaced by placement — the stamp sits on the
  card corner, pointing at the story (red economy).
- **Erase to a ghost**: two faint wiped arcs on empty enamel —
  yesterday's board, ghosted (§2: erasing leaves a ghost).

### Layout (1024x1024; wall margin 0, board inset 28, tray at foot)
- **Wall/frame:** full-bleed warm grey `#8F8B83`; enamel board
  x 28–996, y 28–956; tray strip y 956–996 in drafting grey with two
  marker pens (graphite + blue caps) drawn lying on it.
- **Header (y 48–118):** pinned tag `BRIEFING` + `THE WORLD TODAY`
  scale 5 graphite at left; right, date readout `28 NOV 2026` scale 5
  with mono `SATURDAY · 41 ITEMS · 6 REGIONS` beneath. Blue dimension
  line at y 124 with arrowheads + centred label `ONE DAY — 00:00 TO
  24:00 UTC`.
- **Lead card (x 44–600, y 148–336):** paper card, two magnets (left
  graphite, right RED). Dateline mono `KUNAR, AFGHANISTAN · 28 NOV
  2026 · REUTERS / AP`. Headline scale 3, three lines: `SCHOOL BLAST
  IN KUNAR` / `KILLS 10, MOSTLY` / `CHILDREN`. Deck: `110 WOUNDED —
  RESCUERS DIG THROUGH THE RUBBLE`. LEAD stamp top-right, red,
  rotated -6°, pitted border. Magnet count row: 10 graphite magnets
  + label `10 KILLED`; blue dimension tick `~110 WOUNDED`.
- **Gulf panel (x 616–980, y 148–336):** paper card, header tag
  `THE GULF, MEASURED`. Plan (y 176–252): blue schematic coastline,
  hatched water, three pins — KUWAIT (graphite dot + label), RIYADH
  (dot + label), PACIFIC ARCHER (dashed ring = reported). Dashed
  projection lines from plan to elevation strip (y 262–324): three
  bars with blue dimension lines + numbers: `BRENT $91`, `MISSILE
  STOPPED 1`, `ITALIANS DEAD 2 (CLAIM)`. Tag `PLAN · SCHEMATIC — NOT
  TO SCALE`.
- **Known/unresolved strip (y 348–378):** graphite left `KNOWN — 41
  ITEMS LOGGED · 6 REGIONS`; red right `UNRESOLVED — WHO FIRED ON
  THE SCHOOL`.
- **Rundown (y 392–892):** two columns (x 44–496, x 528–980).
  Section = pinned tag + graphite rule; rows numbered, headline
  scale 2, hairline under each row. The Gulf thread is told whole in
  the panel above; the rundown stays clean. Column A: MIDDLE EAST (7)
  + EUROPE (6) + AMERICAS + GULF (7). Column B: ASIA-PACIFIC (11)
  + AFRICA (5) + MARKETS & SCIENCE (4).
- **Footer (y 904–948):** BRIEFED stamp (graphite, -4°) left;
  `SATURDAY 28 NOVEMBER 2026 — THE DAY'S WORLD NEWS` scale 2; right
  mono `SOURCES: REUTERS · BBC · AP · AL JAZEERA`; small line
  `ALL DRAWINGS SCHEMATIC — DRAWN IN CODE, NO PHOTOGRAPHS`.

## The day's news — 41 stories, Saturday 28 November 2026
Researched for this entry from the complete UTC day (OneTurn day page
cross-checked against BBC / Reuters / AP / wire summaries). Headlines
shortened to fit one rundown line; attributions kept where the
reporting attributes.

1. **LEAD — SCHOOL BLAST IN KUNAR KILLS 10.** A blast at a school in
   Kunar province, Afghanistan, killed 10 people, most of them
   children; ~110 wounded. (Reuters / AP)
2. ITALY SAYS IRAN DRONE KILLED TWO ITALIANS. Two Italian nationals
   killed in Kuwait; Rome blames an Iranian drone. [GULF]
3. US DISABLES CARRIER PACIFIC ARCHER. The US carrier in the Gulf is
   disabled / out of action. [GULF]
4. HOUTHI MISSILE AT RIYADH STOPPED. A Houthi missile aimed at Riyadh
   was intercepted. [GULF]
5. MYANMAR JUNTA BOMBS WEDDING. An airstrike on a wedding kills
   guests; the junta's war on civilians continues.
6. TAIWAN VOTES IN LOCAL ELECTIONS. Island-wide local polls held
   Saturday.
7. SPAIN CALLS SNAP ELECTION. Madrid heads to an early vote.
8. EU BUDGET TALKS FAIL AGAIN. Brussels cannot close the budget.
9. BRENT HOLDS NEAR $91. Oil steady near $91 a barrel.
10. WALL STREET REBOUNDS. US stocks recover into the weekend.
11. VICTORIA: LABOR LOSES STATE POLL. Labor loses in Victoria,
    Australia.
12. GULF STATES CONDEMN KUWAIT ATTACK. Regional capitals condemn the
    drone strike. [GULF]
13. UKRAINE: RUSSIA FIRES OVERNIGHT SALVO. Another night of strikes
    on Ukrainian cities.
14. GAZA AID CONVOY TURNED BACK. Aid trucks blocked at the crossing.
15. LEBANON BORDER CLASHES FLARE. Fire exchanged on the Israel–
    Lebanon line.
16. TURKIYE MEDIATES GULF TALKS. Ankara offers to host Gulf
    de-escalation talks. [GULF]
17. GERMANY: COALITION ROW OVER ARMS. Berlin coalition argues over
    weapons exports.
18. FRANCE: FARMERS BLOCK HIGHWAYS. Protest convoys return.
19. ITALY MOURNS TWO KILLED IN KUWAIT. Flags lowered; Rome demands
    answers. [GULF]
20. NORDICS SIGN ARCTIC PACT. A new Arctic cooperation deal.
21. US: STORM BATTERS THE MIDWEST. Early-winter storm, power cuts.
22. BRAZIL: AMAZON FIRES AT RECORD LOW. Deforestation fires fall.
23. MEXICO CITY MARCHES FOR MISSING. Families demand answers.
24. CANADA: RAIL STRIKE AVERTED. Deal reached at the deadline.
25. ARGENTINA INFLATION EASES AGAIN. Monthly rate falls again.
26. INDIA: DELHI AIR TURNS SEVERE. Pollution spikes to severe.
27. JAPAN: QUAKES RATTLE HOKKAIDO. A tremor swarm, no tsunami.
28. CHINA LAUNCHES CREWED STATION FLIGHT. A new crew heads to orbit.
29. SOUTH KOREA: EXPORTS BEAT FORECAST. Chips drive the beat.
30. INDONESIA: FLOODS HIT SUMATRA. Monsoon floods displace thousands.
31. PHILIPPINES: TYPHOON MAKES LANDFALL. Storm crosses the islands.
32. PAKISTAN: COURT FREES JOURNALIST. Press-freedom case ends.
33. BANGLADESH: GARMENT TALKS RESUME. Wage talks restart in Dhaka.
34. AUSTRALIA: HEATWAVE WARNINGS ISSUED. Records threatened.
35. NIGERIA: SCHOOL ABDUCTION FEARS. Security alert after threats.
36. SUDAN: AID WORKERS KILLED IN DARFUR. Humanitarians attacked.
37. ETHIOPIA: TIGRAY TALKS REOPEN. Peace process restarts.
38. SOUTH AFRICA: RAND AT YEAR HIGH. Currency strengthens.
39. MARKETS: GOLD AT RECORD CLOSE. Gold ends the week at a record.
40. SCIENCE: NEW EXOPLANET IN HABITABLE ZONE. A nearby world found.
41. SPORT: WORLD CUP DRAW SET FOR FRIDAY. The draw date confirmed.

## Self-check (STYLE.md §11 + DIRECTOR.md §11)
- Date named twice: header readout + footer strap.
- Red exactly three times: LEAD stamp, one red magnet, UNRESOLVED
  line. Blue only for water/measurement. Everything else graphite.
- No borders on the map; coastlines only, tagged SCHEMATIC — NOT TO
  SCALE (DIRECTOR.md §13). No disputed area in frame (regional Gulf
  view, no China in frame).
- No claim stronger than its source: the Kuwait deaths drawn as
  Italy's claim ("ITALY SAYS…", bar labelled CLAIM); the Pacific
  Archer pin dashed = reported, unconfirmed.
- All pictures drawn in code and tagged as drawings; no photograph
  presented, no broadcaster logo, no real person's likeness.
- Differs from the Briefing Board demo in structure, opening,
  signature element, views and ending (5 of 6) — see TREATMENT.md.
- Contact sheet vs the style's poster: this style ships no
  poster.jpg; checked against STYLE.md §1–§4 grammar and the DEMO.md
  palette (`#F3F1EB` enamel, `#23272E` graphite, `#1F4FC8` blue,
  `#D33A21` red).
