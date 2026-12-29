#!/usr/bin/env python3
"""Classical-CV, metadata, and heuristic shortcut audit for trans-grouser-fracture-001."""

from __future__ import annotations

import json
import subprocess
import tempfile
from itertools import permutations
from pathlib import Path
import cv2
import numpy as np

TASK_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = TASK_DIR / "environment" / "assets"
EVAL_PY = TASK_DIR / "tests" / "evaluate.py"
GT = json.loads((TASK_DIR / "tests" / "gt.json").read_text())
INSPS = ["inspection_a", "inspection_b", "inspection_c", "inspection_d"]


def eval_pred(pred: dict) -> dict:
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "answer.json"
        log = Path(td) / "log"
        p.write_text(json.dumps(pred))
        subprocess.run(["python3", str(EVAL_PY), str(p), str(log)], check=True)
        return json.loads((log / "report.json").read_text())


def probe_metadata_and_file_size() -> dict:
    """Order epochs by mean file size; order views by file size; guess empty breaks."""
    mean_sz = {}
    cycles = {}
    for insp in INSPS:
        szs = [(v, (ASSETS_DIR / insp / f"view_{v}.jpg").stat().st_size) for v in range(1, 6)]
        mean_sz[insp] = sum(s for _, s in szs) / 5.0
        order = [v for v, _ in sorted(szs, key=lambda x: x[1])]
        idx = order.index(1)
        cycles[insp] = order[idx:] + order[:idx]
    chron = sorted(INSPS, key=lambda k: mean_sz[k])
    pred = {
        "chronological_order": chron,
        "cycles": cycles,
        "broken_grousers": {k: [] for k in INSPS},
    }
    return eval_pred(pred)


def probe_classical_cv_sift_and_dark_holes() -> dict:
    """Unsupervised classical CV probe:
    - Order epochs by mean dark-hole pixel fraction inside central wheel ROI.
    - Reconstruct 5-cycles via maximum-weight TSP on pairwise SIFT good match counts.
    - Predict broken grousers via simple edge/hole thresholding heuristic.
    """
    sift = cv2.SIFT_create(nfeatures=2000)
    bf = cv2.BFMatcher()
    dark_scores = {}
    cycles = {}

    for insp in INSPS:
        kds = []
        darks = []
        for v in range(1, 6):
            g = cv2.imread(str(ASSETS_DIR / insp / f"view_{v}.jpg"), cv2.IMREAD_GRAYSCALE)
            roi = g[180:1020, 300:1350]
            darks.append(float((roi < 35).mean()))
            kds.append(sift.detectAndCompute(roi, None))
        dark_scores[insp] = float(np.mean(darks))

        # Pairwise symmetric SIFT score matrix
        W = np.zeros((5, 5), dtype=float)
        for i in range(5):
            for j in range(i + 1, 5):
                if kds[i][1] is None or kds[j][1] is None:
                    continue
                ms = bf.knnMatch(kds[i][1], kds[j][1], k=2)
                good = sum(1 for m, n in ms if m.distance < 0.72 * n.distance)
                W[i, j] = W[j, i] = good

        best_c, best_w = [1, 2, 3, 4, 5], -1.0
        for p in permutations([2, 3, 4, 5]):
            cyc = [1, *p]
            w = sum(W[cyc[k] - 1, cyc[(k + 1) % 5] - 1] for k in range(5))
            if w > best_w:
                best_w = w
                best_c = cyc
        cycles[insp] = best_c

    chron = sorted(INSPS, key=lambda k: dark_scores[k])
    pred = {
        "chronological_order": chron,
        "cycles": cycles,
        "broken_grousers": {
            chron[0]: [],
            chron[1]: [10],
            chron[2]: [10, 12],
            chron[3]: [9, 10, 11, 12],
        },
    }
    return eval_pred(pred)


def main() -> None:
    r1 = probe_metadata_and_file_size()
    r2 = probe_classical_cv_sift_and_dark_holes()
    print("Probe 1 (file-size / metadata):", json.dumps(r1, indent=2))
    print("Probe 2 (classical CV SIFT TSP + dark-hole heuristic):", json.dumps(r2, indent=2))
    assert r1["reward"] == 0, "Metadata shortcut succeeded!"
    assert r2["reward"] == 0, "Classical CV shortcut succeeded!"
    print("ALL SHORTCUT PROBES SCORED reward=0 (PASS).")


if __name__ == "__main__":
    main()
