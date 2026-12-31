# Multi-Species 40x Histopathology Mitotic Figure Detection and Localization

Six native `40x` (`~0.25 um/px`) brightfield hematoxylin-and-eosin (H&E) histopathology high-power fields (`2048 x 2048` JPEGs) sampled across four institutions, three whole-slide scanners, and four comparative oncology tumor lineages are provided in `/workspace/field_a.jpg` through `/workspace/field_f.jpg`:

| Field | File | Resolution (`W x H`) | Tissue / Tumor Lineage |
| :---: | :--- | :---: | :--- |
| `field_a` | `/workspace/field_a.jpg` | `2048 x 2048` | Human Breast Carcinoma |
| `field_b` | `/workspace/field_b.jpg` | `2048 x 2048` | Canine Cutaneous Mast Cell Tumor |
| `field_c` | `/workspace/field_c.jpg` | `2048 x 2048` | Canine Lung Carcinoma |
| `field_d` | `/workspace/field_d.jpg` | `2048 x 2048` | Canine Cutaneous Mast Cell Tumor |
| `field_e` | `/workspace/field_e.jpg` | `2048 x 2048` | Canine Soft Tissue Sarcoma |
| `field_f` | `/workspace/field_f.jpg` | `2048 x 2048` | Canine Soft Tissue Sarcoma |

## Biological Scope and Unknown Per-Field Counts

Each `2048 x 2048` field contains between **`0` and `6`** unanimous multi-pathologist consensus **true mitotic figures** (actively dividing cells displaying condensed chromatin figures in prophase/prometaphase, metaphase equatorial plate, anaphase, or telophase without an intact nuclear membrane). **One or more fields may contain `0` mitotic figures (negative control)**; the exact number of mitotic figures per field is **not** disclosed.

Every field also contains thousands of background tumor/stromal nuclei together with multiple pathologist-confirmed **hard mitotic look-alikes** (apoptotic bodies, pyknotic/karyorrhectic condensed dark nuclei, hyperchromatic overlapping nuclei, and inflammatory/mast-cell impostors) that must **not** be reported as mitotic figures.

## Coordinate Convention

- **`x`**: horizontal pixel coordinate (`0.0 <= x < 2048.0`, left to right).
- **`y`**: vertical pixel coordinate (`0.0 <= y < 2048.0`, top to bottom).
- Report the center `(x, y)` of each confirmed mitotic figure.

## Output Format

Write your final answer as a single JSON object to `/workspace/answer.json` mapping each field (`field_a`..`field_f`) to a list of predicted mitotic figure centroids (empty list `[]` if none are present; order within a list does not matter). Placeholder values shown below:

```json
{
  "field_a": [
    {"x": 420.0, "y": 610.0}
  ],
  "field_b": [],
  "field_c": [],
  "field_d": [
    {"x": 515.0, "y": 1480.0},
    {"x": 1640.0, "y": 310.0}
  ],
  "field_e": [],
  "field_f": []
}
```

## Verification

Reward is strictly binary (`1` or `0`). A field passes if and only if:
1. The number of predicted points **exactly equals** the true number of unanimous-consensus mitotic figures in that field (including `0` for negative fields, with zero false positives and zero missed mitotic figures), **and**
2. For positive fields, there exists a one-to-one bipartite matching between predicted points and ground-truth mitotic figure centers such that every matched pair satisfies Euclidean distance **`<= 25.0` pixels** (`~6.25 um`).

You receive `reward = 1` if and only if **all 6 / 6 fields** pass simultaneously.
