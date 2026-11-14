"""Consistency checks that need no generator (except 2 and 6, which reuse the recipe in replay.py)."""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("*-pcr-teaching-scores.csv")), encoding="utf-8")))
T = np.array([float(r["Theoretical_Score"]) for r in rows])
C = np.array([float(r["Self_Confidence"]) for r in rows])
exp, ctl = slice(0, 17), slice(17, 33)

print("1. Summaries recomputed from the workbook vs the paper (Results, Baseline Comparison)")
for name, x, pe, pc in (("Theoretical_Score", T, "78.08 ± 5.04", "78.16 ± 5.59"),
                        ("Self_Confidence", C, "3.23 ± 0.58", "3.50 ± 0.53")):
    for g, s, p in (("Experimental n=17", exp, pe), ("Control n=16", ctl, pc)):
        print(f"   {name:18s} {g:18s} workbook {x[s].mean():.2f} ± {x[s].std(ddof=1):.2f}   paper {p}")

print("\n2. Welch t-tests on the workbook columns vs the paper")
for name, x, p in (("Theoretical_Score", T, "t(30.17) = -0.040, P = 0.966"),
                   ("Self_Confidence", C, "t(30.95) = -1.389, P = 0.175")):
    a, b = x[exp], x[ctl]
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    t, pv = stats.ttest_ind(a, b, equal_var=False)
    print(f"   {name:18s} workbook t({df:.2f}) = {t:.3f}, P = {pv:.3f}   paper {p}")

print("\n3. Generator parameters vs the sample statistics of the generated draws (unrounded)")
rng = np.random.RandomState(42)
blocks = [("Theoretical_Score Experimental", rng.normal(78.5, 5.2, 17), 78.5, 5.2),
          ("Theoretical_Score Control", rng.normal(79.3, 6.1, 16), 79.3, 6.1),
          ("Self_Confidence Experimental", rng.normal(3.48, 0.62, 17), 3.48, 0.62),
          ("Self_Confidence Control", rng.normal(3.45, 0.64, 16), 3.45, 0.64)]
for n, g, m, s in blocks:
    print(f"   {n:31s} specified {m} / {s}; sample mean {g.mean():.3f}, SD {g.std(ddof=1):.3f}")
print("   The means and SDs the paper reports are the sample statistics of the (rounded) values,")
print("   not the round numbers 78.5/5.2 etc. that parameterise the draws.")

print("\n4. Uniqueness of the (mean, SD) pair on a 0.1 grid (Theoretical_Score, Control)")
z = np.random.RandomState(42).standard_normal(66)
sol = [(round(m, 1), round(s, 1)) for m in np.arange(60, 100.01, 0.1) for s in np.arange(1, 12.01, 0.1)
       if np.all(np.abs(np.round(m + s * z[17:33], 1) - T[ctl]) < 1e-9)]
print("   pairs reproducing all 16 cells exactly:", sol)
sol = [(round(m, 1), round(s, 1)) for m in np.arange(60, 100.01, 0.1) for s in np.arange(1, 12.01, 0.1)
       if np.all(np.abs(np.round(m + s * z[0:17], 1) - T[exp]) < 1e-9)]
print("   pairs reproducing all 17 Experimental cells exactly:", sol)

print("\n5. Stream bookkeeping")
print("   33 + 33 = 66 cells; the draws occupy stream positions 0-65 with no gap and no unused draw.")
print("   Row order in the workbook (E01-E17, C01-C16) is the draw order within each column.")
print("   Paper (Methods): 'first 16 for control, next 17 for experimental' by student ID; the workbook lists")
print("   the Experimental IDs first (E01-E17), then Control (C01-C16).")

print("\n6. Reported pre/post summaries (not in the workbook; arithmetic on the printed numbers only)")
for g, pre, gain, post, sdpre, sdpost, sdg, n, tp in (("Experimental", 78.08, 6.72, 84.79, 5.04, 3.98, 2.21, 17, 12.54),
                                                      ("Control", 78.16, 2.65, 80.81, 5.59, 5.69, 0.71, 16, 14.97)):
    r = (sdpre ** 2 + sdpost ** 2 - sdg ** 2) / (2 * sdpre * sdpost)
    print(f"   {g:12s} pre + gain = {pre + gain:.2f} (paper post {post}); paired t from gain SD = "
          f"{gain / (sdg / n ** 0.5):.2f} (paper {tp}); pre-post correlation implied by the three SDs = {r:.3f}")
print("   Self-confidence: 3.23 + 0.89 = %.2f (paper 4.12); 3.50 - 0.10 = %.2f (paper 3.40)" % (3.23 + .89, 3.50 - .10))
g_t = (6.72 - 2.65) / (2.21 ** 2 / 17 + 0.71 ** 2 / 16) ** 0.5
print(f"   Welch t on knowledge gains from the printed summaries = {g_t:.2f} (paper t(19.44) = 7.21)")
print("   The post-test, time, error and approval data are not in the workbook, so none of these can be")
print("   checked against raw values.")

print("\n7. Rounding")
print("   every Theoretical_Score is a multiple of 0.1:", bool(np.all(np.abs(T * 10 - np.round(T * 10)) < 1e-9)))
print("   every Self_Confidence is a multiple of 0.01:", bool(np.all(np.abs(C * 100 - np.round(C * 100)) < 1e-9)))

print("\n8. The same Welch tests on the unrounded generated draws (check 3)")
for (n1, g1, *_), (n2, g2, *_) in ((blocks[0], blocks[1]), (blocks[2], blocks[3])):
    t, pv = stats.ttest_ind(g1, g2, equal_var=False)
    print(f"   {n1.split()[0]}: t = {t:.3f}, P = {pv:.3f}")
print("   (paper: t = -0.040, P = 0.966 and t = -1.389, P = 0.175; neither version reproduces both t values exactly)")
