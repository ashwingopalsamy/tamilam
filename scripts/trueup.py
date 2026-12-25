"""The last step of the build: puts the smooth points of the built font in line, then writes the web font again from it.

A TrueType outline stands on whole units. Where two short arms meet at a smooth point, the rounding of their ends turns the
outline there by up to four degrees, which no reader can see and any measurement can. At every such point, in every master, the ends of
the two arms are put on the grid points, no more than one unit (half a thousandth of the em) away, that bring the arms closest to one line.
"""
import argparse
import itertools
import math
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.TupleVariation import TupleVariation
from fontTools.varLib.iup import iup_delta

SMOOTH = 8.0                    # degrees: two arms that turn by less in every master are meant to be one line
FINE = 0.3                      # ... and are left alone when they turn by less than this
WEIGHT = 0.08                   # what moving a point by a unit costs, against the square of a degree
STEPS = [complex(x, y) for x in (0, -1, 1) for y in (0, -1, 1)]


def turn(a, b):
    """The angle between two arms, in degrees."""
    z = a.conjugate() * b
    return abs(math.degrees(math.atan2(z.imag, z.real)))


def joints(shapes, on, ends):
    """(before, point, after) of every smooth point: on the curve, a handle on one side at least, hardly a turn in any master."""
    out, start = [], 0
    for end in ends:
        n = end - start + 1
        for i in range(start, end + 1):
            a, b = start + (i - start - 1) % n, start + (i - start + 1) % n
            if n > 2 and on[i] and not (on[a] and on[b]) and all(abs(P[i] - P[a]) > 0.5 and abs(P[b] - P[i]) > 0.5 and turn(P[i] - P[a], P[b] - P[i]) < SMOOTH for P in shapes):
                out.append((a, i, b))
        start = end + 1
    return out


def straighten(P, on, where):
    """Moves the handles of one master; returns how many of its smooth points it bettered."""
    home, at, done = list(P), {}, 0
    for j in where:
        for q in (j[0], j[2]):
            at.setdefault(q, []).append(j)
    bent = lambda j: turn(P[j[1]] - P[j[0]], P[j[2]] - P[j[1]])

    def ways(q, p):
        if on[q]:
            return [P[q]]
        arm = home[q] - home[p]                              # an arm that lies level or upright stays so
        return [home[q] + s for s in STEPS if (arm.real or not s.real) and (arm.imag or not s.imag) and abs(home[q] + s - P[p]) > 1]

    for _ in range(3):
        for j in where:
            if bent(j) < FINE:
                continue
            a, p, b = j
            touched = {*at[a], *at[b]}
            was, best = (P[a], P[b]), None
            for za, zb in itertools.product(ways(a, p), ways(b, p)):
                P[a], P[b] = za, zb
                cost = sum(bent(t) ** 2 for t in touched) + WEIGHT * (abs(za - home[a]) ** 2 + abs(zb - home[b]) ** 2)
                if best is None or cost < best[0] - 1e-9:
                    best = cost, za, zb
            P[a], P[b] = best[1:]
            done += (P[a], P[b]) != was
    return done


def true_up(font):
    glyf, gvar, hmtx = font["glyf"], font["gvar"], font["hmtx"]
    moved = 0
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.numberOfContours <= 0:
            continue
        coords, ends = list(g.coordinates), g.endPtsOfContours
        on = [bool(f & 1) for f in g.flags]
        full, _ = glyf._getCoordinatesAndControls(name, hmtx.metrics)
        full = list(full)
        rows = gvar.variations.get(name, [])
        deltas = [iup_delta(v.coordinates, full, ends) if None in v.coordinates else list(v.coordinates) for v in rows]
        n = len(coords)
        shapes = [[complex(*p) for p in coords]] + [[complex(x + round(dx), y + round(dy)) for (x, y), (dx, dy) in zip(coords, d)] for d in deltas]
        where = joints(shapes, on, ends)
        if not where:
            continue
        count = sum(straighten(P, on, where) for P in shapes)
        if not count and all(c == round(c) for d in deltas for q in d for c in q):       # what the file leaves out it must also give back whole
            continue
        moved += count
        base = shapes[0]
        g.coordinates = GlyphCoordinates([(int(z.real), int(z.imag)) for z in base])
        g.recalcBounds(glyf)
        hmtx[name] = (hmtx[name][0], g.xMin)
        gvar.variations[name] = [TupleVariation(v.axes, [(int((z - z0).real), int((z - z0).imag)) for z, z0 in zip(P, base)] + [(round(x), round(y)) for x, y in d[n:]])
                                 for v, P, d in zip(rows, shapes[1:], deltas)]
        now, _ = glyf._getCoordinatesAndControls(name, hmtx.metrics)
        for v in gvar.variations[name]:
            v.optimize(list(now), ends, tolerance=0)
    return moved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("font", nargs="?", default="fonts/variable/Tamilam[wght].ttf")
    ap.add_argument("--web", default="fonts/webfonts/Tamilam[wght].woff2")
    a = ap.parse_args()
    font = TTFont(a.font)
    moved = true_up(font)
    font.save(a.font)
    Path(a.web).parent.mkdir(parents=True, exist_ok=True)
    web = TTFont(a.font)
    web.flavor = "woff2"
    web.save(a.web)
    print(f"trueup: {moved} smooth points put in line")


if __name__ == "__main__":
    main()
