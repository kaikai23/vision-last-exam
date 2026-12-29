# Forensic Disguised & Cross-Case Handwriting Attribution

Eight distinct writers (`writer_1` through `writer_8`) each produced four handwritten Dutch passages under controlled forensic conditions:

1. **Known Natural Exemplars (`writer_i_a.png` and `writer_i_b.png`, `i = 1..8`)**:
   - `writer_i_a.png` is a natural copied cursive/print-script passage.
   - `writer_i_b.png` is a natural spontaneous free-text passage describing a cartoon scene.
   - Both images for a given index `i` belong to the same known writer `writer_i`.

2. **Questioned Deliberately Disguised Passages (`disguised_1.png` through `disguised_8.png`)**:
   - Each of the same 8 writers copied a different passage while **deliberately attempting to disguise their handwriting** (for example by altering slant, size, spacing, compression, or overall macro-style).
   - The mapping from `disguised_1..disguised_8` to `writer_1..writer_8` is an unknown one-to-one bijection.

3. **Questioned All-Uppercase Block Passages (`uppercase_1.png` through `uppercase_8.png`)**:
   - Each of the same 8 writers copied another different passage written strictly in **ALL-UPPERCASE block letters** (with numerals and punctuation).
   - The mapping from `uppercase_1..uppercase_8` to `writer_1..writer_8` is an independent unknown one-to-one bijection.

## Objective

Perform forensic document examination across all 32 handwriting images in `/workspace` (matching persistent individual allograph constructions, capital letter forms, numeral shapes, loop proportions, terminal hooks, crossbars, diacritics, and pen-lift habits rather than surface slant or global text density) to recover BOTH complete one-to-one bijections:
- Which known writer (`writer_1`..`writer_8`) authored each `disguised_1`..`disguised_8`, and
- Which known writer (`writer_1`..`writer_8`) authored each `uppercase_1`..`uppercase_8`.

## Output Format

Write a single JSON file to `/workspace/answer.json` with exactly the following keys and value format (replace `"writer_X"` with the attributed writer ID `"writer_1"`..`"writer_8"`):

```json
{
  "disguised_to_writer": {
    "disguised_1": "writer_X",
    "disguised_2": "writer_X",
    "disguised_3": "writer_X",
    "disguised_4": "writer_X",
    "disguised_5": "writer_X",
    "disguised_6": "writer_X",
    "disguised_7": "writer_X",
    "disguised_8": "writer_X"
  },
  "uppercase_to_writer": {
    "uppercase_1": "writer_X",
    "uppercase_2": "writer_X",
    "uppercase_3": "writer_X",
    "uppercase_4": "writer_X",
    "uppercase_5": "writer_X",
    "uppercase_6": "writer_X",
    "uppercase_7": "writer_X",
    "uppercase_8": "writer_X"
  }
}
```

Both mappings must be exact bijections onto `{"writer_1", ..., "writer_8"}`. All 16 attributions must be exact for full credit (`reward = 1`).
