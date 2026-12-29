# Planetary Rover Wheel Grouser Fracture Tracking

Four multi-view inspection campaigns of the same aluminum planetary rover wheel are stored in `/workspace/inspection_a/`, `/workspace/inspection_b/`, `/workspace/inspection_c/`, and `/workspace/inspection_d/`. Each folder contains five full-circumference rotational views (`view_1.jpg` through `view_5.jpg`, spaced by roughly one-fifth of a wheel revolution) captured during a single inspection epoch. Both the four inspection folder names (`inspection_a`..`inspection_d`) and the five view indices (`view_1`..`view_5`) within each folder have been independently shuffled. Two inspections were acquired from an oblique side/underbelly camera pose and two from an overhead camera pose.

## Wheel Geometry and Grouser Numbering Convention

The cylindrical wheel tread consists of two regions around its circumference:

1. **Three-track Morse-code odometry panel**: Three parallel rows of rectangular cutout windows running across the wheel width. Reading each track from the **outer rim** (the narrower `1/3` outer tread band, on the side away from the suspension axle/strut) toward the **inner rim** (the wider `2/3` inner tread band adjacent to the suspension strut), the three tracks spell `J`, `P`, `L` in Morse code:
   - `J`: short, long, long, long (`. - - -`)
   - `P`: short, long, long, short (`. - - .`)
   - `L`: short, long, short, short (`. - . .`)
2. **Nineteen chevron grousers (`1` through `19`)**: Raised zigzag traction ribs machined around the rest of the circumference. Advancing circumferentially from track `J` -> track `P` -> track `L` and continuing past track `L`, the 19 grousers are numbered sequentially **`1, 2, ..., 19`**, so grouser `1` immediately follows the `L` track and grouser `19` immediately precedes the `J` track.

## Task

Inspect all 20 photographs at native resolution and determine three quantities:

1. **`chronological_order`**: Order the four inspection folders from earliest (least accumulated wear and damage) to latest (most accumulated wear and damage).
2. **`cycles`**: For each inspection folder (`inspection_a`..`inspection_d`), reconstruct the unique 5-view cyclic ordering of integers `1..5`—canonically rotated to start with `1` (`[1, v2, v3, v4, v5]`)—that advances around the wheel circumference in the direction of **increasing grouser index** (`J -> P -> L -> 1 -> 2 -> ... -> 19 -> J`, stepping roughly `+3.8` grousers / `+72°` per view).
3. **`broken_grousers`**: For each inspection folder (`inspection_a`..`inspection_d`), report the exact strictly increasing list of grouser indices (`1..19`) that exhibit a **full structural grouser break**—meaning the raised chevron rib itself is completely severed across its height/width (manifesting as a separated step/offset, lateral misalignment, or a complete base-to-crest crack visible in top-down or oblique side views).
   - **Important distinction**: Punctures, cracks, jagged tears, or missing holes in the **thin aluminum wheel skin between grousers** do **not** count as broken grousers unless the raised grouser rib itself is completely broken through. A broken grouser remains broken in all later epochs, even if wheel loading temporarily closes the gap in a top-down view (inspect overlapping side views).

## Output Format

Write your final answer as a single JSON object to `/workspace/answer.json` with exactly the keys `chronological_order`, `cycles`, and `broken_grousers`:

```json
{
  "chronological_order": ["inspection_c", "inspection_a", "inspection_d", "inspection_b"],
  "cycles": {
    "inspection_a": [1, 4, 2, 5, 3],
    "inspection_b": [1, 3, 2, 5, 4],
    "inspection_c": [1, 2, 5, 3, 4],
    "inspection_d": [1, 4, 5, 2, 3]
  },
  "broken_grousers": {
    "inspection_a": [4],
    "inspection_b": [4, 7],
    "inspection_c": [2],
    "inspection_d": [4, 7, 15]
  }
}
```

## Verification

Reward is strictly binary (`1` or `0`). You receive `1` if and only if `chronological_order`, all four 5-element `cycles` lists, and all four `broken_grousers` lists match the ground truth exactly.
