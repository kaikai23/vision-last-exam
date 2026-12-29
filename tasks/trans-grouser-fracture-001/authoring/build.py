#!/usr/bin/env python3
"""Deterministic builder for trans-grouser-fracture-001 from NASA PDS MSL MAHLI imagery.

Source: NASA PDS Imaging Node (Planetary Data System), Mars Science Laboratory (MSL)
MAHLI RDR DRCX images of Curiosity's Left-Middle (LM) wheel across 4 Full MAHLI Wheel
Imaging (FMWI) epochs documented in Rankin et al. (2022), IEEE Aerospace Conference:
  - Epoch 1 (Sol 1591, MSLMHL_0015): 0 broken grousers
  - Epoch 2 (Sol 1641, MSLMHL_0015): grousers 10, 12 broken
  - Epoch 3 (Sol 2407, MSLMHL_0022): grousers 10, 12 broken (overhead pose, reverse roll)
  - Epoch 4 (Sol 3078-3079, MSLMHL_0028): grousers 10, 11, 12 broken (overhead pose)
"""

from __future__ import annotations

import json
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

SRC_DIR = Path("/tmp/vle_build/rover/lm_20")
TASK_DIR = Path("/Users/yifei/Documents/gemini/大bench理论/vision-last-exam/tasks/trans-grouser-fracture-001")
ASSETS_DIR = TASK_DIR / "environment" / "assets"
AUDIT_DIR = Path("/tmp/vle_build/rover/audit")

# Verified against NASA PDS .LBL ROVER_MOTION_COUNTER drive steps, Rankin et al. (2022)
# Figs. 2, 13, 16, 17, 18, and pairwise visual + SIFT tread overlap tracking.
# Each epoch's `inc_order` gives the source frame indices (0..4) advancing in the
# direction of INCREASING grouser index (J -> P -> L -> 1 -> 2 -> ... -> 19 -> J).
EPOCHS = [
    {
        "canonical_name": "E1_sol1591",
        "sol": "1591",
        "pds_volume": "MSLMHL_0015",
        "pose": "underbelly",
        "files": [
            "E1_1591_0_1591MH0002640000601678E01_DRCX.jpg",
            "E1_1591_1_1591MH0002640000601682E01_DRCX.jpg",
            "E1_1591_2_1591MH0002640000601686E01_DRCX.jpg",
            "E1_1591_3_1591MH0002640000601690E01_DRCX.jpg",
            "E1_1591_4_1591MH0002640000601694E01_DRCX.jpg",
        ],
        # Verified directly against Morse J-P-L top->bottom order and Rankin Fig. 16 (10 above 11 above 12):
        # Chronological 0->1->2->3->4 moves features downward, exposing DECREASING grouser indices;
        # thus INCREASING grouser index (J->P->L->1->...->19) is 0->4->3->2->1.
        "inc_order": [0, 4, 3, 2, 1],
        "broken_grousers": [],
    },
    {
        "canonical_name": "E2_sol1641",
        "sol": "1641",
        "pds_volume": "MSLMHL_0015",
        "pose": "underbelly",
        "files": [
            "E2_1641_0_1641MH0002640000602970E01_DRCX.jpg",
            "E2_1641_1_1641MH0002640000602974E01_DRCX.jpg",
            "E2_1641_2_1641MH0002640000602978E01_DRCX.jpg",
            "E2_1641_3_1641MH0002640000602982E01_DRCX.jpg",
            "E2_1641_4_1641MH0002640000602986E01_DRCX.jpg",
        ],
        # Same underbelly geometry and roll direction as E1: increasing grouser index is 0->4->3->2->1.
        "inc_order": [0, 4, 3, 2, 1],
        "broken_grousers": [10, 12],
    },
    {
        "canonical_name": "E3_sol2407",
        "sol": "2407",
        "pds_volume": "MSLMHL_0022",
        "pose": "overhead",
        "files": [
            "E3_2407_0_2407MH0007700010900379E01_DRCX.jpg",
            "E3_2407_1_2407MH0007700010900383E01_DRCX.jpg",
            "E3_2407_2_2407MH0007700010900387E01_DRCX.jpg",
            "E3_2407_3_2407MH0007700010900391E01_DRCX.jpg",
            "E3_2407_4_2407MH0007700010900395E01_DRCX.jpg",
        ],
        # Chronological 0->1->2->3->4 moves wheel features leftward (decreasing grouser index);
        # increasing grouser index (J->P->L->1->...->19) is therefore 0->4->3->2->1.
        "inc_order": [0, 4, 3, 2, 1],
        "broken_grousers": [10, 12],
    },
    {
        "canonical_name": "E4_sol3079",
        "sol": "3078-3079",
        "pds_volume": "MSLMHL_0028",
        "pose": "overhead",
        "files": [
            "E4_3079_0_3078MH0007700011101374E01_DRCX.jpg",
            "E4_3079_1_3079MH0007700011101430E01_DRCX.jpg",
            "E4_3079_2_3079MH0007700011101434E01_DRCX.jpg",
            "E4_3079_3_3079MH0007700011101438E01_DRCX.jpg",
            "E4_3079_4_3079MH0007700011101442E01_DRCX.jpg",
        ],
        "inc_order": [0, 1, 2, 3, 4],
        "broken_grousers": [10, 11, 12],
    },
]


def canonicalize_cycle(cycle: list[int]) -> list[int]:
    idx = cycle.index(1)
    return cycle[idx:] + cycle[:idx]


def main() -> None:
    rng = random.Random(20261229)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    (TASK_DIR / "tests").mkdir(parents=True, exist_ok=True)
    (TASK_DIR / "authoring").mkdir(parents=True, exist_ok=True)

    # Shuffle the 4 epochs into inspection_a..d (ensure non-trivial permutation)
    labels = ["inspection_a", "inspection_b", "inspection_c", "inspection_d"]
    ep_indices = [0, 1, 2, 3]
    rng.shuffle(ep_indices)
    # ep_indices[k] is the chronological epoch index assigned to labels[k]
    label_for_epoch = {ep_idx: labels[k] for k, ep_idx in enumerate(ep_indices)}
    chronological_order = [label_for_epoch[i] for i in range(4)]

    cycles: dict[str, list[int]] = {}
    broken_grousers: dict[str, list[int]] = {}
    mapping_record: dict[str, object] = {
        "seed": 20261229,
        "chronological_order": chronological_order,
        "inspections": {},
    }

    total_bytes = 0
    contact_rows = []

    for label, ep_idx in zip(labels, ep_indices):
        ep = EPOCHS[ep_idx]
        insp_dir = ASSETS_DIR / label
        insp_dir.mkdir(parents=True, exist_ok=True)

        # Permute the 5 source frames into view_1.jpg .. view_5.jpg
        perm = [0, 1, 2, 3, 4]
        while True:
            rng.shuffle(perm)
            src_to_view = {src_idx: v + 1 for v, src_idx in enumerate(perm)}
            cand_cycle = canonicalize_cycle([src_to_view[s] for s in ep["inc_order"]])
            # Ensure non-identity, non-reverse, and distinct cycles across all 4 epochs
            if cand_cycle != [1, 2, 3, 4, 5] and cand_cycle != [1, 5, 4, 3, 2] and cand_cycle not in cycles.values():
                break

        canon_cycle = cand_cycle

        cycles[label] = canon_cycle
        broken_grousers[label] = list(ep["broken_grousers"])

        view_map = {}
        row_thumbs = []
        for v_idx, src_idx in enumerate(perm, start=1):
            src_path = SRC_DIR / ep["files"][src_idx]
            im = Image.open(src_path).convert("RGB")
            # Re-encode purely from raw RGB pixels to strip all EXIF/XMP/comment chunks
            arr = np.asarray(im)
            clean = Image.fromarray(arr, mode="RGB")
            out_path = insp_dir / f"view_{v_idx}.jpg"
            clean.save(out_path, format="JPEG", quality=92, optimize=True, subsampling=1)
            sz = out_path.stat().st_size
            total_bytes += sz
            view_map[f"view_{v_idx}.jpg"] = {
                "source_file": ep["files"][src_idx],
                "source_frame_idx": src_idx,
                "size": list(clean.size),
                "bytes": sz,
            }
            thumb = clean.resize((400, 294), Image.Resampling.LANCZOS)
            draw = ImageDraw.Draw(thumb)
            draw.rectangle([0, 0, 400, 26], fill=(0, 0, 0))
            draw.text((8, 6), f"{label}/view_{v_idx} ({ep['canonical_name']}[{src_idx}])", fill=(255, 255, 0))
            row_thumbs.append(thumb)

        row_img = Image.new("RGB", (400 * 5, 294))
        for i, t in enumerate(row_thumbs):
            row_img.paste(t, (i * 400, 0))
        contact_rows.append(row_img)

        mapping_record["inspections"][label] = {
            "canonical_name": ep["canonical_name"],
            "chronological_rank": ep_idx + 1,
            "sol": ep["sol"],
            "pds_volume": ep["pds_volume"],
            "pose": ep["pose"],
            "increasing_grouser_cycle": canon_cycle,
            "broken_grousers": ep["broken_grousers"],
            "views": view_map,
        }

    # Save audit contact sheet
    sheet = Image.new("RGB", (2000, 294 * 4))
    for r, row in enumerate(contact_rows):
        sheet.paste(row, (0, r * 294))
    sheet.save(AUDIT_DIR / "shuffled_20_audit.jpg", quality=90)

    gt = {
        "chronological_order": chronological_order,
        "cycles": cycles,
        "broken_grousers": broken_grousers,
    }
    (TASK_DIR / "tests" / "gt.json").write_text(json.dumps(gt, indent=2) + "\n")
    (TASK_DIR / "authoring" / "mapping.json").write_text(json.dumps(mapping_record, indent=2) + "\n")

    print(f"Built trans-grouser-fracture-001 assets: 20 JPEGs, total = {total_bytes / (1024*1024):.2f} MiB")
    print("GT =", json.dumps(gt, indent=2))


if __name__ == "__main__":
    main()
