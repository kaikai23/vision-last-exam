# Frontier & Classical Baseline Evaluation Log — `art-pompeii-fresco-001`

## Ground-Truth Verification
- Source: **RePAIR** (*"Re-assembling the past: The RePAIR dataset and benchmark for real world 2D and 3D puzzle solving"*, NeurIPS 2024 Datasets & Benchmarks Track, Italian Institute of Technology & Pompeii Archaeological Park; `Zenodo 15800029`, `CC-BY-SA-4.0`).
- Selected two visually rich Roman wall frescoes with substantial WWII plaster erosion and missing mortar gaps:
  - `panel_a`: `puzzle_0000016_RP_group_15` (17 real fragments; leaping golden stag in red lozenge + yellow/red floral frieze + green vine & berries; anchor `a_01` = central stag fragment).
  - `panel_b`: `puzzle_0000003_RP_group_3` (12 real fragments; yellow Roman bird + blue rosette + red ribbon border + dark dado; anchor `b_01` = central blue-green stem fragment).
- Round-trip verification from the delivered rotated RGBA PNGs back onto the assembled canvases matches the original archaeological composites to `0.736/255` (`panel_a`) and `0.716/255` (`panel_b`) mean absolute pixel error (`2.24 MiB` total unpacked).

## Classical CV & Baseline Audit (All `reward = 0`)
| Baseline | `panel_a` | `panel_b` | Total | Reward |
|---|---:|---:|---:|---:|
| Zero-pose baseline (`angle=0, dx=0, dy=0`) | 0/16 | 0/11 | 0/27 | 0 |
| Pairwise SIFT Lowe-ratio matching to anchor | 0/16 | 0/11 | 0/27 | 0 |

## Blind Airgapped Frontier Model Evaluations (Both `reward = 0`)
| Model | Effort / Budget | `panel_a` | `panel_b` | Total | Reward |
|---|---|---:|---:|---:|---:|
| **GPT-6.3 Astra (`xhigh`)** | 45m59s, 348,078 tokens, 145 scripts/previews | **13/16** | **7/11** | **20/27** | **0** |
| **Gemini Neon (`XHigh`)** | ~1h40m, sterile offline subagent, visual previews | **4/16** | **1/11** | **5/27** | **0** |

### Diagnostic Summary
- **Gemini Neon (`XHigh`)** placed five anchor-adjacent fragments (`a_02, a_05, a_06, a_12, b_06`) accurately within `0.3–2.7°` and `2.8–14.0 px` purely from visual pigment/crack cues, confirming the coordinate and rotation conventions are unambiguous and human-solvable, yet suffered severe global misassembly across eroded gaps (`5/27`, `reward = 0`).
- **GPT-6.3 Astra (`xhigh`)** spent nearly 46 minutes and 348k tokens — even constructing a 2D FFT resampling-periodicity detector (`lattice.py`) to recover fragment orientations modulo `90°` — yet still failed **7 of 27 fragments** (`20/27`, `reward = 0`): inverting the right-hand green garland/dado cluster (`a_13, a_14`) upside-down by `180°` (`298–363 px` error) plus `a_15` (`129 px` error) in `panel_a`, and rotating three red-ribbon fragments (`b_02, b_05, b_09`) by `90°` (`660–834 px` error) plus sliding `b_11` by `85 px` in `panel_b`.
