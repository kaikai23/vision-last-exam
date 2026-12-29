# Frontier & Classical Baseline Evaluation Log — `forensics-disguised-writer-001`

## Ground-Truth Verification
- Source: Firemaker Forensic Handwriting Collection (Netherlands Forensic Institute / University of Groningen & Radboud University, `Zenodo 1194612`, `CC-BY-4.0`, Bulacu et al. ICDAR 2003).
- Physical ground truth independently verified on all 32 raw source TIFF pages via both the printed NFI writer barcode (`990xxx`) and each subject's handwritten birthdate (`geb.dat`) and house number (`huisnr`) in the top header before strictly cropping out the entire header and footer.
- Cohort of 8 writers (`421, 427, 473, 420, 172, 516, 158, 160`) selected from a tight same-pen cluster (pen radius `0.083` in joint stroke-width + ink-intensity space) and rendered onto uniform `1440x1152` metadata-stripped PNG canvases (`4.45 MiB` total).

## Classical CV & Metadata Shortcut Audit (All `reward = 0`)
| Baseline | `disguised_to_writer` | `uppercase_to_writer` | Total | Reward |
|---|---:|---:|---:|---:|
| File-size Hungarian | 0/8 | 0/8 | 0/16 | 0 |
| Ink-density / bbox metadata | 2/8 | 1/8 | 3/16 | 0 |
| Gradient Orientation Histogram (Hungarian chi2) | 0/8 | 2/8 | 2/16 | 0 |
| Bulacu-Schomaker Edge-Hinge (Hungarian chi2) | 0/8 | 0/8 | 0/16 | 0 |
| Distance-Transform Stroke-Width (Hungarian chi2) | 0/8 | 2/8 | 2/16 | 0 |
| Ink Grayscale Intensity Histogram | 1/8 | 0/8 | 1/16 | 0 |
| Combined Texture+Hinge+SW+Ink Ensemble | 0/8 | 3/8 | 3/16 | 0 |
| SIFT Bag-of-Visual-Words (64 clusters) | 1/8 | 5/8 | 6/16 | 0 |

## Blind Airgapped Frontier Model Evaluations (Both `reward = 0`)
| Model | Effort / Budget | `uppercase_to_writer` | `disguised_to_writer` | Total | Reward |
|---|---|---:|---:|---:|---:|
| **GPT-6.3 Astra (`xhigh`)** | 9m56s, 163,858 tokens, Python/OpenCV crops | **8/8** | **2/8** | **10/16** | **0** |
| **Gemini Neon (`XHigh`)** | Sterile offline subagent, zoomed letter crops | **8/8** | **3/8** | **11/16** | **0** |

### Diagnostic Summary
Both frontier models achieved **8/8 (`100%`)** on `uppercase_to_writer` via detailed capital-letter and numeral allograph comparison — establishing clean visual legibility and unambiguous forensic separability across the exact same 8 writers. However, on `disguised_to_writer`, writers who deliberately flipped their macro writing style (e.g., upright print -> forward-slanted cursive and vice versa across `writer_4`, `writer_5`, `writer_7`, `writer_8`, `writer_3`) systematically defeated both models (`2/8` on GPT-6.3 Astra `xhigh`, `3/8` on Gemini Neon `XHigh`), leaving persistent micro-allograph discrimination under intentional adversarial disguise squarely unsolved.
