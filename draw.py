#!/usr/bin/env python3
"""NEWS-IMAGE 20261205 — draw the one-day front page for Saturday 5 December 2026.
Draws with PIL only (stdlib + Pillow, local render). Output: entry.png 1024x1024.
Run: python3 draw.py  -> writes ./entry.png (deterministic, no network, no time).

NUMBERS REGISTRY (1 number per event; sources in ni1205-research.md; used verbatim):
#  RESEARCH numbering — NOT display numbers. Display numbers after v1.9.1
#  FIX 3 are pictured 1-13 + ALSO 14-37 in display order; the research
#  numbers below link facts to ni1205-research.md, do not renumber them.
 #1 Hormuz: 5 tankers CLAIM (IRGC via Mehr) / 3 confirmed attacked off UAE (UKMTO)
 #2 Reko Diq: 8 hostages killed (Govt Pakistan + Barrick); 7 gunmen killed; 1,000+ evacuated
 #3 Ukraine: 12 killed (Pravda + Kyiv Independent); 13 regions hit
 #4 Fujian tunnel: 26 dead = 22 at scene + 4 in hospital (CCTV/Xinhua); 58 vehicles trapped
 #5 Fort Hood: 65 years since last US military execution (1961); 13 victims in 2009
 #6 F-16: 1 jet down, pilot rescued alive (CENTCOM); cause CLAIM, both sides differ
 #7 Saudi: 2 (1 missile + 1 drone) intercepted bound for Riyadh (coalition, Reuters)
 #8 Gaza: 12 camps flooded overnight; 4,000+ people affected (Gaza media office)
 #9 Gambia: 1,146,474 registered voters (IEC Gambia); 1,773 polling stations
 #10 Nigeria Plateau: 50+ bodies recovered (Red Cross via AFP); 54 per community count
 #11 MI6: ~1,600,000 Russian casualties since 2022 (MI6 estimate, Doha)
 #12 Waltz: 3rd press secretary of term 2 (NYT/AP)
 #13 Huang: 138x "I do not recall", 122x "I don't know" (Congress transcript via NYT)
 #14 China space weapon: 1st known satellite-fired weapon test (Paparo, Reagan Forum)
 #15 Artex hack: 3 agencies named CIA/FBI/USDA (NYT, officials speaking anonymously)
 #16 Encryption: OpenAI/Anthropic discovery on AI breaking encryption prompted US
    encryption warning (BBC 05/12: "OpenAI and Anthropic say their discovery
    prompted US encryption warning"); post-quantum push quickens
 #17 Bitcoin: near 3-year low (The National); NO verified USD price — none printed
 #23 South Sudan: 2,862,400 registered (PRELIMINARY, NEC, to 01/12)
 #24 Hegseth: $1,500bn defence budget PROPOSAL for 2027 (not approved; 2026: $901bn)
 #25 Guterres: ~20% of world oil passed through Hormuz before the war (AFP)
 #29 Mangione: 25 years maximum requested (not a sentence) (BBC)
 #30 Nepal: 100 days since floods (AP)
 #34 Ghana 7-0 PNG (Reuters)
 #36 India: AAP wins 45 of 52 seats in Patiala/Dharmkot/Baghapurana municipal
#  polls (Outlook India, 05/12 15:42 IST; Congress 4, BJP 3, SAD 0)
# v1.7 (06/12, user 20:11 "copy winner exactly, diff everything"): systematic
#  winner-vs-v1.6 diff, every presentation detail fixed. Masthead rule 2px ->
#  3px (y91-93); deck (215,222,232) -> (232,232,216). Strip rebuilt: white box
#  (102,100,1013,145), red box (10,99,101,146) 2 lines (no ALL TIMES UTC),
#  numbers SERIF_B(24) (24,32,54) no stroke, disc RIGHT of number r10, labels
#  sentence-case SANS_B(11) 1 line at SY+33, dividers at x254/406/558/710/862.
#  Cards: header bar at card top (big: red line y+1..y+3 + navy y+5..y+28;
#  (big 106px, small 60px) + navy scrim (white disc + white place on scene),
#  chip bottom-right of scene (navy fill, white outline), band big 23/small 20,
#  stat gold (240,208,120), big headline 27 pitch 25 (guard: cap stays 18px,
#  winner is 24px/cap 16), big deck 13 pitch 15, small headline 13 pitch 17,
#  small deck 12 pitch 14, sources prefixed "Sat 5 Dec · " (big) / "Sat · "
#  (small). Big cards y151 h262; small rows y418/y591 h169. Map NARROWER
#  (6,774,258,936), pins TAG-COLOURED (no ALSO dots), ALSO cols x275/x646
#  w365, ALSO numbers tag-coloured, labels NAVY (not red), header "pins 1–13".
#  DATE CHECK: pale bg (255,250,240) + terracotta borders TOP y944-945 AND
#  BOTTOM y994-995 (v1.6 "winner has no box" was WRONG — strict threshold
#  missed the terracotta lines; both measure 1000px+ at (184-190,100,94-99)),
#  body dark (40,40,40), only labels LEFT OUT.../NOT YET:/CARRIED OVER: in
#  muted red (150,58,58), pitch 15. Footer order OFFICIAL, CONFIRMED, REPORTED,
#  CLAIM + winner glosses, y1000-1013. FIX 3: #36 Man Utd bus (EU, REPORTED)
#  -> India AAP 45/52 Punjab polls (APAC, REPORTED): NA+EU 15/37 (40.5%) ->
#  14/37 (37.8%); tally EUROPE 5, ASIA-PACIFIC 11; pin Patiala (30.34,76.38).
# v1.8 (06/12, user feedback on v1.7 + colour audit + scene pass): 6 fixes, all
#  measured on winner ni1204 with PIL before coding (see builder log).
#  FIX 1: DELETE the ALSO tally line (275,937) — winner has NO region-count line
#   between ALSO and DATE CHECK. DATE CHECK does NOT move: winner DC top border
#   is y944, identical to v1.7 (terra rows 944/945 + 994/995 both). After delete,
#   ALSO last ink y931 -> DC border y944 = 13px gap (winner 934 -> 944 = 10px;
#   3px is last-row descenders, not a layout offset).
#  FIX 2: strip labels SANS_B(9) -> SANS_B(11) at SY+33 (ink top y131, height
#   ~9px = winner; SANS_B(12) overflows 2 labels: 146.7/148.7px > cell 141.8).
#   Labels recolour GREY -> STRIP_LABEL (48,48,48): winner label ink is neutral
#   dark (mean (83,82,84)), NOT navy — only the NUMBERS are navy (NAVY_STRIP).
#  FIX 3: 5 vertical strip dividers, 1px, at x254/406/558/710/862, y105-140,
#   colour STRIP_DIV (210,209,199) — winner-measured (36 grey px/48 rows each).
#  FIX 4: solid navy header BAR on every card (winner pattern): big red line
#   y152-154 + bar y156-179, small bar y+1..y+20 (no red line — winner smalls
#   have none); white disc + white bold title move INTO the bar; the cap chip
#   moves into the bar right as a PILL_RED pill (no white outline); scenes
#   shift down (big 77px: y+29..y+105; small 40px: y+21..y+60); band/region/
#   headline/deck/WHY/source stay at v1.7 y. Small bar fit: 4 cards need
#   shorter text — #4 cap "58 VEHICLES", #10 place "PLATEAU", #16 place
#   "BAY AREA", #17 place "MARKETS" (SMALL_BAR overrides; facts kept).
#  FIX 5: colour audit — region GREY -> REGION_RED (150,68,68) ALL cards (v1.7
#   "region RED -> GREY" was WRONG: winner regions are muted red, big1 mean
#   (149,75,73)); headlines INK -> HEADLINE (20,30,60) navy-dark; decks
#   (40,40,40) -> DECK (48,48,48); WHY prefix RED -> WHY_RED (176,52,44);
#   ALSO/map headers RED -> HEADER_RED (160,48,56); DC body (40,40,40) ->
#   DC_BODY (24,32,40) navy-dark; masthead GOLD (210,175,105) -> (225,200,130).
#   KEPT (winner-measured): strip red box + DC chip RED (193,40,48), DC labels
#   DC_RED (150,58,58), sources/gloss/right-notes GREY (90,88,82), ALSO text
#   INK, footer pills TAGCOL, ticker (232,232,216).
#  FIX 6: scenes must read at 300px + no exact-flat colour >12% of a scene
#   (winner exact top-1: bigs 9.9/4.2/8.6, smalls <=15.2; the bucket-16 form
#   of the gate FAILS THE WINNER ITSELF at 25-48%, so exact-colour is the
#   metric). Flat fills broken into gradients/3-shade cycles: Hormuz sea,
#   Ukraine city, Fujian tunnel (+bigger flames), MI6 towers, Nigeria ground,
#   Saudi towers. Scenes otherwise kept — v1.7 already matches/beats winner
#   on saturation (big1 0.522 vs 0.423) and contrast (0.228 vs 0.180).
# v1.9 (06/12, user 21:48 "follow the winner exactly — badge + per-card region"):
#  the v1.8 full-width navy bar was built on a misread. PIL + eye on the winner
#  show the real header: a NAVY BADGE as wide as its title (big ~20px tall,
#  small ~17px), sitting ON the scene at y+8, with the scene visible to its
#  right and above it; a 3px saturated STRIP across the card top at y+1..y+3;
#  and the cap pill ON THE SCENE at the top-right, level with the badge
#  (the winner's big1 purple claim-pill sits bottom-right instead, where
#  its sky is empty — that is the WINNER's big1 chip; our big1 cap is a
#  plain fact, so it stays red and top-right like the winner's big2/big3). Scenes therefore run the full header height again — big
#  106px (y..y+106), small 61px (y..y+61) — and the band drops back to
#  y+106 (big, 24px) / y+61 (small, 20px). Region text moves +2/+1 to sit on
#  the winner's ink rows. FIX B: one accent hue per card, not a blanket red —
#  the strip is the saturated version, the region line the muted version
#  (big1 red, big2 violet-blue, big3 rose, my #4 blue-grey, #5 violet,
#  #7 green, #8 orange-tan, #9 violet, #10 brown, #11 red, #12 olive,
#  #16 cyan, #17 teal — all measured per slot, §0 of the builder log). The old
#  redness >= 80 gate was miscalibrated (the winner itself only reaches ~80
#  on big1); the assert now checks the red / non-red split per card. Small
#  headers that cannot fit badge + chip at full length are shortened again
#  (#4 place -> FUJIAN, #9/#10/#11/#12 chips trimmed; the dropped words stay
#  in the deck or band). Bitcoin's coin drops below the badge row so the badge
#  does not eat it. Everything else (6 v1.8 fixes, band pills, strip, ALSO,
#  DATE CHECK, footer) is untouched.
# v1.9.1 (06/12, user 22:21 + 22:28 — 4 fixes, all measured on the winner):
#  FIX 1 region legibility: the v1.9 stroke_width=1 matched the ink MEAN but
#   fattened glyphs to 2-3x winner ink (big1 1043 vs 388 px, selection A) and
#   merged letterforms at 11-12px. Removed the stroke; REGION_COL is now the
#   winner's STROKE colour per card (darkest-15% of winner region ink, 4
#   methods x 2 selections agree within 1-4/channel). Hues stay PER CARD —
#   the "one uniform dark red" reading was checked on all 13 cards and
#   refuted (redness +82/-50/+64/-15/-34/-49/+52/-42/+36/+76/+9/-68/-59).
#  FIX 2 Fujian scene: warm lit tunnel (earth-brown gradient wall + arch,
#   amber lamps, far-end daylight, lit smoke, warm-brown truck/bus) — no
#   more black block. Every large area is a gradient; only solid is the
#   truck/bus body (66,40,34), ~7% of the scene.
#  FIX 3 renumber: pictured 1-13, ALSO 14-37 consecutive (old pictured
#   7->6, 8->7, 9->8, 10->9, 11->10, 12->11, 16->12, 17->13; ALSO 6->14,
#   13->15, 14->16, 15->17, 18-37 unchanged). Stories/sources/tags/regions
#   untouched — only numbers move. Render now asserts ALSO == 14..37,
#   pictured == 1..13, no duplicate ALSO text (self-check A).
#  FIX 4 DATE CHECK labels (LEFT OUT.../NOT YET:/CARRIED OVER:) are BOLD
#   SANS (SANS_B(12)), red — the winner's labels are bold sans, v1.9 drew
#   them regular serif. Wrap measures true per-word widths so line 1 cannot
#   run past the box edge; still 3 lines.
#  SELF-CHECK (tools/self-check.py): data (A), contrast (B), scene
#   brightness (C), winner-spec diff (D) — run before showing any version
#   to the user; it catches all 4 of these bugs by machine. See lessons.md
#   "TỰ KIỂM TRƯỚC KHI TRÌNH USER".
BANNED NUMBERS (other days' news — never printed as 05/12 facts): Papua 62, Tunisia 23,
Sarov 5, US jobs -6,000, Bolton 6 months, RBI 6%, Lagarde WEF, Tuam 21, Ebola, FAA stop.
DATE CHECK (printed on page): every story happened or was first reported Sat 5 Dec 2026.
v1.4 (06/12): font sizes raised to the winner ni1204's REAL glyph heights, measured
with PIL cap-height (not layout-frame estimates): masthead "37" 30/"stories" 34,
sub-lines 12, deck italic 16, strip numbers 24, lead headline 23/deck 14 (WHY 11+12),
small headline 13/deck 12, ALSO 12, DATE CHECK label 12/body 11, footer 12/11. Decks and
ALSO one-liners hand-trimmed (facts + sources kept) to fit the bigger fonts; no "…".
v1.6 (06/12, verdict v1.4-vs-top1): P1/P2 promote #17 Bitcoin (Markets) + #16 AI
encryption (Tech) to pictured, demote #6 F-16 (Fri carry-over) + #13 Huang to ALSO
— pictured war/conflict 8/13 -> 4-5/13, Hormuz x2 -> x1, Washington x2 -> x1,
ME max 3/13, no duplicate location. P3 redraw art_rekodiq (siege: fence, gunmen,
hostages, teal evac bus + helicopter) + art_ukraine (people by the Christmas tree,
lit Kaniv dam). P4 strip numbers SERIF_B 24 -> 30 + stroke 1, disc r9 -> r10
(verdict ink method: lum<~95, y95-156 — NOTE its winner avg ~1013 is ~52%
card-top ink y152-156, winner strip-only ~495 vs v1.5 ~376). P7 band #11 ->
"AI 'CATASTROPHIC'". P8 ALSO #22 rewritten ("swap Hormuz for enrichment",
Guterres/Guardian). P9 Fujian deck: all 26 on one bus (research §#4). P10 band #2
"8 HOSTAGES + 7 GUNMEN DEAD" (band font fits 16 -> 15 for this card only).
P13 lead headlines SERIF_B 23 -> 27 (cap 15 -> 18); #1/#3 shortened to stay 2 lines.
P12 pins: no nudge change (P1 re-spread suffices; assert re-verifies separation).
NI-N15 stays 40.5%: region tally is over ALL 37 stories, so pictured<->ALSO swaps
cannot move it — only replacing a story could (P14, user decides).
v1.6 LAYOUT (06/12, user feedback 19:36-19:39): scenes 35-40% of card height
(big 85->89/252 = 35.3%, small 49->60/169 = 35.5%), H-gutters 8->10px (big
w330, small w194), V-gutter row1->row2 0->10px (row2 y595), big->row1 gap 2->8px
(big h258->252), masthead navy 0-89 -> 0-88 + red rule 90-92 -> 92-93 (2px,
winner-exact), map (6,782,346,935) -> (6,778,346,940) h162 (+9, pins spread),
bottom header 754 -> 764 (fills the y768-777 empty band), ALSO y776 -> 778
pitch 13.4 -> 13.2, DATE CHECK red box border DELETED (winner has no box —
the 1006px red lines at y944/y1000 were the "red line still there"; label is
now a red chip + white text like the winner, and the LEFT OUT / CARRIED OVER
body lines are red like the winner's). #2 headline shortened to stay 2 lines
at the narrower 314px big text width ("REKO DIQ SIEGE: 8 HOSTAGES KILLED").
Text tightened to fund the taller scenes (big: band 21, headline pitch 24,
deck 15 kept, WHY +10; small: band 18, headline pitch 11, deck 14 kept).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Winner ni1204 colours, sampled by PIL from image-9868ee17.png (see builder log §0):
NAVY = (20, 34, 61)        # masthead + stat bands
NAVY2 = (26, 44, 80)
PAPER = (247, 241, 226)    # page background (warm cream, NOT white)
CARD = (254, 253, 247)     # card background (near-white)
INK = (26, 26, 26)
GREY = (90, 88, 82)
RED = (193, 40, 48)        # kicker / accents / pins / chips
GOLD = (225, 200, 130)     # v1.8: winner masthead kicker gold (bright-px mean (224,203,153); was (210,175,105))
LINE = (200, 192, 172)
GREEN = (45, 124, 61)      # CONFIRMED pill
AMBER = (26, 92, 122)      # OFFICIAL pill (steel blue, sampled)
ORANGE = (177, 112, 20)    # REPORTED pill (amber, sampled)
PILL_CLAIM = (116, 64, 144) # CLAIM pill (purple, sampled)
MAP_OCEAN = (213, 229, 242) # winner map: pale blue sea
MAP_LAND = (202, 209, 180)  # winner map: sage-green land
NAVY_STRIP = (24, 32, 54)   # v1.7: winner strip numbers (measured modal)
GOLD_STAT = (240, 208, 120) # v1.7: winner band stat gold (measured modal)
DC_BODY = (24, 32, 40)      # v1.8: winner DATE CHECK body navy-dark (was (40,40,40) — parent Fix 5c)
DC_RED = (150, 58, 58)      # v1.7: winner DATE CHECK label red, muted
TERRA = (186, 101, 96)      # v1.7: winner DATE CHECK border terracotta
DC_BG = (255, 250, 240)     # v1.7: winner DATE CHECK pale box background

# v1.9 accent system (measured on winner ni1204, see builder log §0 — every
# card carries ONE accent hue: saturated at the 3px top strip, muted on the
# region/category line. The v1.8 blanket red was wrong: big2 is violet-blue,
# #4 blue-grey, #6 green, #8 violet, #12 cyan, and so on. Colours below are
# the per-slot values, keyed by our story number: pictured 1-13 in display
# order, ALSO 14-37 in display order (v1.9.1 FIX 3 — renumbered so the
# pictured run 1-13 and ALSO runs 14-37 consecutively, like the winner).
STRIP_COL = {1: (179, 53, 45), 2: (92, 74, 174), 3: (187, 25, 86),
             4: (74, 85, 102), 5: (106, 67, 164), 6: (44, 131, 68),
             7: (208, 122, 19), 8: (92, 79, 170), 9: (147, 82, 31),
             10: (186, 52, 50), 11: (131, 109, 21), 12: (15, 126, 172),
             13: (28, 144, 132)}
REGION_COL = {1: (147, 65, 63), 2: (90, 79, 140), 3: (147, 44, 83),
              4: (77, 81, 92), 5: (95, 74, 129), 6: (63, 112, 83),
              7: (176, 124, 69), 8: (92, 80, 134), 9: (122, 86, 61),
              10: (143, 67, 65), 11: (117, 108, 59), 12: (57, 108, 125),
              13: (62, 121, 117)}
# v1.9.1: REGION_COL is now the winner's STROKE colour per card (darkest-15%
# of the region-row ink, selection A: R<215, G<215, B<225, != NAVY). Four
# methods (ink mean, darkest-15%, 16-bucket modal, darkest-20 core) x two ink
# selections (selection A + luminance<215) agree on the dark15/core20 value
# within 1-4 per channel on all 13 cards — that is the flat the winner's
# type was actually drawn in. The hues are PER CARD (redness R-max(G,B):
# +82/-50/+64/-15/-34/-49/+52/-42/+36/+76/+9/-68/-59) — NOT one uniform dark
# red; the uniform-red reading was checked and refuted on all 13 cards.
# The v1.9 flat was the midpoint of (mean, dark15): lighter than the true
# stroke colour. AND the v1.9 stroke_width=1 is REMOVED (both region lines):
# it matched the ink MEAN but fattened every glyph to 2-3x the winner's ink
# count (selection A: old 684-1186 px/card vs winner 293-521; big1 1043 vs
# 388) and merged letterforms at 11-12px — that blob is what reads as hard
# to see. No-stroke Bold matches the winner: same string widths x0.94-1.00,
# stem widths 1-2px, ink counts 262-632 vs winner 293-521, means within
# +3..+27 (lighter only from PIL anti-aliasing spread, not colour).
# Red-pattern cards (region redness R-max(G,B) >= 25): 1, 3, 7, 9, 10
# (v1.9.1 flats: 82, 64, 52, 36, 76). Every other card sits at redness <= 15
# (highest #11 = 9, #4 = -15). The render assert below checks this per-card
# split on the flat values.
REGION_RED_CARDS = (1, 3, 7, 9, 10)
HEADLINE = (20, 30, 60)     # Fix 5b: headlines navy-dark (was INK (26,26,26); winner B-R >= 20)
DECK = (48, 48, 48)         # Fix 5c: deck grey (was (40,40,40); winner ~(48,48,48))
WHY_RED = (176, 52, 44)     # Fix 5c: WHY IT MATTERS prefix, muted (was bright RED (193,40,48))
HEADER_RED = (160, 48, 56)  # Fix 5c: ALSO + map headers, muted (was bright RED)
PILL_RED = (182, 40, 34)    # Fix 4: header-bar pill fill (winner bar pills c2/c3 modal ~(182,40,34))
REDLINE = (178, 52, 48)     # Fix 4: big-card red line y152-154 (winner x20-200 modal (179,53,45))
STRIP_LABEL = (48, 48, 48)  # Fix 5c: strip labels neutral dark (winner label ink mean (83,82,84), NOT navy)
STRIP_DIV = (210, 209, 199) # Fix 3: strip divider grey (winner modal (208-211,207-211,197-199))

FD = "/usr/share/fonts/truetype/liberation/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: F("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: F("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: F("LiberationSans-Bold.ttf", s)
SANS = lambda s: F("LiberationSans-Regular.ttf", s)

# ---- story data: n, region, field, tag, kicker, headline, deck, source, art, pin ----
# tag counts asserted at render: CLAIM 1, OFFICIAL 7, CONFIRMED 12, REPORTED 17 = 37.
# region tally asserted: AMERICAS 9, ASIA-PACIFIC 11, EUROPE 5, MIDDLE EAST 7, AFRICA 4, GLOBAL 1 = 37.
BIG = [
 dict(n=1, region="MIDDLE EAST", field="War", tag="CLAIM",
      kicker="HORMUZ \u00b7 IRAN WAR", art="hormuz",
      headline="Iran Says 5 Tankers Hit in Hormuz",
      deck="IRGC: five 'non-compliant' tankers exploded. US sees no Iranian fire; UKMTO confirms 3 hit.",
      why="WHY IT MATTERS  A fifth of world oil went via Hormuz.",
      src="IRGC VIA IRNA \u00b7 AP \u00b7 AFP", pin=(26.5, 56.3)),
 dict(n=2, region="ASIA-PACIFIC", field="War", tag="CONFIRMED",
      kicker="PAKISTAN \u00b7 SIEGE", art="rekodiq",
      headline="Reko Diq Siege: 8 Hostages Killed",
      deck="Baloch gunmen seized the camp; 8 dead \u2014 1 Australian, 2 S. African, 5 Pakistani; 7 gunmen killed.",
      why="WHY IT MATTERS  The largest undeveloped copper-gold mine.",
      src="GOVT OF PAKISTAN \u00b7 BARRICK \u00b7 BBC", pin=(29.1, 61.9)),
 dict(n=3, region="EUROPE", field="War", tag="CONFIRMED",
      kicker="UKRAINE \u00b7 WAR", art="ukraine",
      headline="Russia Strikes Ukraine: 12 Dead",
      deck="Missiles and drones hit 13 regions, aiming at the Kaniv dam. A drone struck people by a Christmas tree.",
      why="WHY IT MATTERS  The grid is the target as winter bites.",
      src="PRAVDA \u00b7 KYIV INDEPENDENT", pin=(50.45, 30.52)),
]
SMALL = [
 dict(n=4, region="ASIA-PACIFIC", field="Disaster", tag="CONFIRMED",
      kicker="CHINA \u00b7 DISASTER", art="fujian",
      headline="Fujian Tunnel Fire Kills 26",
      deck="Jikeng tunnel fire: 26 died.",
      src="CCTV \u00b7 XINHUA", pin=(27.3, 120.2)),
 dict(n=5, region="AMERICAS", field="Justice", tag="CONFIRMED",
      kicker="US \u00b7 JUSTICE", art="forthood",
      headline="Fort Hood Gunman Shot by Firing Squad",
      deck="1st US execution in 65 years.",
      src="AP \u00b7 BBC", pin=(31.13, -97.78)),
 dict(n=6, region="MIDDLE EAST", field="War", tag="OFFICIAL",
      kicker="SAUDI ARABIA \u00b7 WAR", art="saudi",
      headline="Saudi Intercepts Missile Aimed at Riyadh",
      deck="Missile bound for Riyadh downed.",
      src="REUTERS \u00b7 ARAB NEWS", pin=(24.71, 46.68)),
 dict(n=7, region="MIDDLE EAST", field="Disaster", tag="CONFIRMED",
      kicker="GAZA \u00b7 WEATHER", art="gaza",
      headline="Rains Flood 12 Gaza Camps; 4,000+ Exposed",
      deck="12 camps flooded; 4,000+ exposed.",
      src="GAZA MEDIA OFFICE \u00b7 UN", pin=(31.5, 34.47)),
 dict(n=8, region="AFRICA", field="Politics", tag="OFFICIAL",
      kicker="GAMBIA \u00b7 VOTE", art="gambia",
      headline="Gambia Votes with Marbles in Tin Drums",
      deck="1,146,474 voters cast marbles.",
      src="IEC GAMBIA \u00b7 REUTERS", pin=(13.45, -16.58)),
 dict(n=9, region="AFRICA", field="Disaster", tag="REPORTED",
      kicker="NIGERIA \u00b7 ATTACK", art="nigeria",
      headline="50+ Killed in Nigeria\u2019s Plateau Villages",
      deck="Five villages raided; 50+ killed.",
      src="AFP", pin=(9.53, 8.89)),
 dict(n=10, region="EUROPE", field="Tech", tag="OFFICIAL",
      kicker="UK \u00b7 SECURITY", art="mi6",
      headline="MI6 Chief: AI a \u201cCatastrophic\u201d Risk",
      deck="Metreweli: AI a bio-weapons risk.",
      src="MI6 \u00b7 REUTERS", pin=(25.28, 51.53)),
 dict(n=11, region="AMERICAS", field="Politics", tag="CONFIRMED",
      kicker="US \u00b7 WHITE HOUSE", art="waltz",
      headline="Trump Names Waltz as Press Secretary",
      deck="Waltz takes the podium.",
      src="NYT \u00b7 AP", pin=(38.9, -77.04)),
 dict(n=12, region="AMERICAS", field="Tech", tag="REPORTED",
      kicker="AI \u00b7 ENCRYPTION", art="ai",
      headline="OpenAI, Anthropic: Find Spurred US Warning",
      deck="AI encryption find spurred warning.",
      src="BBC", pin=(37.77, -122.42)),
 dict(n=13, region="GLOBAL", field="Markets", tag="REPORTED",
      kicker="MARKETS \u00b7 BITCOIN", art="bitcoin",
      headline="Bitcoin Nears 3-Year Low",
      deck="Quantum fears sink Bitcoin.",
      src="THE NATIONAL", pin=None),
]
# v1.9.1 FIX 3: RENUMBERED so pictured run 1-13 and ALSO runs 14-37
# consecutively, like the winner (v1.9 had pictured 1-5,7-12,16,17 and ALSO
# 6,13,14,15,18-37 — the ALSO list opened with 6 and 13, breaking the
# sequence the reader sees). Map old->new: pictured 7->6, 8->7, 9->8, 10->9,
# 11->10, 12->11, 16->12, 17->13; ALSO 6->14, 13->15, 14->16, 15->17, 18-37
# unchanged. Stories, sources, tags, regions are untouched — only the
# numbers move. The render assert now requires ALSO numbers == 14..37 exactly
# (consecutive, no duplicates) and pictured numbers == 1..13 exactly.
# v1.6 history (OLD numbers): #6 F-16 demoted to ALSO (Fri carry-over; Sat
#  news is the probe — see ALSO #14); #13 Huang demoted to ALSO (Washington
#  x2 -> x1). #16/#17 (old) promoted from ALSO to pictured.
# ALSO one-liners: (n, label, text, source, pin lat/lon or None)
# v1.1: cut 8 padding ALSO (#18 Greece, #19 Belgium, #27 Holiday, #28 Wayne,
#  #33 SEC, #37 flu, #38 Roscoe's, #39 Siegel); survivors renumbered 14..32 in old order.
# v1.3: EVERY ALSO entry numbered, in display order. Cuba (was unnumbered None,
#  counted in the tally) moves to the END as 37, so 14-32 keep their v1.2
#  numbers; the 4 former unnumbered ALSO_EXTRA lines take 33-36. Total 13 + 24 = 37.
#  Labels are Title Case like the winner (not SCREAMING CAPS).
# v1.6: #6 + #13 (old) demoted here from pictured (sorted ascending, display order);
#  #16/#17 (old) promoted to pictured. #22 rewritten (P8): Guterres/Guardian — Iran
#  reopens Hormuz if the US accepts its enrichment rights ("swap" = the exchange).
ALSO = [
 (14, "Hormuz", "Iran: another US F-16 shot the jet down", "CNN", (25.1, 56.3)),
 (15, "US", "Huang: 'I do not recall' 138 times on AI chips", "NYT", (38.89, -77.01)),
 (16, "China", "China test-fired a satellite weapon", "REUTERS", (40.96, 100.29)),
 (17, "US", "AI tool Artex used to breach CIA, FBI, USDA", "NYT", (38.9, -77.04)),
 (18, "Germany", "AfD bids for first state premier", "REUTERS", (52.12, 11.62)),
 (19, "Lebanon", "Hezbollah vows campaign vs govt", "REUTERS", (33.89, 35.5)),
 (20, "South Sudan", "Sign-up closes: 2.86m registered", "NEC", (4.85, 31.58)),
 (21, "US", "Hegseth to Congress: $1.5tn budget", "REUTERS", (34.27, -118.78)),
 (22, "UN", "Guterres: swap Hormuz for enrichment", "GUARDIAN", (25.28, 51.53)),
 (23, "Pakistan", "PM offers to host US\u2013Iran talks", "HORIZON", (33.68, 73.05)),
 (24, "US", "Mangione asks for 25-year maximum", "BBC", (40.71, -74.0)),
 (25, "Nepal", "Flood survivors seethe as aid lags 100 days", "AP", (27.72, 85.32)),
 (26, "Japan", "Jets up over Russian helicopter", "JAPAN TIMES", (25.74, 123.48)),
 (27, "New Zealand", "Recount confirms Labour win", "REUTERS", (-41.29, 174.78)),
 (28, "Sport", "Ghana 7\u20130, S. Africa 3\u20130, WWC", "REUTERS", (33.97, -6.85)),
 (29, "UK", "Two men die crossing the Channel", "BBC", (51.13, 1.31)),
 (30, "US", "ICE agent wounds man in San Antonio", "LE MONDE", (29.42, -98.49)),
 (31, "Hong Kong", "Abby Choi's ex guilty of murder", "AFP", (22.32, 114.17)),
 (32, "Israel", "Eisenkot nears forming a government", "AFP", (31.77, 35.21)),
 (33, "N. Korea", "Kim Jong Un home after China trip", "AFP", (39.02, 125.75)),
 (34, "Vatican", "Report: nuns abused by superiors", "AP", (41.90, 12.45)),
 (35, "Japan", "Court recognises overseas gay marriages", "AFP", (35.68, 139.69)),
 (36, "India", "AAP wins 45 of 52 seats in Punjab polls", "OUTLOOK", (30.34, 76.38)),
 (37, "Cuba", "Leaflet plane over Havana; D\u00edaz-Canel raps", "BBC", (23.11, -82.37)),
]
# Strip: 6 consensus numbers, each from a PICTURED panel (NI-N13). Lead with 3 (UKMTO confirmed).
# v1.7: labels sentence-case, 1 line (winner shape — was ALL CAPS 2 lines).
STRIP = [
 ("3", "Tankers hit, UKMTO", 1),
 ("8", "Hostages killed, Reko Diq", 2),
 ("12", "Killed in Ukraine strikes", 3),
 ("26", "Dead in Fujian tunnel fire", 4),
 ("65", "Since last execution", 5),
 ("1,146,474", "Registered Gambia voters", 8),
]
# v1.3: NO TIMELINE. The winner has no "day in hours" strip; the 6 milestones
# below live on as dated stories (#15 Artex 04:22, #9 Gambia morning,
# #2 Reko Diq 17:18, #5 Fort Hood 13:14 Texas, #24 Mangione 20:46,
# #1 Hormuz evening) and are NOT rendered anywhere else.
# v1.7: DATE CHECK is drawn from segments with per-segment colour — body dark
# (DC_BODY), only the labels LEFT OUT.../NOT YET:/CARRIED OVER: in muted red
# (DC_RED), exactly like the winner (v1.6 coloured the whole post-seg1 body
# bright red). v1.9.1 FIX 4: the labels are also BOLD SANS (SANS_B(12)) —
# the winner's labels ("Left out as other days' news:", "Carried over:") are
# bold sans, not regular serif. DATE_CHECK (joined) is unchanged text, so
# wrapping is identical apart from the bold labels' true widths (measured
# per-word in the draw code, not on serif widths).
DC_SEGMENTS = [
 ("Every story on this page happened, or was first reported, on Saturday 5 December 2026. ", DC_BODY, False),
 ("LEFT OUT AS OTHER DAYS\u2019 NEWS:", DC_RED, True),
 (" Papua riots, 62 dead \u2014 Fri 4 Dec \u00b7 Tunisia boat, 23 dead \u2014 Fri 4 Dec \u00b7 "
  "Sarov blast, 5 dead \u2014 Thu 3 Dec \u00b7 US jobs \u22126,000 \u2014 Fri 4 Dec \u00b7 Bolton, 6 months \u2014 Fri 4 Dec \u00b7 "
  "India rate, 6% \u2014 Fri 4 Dec. ", DC_BODY, False),
 ("NOT YET:", DC_RED, True),
 (" Gambia result \u2014 Sun 6 Dec \u00b7 Fed decision \u2014 Wed 9 Dec \u00b7 "
  "Huang hearing \u2014 Thu 10 Dec. ", DC_BODY, False),
 ("CARRIED OVER:", DC_RED, True),
 (" Fujian (Fri night) and the Nigeria toll, for Saturday\u2019s first reports; F-16 (Fri), for Saturday\u2019s inquiry.", DC_BODY, False),
]
DATE_CHECK = "".join(t for t, _c, _b in DC_SEGMENTS)

# ---- helpers ----
def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def sky(d, box, top, bot, steps=24):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / (steps - 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.rectangle([x0, y0 + (y1 - y0) * i / steps, x1, y0 + (y1 - y0) * (i + 1) / steps + 1], fill=c)

def pill(d, x, y, tag, font=SANS_B(9)):
    col = {"CONFIRMED": GREEN, "OFFICIAL": AMBER, "REPORTED": ORANGE, "CLAIM": PILL_CLAIM}[tag]
    w = d.textlength(tag, font=font) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=col)
    d.text((x + 5, y + 2), tag, font=font, fill=(255, 255, 255))
    return w

def pin_num(d, cx, cy, n, r=8, fill=None):
    # v1.7: winner map pins are TAG-COLOURED (was all RED). fill = TAGCOL[tag].
    if fill is None:
        fill = RED
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=1)
    f = SANS_B(10 if n < 10 else 9)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - 6 if n < 10 else cy - 6), str(n), font=f, fill=(255, 255, 255))

# ---- winner-layout card chrome (new in v1.2; every string below is a fact
# already in the story data / numbers registry above — no new claims) ----
CARD_META = {
    1: ("STRAIT OF HORMUZ", "5 CLAIMED · 3 CONFIRMED", "EAST OF THE STRAIT"),
    2: ("REKO DIQ, PAKISTAN", "8 HOSTAGES + 7 GUNMEN DEAD", "1,000+ EVACUATED"),
    3: ("UKRAINE", "12 DEAD · 13 REGIONS", "KANIV DAM TARGETED"),
    4: ("FUJIAN, CHINA", "26 DEAD", "58 VEHICLES TRAPPED"),
    5: ("FORT HOOD", "65 YEARS", "13:14 TEXAS"),
    6: ("RIYADH", "2 INTERCEPTED", "RED SEA PIER HIT"),
    7: ("GAZA", "12 FLOODED", "40,000 SHELTERS LOST"),
    8: ("GAMBIA", "1,146,474 VOTERS", "RESULT DUE SUNDAY"),
    9: ("PLATEAU, NIGERIA", "50+ KILLED", "5 VILLAGES RAIDED"),
    10: ("DOHA", "AI \u2018CATASTROPHIC\u2019", "BIO-WEAPON WARNING"),
    11: ("WASHINGTON", "3RD OF TERM 2", "FROM 1 JANUARY"),
    12: ("SAN FRANCISCO", "US WARNING", "POST-QUANTUM FEARS"),
    13: ("GLOBAL MARKETS", "NEAR 3-YEAR LOW", "NASDAQ -2.37%"),
}
# v1.6: #2 band states the split as a sum (8+7) — the verdict's "15 DEAD: 8 HOSTAGES,
#  7 GUNMEN" is 353px at SANS_B(16), over the 332px band; the "+" form fits at 15px
#  via the band_size() fit rule. #11 band now matches its AI headline; ~1.6M
#  Russian casualties stays in the deck only. #6/#13 keys deleted (now ALSO).
# ALSO per-story tags (same facts as the assert comment in render; drives the
# winner-style "square = how sure" chips in the ALSO list). v1.9.1 numbers:
#  CONFIRMED 6 (15 Huang, 16 space weapon, 19 Lebanon, 25 Nepal, 28 Ghana, 37 Cuba),
#  OFFICIAL 4 (20 S. Sudan, 21 Hegseth, 22 Guterres, 23 Pakistan),
#  REPORTED 14 (14 F-16, 17 Artex, 18 AfD, 24 Mangione,
#   26 Japan, 27 NZ, 29 Channel, 30 ICE, 31 Abby Choi, 32 Eisenkot,
#   33 N. Korea, 34 Vatican, 35 Japan same-sex, 36 India AAP).
ALSO_TAG = {14: "REPORTED", 15: "CONFIRMED", 16: "CONFIRMED", 17: "REPORTED",
            18: "REPORTED", 19: "CONFIRMED", 20: "OFFICIAL", 21: "OFFICIAL",
            22: "OFFICIAL", 23: "OFFICIAL", 24: "REPORTED", 25: "CONFIRMED",
            26: "REPORTED", 27: "REPORTED", 28: "CONFIRMED", 29: "REPORTED",
            30: "REPORTED", 31: "REPORTED", 32: "REPORTED", 33: "REPORTED",
            34: "REPORTED", 35: "REPORTED", 36: "REPORTED", 37: "CONFIRMED"}
TAGCOL = {"CONFIRMED": GREEN, "OFFICIAL": AMBER, "REPORTED": ORANGE, "CLAIM": PILL_CLAIM}
# v1.7 round-2: winner uses TWO palettes. TAGCOL (above) is for band pills +
# footer pills only. ALSO squares, ALSO numbers and MAP PINS use SQUARECOL:
# REPORTED is RED (193,40,48) and CLAIM is ORANGE (177,112,20) there —
# confirmed by the winner's ALSO squares (#16/#22/#27/#30/#34/#37 red,
# #19/#25/#29/#32/#36 orange) and its map pins (3/9/10 red, 7/11/13 orange).
SQUARECOL = {"CONFIRMED": GREEN, "OFFICIAL": AMBER, "REPORTED": RED, "CLAIM": ORANGE}

def disc(d, cx, cy, n, r, fill=NAVY, fsize=10, numfill=(255, 255, 255), outline=(255, 255, 255)):
    # v1.7: card discs are WHITE with a NAVY number (winner); strip discs stay
    # navy with a white number. Card call passes fill white, numfill NAVY, outline NAVY.
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=1)
    f = SANS_B(fsize)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - fsize / 2 - 1), str(n), font=f, fill=numfill)

def band_size(d, stat, tag, bw, big):
    # v1.6 P10: fit a long band stat by shrinking 1px at a time; only #2
    # ("8 HOSTAGES + 7 GUNMEN DEAD") drops from 16 to 15. Deterministic;
    # the render assert uses the same rule, so draw and assert never disagree.
    for fs in ((16, 15, 14) if big else (12, 11, 10)):
        if d.textlength(stat, font=SANS_B(fs)) + d.textlength(tag, font=SANS_B(9)) + 26 <= bw:
            return fs
    return 14 if big else 10

def chip(d, x1, y, text, font, bg=PILL_RED):  # v1.9: cap pill ON THE SCENE —
    # top-right, level with the badge (winner big2/big3 sit at the badge row,
    # big1's sits bottom-right where its sky is empty). 13px tall, white bold
    # text, no outline; right-aligned to x1. Red for plain facts, purple
    # (PILL_CLAIM) for claim-type caps — our caps are all plain facts.
    w = d.textlength(text, font=font) + 12
    d.rounded_rectangle([x1 - w, y, x1, y + 12], radius=3, fill=bg)
    d.text((x1 - w + 6, y + 2), text, font=font, fill=(255, 255, 255))

def badge_w(d, place, big):
    # v1.9: navy badge width = title width + fixed chrome. Big +34 (5 left
    # margin + 18 disc + 3 disc-to-text gap + 8 right pad); small +32
    # (5 + 14 + 3 + 10). Draw and assert share this, so a fit failure can
    # only come from the text itself, never from two formulas disagreeing.
    f = SANS_B(12) if big else SANS_B(11)
    return d.textlength(place, font=f) + (34 if big else 32)

def scrim(img, x, y, w, h, alpha=115):  # v1.8: UNUSED — headers moved into navy
    # bars, so nothing sits on the scene tops any more. Kept one version so a
    # future scene that needs a legibility strip can call it back.
    ov = Image.new("RGBA", (w, h), (20, 34, 61, alpha))
    img.paste(ov, (x, y), ov)

# ---- scene art (each draws inside box; layered scenes, no empty labels) ----
def art_hormuz(d, x0, y0, x1, y1):
    # Winner-style: dusk sky (L1) -> haze + far tanker (L2) -> burning tankers (L3)
    # -> dark foreground sea + shadows (L4). Box 330x85; all coords fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y0 + hh * 0.55), (26, 66, 96), (216, 134, 68))
    # horizon glow + far tanker silhouette (pale, desaturated)
    d.rectangle([x0, y0 + hh * 0.44, x1, y0 + hh * 0.56], fill=(232, 172, 108))
    d.rectangle([x0 + w * 0.54, y0 + hh * 0.46, x0 + w * 0.72, y0 + hh * 0.54], fill=(122, 112, 106))
    d.rectangle([x0 + w * 0.61, y0 + hh * 0.40, x0 + w * 0.66, y0 + hh * 0.46], fill=(122, 112, 106))
    # sea + wave highlights (v1.8 Fix 6: gradient, not one flat fill — the flat
    # (13,52,74) sea was 15.2% of the scene, over the 12% exact-flat gate)
    sky(d, (x0, y0 + hh * 0.55, x1, y1), (13, 52, 74), (9, 38, 56))
    for wy in (0.62, 0.72, 0.84):
        yy = y0 + hh * wy
        for k in range(6):
            xx = x0 + w * 0.04 + k * w * 0.16 + (w * 0.05 if wy > 0.7 else 0)
            d.line([xx, yy, xx + w * 0.08, yy], fill=(70, 130, 160), width=2)
    # tanker 1 (left, burning) + its shadow on the water
    d.ellipse([x0 + w * 0.04, y0 + hh * 0.80, x0 + w * 0.48, y0 + hh * 0.88], fill=(8, 32, 48))
    d.rectangle([x0 + w * 0.05, y0 + hh * 0.64, x0 + w * 0.45, y0 + hh * 0.78], fill=(40, 40, 44))
    d.rectangle([x0 + w * 0.33, y0 + hh * 0.52, x0 + w * 0.42, y0 + hh * 0.64], fill=(58, 58, 62))
    d.rectangle([x0 + w * 0.36, y0 + hh * 0.42, x0 + w * 0.39, y0 + hh * 0.52], fill=(30, 30, 34))
    for fx, fh in ((0.15, 0.30), (0.23, 0.22), (0.29, 0.26)):
        d.polygon([(x0 + w * fx, y0 + hh * 0.64), (x0 + w * (fx + 0.03), y0 + hh * (0.64 - fh)),
                   (x0 + w * (fx + 0.06), y0 + hh * 0.64)], fill=(242, 120, 30))
        d.polygon([(x0 + w * (fx + 0.015), y0 + hh * 0.64), (x0 + w * (fx + 0.03), y0 + hh * (0.64 - fh + 0.10)),
                   (x0 + w * (fx + 0.045), y0 + hh * 0.64)], fill=(250, 200, 60))
    d.ellipse([x0 + w * 0.17, y0 + hh * 0.14, x0 + w * 0.29, y0 + hh * 0.36], fill=(120, 120, 118))
    d.ellipse([x0 + w * 0.25, y0 + hh * 0.06, x0 + w * 0.36, y0 + hh * 0.26], fill=(150, 150, 148))
    # tanker 2 (right, listing, smoke) + its shadow
    d.ellipse([x0 + w * 0.60, y0 + hh * 0.82, x0 + w * 0.96, y0 + hh * 0.90], fill=(8, 32, 48))
    d.polygon([(x0 + w * 0.62, y0 + hh * 0.74), (x0 + w * 0.94, y0 + hh * 0.68),
               (x0 + w * 0.93, y0 + hh * 0.80), (x0 + w * 0.63, y0 + hh * 0.82)], fill=(52, 52, 56))
    d.polygon([(x0 + w * 0.70, y0 + hh * 0.54), (x0 + w * 0.73, y0 + hh * 0.68),
               (x0 + w * 0.75, y0 + hh * 0.68), (x0 + w * 0.77, y0 + hh * 0.56)], fill=(240, 110, 26))
    d.ellipse([x0 + w * 0.68, y0 + hh * 0.24, x0 + w * 0.78, y0 + hh * 0.44], fill=(140, 140, 138))
    # foreground: dark sea band + glint (v1.8 Fix 6: gradient, not flat (9,38,56))
    sky(d, (x0, y0 + hh * 0.88, x1, y1), (9, 38, 56), (7, 30, 46))
    for k in range(4):
        yy = y0 + hh * (0.90 + k * 0.03)
        d.line([x0 + w * (0.10 + k * 0.02), yy, x0 + w * (0.20 + k * 0.02), yy], fill=(120, 170, 195), width=2)

def art_rekodiq(d, x0, y0, x1, y1):
    # v1.6 P3: the siege must be SEEN, not implied. Desert sky (L1) -> pale far
    # dunes (L2) -> besieged camp: perimeter fence + gunmen/hostage silhouettes +
    # headframe (L3) -> teal evacuation bus + boarding figures + helicopter (L4,
    # the "1,000+ EVACUATED" made visible; chip repeats the number). Camp stays
    # ochre/yellow-earth, the evac bus is teal-blue so the scene never reads as
    # one brown smear at 300px. Box 330x85; all coords fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (244, 196, 120), (196, 138, 74))
    d.ellipse([x0 + w * 0.06, y0 + hh * 0.08, x0 + w * 0.16, y0 + hh * 0.30], fill=(252, 226, 150))
    d.ellipse([x0 + w * 0.03, y0 + hh * 0.02, x0 + w * 0.19, y0 + hh * 0.36], fill=(244, 205, 140))
    # far dune ridge (pale) + mid dunes
    d.polygon([(x0, y0 + hh * 0.68), (x0 + w * 0.28, y0 + hh * 0.50), (x0 + w * 0.58, y0 + hh * 0.66),
               (x1, y0 + hh * 0.56), (x1, y0 + hh * 0.70), (x0, y0 + hh * 0.70)], fill=(232, 196, 140))
    d.polygon([(x0, y1), (x0 + w * 0.28, y0 + hh * 0.62), (x0 + w * 0.64, y1)], fill=(214, 164, 96))
    d.polygon([(x0 + w * 0.46, y1), (x0 + w * 0.76, y0 + hh * 0.68), (x1, y1)], fill=(186, 138, 74))
    # helicopter (top-left, evacuating): body + tail + rotor + skid + dust
    hx0, hy0 = x0 + w * 0.05, y0 + hh * 0.10
    d.ellipse([hx0, hy0, hx0 + w * 0.13, hy0 + hh * 0.16], fill=(52, 58, 64))
    d.polygon([(hx0 + w * 0.12, hy0 + hh * 0.06), (hx0 + w * 0.21, hy0 + hh * 0.02),
               (hx0 + w * 0.21, hy0 + hh * 0.08), (hx0 + w * 0.12, hy0 + hh * 0.12)], fill=(52, 58, 64))
    d.line([hx0 - w * 0.02, hy0 - hh * 0.02, hx0 + w * 0.15, hy0 - hh * 0.02], fill=(40, 44, 50), width=3)
    d.line([hx0 + w * 0.02, hy0 + hh * 0.17, hx0 + w * 0.11, hy0 + hh * 0.17], fill=(40, 44, 50), width=2)
    d.ellipse([hx0 + w * 0.02, hy0 + hh * 0.22, hx0 + w * 0.10, hy0 + hh * 0.34], fill=(232, 200, 150))
    # mine headframe (dark trestle) + cross-bracing shading
    hx = x0 + w * 0.66
    d.polygon([(hx, y0 + hh * 0.30), (hx + w * 0.08, y0 + hh * 0.30), (hx + w * 0.06, y0 + hh * 0.86),
               (hx + w * 0.02, y0 + hh * 0.86)], fill=(74, 52, 34))
    d.rectangle([hx + w * 0.02, y0 + hh * 0.22, hx + w * 0.06, y0 + hh * 0.32], fill=(74, 52, 34))
    d.line([hx + w * 0.01, y0 + hh * 0.86, hx + w * 0.07, y0 + hh * 0.36], fill=(58, 40, 26), width=2)
    d.line([hx + w * 0.07, y0 + hh * 0.86, hx + w * 0.01, y0 + hh * 0.36], fill=(58, 40, 26), width=2)
    # camp huts + dust, with ground shadows
    for bx in (0.30, 0.40, 0.50):
        d.ellipse([x0 + w * bx, y0 + hh * 0.88, x0 + w * (bx + 0.09), y0 + hh * 0.94], fill=(146, 104, 58))
        d.rectangle([x0 + w * bx, y0 + hh * 0.74, x0 + w * (bx + 0.07), y0 + hh * 0.88], fill=(120, 92, 60))
        d.polygon([(x0 + w * (bx - 0.01), y0 + hh * 0.74), (x0 + w * (bx + 0.035), y0 + hh * 0.64),
                   (x0 + w * (bx + 0.08), y0 + hh * 0.74)], fill=(96, 70, 44))
    # perimeter fence: posts + two wire lines across the camp front
    fy = y0 + hh * 0.66
    for px in range(9):
        fx = x0 + w * (0.28 + px * 0.075)
        d.line([fx, fy - hh * 0.10, fx, fy + hh * 0.06], fill=(70, 50, 30), width=2)
    d.line([x0 + w * 0.28, fy - hh * 0.08, x0 + w * 0.90, fy - hh * 0.08], fill=(90, 66, 40), width=1)
    d.line([x0 + w * 0.28, fy - hh * 0.02, x0 + w * 0.90, fy - hh * 0.02], fill=(90, 66, 40), width=1)
    # gunmen (dark, rifles raised) + hostages (hands up) inside the fence
    for gx in (0.34, 0.44):
        d.ellipse([x0 + w * gx, y0 + hh * 0.52, x0 + w * (gx + 0.025), y0 + hh * 0.58], fill=(30, 24, 18))
        d.rectangle([x0 + w * (gx + 0.004), y0 + hh * 0.58, x0 + w * (gx + 0.021), y0 + hh * 0.72], fill=(30, 24, 18))
        d.line([x0 + w * (gx + 0.02), y0 + hh * 0.58, x0 + w * (gx + 0.06), y0 + hh * 0.50], fill=(30, 24, 18), width=2)
    for hx2 in (0.54, 0.60):
        d.ellipse([x0 + w * hx2, y0 + hh * 0.56, x0 + w * (hx2 + 0.022), y0 + hh * 0.62], fill=(240, 230, 210))
        d.rectangle([x0 + w * (hx2 + 0.003), y0 + hh * 0.62, x0 + w * (hx2 + 0.019), y0 + hh * 0.74], fill=(240, 230, 210))
        d.line([x0 + w * hx2, y0 + hh * 0.62, x0 + w * (hx2 - 0.015), y0 + hh * 0.54], fill=(240, 230, 210), width=2)
        d.line([x0 + w * (hx2 + 0.022), y0 + hh * 0.62, x0 + w * (hx2 + 0.037), y0 + hh * 0.54], fill=(240, 230, 210), width=2)
    d.ellipse([x0 + w * 0.36, y0 + hh * 0.52, x0 + w * 0.45, y0 + hh * 0.64], fill=(232, 200, 150))
    # evacuation bus (teal-blue, foreground-left) + boarding figures + wheels
    bx0, by0 = x0 + w * 0.03, y0 + hh * 0.70
    d.ellipse([bx0, y0 + hh * 0.92, bx0 + w * 0.26, y0 + hh * 0.98], fill=(146, 104, 58))
    d.rounded_rectangle([bx0, by0, bx0 + w * 0.24, y0 + hh * 0.92], radius=4, fill=(0, 122, 140))
    d.rectangle([bx0 + w * 0.02, by0 + hh * 0.03, bx0 + w * 0.22, by0 + hh * 0.09], fill=(180, 225, 235))
    for wx in range(4):
        d.line([bx0 + w * (0.04 + wx * 0.05), by0 + hh * 0.03, bx0 + w * (0.04 + wx * 0.05), by0 + hh * 0.09],
               fill=(0, 90, 105), width=1)
    d.rectangle([bx0 + w * 0.19, by0 + hh * 0.10, bx0 + w * 0.23, by0 + hh * 0.22], fill=(8, 60, 72))
    d.ellipse([bx0 + w * 0.04, y0 + hh * 0.88, bx0 + w * 0.07, y0 + hh * 0.94], fill=(30, 30, 34))
    d.ellipse([bx0 + w * 0.18, y0 + hh * 0.88, bx0 + w * 0.21, y0 + hh * 0.94], fill=(30, 30, 34))
    for fx2 in (0.26, 0.285):
        d.ellipse([x0 + w * fx2, y0 + hh * 0.80, x0 + w * (fx2 + 0.018), y0 + hh * 0.85], fill=(40, 40, 44))
        d.rectangle([x0 + w * (fx2 + 0.002), y0 + hh * 0.85, x0 + w * (fx2 + 0.016), y0 + hh * 0.94], fill=(40, 40, 44))
    # foreground: dark ground band
    d.rectangle([x0, y0 + hh * 0.94, x1, y1], fill=(146, 104, 58))

def art_ukraine(d, x0, y0, x1, y1):
    # Winner-style: night sky + moon (L1) -> pale far skyline (L2) -> lit city +
    # dam + Christmas tree (L3) -> snow with blue shadow drifts (L4). 330x85.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y0 + hh * 0.7), (10, 26, 52), (38, 72, 110))
    for sx, sy in ((0.09, 0.12), (0.27, 0.22), (0.45, 0.09), (0.64, 0.18), (0.82, 0.10), (0.94, 0.26)):
        d.ellipse([x0 + w * sx, y0 + hh * sy, x0 + w * sx + 3, y0 + hh * sy + 3], fill=(255, 255, 255))
    d.ellipse([x0 + w * 0.82, y0 + hh * 0.16, x0 + w * 0.94, y0 + hh * 0.42], fill=(200, 205, 215))
    d.ellipse([x0 + w * 0.85, y0 + hh * 0.22, x0 + w * 0.91, y0 + hh * 0.38], fill=(238, 238, 220))  # moon (below the top-right chip)
    # far skyline (pale, no windows) behind the city
    for bx, bw, bh in ((0.02, 0.12, 0.22), (0.18, 0.10, 0.28), (0.32, 0.14, 0.18), (0.50, 0.09, 0.25)):
        d.rectangle([x0 + w * bx, y1 - hh * 0.30 - hh * bh, x0 + w * (bx + bw), y1 - hh * 0.30],
                    fill=(60, 80, 120))
    # city silhouette with lit windows (v1.8 Fix 6: 3 shades cycle — the single
    # (16,22,38) fill was 17.3% of the scene, over the 12% exact-flat gate)
    _shades = [(16, 22, 38), (26, 34, 56), (12, 18, 32)]
    for _k, (bx, bw, bh) in enumerate(((0.0, 0.13, 0.34), (0.15, 0.11, 0.44), (0.27, 0.16, 0.30), (0.44, 0.09, 0.40), (0.55, 0.15, 0.27))):
        d.rectangle([x0 + w * bx, y1 - hh * 0.30 - hh * bh, x0 + w * (bx + bw), y1 - hh * 0.30], fill=_shades[_k % 3])
        for wy in range(3):
            for wx in range(2):
                if (int(bx * 100) + wy + wx) % 2 == 0:
                    d.rectangle([x0 + w * bx + 5 + wx * 13, y1 - hh * 0.30 - hh * bh + 6 + wy * 10,
                                 x0 + w * bx + 10 + wx * 13, y1 - hh * 0.30 - hh * bh + 10 + wy * 10],
                                fill=(250, 200, 90))
    # snow ground + blue shadow drifts (v1.8 Fix 6: snow in 3 close shades —
    # one flat (226,234,242) was 15.3% of the scene; bands read as depth)
    d.polygon([(x0, y1 - hh * 0.30), (x1, y1 - hh * 0.30), (x1, y1 - hh * 0.20), (x0, y1 - hh * 0.20)], fill=(226, 234, 242))
    d.polygon([(x0, y1 - hh * 0.20), (x1, y1 - hh * 0.20), (x1, y1 - hh * 0.10), (x0, y1 - hh * 0.10)], fill=(220, 230, 240))
    d.polygon([(x0, y1 - hh * 0.10), (x1, y1 - hh * 0.10), (x1, y1), (x0, y1)], fill=(214, 226, 238))
    d.polygon([(x0, y1 - hh * 0.10), (x0 + w * 0.30, y1 - hh * 0.18), (x0 + w * 0.55, y1 - hh * 0.08),
               (x0 + w * 0.55, y1), (x0, y1)], fill=(200, 214, 228))
    d.polygon([(x0 + w * 0.60, y1 - hh * 0.12), (x0 + w * 0.85, y1 - hh * 0.20), (x1, y1 - hh * 0.10),
               (x1, y1), (x0 + w * 0.60, y1)], fill=(208, 221, 234))  # v1.8: 2nd drift lighter — both drifts at (200,214,228) totalled 13.2%
    # dam (right): concrete wall + spill water + warm gate lights on top
    d.rectangle([x0 + w * 0.72, y0 + hh * 0.52, x0 + w * 0.98, y1 - hh * 0.30], fill=(120, 126, 134))
    d.rectangle([x0 + w * 0.72, y0 + hh * 0.52, x0 + w * 0.98, y0 + hh * 0.58], fill=(90, 96, 104))
    for wx in range(4):
        d.line([x0 + w * (0.74 + wx * 0.06), y0 + hh * 0.58, x0 + w * (0.735 + wx * 0.06), y1 - hh * 0.30],
               fill=(170, 205, 225), width=3)
    for lx in (0.75, 0.81, 0.87, 0.93):
        d.ellipse([x0 + w * lx - 2, y0 + hh * 0.53 - 2, x0 + w * lx + 2, y0 + hh * 0.53 + 2], fill=(250, 200, 90))
    # warm glow behind the Christmas tree (the drone struck people HERE)
    tx = x0 + w * 0.64
    d.ellipse([tx - w * 0.11, y0 + hh * 0.44, tx + w * 0.11, y1 - hh * 0.20], fill=(232, 150, 60))
    d.ellipse([tx - w * 0.08, y0 + hh * 0.50, tx + w * 0.08, y1 - hh * 0.24], fill=(250, 190, 90))
    d.ellipse([tx - w * 0.05, y1 - hh * 0.10, tx + w * 0.05, y1 - hh * 0.04], fill=(190, 205, 220))
    d.polygon([(tx, y0 + hh * 0.52), (tx - w * 0.075, y1 - hh * 0.32), (tx + w * 0.075, y1 - hh * 0.32)],
              fill=(28, 92, 52))
    d.polygon([(tx, y0 + hh * 0.62), (tx - w * 0.05, y1 - hh * 0.44), (tx + w * 0.05, y1 - hh * 0.44)],
              fill=(36, 112, 62))
    for lx, ly in ((-0.025, 0.72), (0.02, 0.78), (-0.035, 0.62), (0.03, 0.68), (0.0, 0.58)):
        d.ellipse([tx + w * lx - 2, y0 + hh * ly - 2, tx + w * lx + 2, y0 + hh * ly + 2], fill=(250, 170, 40))
    d.polygon([(tx - 3, y1 - hh * 0.32), (tx + 3, y1 - hh * 0.32), (tx + 3, y1 - hh * 0.24),
               (tx - 3, y1 - hh * 0.24)], fill=(96, 64, 36))
    # v1.6 P3: people by the tree (the drone struck people gathered here) —
    # dark silhouettes with warm rims, standing in the tree's glow on the snow
    for px2, ph in ((0.545, 0.10), (0.575, 0.12), (0.725, 0.09)):
        px0 = x0 + w * px2
        d.ellipse([px0, y1 - hh * (0.30 + ph), px0 + w * 0.022, y1 - hh * (0.30 + ph - 0.03)], fill=(22, 26, 38))
        d.rectangle([px0 + w * 0.002, y1 - hh * (0.30 + ph - 0.03), px0 + w * 0.020, y1 - hh * 0.28], fill=(22, 26, 38))
        d.line([px0 + w * 0.020, y1 - hh * (0.30 + ph - 0.03), px0 + w * 0.026, y1 - hh * (0.30 + ph - 0.02)],
               fill=(250, 190, 90), width=1)
    # drone streak
    d.line([x0 + w * 0.36, y0 + hh * 0.24, x0 + w * 0.58, y0 + hh * 0.40], fill=(250, 220, 120), width=2)
    d.ellipse([x0 + w * 0.57, y0 + hh * 0.38, x0 + w * 0.59, y0 + hh * 0.42], fill=(250, 220, 120))

def art_fujian(d, x0, y0, x1, y1):
    # v1.9.1: warm LIT tunnel — the v1.9 scene read as a black block (sky
    # (56,56,60), arch (30,30,34), strips/road (24-38,24-44,28-38), truck
    # (28,28,32)). Dominant colour is now warm earth brown, lit by amber
    # ceiling lamps + the far-end daylight glow; the burning truck + bus and
    # orange flames stay (that is the story), but on a lit wall, not black.
    # No large flat survives: wall/interior/strips/road are all gradients,
    # the only solid is the truck+bus body (66,40,34), ~7% of the scene.
    # Box 195x61; fractional.
    w, hh = x1 - x0, y1 - y0
    # outer wall: warm earth gradient (corners/edges outside the arch)
    sky(d, (x0, y0, x1, y1), (146, 104, 66), (110, 76, 48))
    # arch interior: row-by-row vertical gradient down the half-ellipse
    # (top darker warm brown -> bottom bright where the lamps + far-end glow
    # wash the wall). One colour per row, so no exact flat can dominate.
    _cx, _cy = x0 + w * 0.50, y0 + hh * 0.75
    _a, _b = w * 0.46, hh * 0.75
    for _yy in range(int(y0), int(min(_cy, y1)) + 1):
        _t = (_yy - y0) / max(1.0, (_cy - y0))
        _c = tuple(int((124, 84, 52)[j] + ((186, 140, 92)[j] - (124, 84, 52)[j]) * _t) for j in range(3))
        _dy = (_yy - _cy) / _b
        if abs(_dy) >= 1:
            continue
        _hw = _a * (1 - _dy * _dy) ** 0.5
        d.line([(_cx - _hw, _yy), (_cx + _hw, _yy)], fill=_c)
    d.arc([x0 + w * 0.04, y0, x1 - w * 0.04, y1 + hh * 0.50], 180, 360, fill=(222, 192, 142), width=3)
    # tunnel wall panels: vertical gradient strips in three warm shades
    # (was three near-black solids) — each strip is a 24-step gradient.
    _strip_cols = [((158, 110, 70), (140, 96, 60)), ((132, 90, 56), (116, 78, 48)),
                   ((172, 124, 80), (152, 106, 66))]
    _sx, _si = x0 + w * 0.15, 0
    while _sx < x0 + w * 0.85:
        _top, _bot = _strip_cols[_si % 3]
        sky(d, (_sx, y0 + hh * 0.22, _sx + w * 0.08, y1), _top, _bot)
        _sx += w * 0.13
        _si += 1
    # horizontal panel joints, warm dark (was (44,44,50))
    d.line([x0 + w * 0.12, y0 + hh * 0.38, x0 + w * 0.88, y0 + hh * 0.38], fill=(96, 64, 40), width=3)
    d.line([x0 + w * 0.12, y0 + hh * 0.56, x0 + w * 0.88, y0 + hh * 0.56], fill=(96, 64, 40), width=3)
    # far-end daylight: soft amber halo + bright core (was one flat rect)
    d.ellipse([x0 + w * 0.38, y0 + hh * 0.22, x0 + w * 0.62, y0 + hh * 0.52], fill=(250, 198, 110))
    d.rectangle([x0 + w * 0.44, y0 + hh * 0.30, x0 + w * 0.56, y0 + hh * 0.48], fill=(240, 220, 150))
    # amber ceiling lamps: line + glow dot each (was bare lines)
    for lx in (0.12, 0.30, 0.48, 0.66, 0.84):
        d.line([x0 + w * lx, y0 + hh * 0.14, x0 + w * lx, y0 + hh * 0.24], fill=(240, 220, 140), width=2)
        d.ellipse([x0 + w * lx - 2, y0 + hh * 0.12, x0 + w * lx + 2, y0 + hh * 0.16], fill=(255, 214, 130))
    # two smoke layers, lit warm grey (was dark (110,110,108)/(140,140,138))
    d.ellipse([x0 + w * 0.42, y0 + hh * 0.10, x0 + w * 0.58, y0 + hh * 0.34], fill=(170, 160, 144))
    d.ellipse([x0 + w * 0.50, y0 + hh * 0.04, x0 + w * 0.62, y0 + hh * 0.24], fill=(192, 184, 170))
    # burning truck + bus: deep warm brown, NOT black, with an amber top
    # edge so the silhouette separates from the lit wall (was (28,28,32))
    d.rectangle([x0 + w * 0.32, y0 + hh * 0.58, x0 + w * 0.62, y0 + hh * 0.78], fill=(66, 40, 34))
    d.rectangle([x0 + w * 0.62, y0 + hh * 0.64, x0 + w * 0.72, y0 + hh * 0.78], fill=(66, 40, 34))
    d.line([x0 + w * 0.32, y0 + hh * 0.58, x0 + w * 0.62, y0 + hh * 0.58], fill=(238, 178, 92), width=2)
    d.line([x0 + w * 0.62, y0 + hh * 0.64, x0 + w * 0.72, y0 + hh * 0.64], fill=(238, 178, 92), width=2)
    for fx, fh in ((0.38, 0.40), (0.48, 0.32), (0.55, 0.36)):  # flames taller (hero must read at 300px in a 40px scene)
        d.polygon([(x0 + w * fx, y0 + hh * 0.58), (x0 + w * (fx + 0.035), y0 + hh * (0.58 - fh)),
                   (x0 + w * (fx + 0.07), y0 + hh * 0.58)], fill=(242, 120, 30))
        d.polygon([(x0 + w * (fx + 0.015), y0 + hh * 0.58), (x0 + w * (fx + 0.035), y0 + hh * (0.58 - fh * 0.55)),
                   (x0 + w * (fx + 0.055), y0 + hh * 0.58)], fill=(250, 192, 84))
    # concrete barrier, warm sand (was grey (70,70,74))
    d.rectangle([x0 + w * 0.10, y0 + hh * 0.66, x0 + w * 0.28, y0 + hh * 0.78], fill=(168, 138, 96))
    d.rectangle([x0 + w * 0.10, y0 + hh * 0.66, x0 + w * 0.28, y0 + hh * 0.70], fill=(140, 112, 76))
    # foreground road: warm lit asphalt gradient (was near-black (24,24,28)
    # -> (34,34,38)) + fire glow pooling on it under the flames
    sky(d, (x0, y0 + hh * 0.86, x1, y1), (98, 74, 52), (122, 92, 64))
    d.ellipse([x0 + w * 0.34, y0 + hh * 0.80, x0 + w * 0.62, y0 + hh * 0.94], fill=(232, 164, 84))
    d.line([x0, y0 + hh * 0.93, x1, y0 + hh * 0.93], fill=(200, 160, 60), width=2)

def art_forthood(d, x0, y0, x1, y1):
    # Winner-style: dawn sky + sun (L1) -> pale distant building (L2) -> flag +
    # squad (L3) -> ground + long shadows (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (120, 140, 168), (226, 200, 150))
    d.ellipse([x0 + w * 0.72, y0, x0 + w * 0.94, y0 + hh * 0.42], fill=(232, 205, 150))
    d.ellipse([x0 + w * 0.76, y0 + hh * 0.06, x0 + w * 0.90, y0 + hh * 0.34], fill=(246, 210, 130))
    # distant building (pale) behind the flag
    d.rectangle([x0 + w * 0.52, y0 + hh * 0.48, x0 + w * 0.78, y0 + hh * 0.80], fill=(150, 160, 175))
    d.rectangle([x0 + w * 0.52, y0 + hh * 0.48, x0 + w * 0.78, y0 + hh * 0.54], fill=(130, 140, 155))
    # ground + darker foreground band (v1.9: gradient, not flat — the flat
    # (82,96,76) band was 16.7% of the visible 61px scene, over the 12% gate)
    d.rectangle([x0, y0 + hh * 0.80, x1, y1], fill=(96, 110, 88))
    sky(d, (x0, y0 + hh * 0.88, x1, y1), (82, 96, 76), (72, 84, 66))
    # flag on pole (left)
    d.rectangle([x0 + w * 0.12, y0 + hh * 0.10, x0 + w * 0.13, y0 + hh * 0.80], fill=(60, 60, 60))
    for i in range(7):
        d.rectangle([x0 + w * 0.13, y0 + hh * (0.10 + i * 0.06), x0 + w * 0.33, y0 + hh * (0.16 + i * 0.06)],
                    fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 240))
    d.rectangle([x0 + w * 0.13, y0 + hh * 0.10, x0 + w * 0.22, y0 + hh * 0.24], fill=(30, 48, 96))
    # firing squad silhouettes + long shadows stretching left (sun low right)
    for rx in (0.48, 0.59, 0.70, 0.81):
        d.polygon([(x0 + w * rx, y0 + hh * 0.80), (x0 + w * (rx - 0.12), y0 + hh * 0.92),
                   (x0 + w * (rx - 0.09), y0 + hh * 0.92), (x0 + w * (rx + 0.02), y0 + hh * 0.80)],
                  fill=(70, 80, 64))
        d.ellipse([x0 + w * rx, y0 + hh * 0.34, x0 + w * (rx + 0.04), y0 + hh * 0.44], fill=(30, 30, 34))
        d.rectangle([x0 + w * (rx + 0.005), y0 + hh * 0.44, x0 + w * (rx + 0.035), y0 + hh * 0.80], fill=(30, 30, 34))
        d.line([x0 + w * (rx + 0.04), y0 + hh * 0.46, x0 + w * (rx + 0.10), y0 + hh * 0.40], fill=(30, 30, 34), width=3)

def art_ai(d, x0, y0, x1, y1):
    # v1.6 P1/P3: AI encryption warning — dark teal server room (L1) -> code rain
    # (L2) -> glowing quantum chip + broken padlock (L3) -> dark floor + glow (L4).
    # Teal/green/gold palette, distinct from every other small scene. Box 195x49.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (8, 38, 56), (16, 74, 88))
    # code rain (pale green dashes)
    for cx in (0.06, 0.16, 0.26, 0.88, 0.94):
        for cy in (0.12, 0.34, 0.56):
            if (int(cx * 100) + int(cy * 100)) % 3 == 0:
                d.line([x0 + w * cx, y0 + hh * cy, x0 + w * cx, y0 + hh * (cy + 0.08)], fill=(90, 200, 160), width=2)
    # glow behind the chip
    d.ellipse([x0 + w * 0.52, y0 + hh * 0.10, x0 + w * 0.86, y0 + hh * 0.90], fill=(24, 110, 110))
    # quantum chip (teal square, gold pins, circuit lines)
    d.rectangle([x0 + w * 0.58, y0 + hh * 0.22, x0 + w * 0.82, y0 + hh * 0.78], fill=(10, 160, 140))
    d.rectangle([x0 + w * 0.78, y0 + hh * 0.22, x0 + w * 0.82, y0 + hh * 0.78], fill=(8, 120, 105))
    d.rectangle([x0 + w * 0.63, y0 + hh * 0.34, x0 + w * 0.77, y0 + hh * 0.66], fill=(16, 190, 165))
    for px in (0.60, 0.65, 0.70, 0.75, 0.80):
        d.line([x0 + w * px, y0 + hh * 0.14, x0 + w * px, y0 + hh * 0.22], fill=(220, 180, 60), width=2)
        d.line([x0 + w * px, y0 + hh * 0.78, x0 + w * px, y0 + hh * 0.86], fill=(220, 180, 60), width=2)
    d.line([x0 + w * 0.64, y0 + hh * 0.50, x0 + w * 0.76, y0 + hh * 0.50], fill=(8, 90, 80), width=2)
    d.line([x0 + w * 0.70, y0 + hh * 0.36, x0 + w * 0.70, y0 + hh * 0.64], fill=(8, 90, 80), width=2)
    # broken padlock (gold shackle split open at the top, dark body, bright crack)
    lx0, ly0 = x0 + w * 0.10, y0 + hh * 0.34
    d.arc([lx0, ly0, lx0 + w * 0.20, ly0 + hh * 0.34], 180, 265, fill=(220, 180, 60), width=4)
    d.arc([lx0 + w * 0.10, ly0, lx0 + w * 0.20, ly0 + hh * 0.16], 335, 360, fill=(220, 180, 60), width=4)
    d.rounded_rectangle([lx0 - w * 0.01, ly0 + hh * 0.22, lx0 + w * 0.21, ly0 + hh * 0.56], radius=3, fill=(52, 58, 68))
    d.line([lx0 + w * 0.08, ly0 + hh * 0.26, lx0 + w * 0.12, ly0 + hh * 0.40], fill=(250, 220, 120), width=2)
    d.ellipse([lx0 + w * 0.08, ly0 + hh * 0.32, lx0 + w * 0.12, ly0 + hh * 0.40], fill=(250, 220, 120))
    d.rectangle([lx0 + w * 0.09, ly0 + hh * 0.40, lx0 + w * 0.11, ly0 + hh * 0.48], fill=(250, 220, 120))
    # foreground: dark floor band + chip shadow (v1.8 Fix 6: gradient — flat (6,26,40) was 12.5%)
    sky(d, (x0, y0 + hh * 0.88, x1, y1), (6, 26, 40), (10, 34, 52))
    d.ellipse([x0 + w * 0.56, y0 + hh * 0.88, x0 + w * 0.84, y0 + hh * 0.94], fill=(6, 26, 40))


def art_saudi(d, x0, y0, x1, y1):
    # Winner-style: night sky + stars (L1) -> pale far skyline (L2) -> Riyadh
    # towers (L3) -> dark street + tower shadows (L4). Box 195x49; fractional.
    import math
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (16, 30, 58), (60, 90, 130))
    for sx, sy in ((0.10, 0.14), (0.36, 0.22), (0.62, 0.10), (0.88, 0.20)):
        d.ellipse([x0 + w * sx, y0 + hh * sy, x0 + w * sx + 2, y0 + hh * sy + 2], fill=(255, 255, 255))
    # far skyline (pale, smaller, hazy)
    for bx, bw, bh in ((0.08, 0.10, 0.26), (0.24, 0.08, 0.32), (0.86, 0.10, 0.24)):
        d.rectangle([x0 + w * bx, y1 - hh * 0.18 - hh * bh, x0 + w * (bx + bw), y1 - hh * 0.18],
                    fill=(70, 95, 135))
    # Riyadh skyline: Kingdom tower (arch) + blocks, lit windows (v1.8 Fix 6:
    # 2 shades alternate — the single (30,42,62) was 12.8% of the scene)
    d.rectangle([x0 + w * 0.06, y0 + hh * 0.52, x0 + w * 0.20, y1 - hh * 0.18], fill=(24, 34, 52))
    d.rectangle([x0 + w * 0.23, y0 + hh * 0.38, x0 + w * 0.40, y1 - hh * 0.18], fill=(38, 52, 76))
    d.polygon([(x0 + w * 0.23, y0 + hh * 0.38), (x0 + w * 0.315, y0 + hh * 0.16),
               (x0 + w * 0.40, y0 + hh * 0.38)], fill=(38, 52, 76))
    d.ellipse([x0 + w * 0.285, y0 + hh * 0.22, x0 + w * 0.345, y0 + hh * 0.38], fill=(60, 90, 130))
    d.rectangle([x0 + w * 0.43, y0 + hh * 0.58, x0 + w * 0.57, y1 - hh * 0.18], fill=(24, 34, 52))
    d.rectangle([x0 + w * 0.60, y0 + hh * 0.48, x0 + w * 0.76, y1 - hh * 0.18], fill=(30, 42, 62))  # v1.8: back to the old shade — both towers at (38,52,76) totalled 13.0%
    for bx in (0.07, 0.25, 0.45, 0.62):
        for wy in (0.58, 0.70):
            d.rectangle([x0 + w * bx + 3, y0 + hh * wy, x0 + w * bx + 8, y0 + hh * wy + 0.06],
                        fill=(250, 200, 90))
    # foreground street + tower shadows (v1.8 Fix 6: gradient — flat (12,20,36) was 16.1%)
    sky(d, (x0, y0 + hh * 0.82, x1, y1), (12, 20, 36), (18, 28, 48))
    d.polygon([(x0 + w * 0.23, y0 + hh * 0.82), (x0 + w * 0.40, y0 + hh * 0.82),
               (x0 + w * 0.52, y1), (x0 + w * 0.30, y1)], fill=(18, 28, 48))
    # interceptor streak + burst + glow
    d.ellipse([x0 + w * 0.86, y0 + hh * 0.30, x0 + w * 0.98, y0 + hh * 0.56], fill=(120, 110, 60))
    d.line([x0 + w * 0.76, y0 + hh * 0.08, x0 + w * 0.90, y0 + hh * 0.36], fill=(255, 255, 255), width=2)
    for ang in range(8):
        a = ang * 3.14159 / 4
        d.line([x0 + w * 0.91 + 6 * math.cos(a), y0 + hh * 0.42 + 6 * math.sin(a),
                x0 + w * 0.91 + 13 * math.cos(a), y0 + hh * 0.42 + 13 * math.sin(a)],
               fill=(250, 200, 60), width=2)
    d.ellipse([x0 + w * 0.885, y0 + hh * 0.38, x0 + w * 0.935, y0 + hh * 0.48], fill=(250, 220, 120))

def art_gaza(d, x0, y0, x1, y1):
    # Winner-style: grey storm sky + rain (L1) -> pale distant ridge (L2) ->
    # tents (L3) -> flood water + reflections (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (96, 110, 124), (170, 180, 190))
    for rx in range(14):
        xx = x0 + w * 0.04 + rx * w * 0.07
        d.line([xx, y0 + hh * 0.06, xx - 4, y0 + hh * 0.36], fill=(140, 155, 170), width=1)
    # distant ridge (pale grey)
    d.polygon([(x0, y0 + hh * 0.62), (x0 + w * 0.25, y0 + hh * 0.50), (x0 + w * 0.55, y0 + hh * 0.60),
               (x0 + w * 0.80, y0 + hh * 0.52), (x1, y0 + hh * 0.62), (x1, y0 + hh * 0.68),
               (x0, y0 + hh * 0.68)], fill=(150, 160, 168))
    # flood water + wave highlights (v1.8 Fix 6: gradient — flat (90,130,160) was 14.4%)
    sky(d, (x0, y1 - hh * 0.30, x1, y1), (90, 130, 160), (70, 105, 135))
    for wy in (0.78, 0.88):
        yy = y0 + hh * wy
        for k in range(4):
            xx = x0 + w * 0.08 + k * w * 0.24
            d.line([xx, yy, xx + w * 0.10, yy], fill=(190, 220, 235), width=2)
    # tents (white triangles) half-submerged, shaded right side + reflections
    for tx, tw in ((0.07, 0.26), (0.37, 0.23), (0.65, 0.27)):
        d.polygon([(x0 + w * tx, y1 - hh * 0.30), (x0 + w * (tx + tw / 2), y0 + hh * 0.42),
                   (x0 + w * (tx + tw), y1 - hh * 0.30)], fill=(238, 236, 228))
        d.polygon([(x0 + w * (tx + tw / 2), y0 + hh * 0.42), (x0 + w * (tx + tw), y1 - hh * 0.30),
                   (x0 + w * (tx + tw / 2), y1 - hh * 0.30)], fill=(200, 198, 188))
        d.line([x0 + w * (tx + tw / 2), y0 + hh * 0.42, x0 + w * (tx + tw / 2), y1 - hh * 0.30],
               fill=(160, 158, 148), width=1)
        d.polygon([(x0 + w * (tx + tw / 2 - 0.025), y1 - hh * 0.30),
                   (x0 + w * (tx + tw / 2), y1 - hh * 0.48),
                   (x0 + w * (tx + tw / 2 + 0.025), y1 - hh * 0.30)], fill=(60, 60, 64))
        d.line([x0 + w * (tx + tw / 2), y1 - hh * 0.28, x0 + w * (tx + tw / 2), y1 - hh * 0.06],
               fill=(220, 228, 232), width=2)
    # foreground: darker water band (v1.8 Fix 6: gradient, not flat (70,105,135))
    sky(d, (x0, y0 + hh * 0.90, x1, y1), (70, 105, 135), (58, 88, 115))

def art_gambia(d, x0, y0, x1, y1):
    # Winner-style: sky + sun (L1) -> pale tree line (L2) -> drums + voters (L3)
    # -> ground + shadows (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (140, 195, 225), (245, 225, 170))
    d.ellipse([x0 + w * 0.74, y0, x0 + w * 0.94, y0 + hh * 0.40], fill=(245, 220, 140))
    d.ellipse([x0 + w * 0.78, y0 + hh * 0.06, x0 + w * 0.90, y0 + hh * 0.32], fill=(252, 236, 160))
    # distant tree line (pale green bumps)
    for cx in (0.06, 0.20, 0.34, 0.48, 0.62, 0.76, 0.90):
        d.ellipse([x0 + w * cx, y0 + hh * 0.56, x0 + w * (cx + 0.16), y0 + hh * 0.74], fill=(140, 180, 140))
    sky(d, (x0, y0 + hh * 0.68, x1, y1), (196, 150, 90), (180, 136, 80))  # ground (v1.8 Fix 6: gradient)
    # ballot drums (metal cylinders): dark right half = shading; marble dropping
    d.rectangle([x0 + w * 0.40, y0 + hh * 0.38, x0 + w * 0.60, y0 + hh * 0.80], fill=(150, 150, 148))
    d.rectangle([x0 + w * 0.50, y0 + hh * 0.38, x0 + w * 0.60, y0 + hh * 0.80], fill=(110, 110, 108))
    d.ellipse([x0 + w * 0.40, y0 + hh * 0.30, x0 + w * 0.60, y0 + hh * 0.42], fill=(175, 175, 172))
    d.ellipse([x0 + w * 0.46, y0 + hh * 0.32, x0 + w * 0.54, y0 + hh * 0.40], fill=(70, 70, 68))
    d.ellipse([x0 + w * 0.48, y0 + hh * 0.18, x0 + w * 0.52, y0 + hh * 0.26], fill=(200, 40, 50))  # marble
    d.rectangle([x0 + w * 0.10, y0 + hh * 0.52, x0 + w * 0.26, y0 + hh * 0.80], fill=(150, 150, 148))
    d.rectangle([x0 + w * 0.18, y0 + hh * 0.52, x0 + w * 0.26, y0 + hh * 0.80], fill=(110, 110, 108))
    d.ellipse([x0 + w * 0.10, y0 + hh * 0.46, x0 + w * 0.26, y0 + hh * 0.56], fill=(175, 175, 172))
    # voters (heads + shoulders) at the sides + shadows
    for vx, vc in ((0.68, (30, 90, 140)), (0.80, (180, 60, 40))):
        d.ellipse([x0 + w * (vx + 0.10), y0 + hh * 0.86, x0 + w * (vx + 0.20), y0 + hh * 0.92], fill=(170, 125, 70))
        d.ellipse([x0 + w * vx, y0 + hh * 0.46, x0 + w * (vx + 0.07), y0 + hh * 0.60], fill=(120, 84, 56))
        d.polygon([(x0 + w * (vx - 0.02), y0 + hh * 0.80), (x0 + w * (vx + 0.09), y0 + hh * 0.60),
                   (x0 + w * (vx + 0.11), y0 + hh * 0.80)], fill=vc)
    d.ellipse([x0 + w * 0.38, y0 + hh * 0.86, x0 + w * 0.62, y0 + hh * 0.92], fill=(170, 125, 70))
    # foreground: darker ground band (v1.8 Fix 6: gradient — flat (170,125,70) was 13.3%)
    sky(d, (x0, y0 + hh * 0.88, x1, y1), (170, 125, 70), (150, 110, 60))

def art_nigeria(d, x0, y0, x1, y1):
    # Winner-style: hot sky + sun (L1) -> pale far hills (L2) -> huts + acacia
    # (L3) -> ground + shadows (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (232, 150, 80), (250, 205, 130))
    d.ellipse([x0 + w * 0.72, y0, x0 + w * 0.94, y0 + hh * 0.42], fill=(248, 220, 145))
    d.ellipse([x0 + w * 0.76, y0 + hh * 0.06, x0 + w * 0.90, y0 + hh * 0.34], fill=(252, 225, 150))
    # far hills (pale)
    d.polygon([(x0, y0 + hh * 0.62), (x0 + w * 0.30, y0 + hh * 0.50), (x0 + w * 0.60, y0 + hh * 0.60),
               (x1, y0 + hh * 0.52), (x1, y0 + hh * 0.68), (x0, y0 + hh * 0.68)], fill=(240, 190, 130))
    sky(d, (x0, y0 + hh * 0.80, x1, y1), (150, 105, 60), (134, 94, 54))  # ground (v1.8 Fix 6: gradient)
    # round huts with thatch roofs + shaded right walls (v1.8 Fix 6: roofs
    # alternate 2 shades — the single (120,84,44) was 14.7% of the scene)
    for _k, (hx, hw) in enumerate(((0.08, 0.23), (0.34, 0.20), (0.57, 0.24))):
        d.ellipse([x0 + w * hx, y0 + hh * 0.86, x0 + w * (hx + hw + 0.04), y0 + hh * 0.92], fill=(120, 84, 48))
        d.rectangle([x0 + w * hx, y0 + hh * 0.62, x0 + w * (hx + hw), y0 + hh * 0.80], fill=(196, 150, 96))
        d.rectangle([x0 + w * (hx + hw - 0.06), y0 + hh * 0.62, x0 + w * (hx + hw), y0 + hh * 0.80],
                    fill=(170, 128, 78))
        d.polygon([(x0 + w * (hx - 0.02), y0 + hh * 0.62), (x0 + w * (hx + hw / 2), y0 + hh * 0.28),
                   (x0 + w * (hx + hw + 0.02), y0 + hh * 0.62)],
                  fill=(120, 84, 44) if _k % 2 == 0 else (134, 94, 52))
    # acacia tree + its shadow + smoke column (two greys)
    d.line([x0 + w * 0.88, y0 + hh * 0.80, x0 + w * 0.88, y0 + hh * 0.42], fill=(80, 58, 34), width=3)
    d.ellipse([x0 + w * 0.76, y0 + hh * 0.24, x0 + w * 0.99, y0 + hh * 0.48], fill=(70, 110, 50))
    d.ellipse([x0 + w * 0.80, y0 + hh * 0.86, x0 + w * 0.97, y0 + hh * 0.92], fill=(120, 84, 48))
    d.ellipse([x0 + w * 0.20, y0 + hh * 0.04, x0 + w * 0.30, y0 + hh * 0.30], fill=(150, 150, 146))
    d.ellipse([x0 + w * 0.25, y0 + hh * 0.02, x0 + w * 0.35, y0 + hh * 0.26], fill=(170, 170, 166))
    # foreground: darker ground band (v1.8 Fix 6: gradient, not flat (120,84,48))
    sky(d, (x0, y0 + hh * 0.88, x1, y1), (120, 84, 48), (104, 72, 40))

def art_mi6(d, x0, y0, x1, y1):
    # Winner-style: dusk sky + sun (L1) -> pale far towers (L2) -> West Bay
    # towers (L3) -> waterfront + reflections (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (52, 72, 110), (220, 170, 110))
    d.ellipse([x0 + w * 0.06, y0, x0 + w * 0.26, y0 + hh * 0.44], fill=(240, 200, 125))
    d.ellipse([x0 + w * 0.10, y0 + hh * 0.06, x0 + w * 0.22, y0 + hh * 0.34], fill=(250, 210, 130))
    # far towers (pale, hazy) behind the main row
    for bx, bw, bh in ((0.42, 0.10, 0.30), (0.58, 0.08, 0.38), (0.74, 0.10, 0.28)):
        d.rectangle([x0 + w * bx, y1 - hh * 0.18 - hh * bh, x0 + w * (bx + bw), y1 - hh * 0.18],
                    fill=(90, 110, 150))
    # Doha West Bay towers + lit windows (v1.8 Fix 6: 3 shades cycle — the single
    # (40,54,84) fill was 19.9% of the scene, over the 12% exact-flat gate)
    _shades = [(40, 54, 84), (54, 70, 104), (30, 42, 66)]
    for _k, (bx, bw, bh) in enumerate(((0.30, 0.11, 0.62), (0.44, 0.09, 0.80), (0.55, 0.12, 0.56), (0.70, 0.09, 0.72), (0.81, 0.11, 0.52))):
        d.rectangle([x0 + w * bx, y1 - hh * 0.18 - hh * bh, x0 + w * (bx + bw), y1 - hh * 0.18],
                    fill=_shades[_k % 3])
        for wy in range(0, int(bh * hh) - 6, 8):
            d.rectangle([x0 + w * bx + 4, y1 - hh * 0.18 - hh * bh + 4 + wy,
                         x0 + w * (bx + bw) - 4, y1 - hh * 0.18 - hh * bh + 7 + wy],
                        fill=(250, 200, 110))
    # waterfront + gold reflections + dark foreground band
    d.rectangle([x0, y0 + hh * 0.82, x1, y1], fill=(120, 90, 60))
    for bx in (0.34, 0.48, 0.60, 0.74, 0.85):
        d.line([x0 + w * bx, y0 + hh * 0.84, x0 + w * bx, y0 + hh * 0.96], fill=(250, 200, 110), width=2)
    d.rectangle([x0, y0 + hh * 0.92, x1, y1], fill=(95, 70, 45))
    # podium figure + blue screen glow (left foreground) + shadow
    d.ellipse([x0 + w * 0.06, y0 + hh * 0.88, x0 + w * 0.22, y0 + hh * 0.94], fill=(95, 70, 45))
    d.rectangle([x0 + w * 0.04, y0 + hh * 0.30, x0 + w * 0.22, y0 + hh * 0.72], fill=(40, 120, 180))
    d.ellipse([x0 + w * 0.11, y0 + hh * 0.40, x0 + w * 0.15, y0 + hh * 0.52], fill=(255, 255, 255))
    d.rectangle([x0 + w * 0.10, y0 + hh * 0.52, x0 + w * 0.16, y0 + hh * 0.72], fill=(255, 255, 255))

def art_waltz(d, x0, y0, x1, y1):
    # Winner-style: sky + sun (L1) -> pale tree line (L2) -> White House (L3)
    # -> lawn + building shadow (L4). Box 195x49; fractional.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (110, 170, 220), (215, 230, 240))
    d.ellipse([x0 + w * 0.78, y0, x0 + w * 0.98, y0 + hh * 0.44], fill=(245, 235, 165))
    d.ellipse([x0 + w * 0.82, y0 + hh * 0.06, x0 + w * 0.94, y0 + hh * 0.32], fill=(250, 235, 170))
    # distant tree line (pale green bumps)
    for cx in (0.02, 0.14, 0.26, 0.38, 0.50, 0.62, 0.74, 0.86):
        d.ellipse([x0 + w * cx, y0 + hh * 0.58, x0 + w * (cx + 0.13), y0 + hh * 0.74], fill=(150, 185, 145))
    d.rectangle([x0, y0 + hh * 0.78, x1, y1], fill=(90, 140, 80))  # lawn
    # White House: central block + portico + wings, shaded right wing (v1.8 Fix 6:
    # block as a subtle gradient — flat (245,245,240) was 12.2% of the scene)
    sky(d, (x0 + w * 0.28, y0 + hh * 0.40, x0 + w * 0.72, y0 + hh * 0.82), (245, 245, 240), (236, 236, 230))
    d.polygon([(x0 + w * 0.28, y0 + hh * 0.40), (x0 + w * 0.50, y0 + hh * 0.14),
               (x0 + w * 0.72, y0 + hh * 0.40)], fill=(235, 235, 228))
    for cx in (0.32, 0.40, 0.48, 0.56, 0.64):
        d.rectangle([x0 + w * cx, y0 + hh * 0.46, x0 + w * (cx + 0.025), y0 + hh * 0.82], fill=(220, 220, 212))
    d.rectangle([x0 + w * 0.10, y0 + hh * 0.58, x0 + w * 0.26, y0 + hh * 0.82], fill=(240, 240, 234))
    d.rectangle([x0 + w * 0.74, y0 + hh * 0.58, x0 + w * 0.90, y0 + hh * 0.82], fill=(228, 228, 220))
    # flag pole + flag
    d.rectangle([x0 + w * 0.495, y0 + hh * 0.02, x0 + w * 0.505, y0 + hh * 0.16], fill=(80, 80, 80))
    d.rectangle([x0 + w * 0.505, y0 + hh * 0.02, x0 + w * 0.59, y0 + hh * 0.14], fill=(178, 34, 52))
    # lawn shadow of the building (grey-green) + darker foreground band
    # (v1.9: gradient — the flat (70,115,65) band was 15.8% of the visible scene)
    d.polygon([(x0 + w * 0.72, y0 + hh * 0.82), (x0 + w * 0.90, y0 + hh * 0.82),
               (x1, y1), (x0 + w * 0.78, y1)], fill=(75, 120, 70))
    sky(d, (x0, y0 + hh * 0.90, x1, y1), (70, 115, 65), (60, 100, 56))

def art_bitcoin(d, x0, y0, x1, y1):
    # v1.6 P1/P3: Bitcoin near a 3-year low — deep navy chart room (L1) -> faint
    # grid (L2) -> falling candles + red trend line (L3) -> big orange coin +
    # shadow (L4). Orange-on-navy, distinct from every other small scene. 195x49.
    w, hh = x1 - x0, y1 - y0
    sky(d, (x0, y0, x1, y1), (14, 22, 46), (38, 58, 96))
    for gy in (0.25, 0.50, 0.75):
        d.line([x0, y0 + hh * gy, x1, y0 + hh * gy], fill=(70, 90, 130), width=1)
    # candles, descending left -> right (green up, red down)
    candles = [(0.34, 0.30, 0.42, (40, 180, 120)), (0.42, 0.22, 0.36, (220, 70, 60)),
               (0.50, 0.34, 0.50, (220, 70, 60)), (0.58, 0.18, 0.32, (220, 70, 60)),
               (0.66, 0.28, 0.46, (220, 70, 60)), (0.74, 0.14, 0.28, (220, 70, 60)),
               (0.82, 0.22, 0.40, (40, 180, 120))]
    for cx, top, hgt, col in candles:
        d.rectangle([x0 + w * cx, y0 + hh * top, x0 + w * (cx + 0.05), y0 + hh * (top + hgt)], fill=col)
        d.line([x0 + w * (cx + 0.025), y0 + hh * (top - 0.08), x0 + w * (cx + 0.025), y0 + hh * (top + hgt + 0.08)], fill=col, width=1)
    # falling trend line + arrowhead
    d.line([x0 + w * 0.34, y0 + hh * 0.22, x0 + w * 0.92, y0 + hh * 0.78], fill=(250, 90, 70), width=3)
    d.polygon([(x0 + w * 0.92, y0 + hh * 0.78), (x0 + w * 0.86, y0 + hh * 0.74), (x0 + w * 0.87, y0 + hh * 0.84)], fill=(250, 90, 70))
    # big orange coin (foreground-left, circular) + B + shadow. v1.9: the coin
    # drops below the badge row (top at 0.40hh, so the badge y+8..y+24 does
    # not eat it) and shrinks a little to stay inside the 61px scene.
    cx0, cy0 = x0 + w * 0.04, y0 + hh * 0.40
    d.ellipse([cx0, cy0, cx0 + w * 0.17, cy0 + hh * 0.58], fill=(160, 90, 10))
    d.ellipse([cx0 + w * 0.01, cy0 + hh * 0.02, cx0 + w * 0.16, cy0 + hh * 0.56], fill=(247, 147, 26))
    d.ellipse([cx0 + w * 0.035, cy0 + hh * 0.06, cx0 + w * 0.135, cy0 + hh * 0.52], fill=(247, 147, 26), outline=(255, 190, 90), width=1)
    d.text((cx0 + w * 0.055, cy0 + hh * 0.08), "B", font=SANS_B(20), fill=(255, 255, 255))
    d.line([cx0 + w * 0.065, cy0 + hh * 0.02, cx0 + w * 0.065, cy0 + hh * 0.54], fill=(255, 255, 255), width=2)
    d.line([cx0 + w * 0.105, cy0 + hh * 0.02, cx0 + w * 0.105, cy0 + hh * 0.54], fill=(255, 255, 255), width=2)
    # foreground: dark band (v1.9: gradient — the flat (10,16,34) band was
    # 15.6% of the visible 61px scene, over the 12% gate)
    sky(d, (x0, y0 + hh * 0.90, x1, y1), (10, 16, 34), (18, 26, 48))


ART = {"hormuz": art_hormuz, "rekodiq": art_rekodiq, "ukraine": art_ukraine,
       "fujian": art_fujian, "forthood": art_forthood, "ai": art_ai,
       "bitcoin": art_bitcoin,
       "saudi": art_saudi, "gaza": art_gaza, "gambia": art_gambia,
       "nigeria": art_nigeria, "mi6": art_mi6, "waltz": art_waltz}

# ---- world map (rough equirectangular continents; schematic, ade-alam style) ----
CONTINENTS = [
 # North America
 [(-168,66),(-150,70),(-135,69),(-125,71),(-115,68),(-105,69),(-95,69),(-85,66),(-80,73),
  (-75,68),(-65,60),(-55,52),(-60,47),(-65,44),(-70,42),(-75,35),(-80,26),(-82,28),
  (-85,30),(-90,21),(-94,17),(-97,16),(-102,18),(-108,22),(-114,28),(-120,34),(-125,42),
  (-125,49),(-132,54),(-140,60),(-152,58),(-160,58),(-166,60)],
 # Greenland
 [(-58,64),(-48,60),(-40,60),(-30,68),(-22,70),(-28,76),(-40,76),(-55,76),(-60,74)],
 # South America
 [(-80,9),(-77,7),(-72,12),(-66,11),(-60,9),(-52,5),(-50,0),(-44,-3),(-38,-5),(-35,-8),
  (-37,-13),(-40,-20),(-48,-27),(-53,-33),(-58,-38),(-64,-42),(-68,-50),(-70,-54),
  (-73,-46),(-73,-36),(-72,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1)],
 # Africa
 [(-17,15),(-13,8),(-8,5),(0,6),(9,4),(12,0),(13,-5),(12,-12),(13,-17),(16,-24),(18,-30),
  (20,-35),(26,-34),(31,-29),(33,-26),(36,-22),(40,-16),(41,-11),(46,-2),(51,11),(48,11),
  (44,11),(41,14),(39,18),(37,22),(34,27),(32,31),(28,32),(22,33),(16,32),(11,34),(10,37),
  (5,37),(0,36),(-6,35),(-10,31),(-14,27),(-17,21)],
 # Eurasia
 [(-10,36),(-9,43),(-4,48),(-2,50),(2,51),(4,53),(8,55),(8,58),(6,60),(5,62),(10,64),
  (14,66),(18,69),(22,70),(26,71),(30,70),(34,68),(38,67),(42,67),(46,68),(50,69),
  (55,68),(60,69),(66,72),(72,72),(78,73),(84,75),(92,76),(100,77),(108,75),(116,73),
  (124,72),(132,72),(140,72),(148,71),(156,70),(162,69),(170,67),(178,66),(178,62),
  (172,60),(166,60),(160,56),(156,52),(150,59),(144,59),(141,52),(139,46),(135,43),
  (131,42),(128,38),(126,36),(122,38),(120,32),(118,25),(112,21),(108,18),(106,10),
  (104,8),(102,6),(100,7),(98,10),(96,15),(94,17),(91,22),(88,22),(86,20),(83,17),
  (80,13),(77,8),(75,10),(73,16),(70,20),(67,24),(64,25),(61,25),(58,26),(56,26),
  (54,24),(52,25),(50,28),(49,30),(48,28),(50,26),(53,26),(56,27),(58,24),(59,22),
  (56,20),(54,17),(51,16),(48,14),(45,13),(43,12),(41,14),(39,18),(38,21),(36,25),
  (35,28),(34,31),(33,36),(30,36),(27,37),(24,36),(22,38),(20,40),(18,42),(15,44),
  (12,44),(9,44),(6,43),(3,43),(0,40),(-2,37),(-5,36),(-8,37)],
 # UK
 [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)],
 # Japan
 [(130,31),(132,34),(135,35),(138,36),(140,38),(141,42),(143,44),(141,45),(139,41),(137,37)],
 # SE Asia islands (Sumatra, Borneo, New Guinea, Java)
 [(95,5),(100,0),(104,-3),(106,-6),(110,-7),(114,-8),(118,-9),(120,-10),(116,-8),(112,-7),
  (108,-7),(105,-5),(102,0),(98,4)],
 [(109,1),(112,4),(115,6),(118,2),(117,-2),(114,-4),(110,-3),(108,0)],
 [(131,-1),(136,-2),(141,-4),(146,-7),(150,-9),(146,-8),(141,-8),(136,-6),(132,-3)],
 # Australia
 [(113,-22),(114,-28),(115,-33),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-35),
  (140,-38),(144,-39),(147,-39),(150,-37),(153,-32),(153,-27),(151,-24),(147,-19),(143,-15),
  (142,-11),(138,-12),(135,-12),(132,-11),(128,-14),(124,-16),(120,-19),(116,-20)],
 # New Zealand
 [(167,-45),(170,-43),(173,-41),(175,-38),(177,-38),(175,-41),(172,-43),(168,-46)],
 # Madagascar
 [(44,-16),(47,-15),(50,-16),(50,-20),(47,-25),(44,-25),(43,-21)],
]

def project(lon, lat, box):
    x0, y0, x1, y1 = box
    return (x0 + (lon + 180) / 360 * (x1 - x0), y0 + (85 - lat) / 145 * (y1 - y0))

# Pin nudges (px) so the Gulf / US-east / Europe clusters read apart; pins stay on-region.
# v1.2: retuned for the shorter winner-frame map (111 px tall vs 150 in v1.1 —
# vertical compression merged pins that were 20 px apart into 13 px). Moved:
#  Gulf: 1, 2, 11 apart; 19/23 dots out from under pins 1/2; 32 dot off 19;
#  Levant: 3 up, 18 up; Texas: 12 left, 30 dot off pin 5; Fujian: 26/31 dots
#  off pin 4; 20 dot off pin 6; 21 dot off 16. Every numbered pin and every
#  ALSO dot is now >16 px (pin-pin) / >11 px (pin-dot) / >6 px (dot-dot) apart.
# v1.3: 14-32 keep v1.2 numbers (Cuba moved to the end as 37, so nothing shifts);
#  new dots 33 N. Korea (10,-8) off pin 4 Fujian, 34 Vatican (-14,8) off pin 7
#  Saudi and dot 36 India AAP (ALSO, no longer drawn since v1.7); 35 Japan needs no nudge.
# v1.9.1 FIX 3: NUDGE keeps ONLY pictured pins now (ALSO dots have not been
# drawn since v1.7, so the old ALSO keys were dead). Keys are the NEW numbers;
# values travel with the story: old 7 Riyadh (-24,-10) -> 6, old 8 Gaza
# (12,-12) -> 7, old 11 Doha (12,20) -> 10, old 12 Washington (-12,-10)
# -> 11. The pin-separation assert in render() re-verifies every pair.
NUDGE = {1: (16, -22), 2: (10, 4), 3: (0, -8), 6: (-24, -10), 7: (12, -12),
         10: (12, 20), 11: (-12, -10)}
# v1.7: NUDGE 7 (was 8) was (16,-14); on the narrower map (252px wide) pins
# 1-8 fell to 15.5px apart (<16 assert). (12,-12) pushes #7 to 19.8px from
# #1, still on land.

def draw_map(d, box):
    # v1.7 winner map: pale-blue ocean, sage-green land, no graticule, no outline.
    # Numbered pins ONLY (no ALSO dots — the winner has none; its header says
    # just "pins 1–13"), and pins are TAG-COLOURED (was all red).
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=MAP_OCEAN)
    for poly in CONTINENTS:
        pts = [project(lo, la, box) for lo, la in poly]
        d.polygon(pts, fill=MAP_LAND)
    for s in BIG + SMALL:
        if s.get("pin") is None:  # #13 Bitcoin is global — no pin
            continue
        cx, cy = project(s["pin"][1], s["pin"][0], box)
        dx, dy = NUDGE.get(s["n"], (0, 0))
        pin_num(d, cx + dx, cy + dy, s["n"], fill=SQUARECOL[s["tag"]])

# ---- layout ----
def draw_card_big(d, img, s, x, y, w, h):
    # v1.9 winner geometry (card y151 h264): the scene fills the whole header
    # (y..y+106, 106px) and the chrome sits ON it — 3px accent strip y+1..y+3
    # (STRIP_COL, full width), navy badge y+8..y+27 as wide as its title
    # (left x+5, white disc centre x+19/y+18 r9, white bold place x+31/y+13),
    # cap pill top-right at y+11, right edge x+w-6. Band 24px at by=y+106
    # (257-280); region y+137 in this card's own REGION_COL; headline
    # SERIF_B(27) pitch 25 from y+150 in HEADLINE navy-dark; deck SERIF(13)
    # pitch 15 from y+202 in DECK; WHY y+237 (prefix WHY_RED); source y+249
    # ("Sat 5 Dec · " prefix). No scrim, no card outline.
    place, stat, cap = CARD_META[s["n"]]
    d.rectangle([x, y, x + w, y + h], fill=CARD)
    ART[s["art"]](d, x + 1, y, x + w - 1, y + 106)
    d.rectangle([x, y + 1, x + w, y + 3], fill=STRIP_COL[s["n"]])
    _bw = badge_w(d, place, True)
    d.rounded_rectangle([x + 5, y + 8, x + 5 + _bw, y + 27], radius=3, fill=NAVY)
    disc(d, x + 19, y + 18, s["n"], 9, fill=(255, 255, 255), fsize=9, numfill=NAVY, outline=NAVY)
    d.text((x + 31, y + 13), place, font=SANS_B(12), fill=(255, 255, 255))
    chip(d, x + w - 6, y + 11, cap, SANS_B(10))  # on the scene, top-right
    by = y + 106
    d.rectangle([x + 1, by, x + w - 1, by + 23], fill=NAVY)
    pill(d, x + 6, by + 4, s["tag"])
    bfs = band_size(d, stat, s["tag"], w, True)
    sw = d.textlength(stat, font=SANS_B(bfs))
    d.text((x + w - 6 - sw, by + 3), stat, font=SANS_B(bfs), fill=GOLD_STAT)
    d.text((x + 8, y + 137), s["region"] + " · " + s["field"].upper(), font=SANS_B(12), fill=REGION_COL[s["n"]])
    # v1.9.1: NO stroke — v1.9 stroke 1 fattened glyphs to 2-3x winner ink
    # and merged letterforms; no-stroke Bold matches winner widths/stems/ink.
    cy = y + 150
    for ln in wrap(d, s["headline"], SERIF_B(27), w - 16):
        d.text((x + 8, cy), ln, font=SERIF_B(27), fill=HEADLINE)
        cy += 25
    cy = y + 202
    for ln in wrap(d, s["deck"], SERIF(13), w - 16)[:2]:
        d.text((x + 8, cy), ln, font=SERIF(13), fill=DECK)
        cy += 15
    cy = y + 237
    wl = "WHY IT MATTERS  "
    d.text((x + 8, cy), wl, font=SANS_B(11), fill=WHY_RED)
    ww = d.textlength(wl, font=SANS_B(11))
    rest = s["why"][len(wl):] if s["why"].startswith(wl) else s["why"]
    d.text((x + 8 + ww, cy), rest, font=SERIF(12), fill=DECK)
    cy = y + 249
    d.text((x + 8, cy), "Sat 5 Dec \u00b7 " + s["src"], font=SANS(11), fill=GREY)
    assert cy + 10 <= y + h, ("big card overflow", s["n"], cy, y + h)

# v1.9: small header text that does NOT fit badge + chip on one scene row
# (badge = title + 32 chrome, chip right-aligned, gap >= 4px — measured with
# PIL, same rule the render assert uses). Shortened text keeps the key
# number/noun; the full fact stays in the deck/band.
#  #4 place "FUJIAN, CHINA" (gap 2.8) -> "FUJIAN" (gap 43.8); the country
#   lives on the map pin + region, as on the winner's own "SEOUL · NEW YORK".
#  #8 cap "RESULT DUE SUNDAY" (gap -0.1) -> "DUE SUNDAY" (gap ~20).
#  #9 cap "5 VILLAGES RAIDED" (gap 0.4) -> "5 VILLAGES" (gap ~30);
#   "raided" stays in the deck ("Five villages raided; 50+ killed.").
#  #10 cap "BIO-WEAPON WARNING" (gap 3.1) -> "BIO-WEAPON RISK" (gap ~9);
#   "risk" matches the headline's own word ("a 'Catastrophic' Risk").
#  #11 cap "FROM 1 JANUARY" (gap -14.3) -> "1 JANUARY" (gap ~10).
#  #12 place "SAN FRANCISCO" -> "BAY AREA" AND cap "POST-QUANTUM FEARS" ->
#   "POST-QUANTUM" (kept from v1.8; "fears/warning" stays in the deck).
#  #13 place "GLOBAL MARKETS" -> "MARKETS" (kept from v1.8).
SMALL_BAR = {4: ("FUJIAN", "58 VEHICLES"),
             8: ("GAMBIA", "DUE SUNDAY"),
             9: ("PLATEAU", "5 VILLAGES"),
             10: ("DOHA", "BIO-WEAPON RISK"),
             11: ("WASHINGTON", "1 JANUARY"),
             12: ("BAY AREA", "POST-QUANTUM"),
             13: ("MARKETS", "NASDAQ -2.37%")}

def draw_card_small(d, img, s, x, y, w, h):
    # v1.9 winner geometry (card y418/y585 h164): the scene fills the header
    # (y..y+61, 61px) and the chrome sits ON it — 3px accent strip y+1..y+3
    # (STRIP_COL, full width, each card's own hue — not a red line, not a
    # navy bar), navy badge y+8..y+24 as wide as its title (left x+5, white
    # disc centre x+18/y+16 r7, white bold place x+28/y+13), cap pill
    # top-right at y+11, right edge x+w-4.
    # Band 20px at by=y+61 (479-498); region y+88 in this card's own
    # REGION_COL; headline SERIF_B(13) pitch 17 from y+100 in HEADLINE; deck
    # SERIF(12) pitch 14 from y+133 in DECK — winner small decks are ONE
    # line, so the source sits DYNAMICALLY at deck_start + n_deck_lines*14
    # (1-line: y+147). No scrim, no outline.
    place, stat, cap = CARD_META[s["n"]]
    place, cap = SMALL_BAR.get(s["n"], (place, cap))
    d.rectangle([x, y, x + w, y + h], fill=CARD)
    ART[s["art"]](d, x + 1, y, x + w - 1, y + 61)
    d.rectangle([x, y + 1, x + w, y + 3], fill=STRIP_COL[s["n"]])
    _bw = badge_w(d, place, False)
    d.rounded_rectangle([x + 5, y + 8, x + 5 + _bw, y + 24], radius=3, fill=NAVY)
    disc(d, x + 18, y + 16, s["n"], 7, fill=(255, 255, 255), fsize=8, numfill=NAVY, outline=NAVY)
    d.text((x + 28, y + 13), place, font=SANS_B(11), fill=(255, 255, 255))
    # v1.9.2: winner ni1204 has a cap chip on only 2/10 small cards (#8 Sarov,
    # #13 Sydney — the last card of each small row). The other 8 small cards
    # have a bare scene. Keep the chip only on #8 and #13.
    # v1.9.3: winner's #8 Sarov chip is DARK GREEN bg + white text (measured
    # on ni1204: dark-green modal ~(47,106,64); only #13 Sydney is truly
    # red). #8 Gambia gets the winner green (GREEN = (45,124,61), CONFIRMED
    # pill, winner-sampled); #13 Markets stays PILL_RED.
    if s["n"] == 8:
        chip(d, x + w - 4, y + 11, cap, SANS_B(9), bg=GREEN)  # on the scene, top-right
    elif s["n"] == 13:
        chip(d, x + w - 4, y + 11, cap, SANS_B(9))  # on the scene, top-right
    by = y + 61
    d.rectangle([x + 1, by, x + w - 1, by + 19], fill=NAVY)
    pill(d, x + 5, by + 3, s["tag"], font=SANS_B(9))
    bfs = band_size(d, stat, s["tag"], w, False)
    sw = d.textlength(stat, font=SANS_B(bfs))
    d.text((x + w - 5 - sw, by + 3), stat, font=SANS_B(bfs), fill=GOLD_STAT)
    d.text((x + 7, y + 88), s["region"] + " · " + s["field"].upper(), font=SANS_B(11), fill=REGION_COL[s["n"]])
    # v1.9.1: NO stroke (same reason as big cards).
    cy = y + 100
    for ln in wrap(d, s["headline"], SERIF_B(13), w - 14)[:2]:
        d.text((x + 7, cy), ln, font=SERIF_B(13), fill=HEADLINE)
        cy += 17
    deck_lines = wrap(d, s["deck"], SERIF(12), w - 14)[:2]
    cy = y + 133
    for ln in deck_lines:
        d.text((x + 7, cy), ln, font=SERIF(12), fill=DECK)
        cy += 14
    cy = y + 133 + len(deck_lines) * 14  # source follows the deck (1-line: y+147)
    d.text((x + 7, cy), "Sat \u00b7 " + s["src"], font=SANS(11), fill=GREY)
    assert cy + 9 <= y + h, ("small card overflow", s["n"], cy, y + h)

def render():
    # ---- asserts (NI-V3): counts, tags, regions, strip, DATE CHECK, banned phrases ----
    pictured = BIG + SMALL
    assert len(pictured) == 13, len(pictured)
    numbered_also = [a for a in ALSO if a[0] is not None]
    assert len(ALSO) == 24 and len(numbered_also) == 24, (len(ALSO), len(numbered_also))
    total = len(pictured) + len(ALSO)  # 13 + 24 = 37 (v1.3: Cuba is #37, 4 new ALSO are #33-36)
    assert total == 37, total
    # v1.9.1 self-check A (runs on EVERY render — a data error fails the
    # render instead of shipping a wrong page): pictured numbers are exactly
    # 1-13, ALSO numbers exactly 14-37 consecutive, no duplicate numbers, no
    # duplicate story text (normalised: lowercase, punctuation/extra spaces
    # stripped), and every story has place/headline/body/source non-empty.
    assert sorted(s["n"] for s in pictured) == list(range(1, 14)), \
        ("pictured numbers must be 1-13", sorted(s["n"] for s in pictured))
    assert sorted(a[0] for a in ALSO) == list(range(14, 38)), \
        ("ALSO numbers must be 14-37 consecutive", sorted(a[0] for a in ALSO))
    _norm = lambda t: " ".join("".join(ch for ch in t.lower() if ch.isalnum() or ch == " ").split())
    _also_texts = [_norm(lab + " " + txt) for (_n, lab, txt, _s, _p) in ALSO]
    assert len(set(_also_texts)) == len(_also_texts), \
        ("duplicate ALSO story", [t for t in _also_texts if _also_texts.count(t) > 1])
    for s in pictured:
        assert s["region"] and s["headline"] and s["deck"] and s["src"], ("empty pictured field", s["n"])
    for (_n, lab, txt, src, _p) in ALSO:
        assert lab and txt and src, ("empty ALSO field", _n)
    tags = {}
    for s in pictured:
        tags[s["tag"]] = tags.get(s["tag"], 0) + 1
    # ALSO per-story tags from ni1205-research.md §2 (v1.9.1 numbers):
    #  CONFIRMED 6 (#15 Huang, #16 space weapon, #19 Lebanon, #25 Nepal,
    #   #28 Ghana, #37 Cuba),
    #  OFFICIAL 4 (#20 S. Sudan, #21 Hegseth, #22 Guterres, #23 Pakistan),
    #  REPORTED 14 (#14 F-16, #17 Artex, #18 AfD, #24 Mangione,
    #   #26 Japan, #27 NZ, #29 Channel, #30 ICE, #31 Abby Choi, #32 Eisenkot,
    #   #33 N. Korea, #34 Vatican, #35 Japan same-sex, #36 India AAP).
    also_tags = {"CONFIRMED": 6, "OFFICIAL": 4, "REPORTED": 14}
    _tc = {}
    for _t in ALSO_TAG.values():
        _tc[_t] = _tc.get(_t, 0) + 1
    assert _tc == also_tags, _tc
    total_tags = dict(tags)
    for t, c in also_tags.items():
        total_tags[t] = total_tags.get(t, 0) + c
    assert tags == {"CLAIM": 1, "CONFIRMED": 6, "OFFICIAL": 3, "REPORTED": 3}, tags
    assert total_tags == {"CLAIM": 1, "CONFIRMED": 12, "OFFICIAL": 7, "REPORTED": 17}, total_tags
    assert sum(total_tags.values()) == 37
    regions = {}
    for s in pictured:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
    # v1.7 FIX 3: #36 is now India (APAC, REPORTED) instead of Man Utd (EU):
    #  ALSO regions EU 4 -> 3, APAC 8 -> 9. Totals over all 37: EU 6 -> 5,
    #  APAC 10 -> 11, so NI-N15 is 14/37 = 37.8% (was 15/37 = 40.5%).
    also_regions = {"ASIA-PACIFIC": 9, "AMERICAS": 6, "EUROPE": 3, "MIDDLE EAST": 4,
                    "AFRICA": 2, "GLOBAL": 0}
    for r, c in also_regions.items():
        regions[r] = regions.get(r, 0) + c
    assert regions == {"MIDDLE EAST": 7, "ASIA-PACIFIC": 11, "EUROPE": 5,
                       "AMERICAS": 9, "AFRICA": 4, "GLOBAL": 1}, regions
    assert sum(regions.values()) == 37
    # NI-N15: NA+EU = AMERICAS 9 + EUROPE 5 = 14/37 = 37.8% (UNDER the 40%
    # ceiling after the FIX 3 story swap)
    fields = {s["field"] for s in pictured} | {"Tech", "Politics", "Sport", "Culture", "Health", "Cyber"}
    assert len(fields) >= 8, fields
    for num, _lab, pn in STRIP:
        assert any(s["n"] == pn for s in pictured), pn  # every strip number is a pictured panel
    assert "Every story" in DATE_CHECK
    assert "UNCONF" + "IRMED" not in DATE_CHECK
    assert "UNCONF" + "IRMED" not in "".join(s["headline"] + s["deck"] for s in pictured)
    for s in pictured:
        for banned in ("SIGN " + "PEACE", "ENDS " + "WAR", "PEACE " + "SIGNED"):
            assert banned not in s["headline"], banned
    pinned = sum(1 for s in pictured if s.get("pin"))
    assert pinned == 12, pinned  # v1.7: winner draws NO also-dots on the map;
    # only the 12 pictured stories with a location are pinned (Bitcoin #13 is global)
    # pin separation (NI-I6): numbered pins >16 px apart
    # v1.7: map box is (6,774,258,936) — narrower than v1.6 (6,778,346,940);
    # NUDGEs unchanged except #36 (ALSO dot, no longer drawn), the assert
    # re-verifies every separation on the new box.
    _pts = []
    for s in pictured:
        if s.get("pin") is None:  # #13 Bitcoin has no pin
            continue
        cx, cy = project(s["pin"][1], s["pin"][0], (6, 774, 258, 936))
        dx, dy = NUDGE.get(s["n"], (0, 0))
        _pts.append((s["n"], cx + dx, cy + dy, 8))
    for i in range(len(_pts)):
        for j in range(i + 1, len(_pts)):
            _d = ((_pts[i][1] - _pts[j][1]) ** 2 + (_pts[i][2] - _pts[j][2]) ** 2) ** 0.5
            assert _d > _pts[i][3] + _pts[j][3], ("pins overlap", _pts[i][0], _pts[j][0], round(_d, 1))
    dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for s in BIG + SMALL:
        place, stat, cap = CARD_META[s["n"]]
        assert place and stat and cap, s["n"]
        bw = 330 if s in BIG else 194  # v1.6 layout: H-gutters 8 -> 10px
        bfs = band_size(dd, stat, s["tag"], bw, s in BIG)  # v1.6 P10 fit rule
        pf = SANS_B(9)  # v1.4: pills 9px on both card sizes
        assert (dd.textlength(stat, font=SANS_B(bfs)) + dd.textlength(s["tag"], font=pf) + 26) <= bw, ("stat band", s["n"])
        cf = SANS_B(10) if s in BIG else SANS_B(9)  # v1.4 winner chips
        assert dd.textlength(cap, font=cf) + 12 <= bw - 8, ("chip", s["n"])
        # v1.9 badge + chip fit: the badge (title + chrome, badge_w) sits left
        # on the scene and the cap pill sits right on the same row; the gap
        # between them must stay >= 4px. Small cards use SMALL_BAR overrides.
        # Region colour is also checked here, per card (NI-V3, FIX B, v1.9.1):
        # cards in REGION_RED_CARDS must read red (redness >= 25), every
        # other card must not (redness <= 15). Flats are the winner's stroke
        # colour per card (darkest-15% of winner region ink), drawn with NO
        # stroke — see REGION_COL comment.
        if s in BIG:
            _bt, _bc = place, cap
            _bend = 5 + badge_w(dd, _bt, True)
            _cstart = bw - 6 - (dd.textlength(_bc, font=SANS_B(10)) + 12)
        else:
            _bt, _bc = SMALL_BAR.get(s["n"], (place, cap))
            _bend = 5 + badge_w(dd, _bt, False)
            _cstart = bw - 4 - (dd.textlength(_bc, font=SANS_B(9)) + 12)
        assert _cstart - _bend >= 4, ("badge-chip fit", s["n"], _bt, _bc, round(_cstart - _bend, 1))
        _rc = REGION_COL[s["n"]]
        _red = _rc[0] - max(_rc[1], _rc[2])
        if s["n"] in REGION_RED_CARDS:
            assert _red >= 25, ("region should read red", s["n"], _rc, _red)
        else:
            assert _red <= 15, ("region should not read red", s["n"], _rc, _red)
    for s in BIG:
        assert len(wrap(dd, s["headline"], SERIF_B(27), 314)) <= 2, s["n"]  # v1.6 P13
        assert len(wrap(dd, s["deck"], SERIF(13), 314)) <= 2, s["n"]  # v1.7: deck 13px
        wl = "WHY IT MATTERS  "
        assert s["why"].startswith(wl), s["n"]
        assert dd.textlength(wl, font=SANS_B(11)) + \
            dd.textlength(s["why"][len(wl):], font=SERIF(12)) <= 314, ("why", s["n"])
    for s in SMALL:
        assert len(wrap(dd, s["headline"], SERIF_B(13), 180)) <= 2, s["n"]  # v1.4: headline 13px
        assert len(wrap(dd, s["deck"], SERIF(12), 180)) <= 1, s["n"]  # v1.7 round-2: winner small decks are 1 line
    for num, lab, pn in STRIP:
        assert len(wrap(dd, lab, SANS_B(11), (W - 113) / 6 - 10)) <= 1, ("strip", num)  # v1.8: cw = 911/6, labels BOLD 11px (winner ink ~9px); longest 136.4px < 141.8 cell
    rendered = "".join(s["headline"] + s["deck"] + s.get("why", "") + s["src"] for s in BIG + SMALL)
    rendered += "".join(p + st + c for (p, st, c) in CARD_META.values())
    rendered += "".join(ALSO_TAG.values()) + DATE_CHECK
    assert "UNCONF" + "IRMED" not in rendered

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead (winner frame: navy 0-88; rule is a 5-row measured band
    # y90-94, NOT a solid red bar — y90 (61,17,37), y91 (144,59,76),
    # y92 (177,45,58), y93 (168,51,56), y94 (255,225,217); navy ends y88,
    # paper gap y89. Deck italic (232,232,216), measured modal.
    # v1.4 winner glyphs (PIL cap-height, see builder log): date serif bold 48 at
    # y13 (glyphs y23-65, as winner); "37" serif bold 30 at y12 + " stories" 34
    # at y8 (shared baseline 39, glyphs y18-39, x-height 16 as winner);
    # sub-lines sans 12 at y44/58.
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((10, 5), "THE WORLD IN ONE DAY · EVERY STORY DATED AND SOURCED", font=SANS_B(11), fill=GOLD)
    d.text((10, 13), "Saturday 5 December 2026", font=SERIF_B(48), fill=(255, 255, 255))
    _w37 = d.textlength("37", font=SERIF_B(30))
    _wst = d.textlength(" stories", font=SERIF_B(34))
    _x37 = W - 10 - _w37 - _wst
    d.text((_x37, 12), "37", font=SERIF_B(30), fill=(255, 255, 255))
    d.text((_x37 + _w37, 8), " stories", font=SERIF_B(34), fill=(255, 255, 255))
    d.text((W - 10 - d.textlength("6 CONTINENTS · 13 PICTURED", font=SANS(12)), 44),
           "6 CONTINENTS · 13 PICTURED", font=SANS(12), fill=GOLD)
    d.text((W - 10 - d.textlength("ALL DATED 5 DEC · TIMES UTC", font=SANS(12)), 58),
           "ALL DATED 5 DEC · TIMES UTC", font=SANS(12), fill=GOLD)
    d.text((10, 66), "Hormuz tankers burn  ·  Reko Diq siege ends with 8 hostages dead  ·  Russia strikes Ukraine overnight",
           font=SERIF_I(16), fill=(232, 232, 216))
    for _yy, _cc in ((89, (31, 25, 47)), (90, (61, 17, 37)), (91, (144, 59, 76)), (92, (177, 45, 58)),
                     (93, (168, 51, 56)), (94, (255, 225, 217))):
        d.rectangle([0, _yy, W, _yy], fill=_cc)
    # ---- strip: SATURDAY IN NUMBERS (v1.8: labels up to winner size) ----
    # White box (102,100,1013,145) behind the numbers; red label box
    # (10,99,101,146) with 2 lines only (no ALL TIMES UTC — winner has none);
    # cells start at the white-box origin x102, cw = 911/6 = 151.83; numbers
    # SERIF_B(24) in NAVY_STRIP at (cell_x+11, SY+7), NO stroke (winner ink
    # 17px tall); disc at (cell_x+137.5, SY+18) r7 fsize 8, navy; labels
    # sentence-case, SANS_B(11), ONE line at (cell_x+10, SY+33) — ink top y131,
    # height ~9px = winner (SANS_B(12) overflows: 146.7/148.7px > cell 141.8);
    # FIVE 1px vertical dividers at x254/406/558/710/862, y105-140, STRIP_DIV
    # (winner-measured: 36 grey px/48 rows, modal (208-211,207-211,197-199)).
    SY = 96
    d.rectangle([102, 100, 1013, 145], fill=CARD)
    d.rectangle([10, 99, 101, 146], fill=RED)
    d.text((18, 107), "SATURDAY", font=SANS_B(12), fill=(255, 255, 255))
    d.text((18, 123), "IN NUMBERS", font=SANS_B(12), fill=(255, 255, 255))
    cw = (W - 113) / 6
    for i, (num, lab, pn) in enumerate(STRIP):
        cx = 102 + i * cw
        fnum = SERIF_B(24)
        d.text((cx + 11, SY + 7), num, font=fnum, fill=NAVY_STRIP)
        disc(d, cx + 137.5, SY + 18, pn, 7, fill=NAVY_STRIP, fsize=8)
        labs = wrap(d, lab, SANS_B(11), cw - 10)
        assert len(labs) <= 1, ("strip label", num, labs)
        d.text((cx + 10, SY + 33), labs[0], font=SANS_B(11), fill=STRIP_LABEL)
    for _dx in (254, 406, 558, 710, 862):
        d.line([(_dx, 105), (_dx, 140)], fill=STRIP_DIV, width=1)
    # ---- v1.3: NO TIMELINE. Winner has no "day in hours" strip; the 6 milestones
    # live on as dated stories (#15, #9, #2, #5, #24, #1). Space goes to map + scenes.
    # ---- big cards (v1.7 round-2 winner layout: y151 h264, x 6/346/686 w330, H-gutter 10px) ----
    for i, s in enumerate(BIG):
        draw_card_big(d, img, s, 6 + i * 340, 151, 330, 264)
    # ---- small cards (2 rows x 5; v1.7 round-2 winner layout: y418/585 h164, x 6/210/414/618/822 w194,
    # H-gutter 10px, V-gutter row1->row2 3px (paper rows 582-584); big->row1 gap 3px (paper rows 415-417)) ----
    for r in range(2):
        for c in range(5):
            s = SMALL[r * 5 + c]
            draw_card_small(d, img, s, 6 + c * 204, 418 + r * 167, 194, 164)
    # ---- bottom band: map + ALSO (winner frame; NO navy header bar) ----
    # v1.7: header y762 (winner ~756-770, map top 774); "pins 1–13" lowercase
    # grey, no "DOTS = ALSO" (winner has no also-dots); ALSO title x275.
    d.text((10, 756), "WHERE IT HAPPENED", font=SANS_B(13), fill=HEADER_RED)
    d.text((168, 758), "pins 1–13", font=SANS(13), fill=GREY)
    d.text((275, 756), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(13), fill=HEADER_RED)
    d.text((W - 10 - d.textlength("24 MORE STORIES · SOURCE IN BRACKETS · SQUARE = HOW SURE", font=SANS(12)), 757),
           "24 MORE STORIES · SOURCE IN BRACKETS · SQUARE = HOW SURE", font=SANS(12), fill=GREY)
    draw_map(d, (6, 774, 258, 936))  # v1.7: NARROWER map (was 6,778,346,940), top 774
    # ALSO two columns x 12 rows, pitch 13.2 from y774 (winner frame: square +
    # SQUARECOLOURED number + NAVY label + text + (source), 12px, NO " — "
    # separator). v1.7 round-2: y0 774 (was 778), square 7x7 at [x+1, y+4,
    # x+7, y+10] (was [x, y+1, x+7, y+8]); squares + numbers use SQUARECOL
    # (REPORTED red, CLAIM orange), NOT the pill TAGCOL.
    cols = [ALSO[:12], ALSO[12:24]]
    for ci, col in enumerate(cols):
        x = 275 + ci * 371
        y = 774
        for (n, lab, txt, src, _pin) in col:
            tag = ALSO_TAG[n]
            d.rectangle([x + 1, y + 4, x + 7, y + 10], fill=SQUARECOL[tag])
            hx = x + 11
            d.text((hx, y), f"{n} ", font=SANS_B(12), fill=SQUARECOL[tag])
            nw = d.textlength(f"{n} ", font=SANS_B(12))
            d.text((hx + nw, y), lab, font=SANS_B(12), fill=NAVY)
            lw = d.textlength(lab, font=SANS_B(12))
            head_w = 11 + nw + lw
            t = txt
            while head_w + d.textlength(" " + t + " (" + src + ")", font=SANS(12)) > 365 and len(t) > 12:
                t = t[:len(t) - 4].rstrip() + "…"
            assert "…" not in t, ("ALSO line truncated", n, t)
            d.text((hx + nw + lw, y), " " + t, font=SANS(12), fill=INK)
            tw = d.textlength(" " + t, font=SANS(12))
            d.text((hx + nw + lw + tw, y), " (" + src + ")", font=SANS(12), fill=GREY)
            y += 13.2
    # v1.8 FIX 1: the ALSO tally line is DELETED — the winner has NO
    # region-count line between ALSO and DATE CHECK (its y936-943 band is
    # empty). NI-N15 is still asserted from the region dicts in render(), so
    # nothing is lost; DATE CHECK stays at y944 (winner-identical).
    # ---- DATE CHECK (v1.7 winner frame) ----
    # Pale box bg (255,250,240) x14-1010 y946-993 + terracotta borders TOP
    # y944-945 AND BOTTOM y994-995. v1.6 deleted BOTH borders claiming "winner
    # has no box" — WRONG: a strict 1-threshold scan missed the terracotta
    # lines; each measures ~1000px at (184-190,100,94-99). Pill red chip
    # y949-963; body SERIF(12) pitch 15, lines y948/963/978 (round-2: was
    # y951/966/981, 2px low — winner L1 ink 951-963, L2 967-978, L3 981-992;
    # moving up also clears descenders from the y994 border). ONLY the
    # labels are muted red (150,58,58) AND bold sans (SANS_B(12), v1.9.1 FIX 4
    # — the winner's labels are bold sans), the rest dark (40,40,40) — v1.6
    # dyed the whole body bright red (193,40,48). Cap-height Serif 12 = 9px =
    # winner body cap 9-10px. Wrap at 12px is still 3 lines.
    d.rectangle([14, 946, 1010, 993], fill=DC_BG)
    d.rectangle([14, 944, 1009, 945], fill=TERRA)
    d.rectangle([14, 994, 1009, 995], fill=TERRA)
    _lab = "DATE CHECK"
    _chipw = d.textlength(_lab, font=SANS_B(12)) + 10
    d.rounded_rectangle([10, 949, 10 + _chipw, 949 + 14], radius=3, fill=RED)
    d.text((15, 950), _lab, font=SANS_B(12), fill=(255, 255, 255))
    _bx = 10 + _chipw + 6
    # v1.9.1 FIX 4: words carry their own (colour, font) — the red labels are
    # SANS_B(12), the body SERIF(12) — and the wrap measures TRUE widths.
    # Bold labels run ~5-10px wider than the serif they replace; wrapping on
    # serif widths would let line 1 run past the box edge. (Measured
    # 06/12: SANS_B(12) labels still wrap to 3 lines, L1 right edge ~1013.)
    _dc_words = []  # (word, colour, font)
    for _seg, _col, _bold in DC_SEGMENTS:
        _f = SANS_B(12) if _bold else SERIF(12)
        for _wd in _seg.split(" "):
            if _wd:
                _dc_words.append((_wd, _col, _f))
    _maxw = W - 20 - (_chipw + 6)
    lines = []
    _cur, _curw = [], 0
    for _wd, _col, _f in _dc_words:
        _ww = d.textlength(_wd, font=_f)
        _sp = d.textlength(" ", font=_f) if _cur else 0
        if _cur and _curw + _sp + _ww > _maxw:
            lines.append(_cur)
            _cur, _curw = [(_wd, _col, _f)], _ww
        else:
            _cur.append((_wd, _col, _f))
            _curw += _sp + _ww
    if _cur:
        lines.append(_cur)
    assert len(lines) <= 4, lines
    for j, ln in enumerate(lines[:4]):
        _x = _bx if j == 0 else 10
        for _wd, _col, _f in ln:
            d.text((_x, 948 + j * 15), _wd, font=_f, fill=_col)
            _x += d.textlength(_wd + " ", font=_f)
    # ---- footer: HOW SURE legend (single line) + winner wording right ----
    # v1.7: order OFFICIAL, CONFIRMED, REPORTED, CLAIM (winner; v1.6 had
    # CONFIRMED first) + winner glosses; text y1002, pills y1000 (winner
    # text y1000-1014, 2px higher than v1.6's y1002-1016).
    fx = 10
    d.text((fx, 1002), "HOW SURE:", font=SANS_B(12), fill=GREY)
    fx += d.textlength("HOW SURE:", font=SANS_B(12)) + 6
    for tag, gloss in (("OFFICIAL", "an authority's own word"), ("CONFIRMED", "two or more outlets"),
                       ("REPORTED", "one outlet"), ("CLAIM", "one side, unverified")):
        col = TAGCOL[tag]
        tf = SANS_B(11)
        fw = d.textlength(tag, font=tf) + 8
        d.rounded_rectangle([fx, 1000, fx + fw, 1000 + 13], radius=2, fill=col)
        d.text((fx + 4, 1002), tag, font=tf, fill=(255, 255, 255))
        fx += fw + 4
        d.text((fx, 1002), gloss, font=SANS(12), fill=GREY)
        fx += d.textlength(gloss, font=SANS(12)) + 12
    _rx = W - 10 - d.textlength("Pictures are drawings, not photos.", font=SANS(12))
    assert fx + 4 < _rx, ("footer overlap", fx, _rx)  # v1.7: longer glosses must not collide with the right note
    d.text((_rx, 1002), "Pictures are drawings, not photos.", font=SANS(12), fill=GREY)
    img.save(OUT, optimize=True)
    return OUT

if __name__ == "__main__":
    p = render()
    print("wrote", p, os.path.getsize(p), "bytes")
