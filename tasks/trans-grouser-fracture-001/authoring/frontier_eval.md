# Frontier Blind Self-Evaluation — `trans-grouser-fracture-001`

All evaluations were run strictly **offline / airgapped** (`web_search = disabled`, no external network, sterile workspace containing ONLY `instruction.md` and `inspection_a..d/view_1..5.jpg`, with full Python/PIL/NumPy/OpenCV code-execution access inside the workspace).

## Summary Table

| Evaluator | Reasoning Effort | Duration | Reward | Chronological Order | 5-View Cycles | Broken Grousers | Total Components | Primary Failure Mode |
|---|---|---:|---:|---|---|---|---|---|
| **GPT-6.3 Astra** (`codex exec`) | `xhigh` | 20m 18s (301k tok) | **0** | 1/1 Exact | 4/4 Exact | **3/4** (`inspection_c` wrong) | **8/9** | **False positive**: hallucinated a structural break on intact **Grouser 14** in `inspection_c` (`[10, 11, 12, 14]` vs GT `[10, 11, 12]`) after 9× affine rib-straightening crops |
| **Gemini Neon** (`XHigh`) | `XHigh` | ~51m | **0** | 1/1 Exact | 4/4 Exact | **3/4** (`inspection_c` wrong) | **8/9** | **False negative**: completely missed the newly formed oblique-view structural break on **Grouser 11** in `inspection_c` (`[10, 12]` vs GT `[10, 11, 12]`) despite 6× super-zoom pixel forensic plates |
| Metadata / file-size probe | — | <1s | **0** | 0/1 | 0/4 | 1/4 | **1/9** | File size uncorrelated with epoch or rotation |
| Classical CV (SIFT TSP + dark-hole heuristic) | — | ~8s | **0** | 0/1 | 1/4 | 0/4 | **1/9** | Background motion / skin-tear area cannot resolve grouser numbering or rib fractures |

## Diagnostic Significance
- **Solvability & Zero Ambiguity Confirmed**: Both flagship models independently recovered the exact chronological order (`["inspection_b", "inspection_d", "inspection_a", "inspection_c"]`) and all four 5-view increasing-grouser rotational cycles across both underbelly and overhead camera poses, confirming that the geometric convention and wheel-feature stitching are 100% unambiguous.
- **Substantive Complementary Micro-Perception Failure**: On the exact core engineering task—distinguishing true full-width structural fractures across raised chevron ribs from surrounding aluminum skin cracks and holes—GPT-6.3 Astra (`xhigh`) over-called intact Grouser 14 as broken (`[10, 11, 12, 14]`), while Gemini Neon (`XHigh`) under-called the subtle new Sol-3079 Grouser 11 fracture (`[10, 12]`), proving neither model achieves reliable micro-perception on 3D metallic fracture inspection even with unrestricted Python image-processing code.
