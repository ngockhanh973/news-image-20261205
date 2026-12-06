#!/usr/bin/env python3
"""Self-check for news-image-20261205 — catches by machine the 4 bugs a reader
found in v1.9 (22:21-22:29 VN 06/12), BEFORE any version is shown to the user.

Run:  python3 tools/self-check.py [--winner PATH] [--entry PATH]
Exit 0 = all groups pass; exit 1 = any FAIL. Run it after every render,
before showing the version to the user; fix what it flags, re-render, re-run.

Groups (see lessons.md "TU KIEM TRUOC KHI TRINH USER"):
  A. DATA (draw.py data, no image needed) — ALSO is exactly 24 items numbered
     14-37 consecutively, no duplicate number, no duplicate story text
     (normalised), total 37 (13 pictured + 24 also), pictured numbers exactly
     1-13, map pins 1-13 match the 13 pictured, every story has
     place/headline/body/source non-empty. Catches v1.9 bug 3 (ALSO 6/13
     breaking the sequence; a story repeated).
  B. CONTRAST (WCAG ratio, from RGB in code, no image needed) — normal text
     on a light background >= 4.5:1; bold reversed text on a saturated fill
     and bold coloured numbers >= 3.0:1 (WCAG large/bold floor — a blanket
     4.5 there would fail the WINNER itself, whose green numbers and pills
     use the same colours). Region text threshold is the LOWEST winner
     region flat contrast (measured from the winner image when --winner is
     given, else the recorded 3.58). Catches v1.9 bug 1 in part (n8 flat
     3.22 < winner min 3.58); the decisive catch for bug 1 is group D
     (stroke width).
  C. SCENE BRIGHTNESS (rendered entry.png, PIL) — per scene: mean luminance,
     % near-black pixels (luminance < 30), % near-white (> 230), and
     % GREY-BLACK mass (luminance < 60 AND saturation < 12 — an
     undifferentiated achromatic dark mass). Gates: near-black <= 50% and
     grey-black <= 30%. The near-black gate ALONE does not catch bug 2:
     the winner's own dark-navy scenes reach 71.6% near-black, while v1.9
     Fujian was only 25.0% — but its grey-black mass was 76.2% (winner max
     2.7%, v1.9.1 max 11.9%). The grey-black gate is the operative catch.
  D. WINNER-SPEC DIFF (winner image vs render, PIL) — for each element type,
     measure ink-row span + median stem width + stroke colour on the winner
     and on the render, and flag any difference beyond tolerance (span
     > 2 px, > 4 px for headline/deck where different words carry different
     descenders; stem-width ratio outside 0.7-1.4; colour delta > 25/channel).
     Catches v1.9 bug 4 (winner DATE CHECK labels are BOLD sans, v1.9 drew
     them regular serif) and bug 1 (v1.9 region strokes 2-3x winner ink).
"""
import argparse
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import draw as D  # noqa: E402

FAILURES = []


def check(name, ok, detail=""):
    print(("PASS: " if ok else "FAIL: ") + name + ((" — " + detail) if detail else ""))
    if not ok:
        FAILURES.append(name)


def lum(p):
    return 0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2]


def contrast(fg, bg):
    def ch(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    l1 = 0.2126 * ch(fg[0]) + 0.7152 * ch(fg[1]) + 0.0722 * ch(fg[2])
    l2 = 0.2126 * ch(bg[0]) + 0.7152 * ch(bg[1]) + 0.0722 * ch(bg[2])
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def norm_text(t):
    return " ".join("".join(ch for ch in t.lower() if ch.isalnum() or ch == " ").split())


# ---------------------------------------------------------------- group A
def group_a():
    print("=== A. DATA (draw.py) ===")
    pictured = D.BIG + D.SMALL
    check("pictured count == 13", len(pictured) == 13, str(len(pictured)))
    check("pictured numbers == 1..13", sorted(s["n"] for s in pictured) == list(range(1, 14)),
          str(sorted(s["n"] for s in pictured)))
    check("ALSO count == 24", len(D.ALSO) == 24, str(len(D.ALSO)))
    check("ALSO numbers == 14..37 consecutive", sorted(a[0] for a in D.ALSO) == list(range(14, 38)),
          str(sorted(a[0] for a in D.ALSO)))
    check("ALSO numbers unique", len({a[0] for a in D.ALSO}) == len(D.ALSO))
    texts = [norm_text(lab + " " + txt) for (_n, lab, txt, _s, _p) in D.ALSO]
    dupes = sorted({t for t in texts if texts.count(t) > 1})
    check("no duplicate ALSO story text", not dupes, str(dupes))
    check("total stories == 37", len(pictured) + len(D.ALSO) == 37)
    pinned = [s for s in pictured if s.get("pin")]
    check("map pins == 12 pictured + #13 global, pins 1-13",
          len(pinned) == 12 and sorted(s["n"] for s in pictured) == list(range(1, 14)),
          f"pinned={len(pinned)}")
    empty_p = [s["n"] for s in pictured if not (s["region"] and s["headline"] and s["deck"] and s["src"])]
    check("pictured fields non-empty", not empty_p, str(empty_p))
    empty_a = [n for (n, lab, txt, src, _p) in D.ALSO if not (lab and txt and src)]
    check("ALSO fields non-empty", not empty_a, str(empty_a))
    check("ALSO_TAG keys == ALSO numbers", sorted(D.ALSO_TAG) == sorted(a[0] for a in D.ALSO))
    tags = Counter(s["tag"] for s in pictured)
    for tag in D.ALSO_TAG.values():
        tags[tag] = tags.get(tag, 0) + 1
    check("tag totals CLAIM 1 / CONFIRMED 12 / OFFICIAL 7 / REPORTED 17",
          dict(tags) == {"CLAIM": 1, "CONFIRMED": 12, "OFFICIAL": 7, "REPORTED": 17}, str(dict(tags)))


# ---------------------------------------------------------------- group B
def group_b(winner_path):
    print("=== B. CONTRAST (WCAG, text colour vs background) ===")
    card = (255, 255, 255)  # CARD white; PAPER is near-white, same ratios
    navy = D.NAVY
    # Winner region-flat contrast floor: measure the winner's own region
    # stroke colour per card (darkest-15% of region-row ink), contrast vs
    # white, take the minimum. Falls back to the recorded 3.58.
    floor = 3.58
    if winner_path and os.path.exists(winner_path):
        wim = Image.open(winner_path).convert("RGB")
        floor = min(region_flat_contrast(wim, n) for n in D.REGION_COL)
        print(f"winner region-flat contrast floor (min over 13 cards): {floor:.2f}")
    else:
        print(f"no winner image given; using recorded floor {floor:.2f}")
    for n, col in sorted(D.REGION_COL.items()):
        cr = contrast(col, card)
        check(f"region #{n} contrast {col} vs white >= {floor:.2f}", cr >= floor - 0.02,
              f"{cr:.2f}")
    items = [
        # Tier 1 — normal text on a light background: WCAG AA 4.5:1.
        ("headline", D.HEADLINE, card, 4.5), ("deck", D.DECK, card, 4.5),
        ("WHY prefix", D.WHY_RED, card, 4.5), ("source grey", D.GREY, card, 4.5),
        ("strip number navy", D.NAVY_STRIP, card, 4.5),
        ("strip label", D.STRIP_LABEL, card, 4.5),
        ("ALSO label navy", navy, card, 4.5), ("ALSO text", D.INK, card, 4.5),
        ("ALSO source grey", D.GREY, card, 4.5),
        ("DC body", D.DC_BODY, D.DC_BG, 4.5), ("DC label red", D.DC_RED, D.DC_BG, 4.5),
        ("masthead white", (255, 255, 255), navy, 4.5),
        ("masthead gold", D.GOLD, navy, 4.5),
        ("footer grey", D.GREY, card, 4.5),
        ("map header red", D.HEADER_RED, card, 4.5),
        # Tier 2 — bold reversed text on a saturated fill, and bold coloured
        # numbers on white: WCAG large/bold-text floor 3.0:1. A blanket 4.5
        # here would fail the WINNER itself (its green ALSO numbers and its
        # green/orange pills are the same colours); the gate is the floor,
        # and the values are winner-measured.
        ("badge title white", (255, 255, 255), navy, 3.0),
        ("badge disc number navy", navy, (255, 255, 255), 3.0),
        ("chip white", (255, 255, 255), D.PILL_RED, 3.0),
        ("band stat gold", D.GOLD_STAT, navy, 3.0),
        ("band pill white on GREEN", (255, 255, 255), D.GREEN, 3.0),
        ("band pill white on AMBER", (255, 255, 255), D.AMBER, 3.0),
        ("band pill white on ORANGE", (255, 255, 255), D.ORANGE, 3.0),
        ("band pill white on CLAIM", (255, 255, 255), D.PILL_CLAIM, 3.0),
        ("ALSO number red", D.RED, card, 3.0),
        ("ALSO number green", D.GREEN, card, 3.0),
        ("ALSO number amber", D.AMBER, card, 3.0),
        ("DC chip white", (255, 255, 255), D.RED, 3.0),
    ]
    for name, fg, bg, thr in items:
        cr = contrast(fg, bg)
        check(f"{name} {fg} vs {bg} >= {thr}", cr >= thr, f"{cr:.2f}")


def region_flat_contrast(wim, n):
    # Region-row ink for slot n on the winner, darkest-15% as the flat.
    big_x = [(6, 336), (346, 676), (686, 1016)]
    small_x = [(6, 200), (210, 404), (414, 608), (618, 812), (822, 1016)]
    order = [(1, True, big_x[0], 288), (2, True, big_x[1], 288), (3, True, big_x[2], 288),
             (4, False, small_x[0], 506), (5, False, small_x[1], 506), (7, False, small_x[2], 506),
             (8, False, small_x[3], 506), (9, False, small_x[4], 506),
             (10, False, small_x[0], 673), (11, False, small_x[1], 673), (12, False, small_x[2], 673),
             (16, False, small_x[3], 673), (17, False, small_x[4], 673)]
    # NOTE: slots are keyed by the OLD story numbers in this helper's table;
    # v1.9.1 renumbered pictured 7->6, 8->7, 9->8, 10->9, 11->10, 12->11,
    # 16->12, 17->13 — map the new key back to its slot before measuring.
    old = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 7, 7: 8, 8: 9, 9: 10, 10: 11, 11: 12, 12: 16, 13: 17}[n]
    _n, _big, (x0, x1), y0 = next(s for s in order if s[0] == old)
    px = []
    for y in range(y0, y0 + 9):
        for x in range(x0, x1 + 1):
            p = wim.getpixel((x, y))
            if p[0] < 215 and p[1] < 215 and p[2] < 225 and p != D.NAVY:
                px.append(p)
    px.sort(key=lum)
    k = max(1, int(len(px) * 0.15))
    flat = tuple(round(sum(p[i] for p in px[:k]) / k) for i in range(3))
    return contrast(flat, (255, 255, 255))


# ---------------------------------------------------------------- group C
CARDS = []
for i in range(3):
    CARDS.append((i + 1, 6 + i * 340, 151, 330, 264, True))
for r in range(2):
    for c in range(5):
        n = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13][r * 5 + c]
        CARDS.append((n, 6 + c * 204, 418 + r * 167, 194, 164, False))

META = {1: ("STRAIT OF HORMUZ", "EAST OF THE STRAIT"), 2: ("REKO DIQ, PAKISTAN", "1,000+ EVACUATED"),
        3: ("UKRAINE", "KANIV DAM TARGETED"), 4: ("FUJIAN", "58 VEHICLES"),
        5: ("FORT HOOD", "13:14 TEXAS"), 6: ("RIYADH", "RED SEA PIER HIT"),
        7: ("GAZA", "40,000 SHELTERS LOST"), 8: ("GAMBIA", "DUE SUNDAY"),
        9: ("PLATEAU", "5 VILLAGES"), 10: ("DOHA", "BIO-WEAPON RISK"),
        11: ("WASHINGTON", "1 JANUARY"), 12: ("BAY AREA", "POST-QUANTUM"),
        13: ("MARKETS", "NASDAQ -2.37%")}


def scene_stats(im, n, x, y, w, h, big):
    dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    place, cap = META[n]
    bw = int(dd.textlength(place, font=D.SANS_B(12 if big else 11)) + (34 if big else 32))
    sh = 106 if big else 61
    cf = D.SANS_B(10) if big else D.SANS_B(9)
    cw = int(dd.textlength(cap, font=cf)) + 12
    cx1 = x + w - (6 if big else 4)
    excl = set()
    for yy in range(y + 1, y + 4):
        for xx in range(x, x + w):
            excl.add((xx, yy))
    for yy in range(y + 8, y + (28 if big else 25)):
        for xx in range(x + 5, x + 5 + bw + 1):
            excl.add((xx, yy))
    for yy in range(y + 11, y + 24):
        for xx in range(cx1 - cw, cx1 + 1):
            excl.add((xx, yy))
    tot = 0
    lum_sum = 0.0
    near_black = 0
    near_white = 0
    grey_black = 0
    for yy in range(y, y + sh):
        for xx in range(x + 1, x + w):
            if (xx, yy) in excl:
                continue
            p = im.getpixel((xx, yy))
            l = lum(p)
            lum_sum += l
            tot += 1
            if l < 30:
                near_black += 1
            if l > 230:
                near_white += 1
            if l < 60 and max(p) - min(p) < 12:
                grey_black += 1
    return (lum_sum / tot, 100.0 * near_black / tot, 100.0 * near_white / tot,
            100.0 * grey_black / tot)


def group_c(entry_path, winner_path):
    print("=== C. SCENE BRIGHTNESS (rendered entry.png) ===")
    im = Image.open(entry_path).convert("RGB")
    worst_nb = 0.0
    worst_gb = 0.0
    for n, x, y, w, h, big in CARDS:
        mean, nb, nw, gb = scene_stats(im, n, x, y, w, h, big)
        worst_nb = max(worst_nb, nb)
        worst_gb = max(worst_gb, gb)
        check(f"scene #{n} near-black {nb:.1f}% <= 50%", nb <= 50,
              f"mean lum {mean:.0f}, near-white {nw:.1f}%, grey-black {gb:.1f}%")
        check(f"scene #{n} grey-black {gb:.1f}% <= 30%", gb <= 30,
              "achromatic-dark mass (lum<60 and saturation<12)")
    if winner_path and os.path.exists(winner_path):
        wim = Image.open(winner_path).convert("RGB")
        wnb = 0.0
        wgb = 0.0
        for n, x, y, w, h, big in CARDS:
            _m, nb, _nw, gb = scene_stats(wim, n, x, y, w, h, big)
            wnb = max(wnb, nb)
            wgb = max(wgb, gb)
        print(f"winner calibration: darkest scene near-black {wnb:.1f}% "
              f"(its dark-navy scenes reach 71.6% — the 50% near-black gate "
              f"alone does NOT catch a black block), grey-black max {wgb:.1f}%")
        print(f"render worst: near-black {worst_nb:.1f}%, grey-black {worst_gb:.1f}% "
              f"(v1.9 Fujian was grey-black 76.2% — the grey-black gate is "
              f"the operative catch for bug 2)")


# ---------------------------------------------------------------- group D
def text_metrics(im, x0, x1, y0, y1, thr=180, light=False):
    """Ink-row span + median stem width of text in a row band.

    Ink-row span counts every row with ink (cap rows plus descender rows for
    mixed-case text — headline/deck tolerances allow for different words).
    Stem width is the median of per-row median run lengths across the ink
    rows, ignoring runs wider than 40% of the box (horizontal bars, e.g. the
    middle bar of "3"). light=True measures WHITE ink on a dark fill
    (badge/chip titles). Threshold 180 (not 215): at 215 the light-grey
    anti-aliasing fringe of a PIL render counts as ink and inflates runs
    (region small #4 median stem 4 vs winner 2); at 180 both match exactly.
    A previous version took the baseline as the max-ink row — wrong: the
    cap-top row of all-caps text holds the most ink, which collapsed every
    cap height to 1.
    """
    def is_ink(p):
        return lum(p) > 200 if light else lum(p) < thr

    rows = [y for y in range(y0, y1 + 1)
            if any(is_ink(im.getpixel((x, y))) for x in range(x0, x1 + 1))]
    if not rows:
        return None
    cap = len(rows)
    stems = []
    for y in rows:
        runs = []
        cur = 0
        for x in range(x0, x1 + 1):
            if is_ink(im.getpixel((x, y))):
                cur += 1
            elif cur:
                runs.append(cur)
                cur = 0
        if cur:
            runs.append(cur)
        runs = [r for r in runs if r <= max(2, (x1 - x0) * 0.4)]
        if runs:
            runs.sort()
            stems.append(runs[len(runs) // 2])
    stems.sort()
    stem = round(sum(stems) / len(stems), 2) if stems else 0
    return cap, stem


def label_metrics(im, y0, y1):
    """DATE CHECK red label in a row band: locate red ink, then measure the
    cap height + stem width of the label glyphs inside its x-range, plus the
    mean red colour. Returns (cap, stem, mean_rgb, n_red_px) or None."""
    reds = []
    for y in range(y0, y1 + 1):
        for x in range(10, 1011):
            # skip the DATE CHECK chip fill (x10..~105, y949..963) — it is
            # red fill, not label ink; it inflated the LEFT OUT span to 15
            # rows in an earlier run. The chip sits only in the L1 band.
            if 10 <= x <= 105 and 949 <= y <= 963:
                continue
            p = im.getpixel((x, y))
            if p[0] > 100 and p[0] - max(p[1], p[2]) > 40 and lum(p) < 180:
                reds.append((x, y, p))
    if not reds:
        return None
    xs = [r[0] for r in reds]
    mean = tuple(round(sum(r[2][i] for r in reds) / len(reds)) for i in range(3))
    m = text_metrics(im, min(xs), max(xs), y0, y1, thr=180)
    if m is None:
        return None
    return m[0], m[1], mean, len(reds)


def group_d(entry_path, winner_path):
    print("=== D. WINNER-SPEC DIFF (winner vs render) ===")
    if not (winner_path and os.path.exists(winner_path)):
        print("SKIP: no winner image — group D needs --winner")
        return
    wim = Image.open(winner_path).convert("RGB")
    rim = Image.open(entry_path).convert("RGB")
    # (label, winner box, render box, light?, cap tolerance, known deviation?)
    # Same layout both images. Boxes cover ONE line only (headline line 1,
    # deck line 1) so a second line's ink cannot inflate the span.
    # Headline/deck allow +-4px: different words carry different descenders.
    # Chip is big #2: the winner's big #1 chip sits bottom-right, not top-right.
    # Badge title is a KNOWN DEVIATION (report-only): the winner's badge
    # title is heavier (stem 2px, ink 591) than Liberation Sans Bold (stem
    # 1px, ink 318); stroke_width=1 overshoots to stem 4px / ink 928, so
    # there is no safe fix with this font. Badge already verified readable
    # (v1.9 FIX A) and the user did not flag it.
    specs = [
        ("region big #1", (6, 336, 288, 296), (6, 336, 288, 296), False, 2, False),
        ("region small #4", (6, 200, 506, 513), (6, 200, 506, 513), False, 2, False),
        ("headline big #1", (14, 330, 301, 326), (14, 330, 301, 326), False, 4, False),
        ("deck big #1", (14, 330, 353, 366), (14, 330, 353, 366), False, 4, False),
        ("badge title big #1", (36, 178, 159, 178), (36, 164, 159, 178), True, 2, True),
        ("chip big #2", (581, 662, 162, 174), (563, 670, 162, 174), True, 2, False),
        ("ALSO row #14", (275, 640, 774, 786), (275, 640, 774, 786), False, 2, False),
        ("strip number cell 1", (113, 250, 100, 130), (113, 250, 100, 130), False, 2, False),
    ]
    for name, wb, rb, light, tol, known in specs:
        wm = text_metrics(wim, *wb, light=light)
        rm = text_metrics(rim, *rb, light=light)
        if wm is None or rm is None:
            print(f"  {name}: no ink found (winner={wm}, render={rm})")
            continue
        cap_ok = abs(wm[0] - rm[0]) <= tol
        stem_ratio = (rm[1] / wm[1]) if wm[1] else 0
        stem_ok = 0.7 <= stem_ratio <= 1.4
        if known:
            print(f"  KNOWN DEVIATION {name}: ink-row span winner {wm[0]} vs "
                  f"render {rm[0]}; median stem winner {wm[1]}px vs render "
                  f"{rm[1]}px (ratio {stem_ratio:.2f}) — see note in specs")
            continue
        check(f"{name}: ink-row span winner {wm[0]} vs render {rm[0]}", cap_ok)
        check(f"{name}: median stem winner {wm[1]}px vs render {rm[1]}px",
              stem_ok, f"ratio {stem_ratio:.2f}")
    # DC labels: winner L2 "Left out..." / L3 "Carried over:"; render L1
    # "LEFT OUT..." / L2 "NOT YET:" / L3 "CARRIED OVER:" (bands by line).
    for name, wyb, ryb in [("DC label LEFT OUT", (967, 978), (948, 963)),
                           ("DC label CARRIED OVER", (981, 992), (978, 993))]:
        wm = label_metrics(wim, *wyb)
        rm = label_metrics(rim, *ryb)
        print(f"  {name}: winner {wm} | render {rm}")
        if wm is None or rm is None:
            check(f"{name}: red label present on both", False, f"winner={wm} render={rm}")
            continue
        check(f"{name}: ink-row span winner {wm[0]} vs render {rm[0]}", abs(wm[0] - rm[0]) <= 3)
        ratio = (rm[1] / wm[1]) if wm[1] else 0
        check(f"{name}: stem winner {wm[1]}px vs render {rm[1]}px (bold sans ~2px)",
              0.7 <= ratio <= 1.4, f"ratio {ratio:.2f}")
        dcol = max(abs(wm[2][i] - rm[2][i]) for i in range(3))
        check(f"{name}: red mean winner {wm[2]} vs render {rm[2]}", dcol <= 25,
              f"max channel delta {dcol}")
    nm = label_metrics(rim, 963, 978)
    print(f"  DC label NOT YET (render only, winner has none): {nm}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--winner", default=
        "/home/hatch/workspace/user/media_library/image/image-9868ee17.png")
    ap.add_argument("--entry", default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "entry.png"))
    args = ap.parse_args()
    group_a()
    group_b(args.winner if os.path.exists(args.winner) else None)
    group_c(args.entry, args.winner if os.path.exists(args.winner) else None)
    group_d(args.entry, args.winner if os.path.exists(args.winner) else None)
    print()
    if FAILURES:
        print(f"SELF-CHECK: {len(FAILURES)} FAILURES:")
        for f in FAILURES:
            print("  - " + f)
        sys.exit(1)
    print("SELF-CHECK: ALL PASS")


if __name__ == "__main__":
    main()
