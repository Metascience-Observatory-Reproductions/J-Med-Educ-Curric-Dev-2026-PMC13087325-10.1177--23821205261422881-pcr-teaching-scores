# Reproducing data in "A Four-Step Micro-Research Closed-Loop Model via Online Spreadsheets for Molecular Biology Experimental Teaching: A Polymerase Chain Reaction (PCR) Case Study" with a random number generator

**Summary**

- All 66 cells of the supplementary workbook (`Theoretical_Score` and `Self_Confidence` for 33 students, sheet `Sheet1`) are reproduced at their printed precision by four consecutive normal draws from one NumPy `RandomState(42)`.
- The recipe is `normal(78.5, 5.2, 17)`, `normal(79.3, 6.1, 16)`, `normal(3.48, 0.62, 17)`, `normal(3.45, 0.64, 16)`: stream positions 0–65, with no gap and no spare draw.
- The paper presents these columns as the measured baseline scores of 33 enrolled students ("nonrandomized quasi-experimental study"). It does not say they were simulated.
- The group means and SDs printed in the paper's Baseline Comparison equal the workbook's summaries of these columns.

## Paper

Jing Zhang, Qiaoyun Chu. "A Four-Step Micro-Research Closed-Loop Model via Online Spreadsheets for Molecular Biology Experimental Teaching: A Polymerase Chain Reaction (PCR) Case Study". *Journal of Medical Education and Curricular Development*, 2026, volume 13, article 23821205261422881.
DOI: [10.1177/23821205261422881](https://doi.org/10.1177/23821205261422881) · Europe PMC: [PMC13087325](https://europepmc.org/article/PMC/PMC13087325)

## Dataset

The workbook `sj-xlsx-2-mde-10.1177_23821205261422881.xlsx` has one sheet with 33 rows: `Student_ID` (E01–E17 Experimental, C01–C16 Control), `Group`, `Theoretical_Score` (one decimal) and `Self_Confidence` (two decimals). `J-Med-Educ-Curric-Dev-2026-PMC13087325-10.1177--23821205261422881-pcr-teaching-scores.csv` is a transcription of it.

What the paper says:

- Abstract, Methods: "In a single-institution, nonrandomized quasi-experimental study, 33 students from Capital Medical University were assigned to either an experimental group (n = 17) using the online model or a control group (n = 16) receiving traditional instruction. Both groups completed a 20-item PCR knowledge test and a 5-item self-confidence survey before and after the intervention."
- Results, Baseline Comparison: "The experimental group had a mean theoretical score of 78.08 ± 5.04, while the control group scored 78.16 ± 5.59" and "For experimental confidence, the experimental group averaged 3.23 ± 0.58, compared to 3.50 ± 0.53 in the control group".
- Data Collection and Metrics: "For each student, total scores were calculated at both time points" (knowledge test); confidence is "each student's mean item score at each time point".
- Availability of Data and Materials: "All de-identified raw datasets used for statistical analyses (protocol completion times, approval/iteration logs, error counts, and pre-/post-test confidence scores), as well as the complete 5-point self-confidence survey instrument, are included in the Supplemental Files."
- Nothing in the article mentions simulated, synthetic or randomly generated values. The only uses of "random" concern the non-random allocation of students.

## Finding

```python
import numpy as np
rng = np.random.RandomState(42)
theory_exp  = rng.normal(78.5, 5.2, 17)     # Theoretical_Score, E01-E17   (positions  0-16)
theory_ctrl = rng.normal(79.3, 6.1, 16)     # Theoretical_Score, C01-C16   (positions 17-32)
conf_exp    = rng.normal(3.48, 0.62, 17)    # Self_Confidence,   E01-E17   (positions 33-49)
conf_ctrl   = rng.normal(3.45, 0.64, 16)    # Self_Confidence,   C01-C16   (positions 50-65)
# published = round(generated, 1) for Theoretical_Score, round(generated, 2) for Self_Confidence
```

- Each column is filled in row order: row *i* of a group is draw *i* of its block.
- The four blocks follow each other in the stream (0–65) with nothing skipped, which is what one script drawing the four columns in sequence produces.
- The parameters are round numbers (mean 78.5, SD 5.2, and so on). On a 0.1 grid the pair (79.3, 6.1) is the only one that reproduces all 16 Control scores, and (78.5, 5.2) the only one for the 17 Experimental scores (`checks.py`, item 4).
- The paper's group means and SDs are the sample statistics of the rounded values (for example 78.08 ± 5.04), not the generator parameters (`checks.py`, items 1 and 3).
- Every cell is within half a printed unit of the generated value (maximum |diff| 0.049 for `Theoretical_Score`, 0.0050 for `Self_Confidence`).
- The paper does not state that these values were simulated.

Run `python replay.py`. It prints:

```
Theoretical_Score: 33 of 33 cells reproduced at the printed precision
Self_Confidence: 33 of 33 cells reproduced at the printed precision

66 of 66 cells reproduced.
```

## Published vs generated values

Generated values are rounded to the printed precision for display; `compare.csv` holds the exact output and the differences, for all 33 rows.

<table>
<tr><th rowspan="2">Student_ID</th><th rowspan="2">Group</th><th colspan="2">Theoretical_Score</th><th colspan="2">Self_Confidence</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>E01</td><td>Experimental</td><td>81.1</td><td>81.1</td><td>2.82</td><td>2.82</td></tr>
<tr><td>E02</td><td>Experimental</td><td>77.8</td><td>77.8</td><td>3.99</td><td>3.99</td></tr>
<tr><td>E03</td><td>Experimental</td><td>81.9</td><td>81.9</td><td>2.72</td><td>2.72</td></tr>
<tr><td>E15</td><td>Experimental</td><td>69.5</td><td>69.5</td><td>4.14</td><td>4.14</td></tr>
<tr><td>E16</td><td>Experimental</td><td>75.6</td><td>75.6</td><td>3.69</td><td>3.69</td></tr>
<tr><td>E17</td><td>Experimental</td><td>73.2</td><td>73.2</td><td>2.39</td><td>2.39</td></tr>
<tr><td>C01</td><td>Control</td><td>81.2</td><td>81.2</td><td>3.66</td><td>3.66</td></tr>
<tr><td>C02</td><td>Control</td><td>73.8</td><td>73.8</td><td>3.2</td><td>3.20</td></tr>
<tr><td>C03</td><td>Control</td><td>70.7</td><td>70.7</td><td>3.02</td><td>3.02</td></tr>
<tr><td>C14</td><td>Control</td><td>75.6</td><td>75.6</td><td>2.68</td><td>2.68</td></tr>
<tr><td>C15</td><td>Control</td><td>90.6</td><td>90.6</td><td>3.97</td><td>3.97</td></tr>
<tr><td>C16</td><td>Control</td><td>79.2</td><td>79.2</td><td>4.32</td><td>4.32</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. The workbook's group summaries equal the paper's Baseline Comparison: Theoretical_Score 78.08 ± 5.04 (Experimental) and 78.16 ± 5.59 (Control); Self_Confidence 3.23 ± 0.58 and 3.50 ± 0.53.
2. Welch tests on the workbook columns give t(30.18) = −0.043, P = 0.966 (theory) and t(30.96) = −1.381, P = 0.177 (confidence). The paper reports t(30.17) = −0.040, P = 0.966 and t(30.95) = −1.389, P = 0.175. Similar, not identical (see Not explained).
3. The sample means and SDs of the unrounded draws are 78.07 / 5.04, 78.16 / 5.59, 3.23 / 0.58 and 3.50 / 0.53, against generator parameters of 78.5 / 5.2, 79.3 / 6.1, 3.48 / 0.62 and 3.45 / 0.64.
4. Only one (mean, SD) pair on a 0.1 grid reproduces each Theoretical_Score block (see Finding).
5. The Methods say the first 16 student IDs were the control group and the next 17 the experimental group. The workbook lists the Experimental IDs first, and the Experimental column is the first block of the stream.
6. The paper's pre/post summaries (not in the workbook) are arithmetically consistent: for example 78.08 + 6.72 = 84.80 (reported 84.79), and the Welch t on the knowledge gains from the printed means and SDs is 7.21 (reported 7.21). The three printed SDs imply a pre–post correlation of 0.906 (Experimental) and 0.992 (Control). These are printed-number checks only, since the post-test values are not available.

## Not explained

- **Post-test and other outcomes.** The paper's post-test knowledge and confidence, protocol time, approval, iteration and error data are not in this workbook (it holds the baseline columns only). Whether they came from the same generator could not be tested. The workbook is the only supplementary file in the folder, and the availability statement says the other raw datasets are "included in the Supplemental Files".
- **Small differences in the reported baseline t statistics** (check 2): t = −0.040 and −1.389 against −0.043 and −1.381 recomputed from the workbook (−0.051 and −1.387 from the unrounded draws). Possible explanations include a different rounding or software version; not investigated further.
- **Why the stated parameters (78.5/5.2 and 79.3/6.1) differ between groups,** and what produced the 0.1 and 0.01 rounding, is unknown.
- **The first screen only partly covered the columns.** It reported 64 of the 66 cells in four blocks and joined the Control theory scores to the last Experimental score. Recombining the stream by group, as above, reproduces all 66; the "Generator details" table below shows the screen's own blocks (for example 14 of 17 for F1B2).

## Open checks

- Obtain the other supplementary files (if any) and screen them against the same seed and stream.
- Look for an earlier version of the work (thesis, preprint, conference paper) by the same authors; none was searched for in this reproduction.
- Ask whether a script or template created the workbook (for example for the Tencent Docs form), and whether the workbook is a placeholder for the measured data.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | sj-xlsx-2-mde-10.1177_23821205261422881.xlsx [Sheet1], column 'Self_Confidence' | `np.random.seed(42)`, then `np.random.normal(3.48, 0.62, 50)` | — | 33–49 | 17 of 17 |
| F1B2 | sj-xlsx-2-mde-10.1177_23821205261422881.xlsx [Sheet1], column 'Theoretical_Score' | `np.random.seed(42)`, then `np.random.normal(79.29935491308262, 6.07306673102696, 33)` | — | 16–32 | 14 of 17 |
| F1B3 | sj-xlsx-2-mde-10.1177_23821205261422881.xlsx [Sheet1], column 'Self_Confidence' | `np.random.seed(42)`, then `np.random.normal(3.45, 0.64, 66)` | — | 50–65 | 16 of 16 |
| F1B4 | sj-xlsx-2-mde-10.1177_23821205261422881.xlsx [Sheet1], column 'Theoretical_Score' | `np.random.seed(42)`, then `np.random.normal(78.5, 5.2, 14)` | — | 0–13 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `J-Med-Educ-Curric-Dev-2026-PMC13087325-10.1177--23821205261422881-pcr-teaching-scores.csv` | the workbook's published values, transcribed |
| `replay.py` | regenerates all 66 cells with NumPy and compares them; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference per cell |
| `checks.py` | consistency checks that need no generator, plus the rechecked statistics |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This study was supported by the 2025 Annual Higher Education Scientific Research Planning Project of the China Association of Higher Education (25KC0306)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
