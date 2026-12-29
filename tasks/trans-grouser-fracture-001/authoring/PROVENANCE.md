# Provenance & Ground Truth Verification — `trans-grouser-fracture-001`

## 1. Source Data
- **Platform**: NASA Planetary Data System (PDS) Imaging Node (`https://planetarydata.jpl.nasa.gov/img/data/msl/`)
- **Instrument**: Mars Science Laboratory (MSL) Curiosity — Mars Hand Lens Imager (MAHLI), RDR `DRCX` (`1632x1200` RGB JPEGs, pixel-exact re-encode stripping EXIF/PDS headers).
- **License**: Public Domain (NASA/JPL-Caltech/MSSS, U.S. Government Work).
- **Selected Target**: Curiosity Left-Middle (LM) wheel across 4 Full MAHLI Wheel Imaging (FMWI) inspection campaigns (5 views each = 20 images, `6.21 MiB` total):
  1. `MSLMHL_0015` Sol 1591 (`1591MH0002640000601678E01_DRCX` .. `1694E01_DRCX`, `ROVER_MOTION_COUNTER` drive `2256..2280`, underbelly pose): **0** broken grousers.
  2. `MSLMHL_0015` Sol 1641 (`1641MH0002640000602970E01_DRCX` .. `2986E01_DRCX`, `ROVER_MOTION_COUNTER` drive `2472..2496`, underbelly pose): **grousers `[10, 12]`** first broken.
  3. `MSLMHL_0022` Sol 2407 (`2407MH0007700010900379E01_DRCX` .. `0395E01_DRCX`, `ROVER_MOTION_COUNTER` drive `1408..1432`, overhead pose, reverse roll): **grousers `[10, 12]`** broken (grouser 10 closed in top-down view, full fracture visible in oblique side view; grouser 11 intact).
  4. `MSLMHL_0028` Sol 3078–3079 (`3078MH0007700011101374E01_DRCX` + `3079MH0007700011101430E01_DRCX` .. `1442E01_DRCX`, `ROVER_MOTION_COUNTER` drive `1444..1468`, overhead pose): **grousers `[10, 11, 12]`** broken (grouser 11 fracture visible both top-down and in side-wall view).

## 2. Independent Engineering Ground Truth
- **Grouser numbering & structural fracture records**: Independently published by the NASA JPL MSL Wheel Wear Engineering Team in Rankin et al. (2022), *"Mars Curiosity Rover Wheel Wear: Operational Experience After 26 km of Driving,"* IEEE Aerospace Conference (Figs. 2, 13, 16, 17, 18 and Table 3).
- **Cyclic wheel ordering**: Independently verified from three orthogonal sources:
  1. NASA PDS `.LBL` `ROVER_MOTION_COUNTER` drive-step encoder sequences (`+6` drive increments per step ≈ `72°` = `1/5` wheel revolution);
  2. Visual tracking of the `J-P-L` Morse-code odometry panel (top-to-bottom `J -> P -> L` in underbelly poses `E1, E2` and right-to-left `J -> P -> L` in overhead poses `E3, E4`) and numbered grouser landmarks (`10` above `11` above `12` in Rankin Fig. 16, `12` left of `11` left of `10` in Rankin Figs. 17–18), confirming that chronological drive order `0..4` exposed decreasing grouser indices in `E1, E2, E3` (increasing cycle `[0, 4, 3, 2, 1]`) and increasing grouser indices in `E4` (increasing cycle `[0, 1, 2, 3, 4]`);
  3. Pairwise SIFT wheel-tread displacement vectors confirming monotonic circumferential progression.

## 3. Anti-Shortcut & Hygiene Verification
- Zero EXIF/XMP/PDS comments or timestamps in shipped JPEGs.
- Zero human faces (`strict_zero_face`).
- Both inspection folder names (`inspection_a..d`) and per-epoch view indices (`view_1..5`) are independently shuffled with non-trivial, distinct permutations (`authoring/mapping.json`).
- Camera pose changes across epochs (2 underbelly, 2 overhead), and Sol 3078–3079 spans two illumination conditions, defeating simple brightness/shadow sorting.
