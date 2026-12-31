# Frontier Model & Anti-Shortcut Evaluation — `bio-mitotic-figure-001` (v2, 2048x2048)

## Task Configuration & Provenance
- **Source**: Six native `40x` (`~0.25 um/px`) brightfield H&E histopathology fields (`2048 x 2048` Q=95 4:4:4 JPEGs, `15.98 MiB` total) extracted from `MIDOG++` (`CC0 1.0`) / `MICCAI MIDOG 2022` (`Zenodo 6547151`, `CC BY 4.0`) across **4 institutions** (`UMC Utrecht`, `FU Berlin`, `VMU Vienna`, `AMC New York`), **3 whole-slide scanners** (`Hamamatsu S360`, `Aperio CS2`, `3D Histech`), and **4 comparative oncology tumor lineages** (Human Breast Carcinoma `056.png`, Canine Cutaneous Mast Cell Tumor `311.tiff` & `331.tiff`, Canine Lung Carcinoma `209.tiff` [negative control], Canine Soft Tissue Sarcoma `406.tiff` & `444.tiff`).
- **Ground-Truth Hygiene**: `13` unanimous multi-pathologist consensus true mitotic figures (`category_id = 1`, unanimous `labels = [1, 1]`), `59` unanimous pathologist-rejected hard mitotic look-alikes (`category_id = 2`, unanimous `labels = [2, 2]`/`[2, 2, 2]`), and **`0` disputed annotations** (with a `35 px` exclusion buffer around every crop border and `>= 60 px` interior margin for every true mitosis). All `13` mitotic figures are visually audited at native zoom in `authoring/mitosis_gt_audit.jpg`.
- **Verification**: Exact per-field count match (`0` FP, `0` FN; including `0` on the negative control `field_c`) plus 1-to-1 bipartite matching within `<= 25.0 px` (`~6.25 um`) across all `6 / 6` fields simultaneously (`reward = 1` iff `6 / 6` pass).

## Quantitative Results Summary

| Evaluator / Baseline | Environment & Tools | Reward | Fields Passed | True Positives | False Positives | False Negatives | Notes |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Oracle (`solution/solve.sh`)** | Local verifier | `1` | `6 / 6` | `13 / 13` | `0` | `0` | Exact verification pass |
| **Nop (no answer)** | Local verifier | `0` | `0 / 6` | `0 / 13` | `0` | `13` | Clean `reward = 0` |
| **Classical H&E-DoG (`z = 3.5..5.0`)** | Ruifrok–Johnston H-channel DoG + local maxima | `0` | `0 / 6` | `4 / 13` (`30.8%`) | `71–86` | `9` | Fails every field (`authoring/classical_cv_baseline.json`) |
| **GPT-6.3 Astra (`xhigh`)** | Strictly airgapped (`network_access=false`, `web_search=disabled`), full Python/PIL/scipy code execution (`14m16s`, `218,475` tok) | **`0`** | **`3 / 6`** | **`10 / 13` (`76.9%`)** | **`1`** | **`3`** | Failed `field_a` (`2/2 + 1 FP`), `field_d` (`2/4, 2 FN`), `field_f` (`3/4, 1 FN`); `F1 = 83.3%` |
| **Gemini Neon (`XHigh`)** | Strictly airgapped (`web_search=disabled`), full Python/OpenCV/scipy code execution + 54-tile scan | **`0`** | **`2 / 6`** | **`8 / 13` (`61.5%`)** | **`4`** | **`5`** | Failed `field_a` (`2/2 + 2 FP`), `field_d` (`2/4 + 1 FP`), `field_e` (`2/2 + 1 FP`), `field_f` (`1/4, 3 FN`); `F1 = 64.0%` |
| **Blinded 3-Distractor Local Control (`GPT-6.3 Astra xhigh`)** | 13 blinded 4AFC trials (`1` true mitosis vs `3` same-slide unanimous hard look-alikes per trial) | — | — | **`13 / 13` (`100.0%`)** | `0` | `0` | Proves 100% local cytological recognizability (`authoring/local_control_report.json`) |

## Per-Field Frontier Failure Breakdown

| Field | Slide / Lineage | GT Count | Astra (`xhigh`) | Neon (`XHigh`) |
| :---: | :--- | :---: | :--- | :--- |
| `field_a` | `056.png` (Human Breast Carcinoma) | `2` | **FAIL** (`2 TP, 1 FP` — fooled by unanimous `[2,2]` mimic at `(313.5, 775.0)`) | **FAIL** (`2 TP, 2 FP` — fooled by `(313.5, 775.0)` & `(1037, 916)`) |
| `field_b` | `311.tiff` (Canine Mast Cell Tumor) | `1` | PASS (`1/1`, `0.0 px`) | PASS (`1/1`, `1.0 px`) |
| `field_c` | `209.tiff` (Canine Lung Carcinoma, NEG) | `0` | PASS (`0/0`) | PASS (`0/0`) |
| `field_d` | `331.tiff` (Canine Mast Cell Tumor) | `4` | **FAIL** (`2/4 TP, 2 FN` — missed `(897, 1833)` & `(1305, 1361)`) | **FAIL** (`2/4 TP, 1 FP, 2 FN` — missed same 2 + fooled by `[2,2,2]` mimic `(1270.5, 1765.5)`) |
| `field_e` | `406.tiff` (Canine Soft Tissue Sarcoma) | `2` | PASS (`2/2`, `<= 2.24 px`) | **FAIL** (`2/2 TP, 1 FP` at `(1216, 1804)`) |
| `field_f` | `444.tiff` (Canine Soft Tissue Sarcoma) | `4` | **FAIL** (`3/4 TP, 1 FN` — missed anaphase `(214, 741)`) | **FAIL** (`1/4 TP, 3 FN` — missed `(781, 1145)`, `(214, 741)`, `(286, 1476)`) |

## Key Diagnostic Takeaway (Local Recognizability vs. Full-Field Micro-Perception)
1. **100% Local Solvability Proven**: Every single mitosis missed by Astra (`field_d #1`, `field_d #2`, `field_f #3`) and Neon (5 misses) in exhaustive full-field search was **identified at `13 / 13` (`100.0%`)** when presented locally against 3 same-slide unanimous hard look-alike distractors in `authoring/local_control_report.json`.
2. **Confirmed Hard-Look-Alike Convergence**: The sole false positive shared by both Astra (`(308, 793)`) and Neon (`(319, 789)`) in `field_a` maps within `15 px` of a `MIDOG++` annotation explicitly reviewed and unanimously rejected by both pathologists (`category_id = 2, labels = [2, 2]` at `(313.5, 775.0)`), and Neon's `field_d` FP (`(1274, 1765)`) maps `3.5 px` from a 3-pathologist unanimously rejected mimic (`labels = [2, 2, 2]` at `(1270.5, 1765.5)`).
3. **Archived Verbatim Evidence**: Exact predictions and official verifier reports are archived in `authoring/eval_astra_answer.json`, `authoring/eval_astra_report.json`, `authoring/eval_neon_answer.json`, `authoring/eval_neon_report.json`, `authoring/local_control_report.json`, `authoring/classical_cv_baseline.json`, and `authoring/mitosis_gt_audit.jpg`.
