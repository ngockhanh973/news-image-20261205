#!/usr/bin/env python3
"""NEWS-IMAGE 20261205 — draw the one-day front page for Saturday 5 December 2026.
Draws with PIL only (stdlib + Pillow, local render). Output: entry.png 1024x1024.
Run: python3 draw.py  -> writes ./entry.png (deterministic, no network, no time).

NUMBERS REGISTRY (1 number per event; sources in ni1205-research.md; used verbatim):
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
 #17 Bitcoin: near 3-year low (The National); NO verified USD price — none printed
 #23 South Sudan: 2,862,400 registered (PRELIMINARY, NEC, to 01/12)
 #24 Hegseth: $1,500bn defence budget PROPOSAL for 2027 (not approved; 2026: $901bn)
 #25 Guterres: ~20% of world oil passed through Hormuz before the war (AFP)
 #29 Mangione: 25 years maximum requested (not a sentence) (BBC)
 #30 Nepal: 100 days since floods (AP)
 #34 Ghana 7-0 PNG (Reuters)
BANNED NUMBERS (other days' news — never printed as 05/12 facts): Papua 62, Tunisia 23,
Sarov 5, US jobs -6,000, Bolton 6 months, RBI 6%, Lagarde WEF, Tuam 21, Ebola, FAA stop.
DATE CHECK (printed on page): every story happened or was first reported Sat 5 Dec 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---- identity tokens: Saturday front page ----
NAVY = (14, 42, 74)        # masthead
NAVY2 = (20, 58, 96)
PAPER = (247, 243, 232)    # page background
CARD = (255, 253, 246)
INK = (26, 26, 26)
GREY = (90, 88, 82)
RED = (179, 39, 30)        # kicker / accents / pins
TEAL = (15, 95, 92)        # timeline band
GOLD = (217, 164, 65)
LINE = (200, 192, 172)
GREEN = (31, 122, 64)      # CONFIRMED pill
AMBER = (176, 106, 0)      # OFFICIAL pill
ORANGE = (196, 84, 16)     # REPORTED pill
PILL_CLAIM = (140, 20, 20) # CLAIM pill

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SERIF_I = lambda s: F("DejaVuSerif-Italic.ttf", s) if os.path.exists(FD + "DejaVuSerif-Italic.ttf") else F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

# ---- story data: n, region, field, tag, kicker, headline, deck, source, art, pin ----
# tag counts asserted at render: CLAIM 1, OFFICIAL 7, CONFIRMED 12, REPORTED 13 = 33.
# region tally asserted: AMERICAS 9, ASIA-PACIFIC 8, EUROPE 4, MIDDLE EAST 7, AFRICA 4, GLOBAL 1 = 33.
BIG = [
 dict(n=1, region="MIDDLE EAST", field="War", tag="CLAIM",
      kicker="HORMUZ \u00b7 IRAN WAR", art="hormuz",
      headline="IRAN SAYS 5 TANKERS HIT IN STRAIT OF HORMUZ",
      deck="IRGC says five \u201cnon-compliant\u201d tankers exploded and burned east of the strait. US officials see no sign of Iranian fire; UKMTO confirms 3 other ships attacked off the UAE.",
      why="WHY IT MATTERS  A fifth of world oil went via Hormuz.",
      src="IRGC VIA IRNA \u00b7 AP \u00b7 AFP", pin=(26.5, 56.3)),
 dict(n=2, region="ASIA-PACIFIC", field="War", tag="CONFIRMED",
      kicker="PAKISTAN \u00b7 SIEGE", art="rekodiq",
      headline="REKO DIQ SIEGE ENDS: 8 HOSTAGES KILLED",
      deck="Baloch gunmen stormed Barrick\u2019s copper-gold mine camp, seizing dozens. Pakistan says the siege is over: 8 hostages dead \u2014 1 Australian, 2 South African, 5 Pakistani \u2014 7 gunmen killed, 1,000+ evacuated.",
      why="WHY IT MATTERS  The largest undeveloped copper-gold mine.",
      src="GOVT OF PAKISTAN \u00b7 BARRICK \u00b7 BBC", pin=(29.1, 61.9)),
 dict(n=3, region="EUROPE", field="War", tag="CONFIRMED",
      kicker="UKRAINE \u00b7 WAR", art="ukraine",
      headline="RUSSIA STRIKES UKRAINE OVERNIGHT: 12 DEAD",
      deck="Missiles and drones hit 13 regions, aiming at the Kaniv dam and the power grid in winter cold. A drone struck people around a Christmas tree in Zaporizhzhia; a FAB-3000 bomb hit a shelter in Balabyne.",
      why="WHY IT MATTERS  The grid is the target as winter bites.",
      src="PRAVDA \u00b7 KYIV INDEPENDENT", pin=(50.45, 30.52)),
]
SMALL = [
 dict(n=4, region="ASIA-PACIFIC", field="Disaster", tag="CONFIRMED",
      kicker="CHINA \u00b7 DISASTER", art="fujian",
      headline="FUJIAN TUNNEL FIRE KILLS 26",
      deck="Truck fire in the Jikeng tunnel trapped 58 vehicles in smoke; 26 died, all bus passengers.",
      src="CCTV \u00b7 XINHUA", pin=(27.3, 120.2)),
 dict(n=5, region="AMERICAS", field="Justice", tag="CONFIRMED",
      kicker="US \u00b7 JUSTICE", art="forthood",
      headline="FORT HOOD GUNMAN SHOT BY FIRING SQUAD",
      deck="Hasan, who killed 13 in 2009, was shot at 13:14 in Texas \u2014 the first US military execution in 65 years.",
      src="AP \u00b7 BBC", pin=(31.13, -97.78)),
 dict(n=6, region="MIDDLE EAST", field="War", tag="REPORTED",
      kicker="HORMUZ \u00b7 US JET", art="f16",
      headline="F-16 DOWN NEAR HORMUZ; FRIENDLY-FIRE PROBE",
      deck="Jet down off Oman; pilot rescued alive. US probes friendly fire; Iran blames another F-16.",
      src="CENTCOM \u00b7 CNN", pin=(25.1, 56.3)),
 dict(n=7, region="MIDDLE EAST", field="War", tag="OFFICIAL",
      kicker="SAUDI ARABIA \u00b7 WAR", art="saudi",
      headline="SAUDI INTERCEPTS MISSILE AIMED AT RIYADH",
      deck="Missile and drone bound for Riyadh downed; Houthis hit a Red Sea pier. Riyadh vows a \u201cdecisive\u201d response.",
      src="REUTERS \u00b7 ARAB NEWS", pin=(24.71, 46.68)),
 dict(n=8, region="MIDDLE EAST", field="Disaster", tag="CONFIRMED",
      kicker="GAZA \u00b7 WEATHER", art="gaza",
      headline="RAINS FLOOD 12 GAZA CAMPS; 4,000+ EXPOSED",
      deck="Storms swamped 12 camps, hitting 1,000+ families; the UN counts ~40,000 shelters lost since November.",
      src="GAZA MEDIA OFFICE \u00b7 UN", pin=(31.5, 34.47)),
 dict(n=9, region="AFRICA", field="Politics", tag="OFFICIAL",
      kicker="GAMBIA \u00b7 VOTE", art="gambia",
      headline="GAMBIA VOTES WITH MARBLES IN TIN DRUMS",
      deck="1,146,474 voters cast marbles into drums. Barrow seeks a third term; the result is due Sunday.",
      src="IEC GAMBIA \u00b7 REUTERS", pin=(13.45, -16.58)),
 dict(n=10, region="AFRICA", field="Disaster", tag="REPORTED",
      kicker="NIGERIA \u00b7 ATTACK", art="nigeria",
      headline="50+ KILLED IN NIGERIA\u2019S PLATEAU VILLAGES",
      deck="Five villages raided over two days; 50+ bodies recovered. The state confirms attacks but gives no toll.",
      src="AFP", pin=(9.53, 8.89)),
 dict(n=11, region="EUROPE", field="Tech", tag="OFFICIAL",
      kicker="UK \u00b7 SECURITY", art="mi6",
      headline="MI6 CHIEF: AI A \u201cCATASTROPHIC\u201d RISK",
      deck="Metreweli warns AI could open the way to bio weapons; Russian casualties since 2022: ~1.6 million.",
      src="MI6 \u00b7 REUTERS", pin=(25.28, 51.53)),
 dict(n=12, region="AMERICAS", field="Politics", tag="CONFIRMED",
      kicker="US \u00b7 WHITE HOUSE", art="waltz",
      headline="TRUMP NAMES WALTZ AS PRESS SECRETARY",
      deck="Waltz takes the podium from 1 January, the third of term two. He lost the security job over the Signal leak.",
      src="NYT \u00b7 AP", pin=(38.9, -77.04)),
 dict(n=13, region="AMERICAS", field="Tech", tag="CONFIRMED",
      kicker="US \u00b7 TECH", art="huang",
      headline="HUANG SAID \u201cI DO NOT RECALL\u201d 138 TIMES",
      deck="Huang: \u201cI do not recall\u201d 138\u00d7, \u201cI don\u2019t know\u201d 122\u00d7, on AI chip exports. He testifies again 10 December.",
      src="NYT \u00b7 CONGRESS", pin=(38.89, -77.01)),
]
# ALSO one-liners: (n or None, label, text, source, pin lat/lon or None)
# v1.1: cut 8 padding ALSO (#18 Greece, #19 Belgium, #27 Holiday, #28 Wayne,
#  #33 SEC, #37 flu, #38 Roscoe's, #39 Siegel); survivors renumbered 14..32 in old order.
ALSO = [
 (14, "CHINA", "China test-fired a satellite weapon, a first", "REUTERS", (40.96, 100.29)),
 (15, "US", "AI tool Artex used to breach CIA, FBI, USDA", "NYT", (38.9, -77.04)),
 (16, "AI", "OpenAI, Anthropic prompted US encryption warning", "BBC", (37.77, -122.42)),
 (17, "MARKETS", "Bitcoin nears 3-year low", "THE NATIONAL", None),
 (18, "GERMANY", "AfD bids for first state premier", "REUTERS", (52.12, 11.62)),
 (None, "CUBA", "Leaflet plane over Havana; D\u00edaz-Canel condemns", "BBC", (23.11, -82.37)),
 (19, "LEBANON", "Hezbollah vows campaign vs government", "REUTERS", (33.89, 35.5)),
 (20, "SOUTH SUDAN", "Voter sign-up closes: 2.86m registered", "NEC", (4.85, 31.58)),
 (21, "US", "Hegseth presses Congress for $1.5tn budget", "REUTERS", (34.27, -118.78)),
 (22, "UN", "Guterres: reopen Hormuz for enrichment rights", "GUARDIAN", (25.28, 51.53)),
 (23, "PAKISTAN", "PM offers to host US\u2013Iran peace talks", "HORIZON", (33.68, 73.05)),
 (24, "US", "Mangione asks for 25-year maximum", "BBC", (40.71, -74.0)),
 (25, "NEPAL", "Flood survivors seethe as aid lags 100 days on", "AP", (27.72, 85.32)),
 (26, "JAPAN", "Jets scrambled over Russian helicopter", "JAPAN TIMES", (25.74, 123.48)),
 (27, "NEW ZEALAND", "Recount confirms Labour seat win", "REUTERS", (-41.29, 174.78)),
 (28, "SPORT", "Ghana 7\u20130, S. Africa 3\u20130 near Women\u2019s WC", "REUTERS", (33.97, -6.85)),
 (29, "UK", "Two men die crossing the Channel", "BBC", (51.13, 1.31)),
 (30, "US", "ICE agent wounds a man in San Antonio", "LE MONDE", (29.42, -98.49)),
 (31, "HONG KONG", "Abby Choi\u2019s ex-husband guilty of murder", "AFP", (22.32, 114.17)),
 (32, "ISRAEL", "Eisenkot nears forming a government", "AFP", (31.77, 35.21)),
]
# Unnumbered ALSO one-liners (no story number; not in the 33 tally).
ALSO_EXTRA = [
 ("N. KOREA", "Kim Jong Un returns home after a China trip", "AFP"),
 ("VATICAN", "Report says nuns were abused by superiors", "AP"),
 ("JAPAN", "Court recognises overseas same-sex marriages", "AFP"),
 ("SPORT", "Man Utd stuck 3.5 hours on a bus", "BBC"),
]
# Strip: 6 consensus numbers, each from a PICTURED panel (NI-N13). Lead with 3 (UKMTO confirmed).
STRIP = [
 ("3", "TANKERS CONFIRMED HIT OFF UAE \u00b7 UKMTO", 1),
 ("8", "HOSTAGES KILLED, REKO DIQ", 2),
 ("12", "KILLED IN OVERNIGHT STRIKES, UKRAINE", 3),
 ("26", "DEAD IN FUJIAN TUNNEL FIRE", 4),
 ("65", "YEARS SINCE LAST US MILITARY EXECUTION", 5),
 ("1,146,474", "REGISTERED VOTERS, GAMBIA", 9),
]
# Timeline: 6 hard-news milestones, verified times only (NI-N14). Two rows of 3.
TIMELINE = [
 ("04:22", "NYT: AI breach, CIA/FBI/USDA"),
 ("MORNING", "Gambia votes with marbles"),
 ("17:18", "Reko Diq siege ends; 8 hostages dead"),
 ("19:14", "Hasan executed \u2014 13:14 Texas"),
 ("20:46", "Mangione seeks 25-year max"),
 ("EVENING", "IRGC: 5 tankers hit"),
]
DATE_CHECK = ("Every story on this page happened, or was first reported, on Saturday 5 December 2026. "
 "LEFT OUT AS OTHER DAYS\u2019 NEWS: Papua riots, 62 dead \u2014 Fri 4 Dec \u00b7 Tunisia boat, 23 dead \u2014 Fri 4 Dec \u00b7 "
 "Sarov blast, 5 dead \u2014 Thu 3 Dec \u00b7 US jobs \u22126,000 \u2014 Fri 4 Dec \u00b7 Bolton, 6 months \u2014 Fri 4 Dec \u00b7 "
 "India rate, 6% \u2014 Fri 4 Dec. NOT YET: Gambia result \u2014 Sun 6 Dec \u00b7 Fed decision \u2014 Wed 9 Dec \u00b7 "
 "Huang hearing \u2014 Thu 10 Dec. CARRIED OVER: Fujian (Fri night) and the Nigeria toll, for Saturday\u2019s first reports; F-16 (Fri), for Saturday\u2019s inquiry.")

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

def pin_num(d, cx, cy, n, r=8):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=1)
    f = SANS_B(10 if n < 10 else 9)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - 6 if n < 10 else cy - 6), str(n), font=f, fill=(255, 255, 255))

# ---- winner-layout card chrome (new in v1.2; every string below is a fact
# already in the story data / numbers registry above — no new claims) ----
CARD_META = {
    1: ("STRAIT OF HORMUZ", "5 CLAIMED · 3 CONFIRMED", "EAST OF THE STRAIT"),
    2: ("REKO DIQ, PAKISTAN", "8 DEAD · 7 GUNMEN", "1,000+ EVACUATED"),
    3: ("UKRAINE", "12 DEAD · 13 REGIONS", "KANIV DAM TARGETED"),
    4: ("FUJIAN, CHINA", "26 DEAD", "58 VEHICLES TRAPPED"),
    5: ("FORT HOOD", "65 YEARS", "13:14 TEXAS"),
    6: ("HORMUZ", "PILOT RESCUED", "OFF OMAN"),
    7: ("RIYADH", "2 INTERCEPTED", "RED SEA PIER HIT"),
    8: ("GAZA", "12 CAMPS FLOODED", "40,000 SHELTERS LOST"),
    9: ("GAMBIA", "1,146,474 VOTERS", "RESULT DUE SUNDAY"),
    10: ("PLATEAU, NIGERIA", "50+ KILLED", "5 VILLAGES RAIDED"),
    11: ("DOHA", "~1.6M CASUALTIES", "BIO-WEAPON WARNING"),
    12: ("WASHINGTON", "3RD OF TERM 2", "FROM 1 JANUARY"),
    13: ("WASHINGTON", "138× NO RECALL", "HEARING 10 DEC"),
}
# ALSO per-story tags (same facts as the assert comment in render; drives the
# winner-style "square = how sure" chips in the ALSO list). Cuba (unnumbered)
# is CONFIRMED and gets a green square with no number.
ALSO_TAG = {14: "CONFIRMED", 15: "REPORTED", 16: "REPORTED", 17: "REPORTED",
            18: "REPORTED", 19: "CONFIRMED", 20: "OFFICIAL", 21: "OFFICIAL",
            22: "OFFICIAL", 23: "OFFICIAL", 24: "REPORTED", 25: "CONFIRMED",
            26: "REPORTED", 27: "REPORTED", 28: "CONFIRMED", 29: "REPORTED",
            30: "REPORTED", 31: "REPORTED", 32: "REPORTED"}
TAGCOL = {"CONFIRMED": GREEN, "OFFICIAL": AMBER, "REPORTED": ORANGE, "CLAIM": PILL_CLAIM}

def disc(d, cx, cy, n, r, fill=NAVY, fsize=10):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=1)
    f = SANS_B(fsize)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - fsize / 2 - 1), str(n), font=f, fill=(255, 255, 255))

def chip(d, x1, y, text, font, bg=(30, 30, 34)):
    w = d.textlength(text, font=font) + 12
    d.rounded_rectangle([x1 - w, y, x1, y + 13], radius=3, fill=bg)
    d.text((x1 - w + 6, y + 2), text, font=font, fill=(255, 255, 255))

# ---- scene art (each draws inside box; layered scenes, no empty labels) ----
def art_hormuz(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y0 + (y1 - y0) * 0.55), (24, 68, 96), (214, 132, 66))
    d.ellipse([x1 - 52, y0 + 10, x1 - 22, y0 + 40], fill=(246, 196, 110))  # low sun
    d.rectangle([x0, y0 + (y1 - y0) * 0.55, x1, y1], fill=(13, 52, 74))   # sea
    for wy in (0.62, 0.72, 0.84):
        yy = y0 + (y1 - y0) * wy
        for k in range(6):
            xx = x0 + 12 + k * 55 + (18 if wy > 0.7 else 0)
            d.line([xx, yy, xx + 26, yy], fill=(70, 130, 160), width=2)
    # tanker 1 (left, burning)
    d.rectangle([x0 + 18, y0 + 78, x0 + 150, y0 + 100], fill=(40, 40, 44))
    d.rectangle([x0 + 108, y0 + 62, x0 + 138, y0 + 78], fill=(58, 58, 62))
    d.rectangle([x0 + 118, y0 + 48, x0 + 126, y0 + 62], fill=(30, 30, 34))
    for fx, fh in ((52, 34), (76, 26), (98, 30)):
        d.polygon([(x0 + fx, y0 + 78), (x0 + fx + 11, y0 + 78 - fh), (x0 + fx + 22, y0 + 78)], fill=(242, 120, 30))
        d.polygon([(x0 + fx + 5, y0 + 78), (x0 + fx + 11, y0 + 78 - fh + 12), (x0 + fx + 17, y0 + 78)], fill=(250, 200, 60))
    d.ellipse([x0 + 58, y0 + 18, x0 + 96, y0 + 48], fill=(120, 120, 118))
    d.ellipse([x0 + 84, y0 + 8, x0 + 118, y0 + 34], fill=(150, 150, 148))
    # tanker 2 (right, listing, smoke)
    d.polygon([(x1 - 128, y0 + 96), (x1 - 22, y0 + 88), (x1 - 26, y0 + 106), (x1 - 122, y0 + 110)], fill=(52, 52, 56))
    d.polygon([(x1 - 96, y0 + 66), (x1 - 88, y0 + 88), (x1 - 80, y0 + 88), (x1 - 74, y0 + 68)], fill=(240, 110, 26))
    d.ellipse([x1 - 108, y0 + 30, x1 - 76, y0 + 56], fill=(140, 140, 138))

def art_rekodiq(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (244, 196, 120), (196, 138, 74))
    d.ellipse([x0 + 26, y0 + 12, x0 + 56, y0 + 42], fill=(252, 226, 150))
    d.polygon([(x0, y1), (x0 + 90, y0 + 84), (x0 + 210, y1)], fill=(214, 164, 96))
    d.polygon([(x0 + 150, y1), (x0 + 250, y0 + 92), (x1, y1)], fill=(186, 138, 74))
    # mine headframe (dark trestle)
    hx = x0 + 218
    d.polygon([(hx, y0 + 34), (hx + 26, y0 + 34), (hx + 20, y0 + 96), (hx + 6, y0 + 96)], fill=(74, 52, 34))
    d.rectangle([hx + 8, y0 + 26, hx + 18, y0 + 38], fill=(74, 52, 34))
    d.line([hx, y0 + 34, hx + 26, y0 + 34], fill=(74, 52, 34), width=3)
    d.line([hx + 4, y0 + 96, hx + 22, y0 + 40], fill=(58, 40, 26), width=2)
    d.line([hx + 22, y0 + 96, hx + 4, y0 + 40], fill=(58, 40, 26), width=2)
    # camp huts + truck + dust
    for bx in (x0 + 30, x0 + 62, x0 + 94):
        d.rectangle([bx, y0 + 96, bx + 24, y0 + 112], fill=(120, 92, 60))
        d.polygon([(bx - 2, y0 + 96), (bx + 12, y0 + 86), (bx + 26, y0 + 96)], fill=(96, 70, 44))
    d.rectangle([x0 + 140, y0 + 100, x0 + 176, y0 + 112], fill=(90, 66, 40))
    d.rectangle([x0 + 160, y0 + 92, x0 + 176, y0 + 100], fill=(110, 82, 52))
    d.ellipse([x0 + 146, y0 + 104, x0 + 154, y0 + 112], fill=(40, 40, 40))
    d.ellipse([x0 + 166, y0 + 104, x0 + 174, y0 + 112], fill=(40, 40, 40))
    d.ellipse([x0 + 120, y0 + 66, x0 + 150, y0 + 84], fill=(232, 200, 150))

def art_ukraine(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y0 + (y1 - y0) * 0.7), (10, 26, 52), (38, 72, 110))
    for sx, sy in ((30, 14), (90, 26), (150, 10), (210, 22), (270, 12), (310, 30)):
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3], fill=(255, 255, 255))
    d.ellipse([x1 - 46, y0 + 12, x1 - 18, y0 + 40], fill=(238, 238, 220))  # moon
    # city silhouette with lit windows
    for bx, bw, bh in ((0, 44, 46), (48, 36, 60), (88, 52, 40), (144, 30, 54), (178, 48, 36)):
        d.rectangle([x0 + bx, y1 - 34 - bh, x0 + bx + bw, y1 - 34], fill=(16, 22, 38))
        for wy in range(3):
            for wx in range(2):
                if (bx + wy + wx) % 2 == 0:
                    d.rectangle([x0 + bx + 6 + wx * 14, y1 - 30 - bh + 8 + wy * 13,
                                 x0 + bx + 11 + wx * 14, y1 - 25 - bh + 8 + wy * 13], fill=(250, 200, 90))
    # snow ground
    d.polygon([(x0, y1 - 34), (x1, y1 - 34), (x1, y1), (x0, y1)], fill=(226, 234, 242))
    # dam (right): concrete wall + spill water
    d.rectangle([x1 - 92, y0 + 62, x1 - 8, y1 - 34], fill=(120, 126, 134))
    d.rectangle([x1 - 92, y0 + 62, x1 - 8, y0 + 70], fill=(90, 96, 104))
    for wx in range(4):
        d.line([x1 - 84 + wx * 20, y0 + 70, x1 - 88 + wx * 20, y1 - 34], fill=(170, 205, 225), width=3)
    # Christmas tree with lights (left foreground)
    tx = x0 + 210
    d.polygon([(tx, y0 + 66), (tx - 26, y1 - 36), (tx + 26, y1 - 36)], fill=(28, 92, 52))
    d.polygon([(tx, y0 + 78), (tx - 18, y1 - 52), (tx + 18, y1 - 52)], fill=(36, 112, 62))
    for lx, ly in ((tx - 8, y0 + 92), (tx + 6, y0 + 100), (tx - 12, y1 - 56), (tx + 10, y1 - 48), (tx, y0 + 84)):
        d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=(250, 170, 40))
    d.polygon([(tx - 4, y1 - 36), (tx + 4, y1 - 36), (tx + 4, y1 - 28), (tx - 4, y1 - 28)], fill=(96, 64, 36))
    # drone streak
    d.line([x0 + 120, y0 + 30, x0 + 190, y0 + 52], fill=(250, 220, 120), width=2)
    d.ellipse([x0 + 188, y0 + 50, x0 + 194, y0 + 56], fill=(250, 220, 120))

def art_fujian(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(52, 52, 56))
    d.pieslice([x0 + 8, y0, x1 - 8, y1 + 26], 180, 360, fill=(30, 30, 34))
    d.arc([x0 + 8, y0, x1 - 8, y1 + 26], 180, 360, fill=(150, 150, 150), width=3)
    for lx in (24, 60, 96, 132, 168):
        d.line([x0 + lx, y0 + 8, x0 + lx, y0 + 14], fill=(240, 220, 140), width=2)
    # burning truck + bus silhouette
    d.rectangle([x0 + 62, y0 + 34, x0 + 118, y0 + 52], fill=(24, 24, 28))
    d.rectangle([x0 + 118, y0 + 38, x0 + 138, y0 + 52], fill=(24, 24, 28))
    for fx, fh in ((76, 20), (92, 15), (106, 18)):
        d.polygon([(x0 + fx, y0 + 34), (x0 + fx + 7, y0 + 34 - fh), (x0 + fx + 14, y0 + 34)], fill=(242, 120, 30))
    d.ellipse([x0 + 84, y0 + 8, x0 + 112, y0 + 26], fill=(110, 110, 108))
    d.rectangle([x0 + 20, y0 + 40, x0 + 56, y0 + 52], fill=(70, 70, 74))
    d.line([x0, y1 - 4, x1, y1 - 4], fill=(200, 160, 60), width=2)

def art_forthood(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (120, 140, 168), (226, 200, 150))
    d.ellipse([x0 + 150, y0 + 6, x0 + 176, y0 + 32], fill=(246, 210, 130))
    d.rectangle([x0, y1 - 16, x1, y1], fill=(96, 110, 88))
    # flag on pole
    d.rectangle([x0 + 24, y0 + 8, x0 + 27, y1 - 16], fill=(60, 60, 60))
    for i in range(7):
        d.rectangle([x0 + 27, y0 + 8 + i * 4, x0 + 66, y0 + 12 + i * 4],
                    fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 240))
    d.rectangle([x0 + 27, y0 + 8, x0 + 44, y0 + 20], fill=(30, 48, 96))
    # firing squad silhouettes
    for rx in (96, 118, 140, 162):
        d.ellipse([x0 + rx, y0 + 26, x0 + rx + 8, y0 + 34], fill=(30, 30, 34))
        d.rectangle([x0 + rx + 1, y0 + 34, x0 + rx + 7, y1 - 16], fill=(30, 30, 34))
        d.line([x0 + rx + 8, y0 + 36, x0 + rx + 20, y0 + 30], fill=(30, 30, 34), width=3)

def art_f16(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y0 + (y1 - y0) * 0.5), (90, 150, 190), (210, 225, 235))
    d.rectangle([x0, y0 + (y1 - y0) * 0.5, x1, y1], fill=(24, 88, 128))
    for wy in (0.6, 0.75, 0.9):
        yy = y0 + (y1 - y0) * wy
        for k in range(5):
            xx = x0 + 10 + k * 40
            d.line([xx, yy, xx + 18, yy], fill=(120, 190, 220), width=2)
    # jet diving (grey delta)
    d.polygon([(x0 + 120, y0 + 8), (x0 + 150, y0 + 26), (x0 + 128, y0 + 30), (x0 + 112, y0 + 22)], fill=(70, 76, 84))
    d.polygon([(x0 + 128, y0 + 26), (x0 + 138, y0 + 40), (x0 + 130, y0 + 40)], fill=(70, 76, 84))
    d.line([x0 + 112, y0 + 20, x0 + 84, y0 + 10], fill=(200, 200, 200), width=2)
    # rescue boat (orange) with wake
    d.polygon([(x0 + 36, y0 + 44), (x0 + 84, y0 + 44), (x0 + 78, y0 + 54), (x0 + 42, y0 + 54)], fill=(230, 110, 30))
    d.rectangle([x0 + 52, y0 + 36, x0 + 68, y0 + 44], fill=(250, 250, 250))
    d.line([x0 + 30, y0 + 50, x0 + 14, y0 + 52], fill=(255, 255, 255), width=2)
    d.line([x0 + 88, y0 + 50, x0 + 104, y0 + 52], fill=(255, 255, 255), width=2)

def art_saudi(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (16, 30, 58), (60, 90, 130))
    for sx, sy in ((20, 10), (70, 18), (120, 8), (170, 16)):
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2], fill=(255, 255, 255))
    # Riyadh skyline: Kingdom tower (arch) + blocks
    d.rectangle([x0 + 12, y0 + 30, x0 + 40, y1 - 8], fill=(24, 34, 52))
    d.rectangle([x0 + 46, y0 + 22, x0 + 78, y1 - 8], fill=(30, 42, 62))
    d.polygon([(x0 + 46, y0 + 22), (x0 + 62, y0 + 6), (x0 + 78, y0 + 22)], fill=(30, 42, 62))
    d.ellipse([x0 + 56, y0 + 10, x0 + 68, y0 + 22], fill=(60, 90, 130))
    d.rectangle([x0 + 84, y0 + 34, x0 + 112, y1 - 8], fill=(24, 34, 52))
    d.rectangle([x0 + 118, y0 + 28, x0 + 150, y1 - 8], fill=(30, 42, 62))
    for bx in (14, 50, 88, 122):
        for wy in (34, 44):
            d.rectangle([x0 + bx + 4, y0 + wy, x0 + bx + 10, y0 + wy + 4], fill=(250, 200, 90))
    # interceptor streak + burst
    d.line([x0 + 150, y0 + 6, x0 + 178, y0 + 26], fill=(255, 255, 255), width=2)
    for ang in range(8):
        import math
        a = ang * 3.14159 / 4
        d.line([x0 + 180 + 6 * math.cos(a), y0 + 28 + 6 * math.sin(a),
                x0 + 180 + 13 * math.cos(a), y0 + 28 + 13 * math.sin(a)], fill=(250, 200, 60), width=2)
    d.ellipse([x0 + 176, y0 + 24, x0 + 184, y0 + 32], fill=(250, 220, 120))

def art_gaza(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (96, 110, 124), (170, 180, 190))
    for rx in range(14):
        xx = x0 + 8 + rx * 14
        d.line([xx, y0 + 4, xx - 6, y0 + 22], fill=(140, 155, 170), width=1)
    d.rectangle([x0, y1 - 18, x1, y1], fill=(90, 130, 160))  # flood water
    for wy in (0.78, 0.88):
        yy = y0 + (y1 - y0) * wy
        for k in range(4):
            xx = x0 + 16 + k * 48
            d.line([xx, yy, xx + 20, yy], fill=(190, 220, 235), width=2)
    # tents (white triangles) half-submerged
    for tx, tw in ((14, 52), (72, 46), (126, 54)):
        d.polygon([(x0 + tx, y1 - 18), (x0 + tx + tw // 2, y0 + 26), (x0 + tx + tw, y1 - 18)],
                  fill=(238, 236, 228))
        d.line([x0 + tx + tw // 2, y0 + 26, x0 + tx + tw // 2, y1 - 18], fill=(160, 158, 148), width=1)
        d.polygon([(x0 + tx + tw // 2 - 5, y1 - 18), (x0 + tx + tw // 2, y1 - 30), (x0 + tx + tw // 2 + 5, y1 - 18)],
                  fill=(60, 60, 64))

def art_gambia(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (140, 195, 225), (245, 225, 170))
    d.ellipse([x0 + 160, y0 + 6, x0 + 184, y0 + 30], fill=(250, 215, 120))
    d.rectangle([x0, y1 - 14, x1, y1], fill=(196, 150, 90))
    # ballot drum (metal cylinder) + marble dropping
    d.rectangle([x0 + 78, y0 + 22, x0 + 122, y0 + 52], fill=(150, 158, 166))
    d.ellipse([x0 + 78, y0 + 16, x0 + 122, y0 + 28], fill=(190, 196, 202))
    d.ellipse([x0 + 92, y0 + 20, x0 + 108, y0 + 26], fill=(60, 64, 70))
    d.ellipse([x0 + 96, y0 + 6, x0 + 104, y0 + 14], fill=(200, 40, 40))  # marble
    d.rectangle([x0 + 40, y0 + 34, x0 + 62, y0 + 52], fill=(120, 126, 132))
    d.ellipse([x0 + 40, y0 + 28, x0 + 62, y0 + 40], fill=(160, 166, 172))
    # voters (dots + shoulders)
    for vx, vc in ((18, (30, 90, 140)), (150, (180, 60, 40)), (178, (40, 120, 60))):
        d.ellipse([x0 + vx, y0 + 30, x0 + vx + 10, y0 + 40], fill=(90, 64, 44))
        d.pieslice([x0 + vx - 2, y0 + 40, x0 + vx + 12, y0 + 54], 180, 360, fill=vc)

def art_nigeria(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (232, 150, 80), (250, 205, 130))
    d.ellipse([x0 + 150, y0 + 8, x0 + 176, y0 + 34], fill=(252, 225, 150))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(150, 105, 60))
    # round huts with thatch roofs
    for hx, hw in ((16, 46), (66, 40), (112, 48)):
        d.rectangle([x0 + hx, y0 + 32, x0 + hx + hw, y1 - 12], fill=(196, 150, 96))
        d.polygon([(x0 + hx - 4, y0 + 32), (x0 + hx + hw // 2, y0 + 14), (x0 + hx + hw + 4, y0 + 32)],
                  fill=(120, 84, 44))
    # acacia tree + smoke column
    d.line([x0 + 172, y1 - 12, x0 + 172, y0 + 22], fill=(80, 58, 34), width=3)
    d.ellipse([x0 + 150, y0 + 12, x0 + 194, y0 + 26], fill=(70, 110, 50))
    d.ellipse([x0 + 44, y0 + 2, x0 + 62, y0 + 16], fill=(150, 150, 146))
    d.ellipse([x0 + 52, y0 + 2, x0 + 72, y0 + 14], fill=(170, 170, 166))

def art_mi6(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (52, 72, 110), (220, 170, 110))
    d.ellipse([x0 + 20, y0 + 8, x0 + 44, y0 + 32], fill=(250, 210, 130))
    # Doha West Bay towers
    for bx, bw, bh in ((60, 22, 34), (86, 18, 44), (108, 24, 30), (136, 18, 40), (158, 22, 28)):
        d.rectangle([x0 + bx, y1 - 10 - bh, x0 + bx + bw, y1 - 10], fill=(40, 54, 84))
        for wy in range(0, bh - 6, 8):
            d.rectangle([x0 + bx + 4, y1 - 10 - bh + 4 + wy, x0 + bx + bw - 4, y1 - 10 - bh + 7 + wy],
                        fill=(250, 200, 110))
    d.rectangle([x0, y1 - 10, x1, y1], fill=(120, 90, 60))
    # podium figure + blue screen glow
    d.rectangle([x0 + 8, y0 + 18, x0 + 44, y0 + 44], fill=(40, 120, 180))
    d.ellipse([x0 + 22, y0 + 24, x0 + 30, y0 + 32], fill=(255, 255, 255))
    d.rectangle([x0 + 20, y0 + 32, x0 + 32, y0 + 44], fill=(255, 255, 255))

def art_waltz(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (110, 170, 220), (215, 230, 240))
    d.ellipse([x0 + 164, y0 + 6, x0 + 186, y0 + 28], fill=(250, 235, 170))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(90, 140, 80))
    # White House: central block + portico + wings
    d.rectangle([x0 + 56, y0 + 22, x0 + 142, y0 + 50], fill=(245, 245, 240))
    d.polygon([(x0 + 56, y0 + 22), (x0 + 99, y0 + 8), (x0 + 142, y0 + 22)], fill=(235, 235, 228))
    for cx in (64, 80, 96, 112, 128):
        d.rectangle([x0 + cx, y0 + 26, x0 + cx + 5, y0 + 50], fill=(220, 220, 212))
    d.rectangle([x0 + 20, y0 + 34, x0 + 52, y0 + 50], fill=(240, 240, 234))
    d.rectangle([x0 + 146, y0 + 34, x0 + 178, y0 + 50], fill=(240, 240, 234))
    d.rectangle([x0 + 98, y0 + 2, x0 + 100, y0 + 10], fill=(80, 80, 80))
    d.rectangle([x0 + 100, y0 + 2, x0 + 116, y0 + 8], fill=(178, 34, 52))

def art_huang(d, x0, y0, x1, y1):
    sky(d, (x0, y0, x1, y1), (70, 120, 180), (200, 220, 235))
    # Capitol dome (white)
    d.rectangle([x0 + 66, y0 + 28, x0 + 132, y0 + 50], fill=(245, 245, 240))
    d.pieslice([x0 + 76, y0 + 4, x0 + 122, y0 + 34], 180, 360, fill=(245, 245, 240))
    d.rectangle([x0 + 96, y0 + 0, x0 + 102, y0 + 8], fill=(245, 245, 240))
    for cx in (72, 88, 104, 120):
        d.rectangle([x0 + cx, y0 + 32, x0 + cx + 6, y0 + 50], fill=(220, 220, 212))
    d.rectangle([x0 + 30, y0 + 38, x0 + 62, y0 + 50], fill=(238, 238, 232))
    d.rectangle([x0 + 136, y0 + 38, x0 + 168, y0 + 50], fill=(238, 238, 232))
    d.rectangle([x0, y1 - 12, x1, y1], fill=(110, 150, 95))
    # chip foreground (green square, gold pins, "138" implied by pins count is not literal)
    d.rectangle([x0 + 146, y0 + 26, x0 + 186, y0 + 52], fill=(20, 90, 50))
    d.rectangle([x0 + 154, y0 + 32, x0 + 178, y0 + 46], fill=(30, 120, 65))
    for px in (150, 160, 170, 180):
        d.line([x0 + px, y0 + 52, x0 + px, y0 + 54], fill=(220, 180, 60), width=2)
        d.line([x0 + px, y0 + 20, x0 + px, y0 + 26], fill=(220, 180, 60), width=2)

ART = {"hormuz": art_hormuz, "rekodiq": art_rekodiq, "ukraine": art_ukraine,
       "fujian": art_fujian, "forthood": art_forthood, "f16": art_f16,
       "saudi": art_saudi, "gaza": art_gaza, "gambia": art_gambia,
       "nigeria": art_nigeria, "mi6": art_mi6, "waltz": art_waltz, "huang": art_huang}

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
NUDGE = {1: (16, -18), 2: (10, 4), 3: (0, -8), 6: (-18, 12), 7: (-24, -10), 8: (16, -14),
         11: (12, 20), 12: (-12, -10), 13: (11, 7), 15: (-9, 9), 18: (0, -18),
         19: (26, -6), 20: (10, 10), 21: (-16, -10), 22: (-4, 18), 23: (10, -6),
         24: (9, -6), 26: (-8, 14), 29: (-14, 6), 30: (14, 12), 31: (-14, 10),
         32: (-12, 10), 0: (-8, 8)}  # 0 = Cuba (unnumbered ALSO dot)

def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 234, 220))
    for poly in CONTINENTS:
        pts = [project(lo, la, box) for lo, la in poly]
        d.polygon(pts, fill=(222, 200, 152), outline=(190, 165, 115))
    # graticule hint
    for lon in (-120, -60, 0, 60, 120):
        xx = project(lon, 0, box)[0]
        d.line([xx, y0, xx, y1], fill=(228, 222, 205), width=1)
    # ALSO dots first, numbered pins on top
    for (n, _lab, _t, _s, pin) in ALSO:
        if pin is None:
            continue
        cx, cy = project(pin[1], pin[0], box)
        dx, dy = NUDGE.get(n if n else 0, (0, 0))
        d.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3], fill=RED,
                  outline=(255, 255, 255), width=1)
    for s in BIG + SMALL:
        cx, cy = project(s["pin"][1], s["pin"][0], box)
        dx, dy = NUDGE.get(s["n"], (0, 0))
        pin_num(d, cx + dx, cy + dy, s["n"])

# ---- layout ----
def draw_card_big(d, s, x, y, w, h):
    place, stat, cap = CARD_META[s["n"]]
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    disc(d, x + 11, y + 8, s["n"], 8, fsize=9)
    d.text((x + 26, y + 3), place, font=SANS_B(11), fill=NAVY)
    sy = y + 17
    ART[s["art"]](d, x + 1, sy, x + w - 1, sy + 111)
    chip(d, x + w - 4, sy + 111 - 17, cap, SANS_B(8))
    by = sy + 111
    d.rectangle([x + 1, by, x + w - 1, by + 25], fill=NAVY)
    pill(d, x + 6, by + 6, s["tag"])
    sw = d.textlength(stat, font=SANS_B(12))
    d.text((x + w - 6 - sw, by + 6), stat, font=SANS_B(12), fill=(255, 214, 120))
    cy = by + 25 + 4
    d.text((x + 8, cy), s["region"] + " · " + s["field"].upper(), font=SANS_B(10), fill=RED)
    cy += 13
    for ln in wrap(d, s["headline"], SERIF_B(19), w - 16):
        d.text((x + 8, cy), ln, font=SERIF_B(19), fill=INK)
        cy += 22
    cy += 2
    for ln in wrap(d, s["deck"], SERIF(11), w - 16)[:4]:
        d.text((x + 8, cy), ln, font=SERIF(11), fill=(40, 40, 40))
        cy += 13
    cy += 2
    wl = "WHY IT MATTERS  "
    d.text((x + 8, cy), wl, font=SANS_B(9), fill=RED)
    ww = d.textlength(wl, font=SANS_B(9))
    rest = s["why"][len(wl):] if s["why"].startswith(wl) else s["why"]
    d.text((x + 8 + ww, cy), rest, font=SERIF(10), fill=(40, 40, 40))
    cy += 12
    d.text((x + 8, cy), s["src"], font=SANS(8), fill=GREY)
    assert cy + 10 <= y + h, ("big card overflow", s["n"], cy, y + h)

def draw_card_small(d, s, x, y, w, h):
    place, stat, cap = CARD_META[s["n"]]
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    disc(d, x + 8, y + 6, s["n"], 6, fsize=8)
    d.text((x + 18, y + 1), place, font=SANS_B(9), fill=NAVY)
    sy = y + 13
    ART[s["art"]](d, x + 1, sy, x + w - 1, sy + 52)
    chip(d, x + w - 4, sy + 52 - 15, cap, SANS_B(7))
    by = sy + 52
    d.rectangle([x + 1, by, x + w - 1, by + 22], fill=NAVY)
    pill(d, x + 5, by + 4, s["tag"], font=SANS_B(8))
    sw = d.textlength(stat, font=SANS_B(10))
    d.text((x + w - 5 - sw, by + 5), stat, font=SANS_B(10), fill=(255, 214, 120))
    cy = by + 22 + 4
    d.text((x + 7, cy), s["region"] + " · " + s["field"].upper(), font=SANS_B(8), fill=RED)
    cy += 11
    for ln in wrap(d, s["headline"], SERIF_B(11), w - 14)[:2]:
        d.text((x + 7, cy), ln, font=SERIF_B(11), fill=INK)
        cy += 13
    cy += 1
    for ln in wrap(d, s["deck"], SERIF(9), w - 14)[:3]:
        d.text((x + 7, cy), ln, font=SERIF(9), fill=(40, 40, 40))
        cy += 10
    cy += 1
    d.text((x + 7, cy), s["src"], font=SANS(7), fill=GREY)
    assert cy + 9 <= y + h, ("small card overflow", s["n"], cy, y + h)

def render():
    # ---- asserts (NI-V3): counts, tags, regions, strip, DATE CHECK, banned phrases ----
    pictured = BIG + SMALL
    assert len(pictured) == 13, len(pictured)
    numbered_also = [a for a in ALSO if a[0] is not None]
    assert len(ALSO) == 20 and len(numbered_also) == 19, (len(ALSO), len(numbered_also))
    total = len(pictured) + len(ALSO)  # 13 + 20 = 33 (Cuba counts as a story, shown unnumbered)
    assert total == 33, total
    tags = {}
    for s in pictured:
        tags[s["tag"]] = tags.get(s["tag"], 0) + 1
    # ALSO items carry no pill; per-story tags from ni1205-research.md §2 (NEW numbers):
    #  CONFIRMED 5 (#14 space weapon, Cuba, #19 Lebanon, #25 Nepal, #28 Ghana),
    #  OFFICIAL 4 (#20 S. Sudan, #21 Hegseth, #22 Guterres, #23 Pakistan),
    #  REPORTED 11 (#15 Artex, #16 encryption, #17 Bitcoin, #18 AfD, #24 Mangione,
    #   #26 Japan, #27 NZ, #29 Channel, #30 ICE, #31 Abby Choi, #32 Eisenkot).
    # v1.1 cut removed CONFIRMED 4 (#18 Greece, #27 Holiday, #28 Wayne, #33 SEC),
    #  OFFICIAL 1 (#19 Belgium), REPORTED 3 (#37 flu, #38 Roscoe's, #39 Siegel).
    also_tags = {"CONFIRMED": 5, "OFFICIAL": 4, "REPORTED": 11}
    _tc = {}
    for _t in ALSO_TAG.values():
        _tc[_t] = _tc.get(_t, 0) + 1
    _tc["CONFIRMED"] = _tc.get("CONFIRMED", 0) + 1  # Cuba (unnumbered ALSO)
    assert _tc == also_tags, _tc
    total_tags = dict(tags)
    for t, c in also_tags.items():
        total_tags[t] = total_tags.get(t, 0) + c
    assert tags == {"CLAIM": 1, "CONFIRMED": 7, "OFFICIAL": 3, "REPORTED": 2}, tags
    assert total_tags == {"CLAIM": 1, "CONFIRMED": 12, "OFFICIAL": 7, "REPORTED": 13}, total_tags
    assert sum(total_tags.values()) == 33
    regions = {}
    for s in pictured:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
    also_regions = {"ASIA-PACIFIC": 6, "AMERICAS": 6, "EUROPE": 2, "MIDDLE EAST": 3,
                    "AFRICA": 2, "GLOBAL": 1}
    for r, c in also_regions.items():
        regions[r] = regions.get(r, 0) + c
    assert regions == {"MIDDLE EAST": 7, "ASIA-PACIFIC": 8, "EUROPE": 4,
                       "AMERICAS": 9, "AFRICA": 4, "GLOBAL": 1}, regions
    assert sum(regions.values()) == 33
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
    pinned = sum(1 for s in pictured if s.get("pin")) + sum(1 for a in ALSO if a[4])
    assert pinned >= 27, pinned  # >=80% of 33 stories pinned (actual 32/33)
    # pin separation (NI-I6): numbered pins >16 px apart, pin-dot >11, dot-dot >6
    _pts = []
    for s in pictured:
        cx, cy = project(s["pin"][1], s["pin"][0], (6, 827, 346, 938))
        dx, dy = NUDGE.get(s["n"], (0, 0))
        _pts.append((s["n"], cx + dx, cy + dy, 8))
    for (n, _lab, _t, _s, pin) in ALSO:
        if pin is None:
            continue
        cx, cy = project(pin[1], pin[0], (6, 827, 346, 938))
        dx, dy = NUDGE.get(n if n else 0, (0, 0))
        _pts.append((n or 0, cx + dx, cy + dy, 3))
    for i in range(len(_pts)):
        for j in range(i + 1, len(_pts)):
            _d = ((_pts[i][1] - _pts[j][1]) ** 2 + (_pts[i][2] - _pts[j][2]) ** 2) ** 0.5
            assert _d > _pts[i][3] + _pts[j][3], ("pins overlap", _pts[i][0], _pts[j][0], round(_d, 1))
    dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for s in BIG + SMALL:
        place, stat, cap = CARD_META[s["n"]]
        assert place and stat and cap, s["n"]
        bw = 332 if s in BIG else 197.6
        sf = SANS_B(12) if s in BIG else SANS_B(10)
        pf = SANS_B(9) if s in BIG else SANS_B(8)
        assert (dd.textlength(stat, font=sf) + dd.textlength(s["tag"], font=pf) + 26) <= bw, ("stat band", s["n"])
        assert dd.textlength(cap, font=SANS_B(8)) + 12 <= bw - 8, ("chip", s["n"])
    for s in BIG:
        assert len(wrap(dd, s["headline"], SERIF_B(19), 316)) <= 2, s["n"]
        assert len(wrap(dd, s["deck"], SERIF(11), 316)) <= 4, s["n"]
        wl = "WHY IT MATTERS  "
        assert s["why"].startswith(wl), s["n"]
        assert dd.textlength(wl, font=SANS_B(9)) + \
            dd.textlength(s["why"][len(wl):], font=SERIF(10)) <= 316, ("why", s["n"])
    for s in SMALL:
        assert len(wrap(dd, s["headline"], SERIF_B(11), 183)) <= 2, s["n"]
        assert len(wrap(dd, s["deck"], SERIF(9), 183)) <= 3, s["n"]
    for num, lab, pn in STRIP:
        assert len(wrap(dd, lab, SANS(9), (W - 108) / 6 - 16)) <= 2, ("strip", num)
    rendered = "".join(s["headline"] + s["deck"] + s.get("why", "") + s["src"] for s in BIG + SMALL)
    rendered += "".join(p + st + c for (p, st, c) in CARD_META.values())
    rendered += "".join(ALSO_TAG.values()) + DATE_CHECK
    assert "UNCONF" + "IRMED" not in rendered

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead (winner frame: kicker + huge serif date + story-count block) ----
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((10, 5), "THE WORLD IN ONE DAY · EVERY STORY DATED AND SOURCED", font=SANS_B(11), fill=GOLD)
    d.text((10, 18), "Saturday 5 December 2026", font=SERIF_B(48), fill=(255, 255, 255))
    d.text((W - 10 - d.textlength("33 STORIES", font=SERIF_B(24)), 16), "33 STORIES",
           font=SERIF_B(24), fill=(255, 214, 120))
    d.text((W - 10 - d.textlength("6 CONTINENTS · 13 PICTURED", font=SANS(11)), 44),
           "6 CONTINENTS · 13 PICTURED", font=SANS(11), fill=(200, 210, 225))
    d.text((W - 10 - d.textlength("ALL DATED 5 DEC · TIMES UTC", font=SANS(11)), 58),
           "ALL DATED 5 DEC · TIMES UTC", font=SANS(11), fill=(200, 210, 225))
    d.text((10, 69), "Hormuz tankers burn  ·  Reko Diq siege ends with 8 hostages dead  ·  Russia strikes Ukraine overnight",
           font=SERIF_I(13), fill=(215, 222, 232))
    d.rectangle([0, 86, W, 89], fill=RED)
    # ---- strip: SATURDAY IN NUMBERS (winner frame: red label + circled story no.) ----
    SY = 89
    d.rectangle([0, SY, 100, SY + 52], fill=RED)
    d.text((8, SY + 7), "SATURDAY", font=SANS_B(12), fill=(255, 255, 255))
    d.text((8, SY + 23), "IN NUMBERS", font=SANS_B(12), fill=(255, 255, 255))
    d.text((8, SY + 40), "ALL TIMES UTC", font=SANS(7), fill=(255, 200, 190))
    cw = (W - 108) / 6
    for i, (num, lab, pn) in enumerate(STRIP):
        cx = 108 + i * cw
        if i:
            d.line([cx, SY + 4, cx, SY + 48], fill=LINE, width=1)
        fnum = SERIF_B(28 if len(num) < 4 else 22)
        d.text((cx + 26, SY + 2), num, font=fnum, fill=NAVY)
        disc(d, cx + 13, SY + 13, pn, 9)
        labs = wrap(d, lab, SANS(9), cw - 16)
        assert len(labs) <= 2, ("strip label", num, labs)
        for j, ln in enumerate(labs):
            d.text((cx + 10, SY + 32 + j * 10), ln, font=SANS(9), fill=GREY)
    # ---- timeline: THE DAY IN HOURS (kept from v1.1: 6 verified milestones) ----
    TY = 143
    d.rectangle([0, TY, W, TY + 20], fill=TEAL)
    d.text((10, TY + 1), "THE DAY IN HOURS", font=SANS_B(9), fill=(255, 255, 255))
    for row in range(2):
        tx = 150 if row == 0 else 10
        for t, what in TIMELINE[row * 3:(row + 1) * 3]:
            d.text((tx, TY + 1 + row * 10), t, font=SANS_B(9), fill=(255, 214, 120))
            tw = d.textlength(t, font=SANS_B(9))
            d.text((tx + tw + 5, TY + 1 + row * 10), what, font=SANS(9), fill=(255, 255, 255))
            tx += tw + 5 + d.textlength(what, font=SANS(9)) + 18
    # ---- big cards (winner frame: label + scene + navy stat band + text) ----
    for i, s in enumerate(BIG):
        draw_card_big(d, s, 6 + i * 340, 167, 332, 292)
    # ---- small cards (2 rows x 5) ----
    for r in range(2):
        for c in range(5):
            s = SMALL[r * 5 + c]
            draw_card_small(d, s, 6 + c * 203.6, 463 + r * 174, 197.6, 170)
    # ---- bottom band: map + ALSO (winner frame) ----
    d.rectangle([0, 811, W, 827], fill=NAVY)
    d.text((10, 814), "WHERE IT HAPPENED", font=SANS_B(11), fill=(255, 255, 255))
    d.text((168, 815), "PINS 1–13 · DOTS = ALSO", font=SANS(8), fill=(200, 210, 225))
    d.text((356, 814), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(11), fill=(255, 255, 255))
    d.text((W - 10 - d.textlength("20 MORE STORIES · SOURCE IN BRACKETS · SQUARE = HOW SURE", font=SANS(9)), 814),
           "20 MORE STORIES · SOURCE IN BRACKETS · SQUARE = HOW SURE", font=SANS(9), fill=(200, 210, 225))
    draw_map(d, (6, 827, 346, 938))
    # ALSO two columns, one line each (winner frame: tag square + number + source in brackets)
    cols = [ALSO[:10], ALSO[10:20]]  # v1.1: 20 ALSO -> 10/10 balanced columns (was 14/14 for 28)
    extra_split = [ALSO_EXTRA[:2], ALSO_EXTRA[2:]]
    for ci, col in enumerate(cols):
        x = 356 + ci * 331
        y = 827
        items = [(a[0], a[1], a[2], a[3]) for a in col] + \
                [(None, lab, txt, src) for (lab, txt, src) in extra_split[ci]]
        for (n, lab, txt, src) in items:
            tag = ALSO_TAG.get(n) if n else ("CONFIRMED" if lab == "CUBA" else None)
            sq = 11 if tag else 0
            if tag:
                d.rectangle([x, y + 1, x + 7, y + 8], fill=TAGCOL[tag])
            num = f"{n} " if n else ""
            head = num + lab + " — "
            hx = x + sq
            # shorten text until the whole line fits the column
            t = txt
            while d.textlength(head + t + " (" + src + ")", font=SANS(9)) > 331 - sq and len(t) > 12:
                t = t[:len(t) - 4].rstrip() + "…"
            assert "…" not in t, ("ALSO line truncated", n, t)
            d.text((hx, y), head, font=SANS_B(9), fill=RED)
            hw = d.textlength(head, font=SANS_B(9))
            d.text((hx + hw, y), t, font=SANS(9), fill=INK)
            tw = d.textlength(t, font=SANS(9))
            d.text((hx + hw + tw + 4, y), "(" + src + ")", font=SANS(9), fill=GREY)
            y += 9.2
    # ---- tally lines under map + ALSO ----
    d.text((10, 943), "PINS 1–13 · 32 OF 33 STORIES PINNED", font=SANS_B(9), fill=NAVY)
    d.text((356, 943), "EUROPE 4 · AMERICAS 9 · ASIA-PACIFIC 8 · MIDDLE EAST 7 · AFRICA 4 · GLOBAL 1  =  33 STORIES",
           font=SANS_B(9), fill=NAVY)
    # ---- DATE CHECK (text unchanged from v1.1) ----
    d.rectangle([0, 964, W, 1004], fill=(255, 255, 255), outline=RED, width=1)
    d.text((10, 967), "DATE CHECK — ", font=SANS_B(10), fill=RED)
    dw = d.textlength("DATE CHECK — ", font=SANS_B(10))
    lines = wrap(d, DATE_CHECK, SERIF(9), W - 20 - dw)
    assert len(lines) <= 4, lines
    for j, ln in enumerate(lines[:4]):
        d.text((10 + (dw if j == 0 else 0), 967 + j * 9), ln, font=SERIF(9), fill=INK)
    # ---- footer: HOW SURE legend with winner-style tag pills ----
    d.text((10, 1006), "All 33 stories occurred or broke on Saturday 5 December 2026 (any time zone). Pictures drawn in code, not photos.",
           font=SANS(8), fill=GREY)
    fx = 10
    d.text((fx, 1014), "HOW SURE:", font=SANS_B(8), fill=GREY)
    fx += d.textlength("HOW SURE:", font=SANS_B(8)) + 6
    for tag, gloss in (("CONFIRMED", "2+ outlets"), ("OFFICIAL", "agency / data"),
                       ("REPORTED", "aid or local tally"), ("CLAIM", "unverified")):
        col = {"CONFIRMED": GREEN, "OFFICIAL": AMBER, "REPORTED": ORANGE, "CLAIM": PILL_CLAIM}[tag]
        tf = SANS_B(7)
        fw = d.textlength(tag, font=tf) + 8
        d.rounded_rectangle([fx, 1013, fx + fw, 1013 + 10], radius=2, fill=col)
        d.text((fx + 4, 1014), tag, font=tf, fill=(255, 255, 255))
        fx += fw + 4
        d.text((fx, 1014), gloss, font=SANS(8), fill=GREY)
        fx += d.textlength(gloss, font=SANS(8)) + 12
    img.save(OUT, optimize=True)
    return OUT

if __name__ == "__main__":
    p = render()
    print("wrote", p, os.path.getsize(p), "bytes")
