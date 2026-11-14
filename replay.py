"""Regenerate the PCR-course workbook values (Theoretical_Score, Self_Confidence) with NumPy only.

One program, seeded once, four consecutive normal draws (legacy RandomState):
    rng = np.random.RandomState(42)
    theory_exp  = rng.normal(78.5, 5.2, 17)    # Experimental group, stream positions  0-16
    theory_ctrl = rng.normal(79.3, 6.1, 16)    # Control group,      stream positions 17-32
    conf_exp    = rng.normal(3.48, 0.62, 17)   # Experimental group, stream positions 33-49
    conf_ctrl   = rng.normal(3.45, 0.64, 16)   # Control group,      stream positions 50-65
Theoretical_Score is printed to 1 decimal, Self_Confidence to 2 decimals.
Writes compare.csv and exits non-zero unless every cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = next(HERE.glob("*-pcr-teaching-scores.csv"))

rng = np.random.RandomState(42)
theory = np.concatenate([rng.normal(78.5, 5.2, 17), rng.normal(79.3, 6.1, 16)])
conf = np.concatenate([rng.normal(3.48, 0.62, 17), rng.normal(3.45, 0.64, 16)])

rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
assert len(rows) == 33

def cmp(pub, gen, step):
    d = pub - gen
    return repr(gen), ("0" if d == 0 else f"{d:.2e}"), abs(d) <= step / 2 + 1e-9

out, ok, n = [], {"Theoretical_Score": 0, "Self_Confidence": 0}, 0
for i, r in enumerate(rows):
    rec = {"Student_ID": r["Student_ID"], "Group": r["Group"]}
    for col, gen, step in (("Theoretical_Score", theory[i], 0.1), ("Self_Confidence", conf[i], 0.01)):
        pub = float(r[col])
        g, d, good = cmp(pub, float(gen), step)
        rec[f"{col}_published"], rec[f"{col}_generated"], rec[f"{col}_diff"] = r[col], g, d
        ok[col] += good
    out.append(rec)
    n += 1

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, k in ok.items():
    print(f"{col}: {k} of {n} cells reproduced at the printed precision")
total = sum(ok.values())
print(f"\n{total} of {2 * n} cells reproduced.")
sys.exit(0 if total == 2 * n else 1)
