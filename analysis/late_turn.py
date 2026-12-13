#!/usr/bin/env python3
"""A turn that comes late: what the record can and cannot say about the last leg.

Sections 81 and 84 test a one-way run that starts when the aircraft reaches the line.  A different question, raised
by an independent study in the open challenge (Vermilion 2, entries R402 to R406), is an aircraft that searches back
and forth and only later stops turning: it holds its heading after the last call at 2013 GMT, or takes one way
at 2000 GMT.  The radio tests end with the last call, so they bind such a leg weakly or not at all.

For each case, against turning back and forth to the end: flights passing every test; the same times the chance
nobody noticed and the sonar missed; the share of what remains lying more than 140 nm from Howland; and the share
inside the first 40 and first 7 squares of section 80.  Endings off the map count as unseen and unsearched.

    python3 late_turn.py        # out/late_turn.json   (about ten minutes)
"""
import csv
import json
import os

import numpy as np

import where
from where_pooled import unnoticed

H = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(H, "out")
RUNS = 4
CASES = {
    "turning back and forth to the end": {},
    "holds its heading after the last call (2013)": dict(hold_after=where.T_LAST),
    "takes 337 (north) at 2000 and keeps it": dict(hold_after=20.0, commit=(20.0, 1.0)),
    "takes 157 (south) at 2000 and keeps it": dict(hold_after=20.0, commit=(20.0, -1.0)),
    "one way north from reaching the line": dict(reversals=False, first_north=1.0),
    "one way south from reaching the line": dict(reversals=False, first_north=0.0),
}


def main():
    arr = where.arrivals()
    E = where.field()
    un = unnoticed()
    fs = np.load(os.path.join(O, "where_final_outline.npz"))["found_share"].astype(float)
    xc, yc = (where.X_EDGES[:-1] + where.X_EDGES[1:]) / 2, (where.Y_EDGES[:-1] + where.Y_EDGES[1:]) / 2
    XX, YY = np.meshgrid(xc, yc)
    far = np.hypot(XX, YY) > 140
    al, ac = where.to_line(XX, YY)
    kx = 60 * np.cos(np.radians(where.HOWLAND[0]))
    first = []
    for q in list(csv.DictReader(open(os.path.join(O, "plan_all.csv"))))[:40]:
        a0, c0 = where.to_line((float(q["lon"]) - where.HOWLAND[1]) * kx, (float(q["lat"]) - where.HOWLAND[0]) * 60)
        first.append((np.floor(al / 10) == np.floor(a0 / 10)) & (np.floor(ac / 10) == np.floor(c0 / 10)))
    in40, in7 = np.any(first, 0), np.any(first[:7], 0)
    res = {}
    for name, ch in CASES.items():
        P = dict(where.BASE, **where.CONS["consolidated"])
        P.update(ch)
        rng = np.random.default_rng(1937)
        g, off, tot = 0.0, 0.0, 0.0
        for k in range(RUNS):
            a = {s: rng.choice(v, len(v)) + rng.normal(0, 1.0, len(v)) for s, v in arr.items()}
            grid, diag = where.run(P, a, E, seed=9000 + k)
            sc = [v for kk, v in diag.items() if not kk.startswith("_")]
            inside = np.mean([v["mean_weight"] * v["share_inside_map"] for v in sc])
            total = np.mean([v["mean_weight"] for v in sc])
            g = g + grid / grid.sum() * inside
            off += total - inside
            tot += total
        post = g * un * (1 - fs)
        left = post.sum() + off
        res[name] = dict(flights_passing_every_test=tot / RUNS, all_together=left / RUNS,
                         pct_of_what_remains_beyond_140_nm=round(100 * (post[far].sum() + off) / left, 1),
                         pct_in_the_first_40_squares=round(100 * post[in40].sum() / left, 1),
                         pct_in_the_first_7_squares=round(100 * post[in7].sum() / left, 1),
                         pct_of_passing_flights_ending_off_the_map=round(100 * off / tot, 1))
        print(name, res[name], flush=True)
    ref = res["turning back and forth to the end"]
    for v in res.values():
        v["tests_against_back_and_forth"] = round(v["flights_passing_every_test"] / ref["flights_passing_every_test"], 3)
        v["all_together_against_back_and_forth"] = round(v["all_together"] / ref["all_together"], 3)
    for v in res.values():
        v["flights_passing_every_test"] = round(v["flights_passing_every_test"], 5)
        v["all_together"] = round(v["all_together"], 5)
    json.dump(dict(runs=RUNS, radio="strength 5 inside 87 nm", cases=res), open(os.path.join(O, "late_turn.json"), "w"), indent=1)
    for k, v in res.items():
        print("%-48s tests x%.2f  all x%.2f  beyond 140 nm %4.1f%%  first 40 %4.1f%%  first 7 %4.1f%%" % (
            k, v["tests_against_back_and_forth"], v["all_together_against_back_and_forth"], v["pct_of_what_remains_beyond_140_nm"],
            v["pct_in_the_first_40_squares"], v["pct_in_the_first_7_squares"]))


if __name__ == "__main__":
    main()
