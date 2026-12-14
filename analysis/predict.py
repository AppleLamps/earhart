#!/usr/bin/env python3
"""One answer: the single most likely resting place, and how much of the remaining chance surrounds it.

Reads the map after the searches (out/where_final_outline.npz, the chart placed as in section 75) and the
consensus order over all variants (out/plan_all.json). The map is a flat rim, so a point estimate is weak on
its own; this script gives the point, then the areas round it that hold 10%, 25% and 50% of what remains, so
the point is read with its spread.

    python3 predict.py        # out/predict.json, out/predict.png
"""
import json
import os

import numpy as np

import where

H = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(H, "out")


def latlon(x, y):
    return (round(where.HOWLAND[0] + y / where.NM_PER_DEG, 3),
            round(where.HOWLAND[1] + x / (where.NM_PER_DEG * np.cos(np.radians(where.HOWLAND[0]))), 3))


def describe(x, y):
    r = float(np.hypot(x, y))
    b = float(np.degrees(np.arctan2(x, y)) % 360)
    return round(r, 1), round(b)


def main():
    from scipy.ndimage import uniform_filter
    z = np.load(os.path.join(O, "where_final_outline.npz"))
    after = z["after"].astype(float)
    after /= after.sum()
    prior = z["prior"].astype(float)
    prior /= prior.sum()
    xc = (where.X_EDGES[:-1] + where.X_EDGES[1:]) / 2
    yc = (where.Y_EDGES[:-1] + where.Y_EDGES[1:]) / 2
    X, Y = np.meshgrid(xc, yc)
    al, ac = where.to_line(X, Y)
    cell = where.CELL ** 2
    out = dict(grid_nm=where.CELL)

    # the densest 10 x 10 nm square (5 x 5 cells) anywhere on the map, at any alignment
    win = 5
    dens = uniform_filter(after, size=win, mode="constant") * win * win
    i, j = np.unravel_index(np.argmax(dens), dens.shape)
    lat, lon = latlon(xc[j], yc[i])
    r, b = describe(xc[j], yc[i])
    out["densest_10nm_square"] = dict(lat=lat, lon=lon, nm_from_howland=r, bearing=b, share_pct=round(100 * float(dens[i, j]), 2),
                                      across_line_nm=round(float(ac[i, j]), 1), along_line_nm=round(float(al[i, j]), 1))

    # the same at 20 and 30 nm, to show how fast the share grows with area
    for w_nm in (20, 30):
        k = int(w_nm / where.CELL)
        d = uniform_filter(after, size=k, mode="constant") * k * k
        a, c = np.unravel_index(np.argmax(d), d.shape)
        la, lo = latlon(xc[c], yc[a])
        rr, bb = describe(xc[c], yc[a])
        out["densest_%dnm_square" % w_nm] = dict(lat=la, lon=lo, nm_from_howland=rr, bearing=bb, share_pct=round(100 * float(d[a, c]), 1))

    # areas holding a share of what remains, densest first
    flat = np.sort(after.ravel())[::-1]
    cum = np.cumsum(flat)
    out["sq_nm_holding"] = {"%d%%" % (100 * q): int(round((np.searchsorted(cum, q) + 1) * cell)) for q in (0.1, 0.25, 0.5, 0.9)}

    # where the rest lies, in plain sectors
    rr = np.hypot(X, Y)
    out["shares_pct"] = dict(
        east_of_howland_meridian_before_searches=round(100 * float(prior[X > 0].sum()), 1),
        east_of_howland_meridian_now=round(100 * float(after[X > 0].sum()), 1),
        east_of_the_157_337_line_now=round(100 * float(after[ac > 0].sum()), 1),
        within_30nm_now=round(100 * float(after[rr <= 30].sum()), 1),
        within_90nm_now=round(100 * float(after[rr <= 90].sum()), 1),
        east_strip_5_to_30nm_east_of_line_40S_to_80N=round(100 * float(after[(ac >= 5) & (ac <= 30) & (al >= -40) & (al <= 80)].sum()), 1),
        north_west_rim_beyond_70nm_NNW=round(100 * float(after[(al > 70) & (ac < 0)].sum()), 1))

    plan = json.load(open(os.path.join(O, "plan_all.json")))
    out["consensus_first_square"] = plan["order"][0]
    out["consensus_first_ten"] = plan["order"][:10]
    json.dump(out, open(os.path.join(O, "predict.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "consensus_first_ten"}, indent=1))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 9))
    ax.imshow(after, origin="lower", extent=[where.X_EDGES[0], where.X_EDGES[-1], where.Y_EDGES[0], where.Y_EDGES[-1]],
              cmap="BuPu", vmax=np.quantile(after, 0.999))
    thr = {q: flat[np.searchsorted(cum, q)] for q in (0.25, 0.5)}
    ax.contour(xc, yc, after, levels=[thr[0.5], thr[0.25]], colors=["#777", "#222"], linewidths=[1, 1.5])
    s = out["densest_10nm_square"]
    sx = (s["lon"] - where.HOWLAND[1]) * where.NM_PER_DEG * np.cos(np.radians(where.HOWLAND[0]))
    sy = (s["lat"] - where.HOWLAND[0]) * where.NM_PER_DEG
    ax.add_patch(plt.Rectangle((sx - 5, sy - 5), 10, 10, fill=False, ec="red", lw=2))
    ax.plot(0, 0, "ko")
    ax.annotate("Howland", (0, 0), xytext=(-6, 0), textcoords="offset points", ha="right", va="center")
    ax.plot(*where.BAKER_XY, "ko", ms=4)
    ax.annotate("Baker", where.BAKER_XY, xytext=(6, -3), textcoords="offset points")
    ax.set_xlim(-130, 90)
    ax.set_ylim(-130, 150)
    ax.set_xlabel("nm east of Howland")
    ax.set_ylabel("nm north of Howland")
    ax.set_title("Most likely 10 nm square (red) and the areas holding 25% and 50% of what remains")
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.savefig(os.path.join(O, "predict.png"), dpi=110)


if __name__ == "__main__":
    main()
