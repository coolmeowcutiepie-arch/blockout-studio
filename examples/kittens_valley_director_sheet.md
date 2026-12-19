# Director sheet - kittens valley (example) - version 1

## 1. What you gave
- Story: Two kittens run through a valley, cross a river by a footbridge, and play around a big tree.
- Photos: none - text only

## 2. What Claude understood
Environment: 44 x 34 m, open (no walls). Frame 1280x720, 12.0 s.

### Environment and assets
| Name | Role | Shape | Size (m) | Colour | Start (x, y, z) | Moves |
|---|---|---|---|---|---|---|
| river | scenery | box | 44.00 x 3.00 x 0.01 | #3366e6 | (0.0, 0.0, 0.0) | - |
| bridge | scenery | box | 1.60 x 4.40 x 0.01 | #805433 | (0.0, 0.0, 0.0) | - |
| rail_left | scenery | box | 0.10 x 4.40 x 0.50 | #805433 | (-0.8, 0.0, 0.0) | - |
| hill_west | scenery | cone | 16.00 x 14.00 x 7.00 | #2f7d32 | (-19.0, 10.0, 0.0) | - |
| hill_east | scenery | cone | 14.00 x 16.00 x 6.00 | #2f7d32 | (19.0, -11.0, 0.0) | - |
| hill_far | scenery | cone | 22.00 x 8.00 x 9.00 | #2a6b2d | (6.0, 18.0, 0.0) | - |
| trunk0 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (8.0, 5.0, 0.0) | - |
| crown0 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (8.0, 5.0, 1.2) | - |
| trunk1 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (-10.0, 7.0, 0.0) | - |
| crown1 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (-10.0, 7.0, 1.2) | - |
| trunk2 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (8.0, -8.0, 0.0) | - |
| crown2 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (8.0, -8.0, 1.2) | - |
| trunk3 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (-5.0, 11.0, 0.0) | - |
| crown3 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (-5.0, 11.0, 1.2) | - |
| trunk4 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (-8.0, -3.0, 0.0) | - |
| crown4 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (-8.0, -3.0, 1.2) | - |
| trunk5 | scenery | cylinder | 0.30 x 0.30 x 1.20 | #805433 | (-12.0, -8.0, 0.0) | - |
| crown5 | scenery | cone | 1.80 x 1.80 x 2.50 | #33b240 | (-12.0, -8.0, 1.2) | - |
| kitten_orange | character | box | 0.20 x 0.40 x 0.25 | #f2801a | (-7.0, -6.5, 0.0) | yes |
| kitten_grey | character | box | 0.20 x 0.40 x 0.25 | #999999 | (-8.8, -7.4, 0.0) | yes |

### Assumptions Claude made
- Valley floor 44 x 34 m, river 3 m wide running east-west, footbridge 1.6 m wide in the middle
- Kittens are about 0.2 x 0.4 x 0.25 m and can run up to 5.5 m/s
- Hills and trees are rough cones: they set the scale and the horizon, not the final look

## 3. Story beats
| Time | What happens |
|---|---|
| 0.0 s | The orange kitten runs from the south bank toward the footbridge, the grey kitten chases close behind |
| 2.2 s | Orange crosses the bridge, grey follows 0.7 s later |
| 3.8 s | Both race across the north bank to the big tree |
| 5.2 s | Orange circles the tree once with grey chasing on the same circle |
| 9.7 s | Orange breaks away to the east bank, grey stops under the tree |
| 11.5 s | They turn to face each other |

## 4. Camera
| Shot | Time | Lens | Position / movement | Looks at | Keeps in frame | Motion |
|---|---|---|---|---|---|---|
| 1 | 0.0-2.2 s | 34 mm | moves (-10.0, -11.0, 3.2) -> (-8.0, -10.0, 2.5) | (-7.5, -6.6, 0.1) -> (-3.0, -4.0, 0.3) | kitten_orange, kitten_grey | eased |
| 2 | 2.2-3.8 s | 28 mm | (5.5, -0.5, 0.8) | (0.0, 0.0, 0.3) | kitten_orange, kitten_grey | eased |
| 3 | 3.8-5.2 s | 35 mm | moves (6.0, -3.0, 3.5) -> (9.0, -1.0, 3.5) | kitten_orange | kitten_orange, kitten_grey | eased |
| 4 | 5.2-5.7 s | 24 mm | moves (0.9, 8.8, 3.2) -> (0.2, 3.3, 3.2) | (5.3, 6.5, 0.2) -> (5.0, 4.4, 0.2) | kitten_orange, kitten_grey | constant speed |
| 5 | 5.7-6.2 s | 24 mm | moves (0.2, 3.3, 3.2) -> (3.1, -1.3, 3.2) | (5.0, 4.4, 0.2) -> (6.1, 2.6, 0.2) | kitten_orange, kitten_grey | constant speed |
| 6 | 6.2-6.7 s | 24 mm | moves (3.1, -1.3, 3.2) -> (8.3, -3.0, 3.2) | (6.1, 2.6, 0.2) -> (8.1, 1.9, 0.2) | kitten_orange, kitten_grey | constant speed |
| 7 | 6.7-7.2 s | 24 mm | moves (8.3, -3.0, 3.2) -> (13.4, -0.9, 3.2) | (8.1, 1.9, 0.2) -> (10.1, 2.7, 0.2) | kitten_orange, kitten_grey | constant speed |
| 8 | 7.2-7.7 s | 24 mm | moves (13.4, -0.9, 3.2) -> (15.9, 3.9, 3.2) | (10.1, 2.7, 0.2) -> (11.1, 4.6, 0.2) | kitten_orange, kitten_grey | constant speed |
| 9 | 7.7-8.2 s | 24 mm | moves (15.9, 3.9, 3.2) -> (14.8, 9.2, 3.2) | (11.1, 4.6, 0.2) -> (10.6, 6.6, 0.2) | kitten_orange, kitten_grey | constant speed |
| 10 | 8.2-8.7 s | 24 mm | moves (14.8, 9.2, 3.2) -> (10.5, 12.6, 3.2) | (10.6, 6.6, 0.2) -> (9.0, 7.9, 0.2) | kitten_orange, kitten_grey | constant speed |
| 11 | 8.7-9.2 s | 24 mm | moves (10.5, 12.6, 3.2) -> (5.0, 12.4, 3.2) | (9.0, 7.9, 0.2) -> (6.8, 7.9, 0.2) | kitten_orange, kitten_grey | constant speed |
| 12 | 9.2-9.7 s | 24 mm | moves (5.0, 12.4, 3.2) -> (0.9, 8.8, 3.2) | (6.8, 7.9, 0.2) -> (5.3, 6.5, 0.2) | kitten_orange, kitten_grey | constant speed |
| 13 | 9.7-12.0 s | 26 mm | (7.0, -1.5, 2.4) | (7.0, 3.8, 0.3) | kitten_orange, kitten_grey | eased |

## 5. Lighting (for the video prompt)
Late afternoon sun, low from the west-south-west, warm golden light, long soft shadows on the grass, cool blue shadows, pale sky, the river catching the sky Note: the Blender blockout itself uses one neutral studio light; this lighting is NOT in the .blend.

## 6. What the code did
- Round 1: 2 problem(s) found: [overlap] 'river' and 'hill_west' are inside each other; [frame] shot 3: 'kitten_orange' is hidden behind 'crown0'
- Round 2: 1 problem(s) found: [frame] shot 3: 'kitten_orange' is tiny in the picture (1.8% of the width, needs 3%)
- Round 3: script ran and all logic checks passed
- Claude looked at the preview frames and approved them.
- Blender built the scene, rendered 5 preview stills and the video in 95 s.
- Claude tokens used: 41,230

## 7. Limits for this run
- No logic warnings left.
- Blocks show position, size, facing and timing - not body pose, faces or materials.
