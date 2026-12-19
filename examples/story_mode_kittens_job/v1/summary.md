# Director sheet - 2026-12-19_2023_two-kittens-running-in-a-valle - version 1

## 1. What you gave
- Story (what you typed): two kittens running in a valley with river
- Photos: none - text only
- Mode: Story (Claude invented the world and story)

## 2. The story Claude wrote (expanded from what you typed)
Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.

### The director's plan (written by Claude before any code)
## Plan

**Story: "The Stepping Stones"**
Two kittens live in a green valley split by a winding river: bold, orange **Ginger** and careful, grey **Smokey**. A yellow **Butterfly** drifts down the west bank and Ginger decides she must catch it. Both kittens race north along the bank after it.

- **Beginning:** the kittens tumble after the butterfly through the grass.
- **Middle:** the butterfly crosses the river. Ginger skids to a stop at the water's edge and hesitates. Smokey spots the line of stepping stones, hops across them one by one, and Ginger follows with a nervous bounding leap.
- **End:** the butterfly lands on a pink flower beside a boulder. The kittens creep up and sit side by side, watching it. It lifts off, they chase it a little way up the slope, then sit and watch it vanish over the hills in the golden evening light.

**Place and landmarks**
- The valley floor is green, with the river running north–south in a gentle S-curve through the middle. The river is built from five slightly rotated blue slabs.
- Domed hills (squashed spheres) close the valley on the west, east and north, leaving a gap where the river exits.
- There are cone-and-trunk pine trees on both banks and boulders on the banks and in the water.
- Four stepping stones cross at y≈2. The pink flower and boulder sit on the east bank at (6, 5.5).

**Movement**
- The kittens walk and hop (lift) on the stones. Ginger hesitates at the bank from t=11 to 15.
- The butterfly flies with changing heights, lands on the flower from t=20 to 24, then climbs away.

**Camera (kittens are small, so shots are close and low)**
1. 0–5 s: low, 28–30 mm, tracking the kittens' start through the grass.
2. 5–11 s: from the river side, 35 mm, tracking Ginger as she runs along the bank.
3. 11–16 s: from the west bank, 45 mm, Ginger hesitating while Smokey starts across.
4. 16–20 s: low, 26 mm, from the south, sliding along the stones as both cross.
5. 20–24 s: 40 mm over-the-shoulder from the south-east as the kittens creep up and the butterfly lands.
6. 24–28 s: 35 mm tracking the kittens' chase.
7. 28–32 s: a rising pull-back, 40 mm, showing the kittens small in the big valley.

**Lighting:** late-afternoon golden hour, low sun from the west, long soft shadows, warm light on the grass and cool blue water.

## 3. What Claude understood
Environment: 44 x 36 m, open (no walls). Frame 1280x720, 32.0 s.

### Environment and assets
| Name | Role | Shape | Size (m) | Colour | Start (x, y, z) | Moves |
|---|---|---|---|---|---|---|
| River0 | scenery | box | 4.60 x 7.90 x 0.10 | #3366e6 | (2.5, -14.0, 0.0) | - |
| River1 | scenery | box | 4.60 x 7.90 x 0.10 | #3366e6 | (1.5, -6.0, 0.0) | - |
| River2 | scenery | box | 4.60 x 7.90 x 0.10 | #3366e6 | (0.0, 2.0, 0.0) | - |
| River3 | scenery | box | 4.60 x 7.90 x 0.10 | #3366e6 | (-1.5, 10.0, 0.0) | - |
| River4 | scenery | box | 4.60 x 3.90 x 0.10 | #3366e6 | (-0.5, 16.0, 0.0) | - |
| RiverRock1 | scenery | sphere | 1.00 x 1.00 x 0.60 | #999999 | (1.2, -6.5, 0.1) | - |
| RiverRock2 | scenery | sphere | 0.80 x 0.70 x 0.50 | #999999 | (0.2, 7.5, 0.1) | - |
| Stone0 | scenery | cylinder | 0.80 x 0.80 x 0.15 | #999999 | (-1.6, 2.0, 0.1) | - |
| Stone1 | scenery | cylinder | 0.80 x 0.80 x 0.15 | #999999 | (-0.5, 2.4, 0.1) | - |
| Stone2 | scenery | cylinder | 0.80 x 0.80 x 0.15 | #999999 | (0.7, 2.0, 0.1) | - |
| Stone3 | scenery | cylinder | 0.80 x 0.80 x 0.15 | #999999 | (1.9, 2.3, 0.1) | - |
| HillW1 | scenery | cone | 8.00 x 14.00 x 7.00 | #33b240 | (-18.0, -5.0, 0.0) | - |
| HillW2 | scenery | cone | 8.00 x 14.00 x 9.00 | #33b240 | (-18.0, 10.0, 0.0) | - |
| HillE1 | scenery | cone | 8.00 x 14.00 x 8.00 | #33b240 | (18.0, -5.0, 0.0) | - |
| HillE2 | scenery | cone | 8.00 x 14.00 x 10.00 | #33b240 | (18.0, 10.0, 0.0) | - |
| HillN1 | scenery | cone | 9.00 x 8.00 x 8.00 | #33b240 | (-9.0, 19.0, 0.0) | - |
| HillN2 | scenery | cone | 9.00 x 8.00 x 9.00 | #33b240 | (9.0, 19.0, 0.0) | - |
| HillS1 | scenery | cone | 12.00 x 6.00 x 5.00 | #33b240 | (-12.0, -18.0, 0.0) | - |
| HillS2 | scenery | cone | 12.00 x 6.00 x 5.00 | #33b240 | (12.0, -18.0, 0.0) | - |
| Trunk0 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (-9.0, -3.0, 0.0) | - |
| Pine0 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (-9.0, -3.0, 2.0) | - |
| Trunk1 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (-11.0, 3.0, 0.0) | - |
| Pine1 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (-11.0, 3.0, 2.0) | - |
| Trunk2 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (-8.0, 8.0, 0.0) | - |
| Pine2 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (-8.0, 8.0, 2.0) | - |
| Trunk3 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (-10.0, -9.0, 0.0) | - |
| Pine3 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (-10.0, -9.0, 2.0) | - |
| Trunk4 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (9.0, -6.0, 0.0) | - |
| Pine4 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (9.0, -6.0, 2.0) | - |
| Trunk5 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (11.0, -1.0, 0.0) | - |
| Pine5 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (11.0, -1.0, 2.0) | - |
| Trunk6 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (10.0, 12.0, 0.0) | - |
| Pine6 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (10.0, 12.0, 2.0) | - |
| Trunk7 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (11.0, 5.0, 0.0) | - |
| Pine7 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (11.0, 5.0, 2.0) | - |
| Trunk8 | scenery | cylinder | 0.40 x 0.40 x 2.00 | #805433 | (-6.0, 13.0, 0.0) | - |
| Pine8 | scenery | cone | 2.60 x 2.60 x 3.80 | #33b240 | (-6.0, 13.0, 2.0) | - |
| Boulder0 | scenery | sphere | 1.30 x 1.00 x 0.70 | #999999 | (-5.5, 6.5, 0.0) | - |
| Boulder1 | scenery | sphere | 1.17 x 0.90 x 0.63 | #999999 | (5.0, -3.5, 0.0) | - |
| Boulder2 | scenery | sphere | 0.91 x 0.70 x 0.49 | #999999 | (-7.0, -1.0, 0.0) | - |
| Boulder3 | scenery | sphere | 1.56 x 1.20 x 0.84 | #999999 | (7.5, 6.6, 0.0) | - |
| Boulder4 | scenery | sphere | 1.04 x 0.80 x 0.56 | #999999 | (1.6, 11.5, 0.0) | - |
| Flower | scenery | cylinder | 0.05 x 0.05 x 0.50 | #33b240 | (6.0, 5.5, 0.0) | - |
| FlowerHead | scenery | sphere | 0.22 x 0.22 x 0.12 | #f280b2 | (6.0, 5.5, 0.5) | - |
| Stem0 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (-6.0, -6.0, 0.0) | - |
| Bloom0 | scenery | sphere | 0.15 x 0.15 x 0.10 | #f2d933 | (-6.0, -6.0, 0.3) | - |
| Stem1 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (-5.0, 3.0, 0.0) | - |
| Bloom1 | scenery | sphere | 0.15 x 0.15 x 0.10 | #d92626 | (-5.0, 3.0, 0.3) | - |
| Stem2 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (-7.5, 5.0, 0.0) | - |
| Bloom2 | scenery | sphere | 0.15 x 0.15 x 0.10 | #f2d933 | (-7.5, 5.0, 0.3) | - |
| Stem3 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (5.5, -8.0, 0.0) | - |
| Bloom3 | scenery | sphere | 0.15 x 0.15 x 0.10 | #d92626 | (5.5, -8.0, 0.3) | - |
| Stem4 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (8.0, 1.0, 0.0) | - |
| Bloom4 | scenery | sphere | 0.15 x 0.15 x 0.10 | #f2d933 | (8.0, 1.0, 0.3) | - |
| Stem5 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (7.5, 9.0, 0.0) | - |
| Bloom5 | scenery | sphere | 0.15 x 0.15 x 0.10 | #d92626 | (7.5, 9.0, 0.3) | - |
| Stem6 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (8.8, 7.5, 0.0) | - |
| Bloom6 | scenery | sphere | 0.15 x 0.15 x 0.10 | #f2d933 | (8.8, 7.5, 0.3) | - |
| Stem7 | scenery | cylinder | 0.04 x 0.04 x 0.30 | #33b240 | (-3.5, -9.0, 0.0) | - |
| Bloom7 | scenery | sphere | 0.15 x 0.15 x 0.10 | #d92626 | (-3.5, -9.0, 0.3) | - |
| Ginger | character | box | 0.18 x 0.40 x 0.28 | #f2801a | (-7.5, -10.0, 0.0) | yes |
| Smokey | character | box | 0.18 x 0.40 x 0.28 | #999999 | (-8.5, -10.5, 0.0) | yes |
| Butterfly | flying | box | 0.14 x 0.14 x 0.08 | #f2d933 | (-6.5, -8.0, 0.8) | yes |

### Assumptions Claude made
- Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera
- River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m
- Mountains are cones ringing the valley, with the river exiting north between the two north peaks
- Kittens run on separate lanes so they never pass through boulders or flowers

## 4. Story beats
| Time | What happens |
|---|---|
| 0.0 s | Ginger and Smokey spot a butterfly and race north along the west bank |
| 5.0 s | Ginger leads the chase through the grass, butterfly drifting ahead |
| 11.0 s | Butterfly crosses the river; Ginger stops at the edge, afraid of the water |
| 13.0 s | Smokey finds the stepping stones and hops across |
| 16.0 s | Ginger summons courage and bounds across the stones |
| 20.0 s | Butterfly lands on a pink flower; kittens creep up and sit |
| 24.0 s | Butterfly lifts off; the kittens chase it north up the bank |
| 29.0 s | Butterfly drifts away over the valley; the kittens sit and watch it go |

## 5. Camera
| Shot | Time | Lens | Position / movement | Looks at | Keeps in frame | Motion |
|---|---|---|---|---|---|---|
| 1 | 0.0-5.0 s | 28 mm | moves (-10.0, -14.0, 1.6) -> (-9.5, -7.0, 1.0) | (-7.0, -9.5, 0.5) -> (-5.5, -5.0, 0.4) | Ginger, Smokey | eased |
| 2 | 5.0-11.0 s | 35 mm | moves (-2.5, -5.0, 0.5) -> (-2.0, 0.0, 0.6) | Ginger | Ginger | eased |
| 3 | 11.0-16.0 s | 35 mm | moves (-6.0, 0.5, 0.9) -> (-6.0, 0.9, 0.9) | (-2.5, 2.3, 0.3) -> (-1.5, 2.3, 0.3) | Ginger, Smokey | eased |
| 4 | 16.0-20.0 s | 26 mm | moves (0.5, -1.2, 0.7) -> (4.2, -1.0, 0.7) | (0.0, 2.2, 0.4) -> (2.8, 3.0, 0.4) | Ginger, Smokey | eased |
| 5 | 20.0-24.0 s | 40 mm | moves (11.5, 2.0, 0.8) -> (11.5, 2.3, 0.7) | (5.5, 4.0, 0.4) -> (5.8, 4.6, 0.4) | Ginger, Smokey | eased |
| 6 | 24.0-28.0 s | 30 mm | moves (2.6, 4.0, 0.7) -> (2.6, 8.0, 0.8) | (5.6, 5.0, 0.4) -> (5.4, 9.2, 0.4) | Ginger, Smokey | eased |
| 7 | 28.0-32.0 s | 35 mm | moves (5.0, 6.0, 0.6) -> (5.0, 5.5, 0.9) | (5.0, 9.5, 0.6) -> (4.6, 12.5, 1.5) | Ginger, Smokey | eased |

## 6. Lighting (for the video prompt)
Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky. Note: the Blender blockout itself uses one neutral studio light; this lighting is NOT in the .blend.

## 7. What the code did
- Round 1: 40 problem(s) found: [overlap] 'River0' and 'River1' are inside each other (t=0.0-32.0s); [overlap] 'River1' and 'River2' are inside each other (t=0.0-32.0s); [overlap] 'River1' and 'RiverRock1' are inside each other (t=0.0-32.0s); [overlap] 'River2' and 'River3' are inside each other (t=0.0-32.0s); [overlap] 'River2' and 'Stone0' are inside each other (t=0.0-32.0s); [overlap] 'River2' and 'Stone1' are inside each other (t=0.0-32.0s); [overlap] 'River2' and 'Stone2' are inside each other (t=0.0-32.0s); [overlap] 'River2' and 'Stone3' are inside each other (t=0.0-32.0s); [overlap] 'River3' and 'River4' are inside e
- Round 2: 10 problem(s) found: [frame] shot 3: 'Ginger' is outside the picture (x=-1.05 y=-0.69, must be within -1..1) (t=11.0-15.1s); [frame] shot 3: 'Smokey' is outside the picture (x=-0.33 y=-1.82, must be within -1..1) (t=11.0-11.4s); [frame] shot 5: 'Smokey' is hidden behind 'Ginger' (t=22.1-22.4s); [frame] shot 6: 'Ginger' is hidden behind 'Flower' (t=24.1-24.2s); [frame] shot 6: 'Ginger' is hidden behind 'Boulder3' (t=25.2-27.2s); [overlap] 'Boulder3' and 'Ginger' are inside each other (t=25.4-27.4s); [overlap] 'Boulder3' and 'Smokey' are inside each other (t=25.7-26.8s); [frame] shot 6: 'Smokey' is hidden behind 'Bo
- Round 3: 1 problem(s) found: [frame] shot 4: 'Smokey' is hidden behind 'Ginger' (t=19.9-20.0s)
- Round 4: script ran and all logic checks passed
- Round 5: script ran and all logic checks passed
- Round 6: script ran and all logic checks passed
- Look 1: Claude saw the render and improved the script.
- Look 2: Claude saw the render and improved the script.
- Look 3: Claude was happy with the render and finished.
- Blender built the scene, rendered 7 preview stills and the video in 245 s.
- Claude tokens used: 219,921

## 8. What the pipeline produced
- Plan: 769 frames at 24 fps (32.0 s), 63 blocks, 7 camera shots, picture 1280x720
- Blender (headless, Workbench renderer) built the floor, walls and blocks, keyframed every block and the camera on every frame, saved scene.blend with block colours and the story camera on, rendered the preview stills and the video
- Files in this version: blockout.mp4, plan.json, rounds/draft_1.py, rounds/draft_2.py, rounds/draft_3.py, rounds/draft_4.py, rounds/draft_5.py, rounds/draft_6.py, scene.blend, scene.blend1, script.py, stills/frame_0061.png, stills/frame_0193.png, stills/frame_0325.png, stills/frame_0433.png, stills/frame_0529.png, stills/frame_0625.png, stills/frame_0721.png, stills/overview.png, treatment.md

## 9. The script Claude wrote (final)
```python
frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- mountains (cones that sit flat on the floor, ringing the valley) ----------
hills = [("HillW1", (8, 14, 7), (-18, -5)), ("HillW2", (8, 14, 9), (-18, 10)),
         ("HillE1", (8, 14, 8), (18, -5)), ("HillE2", (8, 14, 10), (18, 10)),
         ("HillN1", (9, 8, 8), (-9, 19)), ("HillN2", (9, 8, 9), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="cone", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (1.6, 11.5, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (8.8, 7.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly: crosses the river, rests on the flower (20-24), then drifts north and up
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 6.5, 7.6),
                   (29, 5.5, 11.5), (32, 2.5, 15.5)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.6), (29, 2.5), (32, 4.5)])

# Ginger: bold, hesitates at the river, then leaps across, then chases up the bank
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (21, 4.5, 3.3), (22, 5.7, 3.5), (23, 6.6, 3.7), (24, 6.6, 3.7),
                (25, 5.6, 4.5), (26, 5.3, 6.0), (27, 5.3, 7.4), (29, 5.4, 9.5), (31, 5.4, 11.2),
                (32, 5.4, 11.2)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone, then creeps up the north lane
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3.0, 2.8), (20, 3.6, 3.9), (21, 4.2, 4.4), (22, 4.8, 5.0), (23, 5.0, 5.2),
                (24, 5.0, 5.2), (25, 4.7, 6.4), (27, 4.7, 8.3), (29, 4.7, 10.0), (31, 4.7, 11.3),
                (32, 4.7, 11.3)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
# 1: low in the grass, kittens set off
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 2: tracking Ginger along the bank
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
# 3: west bank, wider and further back so both kittens stay in frame
shot(11, 16, (-6.0, 0.5, 0.9), (-2.5, 2.3, 0.3), lens=35, pos_end=(-6.0, 0.9, 0.9),
     look_at_end=(-1.5, 2.3, 0.3), keep_in_frame=["Ginger", "Smokey"])
# 4: low from the south, sliding east along the bank so the kittens stay separated on the stones
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(4.2, -1.0, 0.7),
     look_at_end=(2.8, 3.0, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 5: from the east bank, kittens creep toward the flower on separate lanes
shot(20, 24, (11.5, 2.0, 0.8), (5.5, 4.0, 0.4), lens=40, pos_end=(11.5, 2.3, 0.7),
     look_at_end=(5.8, 4.6, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 6: tracking from the west bank as they chase the butterfly north
shot(24, 28, (2.6, 4.0, 0.7), (5.6, 5.0, 0.4), lens=30, pos_end=(2.6, 8.0, 0.8),
     look_at_end=(5.4, 9.2, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 7: low behind the kittens (between their lanes), easing back; gaze stays near the grass
#    so the kittens stay in frame while the butterfly climbs into the sky above them
shot(28, 32, (5.05, 6.0, 0.6), (5.0, 9.5, 0.6), lens=35, pos_end=(5.05, 5.5, 0.9),
     look_at_end=(4.6, 12.5, 1.5), keep_in_frame=["Ginger", "Smokey"])

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it north up the bank"),
             (29, "Butterfly drifts away over the valley; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Mountains are cones ringing the valley, with the river exiting north between the two north peaks",
                   "Kittens run on separate lanes so they never pass through boulders or flowers"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.")
```

## 10. What was sent to Claude
```python
ENVIRONMENT PHOTOS (0):
ASSET PHOTOS (0). The block name must be the asset name given:
STORY:
two kittens running in a valley with river

(plus the standing instructions and the list of stage functions: see SYSTEM in agent.py and API_DOC in stage.py)
```

### Draft 1 (round 1): 40 problem(s) found
```python
# Problems found with this draft:
# - [overlap] 'River0' and 'River1' are inside each other (t=0.0-32.0s)
# - [overlap] 'River1' and 'River2' are inside each other (t=0.0-32.0s)
# - [overlap] 'River1' and 'RiverRock1' are inside each other (t=0.0-32.0s)
# - [overlap] 'River2' and 'River3' are inside each other (t=0.0-32.0s)
# - [overlap] 'River2' and 'Stone0' are inside each other (t=0.0-32.0s)
# - [overlap] 'River2' and 'Stone1' are inside each other (t=0.0-32.0s)
# - [overlap] 'River2' and 'Stone2' are inside each other (t=0.0-32.0s)
# - [overlap] 'River2' and 'Stone3' are inside each other (t=0.0-32.0s)
# - [overlap] 'River3' and 'River4' are inside each other (t=0.0-32.0s)
# - [overlap] 'River3' and 'RiverRock2' are inside each other (t=0.0-32.0s)
# - [overlap] 'River3' and 'Stem6' are inside each other (t=0.0-32.0s)
# - [overlap] 'River4' and 'HillN1' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillW1' and 'Pine3' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillW2' and 'HillN1' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillE1' and 'HillE2' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillE1' and 'Trunk7' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillE1' and 'Pine7' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillE2' and 'HillN2' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillN1' and 'Trunk8' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillN1' and 'Pine8' are inside each other (t=0.0-32.0s)
# - [overlap] 'HillN2' and 'Pine6' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk0' and 'Pine0' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk1' and 'Pine1' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk2' and 'Pine2' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk3' and 'Pine3' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk4' and 'Pine4' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk5' and 'Pine5' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk6' and 'Pine6' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk7' and 'Pine7' are inside each other (t=0.0-32.0s)
# - [overlap] 'Trunk8' and 'Pine8' are inside each other (t=0.0-32.0s)
# - [floor] 'HillW1' is sunk 4.00 m below the floor (t=0.0-32.0s)
# - [floor] 'HillW2' is sunk 5.00 m below the floor (t=0.0-32.0s)
# - [floor] 'HillE1' is sunk 4.50 m below the floor (t=0.0-32.0s)
# - [floor] 'HillE2' is sunk 5.50 m below the floor (t=0.0-32.0s)
# - [floor] 'HillN1' is sunk 4.50 m below the floor (t=0.0-32.0s)
# - [floor] 'HillN2' is sunk 5.00 m below the floor (t=0.0-32.0s)
# - [floor] 'HillS1' is sunk 2.50 m below the floor (t=0.0-32.0s)
# - [floor] 'HillS2' is sunk 2.50 m below the floor (t=0.0-32.0s)
# - [floor] 'Pine0' floats 2.00 m above the floor with nothing under it (t=0.0-32.0s)
# - [floor] 'Pine1' floats 2.00 m above the floor with nothing under it (t=0.0-32.0s)

frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (gentle S-curve) ----------
rv = [(2.5, -16, 10), (1.0, -8, 9), (0.0, 0, 1), (0.8, 8, 3), (-1.0, 16, 12)]
for i, (x, y, h) in enumerate(rv):
    block("River" + str(i), (4.6, 10, 0.1), (x, y), color="blue", role="scenery", heading=h)

# river rocks
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery")
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.0), color="grey", shape="sphere", role="scenery")

# stepping stones
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery")

# ---------- hills ----------
hills = [("HillW1", (14, 16, 8), (-20, -5), -4), ("HillW2", (12, 14, 10), (-19, 10), -5),
         ("HillE1", (14, 18, 9), (20, 0), -4.5), ("HillE2", (12, 14, 11), (19, 14), -5.5),
         ("HillN1", (16, 8, 9), (-11, 17), -4.5), ("HillN2", (16, 8, 10), (11, 17), -5),
         ("HillS1", (14, 6, 5), (-14, -18), -2.5), ("HillS2", (14, 6, 5), (14, -18), -2.5)]
for n, s, p, z in hills:
    block(n, s, p, color="green", shape="sphere", role="scenery", z=z)

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-12, -9), (9, -6), (11, -1), (10, 12), (13, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.5), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-4.5, 6.5, 1.0), (4.8, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (3.6, 10, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (4, -8), (8, 1), (7.5, 9), (2.5, 6.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 7.5, 8),
                   (29, 11, 11), (32, 14, 15)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.5), (29, 4), (32, 6)])

# Ginger: bold, hesitates at the river, then leaps across
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (23, 6.8, 4.7), (24, 6.8, 4.7), (26, 7.5, 6.3), (29, 9.5, 8.5), (32, 9.5, 8.5)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.15), (16.5, 0.15), (17, 0.15), (17.5, 0.15), (18, 0.15),
                (18.6, 0.15), (19, 0.15), (19.6, 0.4), (20, 0)])

# Smokey: careful, hops stone to stone
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3, 2.8), (22, 5.2, 4.7), (24, 5.2, 4.7), (26, 6.8, 6.8), (29, 8.5, 9), (32, 8.5, 9)])
lift("Smokey", [(13, 0), (13.5, 0.4), (14, 0.15), (14.5, 0.4), (15, 0.15), (15.5, 0.4), (16, 0.15),
                (16.5, 0.4), (17, 0.15), (17.5, 0.3), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
shot(11, 16, (-4.8, 0.2, 0.8), (-2, 2.2, 0.3), lens=45, pos_end=(-4.6, 0.3, 0.8),
     look_at_end=(-1.5, 2.2, 0.3), keep_in_frame=["Ginger", "Smokey"])
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(1.8, -1.0, 0.7),
     look_at_end=(2, 2.5, 0.4), keep_in_frame=["Ginger", "Smokey"])
shot(20, 24, (8.5, 2.5, 0.8), (5, 4, 0.4), lens=40, pos_end=(8.5, 2.8, 0.7),
     look_at_end=(6, 5, 0.5), keep_in_frame=["Ginger", "Smokey"])
shot(24, 28, (3, 8, 0.7), "Smokey", lens=35, pos_end=(5, 9, 1.0), keep_in_frame=["Ginger", "Smokey"])
shot(28, 32, (6.5, 5.5, 0.5), (9, 8.8, 0.8), lens=40, pos_end=(3, 1, 3.5), look_at_end=(11, 10, 2.5))

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it up the slope"),
             (29, "Butterfly soars over the hills; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, stepping stones 0.8 m wide spaced about 1.1 m",
                   "Hills are domed spheres around the valley with the river exiting north"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the hills in the golden evening light while they watch it go.")
```

### Draft 2 (round 2): 10 problem(s) found
```python
# Problems found with this draft:
# - [frame] shot 3: 'Ginger' is outside the picture (x=-1.05 y=-0.69, must be within -1..1) (t=11.0-15.1s)
# - [frame] shot 3: 'Smokey' is outside the picture (x=-0.33 y=-1.82, must be within -1..1) (t=11.0-11.4s)
# - [frame] shot 5: 'Smokey' is hidden behind 'Ginger' (t=22.1-22.4s)
# - [frame] shot 6: 'Ginger' is hidden behind 'Flower' (t=24.1-24.2s)
# - [frame] shot 6: 'Ginger' is hidden behind 'Boulder3' (t=25.2-27.2s)
# - [overlap] 'Boulder3' and 'Ginger' are inside each other (t=25.4-27.4s)
# - [overlap] 'Boulder3' and 'Smokey' are inside each other (t=25.7-26.8s)
# - [frame] shot 6: 'Smokey' is hidden behind 'Boulder3' (t=25.9-26.5s)
# - [overlap] 'Pine6' and 'Butterfly' are inside each other (t=28.7-29.3s)
# - [overlap] 'HillE2' and 'Butterfly' are inside each other (t=32.0-32.0s)

frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- hills (spaced apart, sitting on the floor) ----------
hills = [("HillW1", (8, 14, 8), (-18, -5)), ("HillW2", (8, 14, 10), (-18, 10)),
         ("HillE1", (8, 14, 9), (18, -5)), ("HillE2", (8, 14, 11), (18, 10)),
         ("HillN1", (9, 8, 9), (-9, 19)), ("HillN2", (9, 8, 10), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="sphere", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (3.6, 10, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (3.2, 7), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 7.5, 8),
                   (29, 11, 11), (32, 14, 15)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.5), (29, 4), (32, 6)])

# Ginger: bold, hesitates at the river, then leaps across
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (23, 6.8, 4.7), (24, 6.8, 4.7), (26, 7.5, 6.3), (29, 9.5, 8.5), (32, 9.5, 8.5)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3, 2.8), (22, 5.2, 4.7), (24, 5.2, 4.7), (26, 6.8, 6.8), (29, 8.5, 9), (32, 8.5, 9)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
shot(11, 16, (-4.8, 0.2, 0.8), (-2, 2.2, 0.3), lens=45, pos_end=(-4.6, 0.3, 0.8),
     look_at_end=(-1.5, 2.2, 0.3), keep_in_frame=["Ginger", "Smokey"])
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(1.8, -1.0, 0.7),
     look_at_end=(2, 2.5, 0.4), keep_in_frame=["Ginger", "Smokey"])
shot(20, 24, (8.5, 2.5, 0.8), (5, 4, 0.4), lens=40, pos_end=(8.5, 2.8, 0.7),
     look_at_end=(6, 5, 0.5), keep_in_frame=["Ginger", "Smokey"])
shot(24, 28, (3, 8, 0.7), "Smokey", lens=35, pos_end=(5, 9, 1.0), keep_in_frame=["Ginger", "Smokey"])
shot(28, 32, (6.5, 5.5, 0.5), (9, 8.8, 0.8), lens=40, pos_end=(3, 1, 3.5), look_at_end=(11, 10, 2.5))

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it up the slope"),
             (29, "Butterfly soars over the hills; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Hills are domed spheres around the valley with the river exiting north between the two north hills"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the hills in the golden evening light while they watch it go.")
```

### Draft 3 (round 3): 1 problem(s) found
```python
# Problems found with this draft:
# - [frame] shot 4: 'Smokey' is hidden behind 'Ginger' (t=19.9-20.0s)

frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- hills (spaced apart, sitting on the floor) ----------
hills = [("HillW1", (8, 14, 8), (-18, -5)), ("HillW2", (8, 14, 10), (-18, 10)),
         ("HillE1", (8, 14, 9), (18, -5)), ("HillE2", (8, 14, 11), (18, 10)),
         ("HillN1", (9, 8, 9), (-9, 19)), ("HillN2", (9, 8, 10), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="sphere", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (1.6, 11.5, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (8.8, 7.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly: crosses the river, rests on the flower (20-24), then flies north over the valley
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 6.5, 7.6),
                   (29, 5.5, 11.5), (32, 2.5, 15.5)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.6), (29, 3.5), (32, 6)])

# Ginger: bold, hesitates at the river, then leaps across, then chases up the bank
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (21, 4.5, 3.3), (22, 5.7, 3.5), (23, 6.6, 3.7), (24, 6.6, 3.7),
                (25, 5.6, 4.5), (26, 5.3, 6.0), (27, 5.3, 7.4), (29, 5.4, 9.5), (31, 5.4, 11.2),
                (32, 5.4, 11.2)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone, then creeps up the north lane
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3.0, 2.8), (20, 3.6, 3.9), (21, 4.2, 4.4), (22, 4.8, 5.0), (23, 5.0, 5.2),
                (24, 5.0, 5.2), (25, 4.7, 6.4), (27, 4.7, 8.3), (29, 4.7, 10.0), (31, 4.7, 11.3),
                (32, 4.7, 11.3)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
# 1: low in the grass, kittens set off
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 2: tracking Ginger along the bank
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
# 3: west bank, wider and further back so both kittens stay in frame
shot(11, 16, (-6.0, 0.5, 0.9), (-2.5, 2.3, 0.3), lens=35, pos_end=(-6.0, 0.9, 0.9),
     look_at_end=(-1.5, 2.3, 0.3), keep_in_frame=["Ginger", "Smokey"])
# 4: low from the south, along the stones
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(1.8, -1.0, 0.7),
     look_at_end=(2, 2.5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 5: from the east bank, kittens creep toward the flower on separate lanes
shot(20, 24, (11.5, 2.0, 0.8), (5.5, 4.0, 0.4), lens=40, pos_end=(11.5, 2.3, 0.7),
     look_at_end=(5.8, 4.6, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 6: tracking from the west bank as they chase the butterfly north
shot(24, 28, (2.6, 4.0, 0.7), (5.6, 5.0, 0.4), lens=30, pos_end=(2.6, 8.0, 0.8),
     look_at_end=(5.4, 9.2, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 7: rising pull-back, butterfly leaves over the valley
shot(28, 32, (2.6, 8.0, 0.8), (5.0, 10.0, 0.5), lens=35, pos_end=(3.5, 2.0, 2.0),
     look_at_end=(4.4, 12.5, 2.5))

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it north up the bank"),
             (29, "Butterfly soars away over the valley; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Hills are domed spheres around the valley with the river exiting north between the two north hills",
                   "Kittens run on separate lanes so they never pass through boulders or flowers"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.")
```

### Draft 4 (round 4): passed the checks
```python
frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- hills (spaced apart, sitting on the floor) ----------
hills = [("HillW1", (8, 14, 8), (-18, -5)), ("HillW2", (8, 14, 10), (-18, 10)),
         ("HillE1", (8, 14, 9), (18, -5)), ("HillE2", (8, 14, 11), (18, 10)),
         ("HillN1", (9, 8, 9), (-9, 19)), ("HillN2", (9, 8, 10), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="sphere", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (1.6, 11.5, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (8.8, 7.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly: crosses the river, rests on the flower (20-24), then flies north over the valley
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 6.5, 7.6),
                   (29, 5.5, 11.5), (32, 2.5, 15.5)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.6), (29, 3.5), (32, 6)])

# Ginger: bold, hesitates at the river, then leaps across, then chases up the bank
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (21, 4.5, 3.3), (22, 5.7, 3.5), (23, 6.6, 3.7), (24, 6.6, 3.7),
                (25, 5.6, 4.5), (26, 5.3, 6.0), (27, 5.3, 7.4), (29, 5.4, 9.5), (31, 5.4, 11.2),
                (32, 5.4, 11.2)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone, then creeps up the north lane
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3.0, 2.8), (20, 3.6, 3.9), (21, 4.2, 4.4), (22, 4.8, 5.0), (23, 5.0, 5.2),
                (24, 5.0, 5.2), (25, 4.7, 6.4), (27, 4.7, 8.3), (29, 4.7, 10.0), (31, 4.7, 11.3),
                (32, 4.7, 11.3)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
# 1: low in the grass, kittens set off
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 2: tracking Ginger along the bank
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
# 3: west bank, wider and further back so both kittens stay in frame
shot(11, 16, (-6.0, 0.5, 0.9), (-2.5, 2.3, 0.3), lens=35, pos_end=(-6.0, 0.9, 0.9),
     look_at_end=(-1.5, 2.3, 0.3), keep_in_frame=["Ginger", "Smokey"])
# 4: low from the south, sliding east along the bank so the kittens stay separated on the stones
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(4.2, -1.0, 0.7),
     look_at_end=(2.8, 3.0, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 5: from the east bank, kittens creep toward the flower on separate lanes
shot(20, 24, (11.5, 2.0, 0.8), (5.5, 4.0, 0.4), lens=40, pos_end=(11.5, 2.3, 0.7),
     look_at_end=(5.8, 4.6, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 6: tracking from the west bank as they chase the butterfly north
shot(24, 28, (2.6, 4.0, 0.7), (5.6, 5.0, 0.4), lens=30, pos_end=(2.6, 8.0, 0.8),
     look_at_end=(5.4, 9.2, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 7: rising pull-back, butterfly leaves over the valley
shot(28, 32, (2.6, 8.0, 0.8), (5.0, 10.0, 0.5), lens=35, pos_end=(3.5, 2.0, 2.0),
     look_at_end=(4.4, 12.5, 2.5))

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it north up the bank"),
             (29, "Butterfly soars away over the valley; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Hills are domed spheres around the valley with the river exiting north between the two north hills",
                   "Kittens run on separate lanes so they never pass through boulders or flowers"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.")
```

### Draft 5 (round 5): passed the checks
```python
frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- mountains (cones that sit flat on the floor, ringing the valley) ----------
hills = [("HillW1", (8, 14, 7), (-18, -5)), ("HillW2", (8, 14, 9), (-18, 10)),
         ("HillE1", (8, 14, 8), (18, -5)), ("HillE2", (8, 14, 10), (18, 10)),
         ("HillN1", (9, 8, 8), (-9, 19)), ("HillN2", (9, 8, 9), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="cone", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (1.6, 11.5, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (8.8, 7.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly: crosses the river, rests on the flower (20-24), then flies north over the valley
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 6.5, 7.6),
                   (29, 5.5, 11.5), (32, 2.5, 15.5)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.6), (29, 3.5), (32, 6)])

# Ginger: bold, hesitates at the river, then leaps across, then chases up the bank
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (21, 4.5, 3.3), (22, 5.7, 3.5), (23, 6.6, 3.7), (24, 6.6, 3.7),
                (25, 5.6, 4.5), (26, 5.3, 6.0), (27, 5.3, 7.4), (29, 5.4, 9.5), (31, 5.4, 11.2),
                (32, 5.4, 11.2)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone, then creeps up the north lane
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3.0, 2.8), (20, 3.6, 3.9), (21, 4.2, 4.4), (22, 4.8, 5.0), (23, 5.0, 5.2),
                (24, 5.0, 5.2), (25, 4.7, 6.4), (27, 4.7, 8.3), (29, 4.7, 10.0), (31, 4.7, 11.3),
                (32, 4.7, 11.3)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
# 1: low in the grass, kittens set off
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 2: tracking Ginger along the bank
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
# 3: west bank, wider and further back so both kittens stay in frame
shot(11, 16, (-6.0, 0.5, 0.9), (-2.5, 2.3, 0.3), lens=35, pos_end=(-6.0, 0.9, 0.9),
     look_at_end=(-1.5, 2.3, 0.3), keep_in_frame=["Ginger", "Smokey"])
# 4: low from the south, sliding east along the bank so the kittens stay separated on the stones
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(4.2, -1.0, 0.7),
     look_at_end=(2.8, 3.0, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 5: from the east bank, kittens creep toward the flower on separate lanes
shot(20, 24, (11.5, 2.0, 0.8), (5.5, 4.0, 0.4), lens=40, pos_end=(11.5, 2.3, 0.7),
     look_at_end=(5.8, 4.6, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 6: tracking from the west bank as they chase the butterfly north
shot(24, 28, (2.6, 4.0, 0.7), (5.6, 5.0, 0.4), lens=30, pos_end=(2.6, 8.0, 0.8),
     look_at_end=(5.4, 9.2, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 7: low behind the kittens, easing back and tilting up to follow the butterfly into the sky
shot(28, 32, (2.6, 8.0, 0.8), (5.0, 10.0, 0.5), lens=40, pos_end=(3.6, 6.5, 0.6),
     look_at_end=(3.5, 13.0, 3.2))

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it north up the bank"),
             (29, "Butterfly soars away over the valley; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Mountains are cones ringing the valley, with the river exiting north between the two north peaks",
                   "Kittens run on separate lanes so they never pass through boulders or flowers"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.")
```

### Draft 6 (round 6): passed the checks
```python
frame(1280, 720)
room(44, 36, height=12, openings=[], walls=False, color="green")
length(32)

# ---------- river (stepped S-curve, slabs touch end to end without overlapping) ----------
rv = [(2.5, -14, 7.9), (1.5, -6, 7.9), (0.0, 2, 7.9), (-1.5, 10, 7.9), (-0.5, 16, 3.9)]
for i, (x, y, L) in enumerate(rv):
    block("River" + str(i), (4.6, L, 0.1), (x, y), color="blue", role="scenery")

# river rocks (sit on the river surface)
block("RiverRock1", (1.0, 1.0, 0.6), (1.2, -6.5), color="grey", shape="sphere", role="scenery", z=0.1)
block("RiverRock2", (0.8, 0.7, 0.5), (0.2, 7.5), color="grey", shape="sphere", role="scenery", z=0.1)

# stepping stones (on the river surface)
stones = [(-1.6, 2.0), (-0.5, 2.4), (0.7, 2.0), (1.9, 2.3)]
for i, (x, y) in enumerate(stones):
    block("Stone" + str(i), (0.8, 0.8, 0.15), (x, y), color="grey", shape="cylinder", role="scenery", z=0.1)

# ---------- mountains (cones that sit flat on the floor, ringing the valley) ----------
hills = [("HillW1", (8, 14, 7), (-18, -5)), ("HillW2", (8, 14, 9), (-18, 10)),
         ("HillE1", (8, 14, 8), (18, -5)), ("HillE2", (8, 14, 10), (18, 10)),
         ("HillN1", (9, 8, 8), (-9, 19)), ("HillN2", (9, 8, 9), (9, 19)),
         ("HillS1", (12, 6, 5), (-12, -18)), ("HillS2", (12, 6, 5), (12, -18))]
for n, s, p in hills:
    block(n, s, p, color="green", shape="cone", role="scenery")

# ---------- trees ----------
trees = [(-9, -3), (-11, 3), (-8, 8), (-10, -9), (9, -6), (11, -1), (10, 12), (11, 5), (-6, 13)]
for i, (x, y) in enumerate(trees):
    block("Trunk" + str(i), (0.4, 0.4, 2.0), (x, y), color="brown", shape="cylinder", role="scenery")
    block("Pine" + str(i), (2.6, 2.6, 3.8), (x, y), color="green", shape="cone", role="scenery", z=2.0)

# ---------- boulders on banks ----------
rocks = [(-5.5, 6.5, 1.0), (5.0, -3.5, 0.9), (-7, -1, 0.7), (7.5, 6.6, 1.2), (1.6, 11.5, 0.8)]
for i, (x, y, s) in enumerate(rocks):
    block("Boulder" + str(i), (s * 1.3, s, s * 0.7), (x, y), color="grey", shape="sphere", role="scenery")

# ---------- flowers ----------
block("Flower", (0.05, 0.05, 0.5), (6, 5.5), color="green", shape="cylinder", role="scenery")
block("FlowerHead", (0.22, 0.22, 0.12), (6, 5.5), color="pink", shape="sphere", role="scenery", z=0.5)
extra = [(-6, -6), (-5, 3), (-7.5, 5), (5.5, -8), (8, 1), (7.5, 9), (8.8, 7.5), (-3.5, -9)]
for i, (x, y) in enumerate(extra):
    block("Stem" + str(i), (0.04, 0.04, 0.3), (x, y), color="green", shape="cylinder", role="scenery")
    block("Bloom" + str(i), (0.15, 0.15, 0.1), (x, y), color="yellow" if i % 2 == 0 else "red",
          shape="sphere", role="scenery", z=0.3)

# ---------- characters ----------
block("Ginger", (0.18, 0.4, 0.28), (-7.5, -10), color="orange", role="character")
block("Smokey", (0.18, 0.4, 0.28), (-8.5, -10.5), color="grey", role="character")
block("Butterfly", (0.14, 0.14, 0.08), (-6.5, -8), color="yellow", role="flying", z=0.8)

# Butterfly: crosses the river, rests on the flower (20-24), then drifts north and up
walk("Butterfly", [(0, -6.5, -8), (3, -5.5, -4.5), (6, -4.5, -1.5), (9, -3.5, 1.5), (12, -1, 3.2),
                   (15, 2, 4), (18, 5, 4.8), (20, 6, 5.5), (24, 6, 5.5), (26, 6.5, 7.6),
                   (29, 5.5, 11.5), (32, 2.5, 15.5)])
lift("Butterfly", [(0, 0.8), (3, 1.4), (6, 0.9), (9, 1.5), (12, 1.2), (15, 1.6), (18, 1.0),
                   (20, 0.65), (24, 0.65), (26, 1.6), (29, 2.5), (32, 4.5)])

# Ginger: bold, hesitates at the river, then leaps across, then chases up the bank
walk("Ginger", [(0, -7.5, -10), (3, -6.5, -7), (6, -5.5, -4), (9, -4.5, -1), (11, -3.6, 2.2),
                (15, -3.4, 2.3), (16, -1.6, 2.0), (17, -0.5, 2.4), (18, 0.7, 2.0), (19, 1.9, 2.3),
                (20, 3.2, 3.0), (21, 4.5, 3.3), (22, 5.7, 3.5), (23, 6.6, 3.7), (24, 6.6, 3.7),
                (25, 5.6, 4.5), (26, 5.3, 6.0), (27, 5.3, 7.4), (29, 5.4, 9.5), (31, 5.4, 11.2),
                (32, 5.4, 11.2)])
lift("Ginger", [(15, 0), (15.6, 0.45), (16, 0.25), (16.5, 0.25), (17, 0.25), (17.5, 0.25), (18, 0.25),
                (18.6, 0.25), (19, 0.25), (19.6, 0.5), (20, 0)])

# Smokey: careful, hops stone to stone, then creeps up the north lane
walk("Smokey", [(0, -8.5, -10.5), (3, -7.5, -7.5), (6, -6.5, -4.5), (9, -5.5, -1.5), (11.5, -3.6, 1.6),
                (13, -2.8, 2.0), (14, -1.6, 2.0), (15, -0.5, 2.4), (16, 0.7, 2.0), (17, 1.9, 2.3),
                (18, 3.0, 2.8), (20, 3.6, 3.9), (21, 4.2, 4.4), (22, 4.8, 5.0), (23, 5.0, 5.2),
                (24, 5.0, 5.2), (25, 4.7, 6.4), (27, 4.7, 8.3), (29, 4.7, 10.0), (31, 4.7, 11.3),
                (32, 4.7, 11.3)])
lift("Smokey", [(13, 0), (13.5, 0.5), (14, 0.25), (14.5, 0.5), (15, 0.25), (15.5, 0.5), (16, 0.25),
                (16.5, 0.5), (17, 0.25), (17.5, 0.4), (18, 0)])

face("Ginger", 23.8, "Flower")
face("Smokey", 23.8, "Flower")
face("Ginger", 32, "Butterfly")
face("Smokey", 32, "Butterfly")

# ---------- camera ----------
# 1: low in the grass, kittens set off
shot(0, 5, (-10, -14, 1.6), (-7, -9.5, 0.5), lens=28, pos_end=(-9.5, -7, 1.0),
     look_at_end=(-5.5, -5, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 2: tracking Ginger along the bank
shot(5, 11, (-2.5, -5, 0.5), "Ginger", lens=35, pos_end=(-2.0, 0, 0.6), keep_in_frame=["Ginger"])
# 3: west bank, wider and further back so both kittens stay in frame
shot(11, 16, (-6.0, 0.5, 0.9), (-2.5, 2.3, 0.3), lens=35, pos_end=(-6.0, 0.9, 0.9),
     look_at_end=(-1.5, 2.3, 0.3), keep_in_frame=["Ginger", "Smokey"])
# 4: low from the south, sliding east along the bank so the kittens stay separated on the stones
shot(16, 20, (0.5, -1.2, 0.7), (0, 2.2, 0.4), lens=26, pos_end=(4.2, -1.0, 0.7),
     look_at_end=(2.8, 3.0, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 5: from the east bank, kittens creep toward the flower on separate lanes
shot(20, 24, (11.5, 2.0, 0.8), (5.5, 4.0, 0.4), lens=40, pos_end=(11.5, 2.3, 0.7),
     look_at_end=(5.8, 4.6, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 6: tracking from the west bank as they chase the butterfly north
shot(24, 28, (2.6, 4.0, 0.7), (5.6, 5.0, 0.4), lens=30, pos_end=(2.6, 8.0, 0.8),
     look_at_end=(5.4, 9.2, 0.4), keep_in_frame=["Ginger", "Smokey"])
# 7: low behind the kittens (between their lanes), easing back; gaze stays near the grass
#    so the kittens stay in frame while the butterfly climbs into the sky above them
shot(28, 32, (5.05, 6.0, 0.6), (5.0, 9.5, 0.6), lens=35, pos_end=(5.05, 5.5, 0.9),
     look_at_end=(4.6, 12.5, 1.5), keep_in_frame=["Ginger", "Smokey"])

notes(beats=[(0, "Ginger and Smokey spot a butterfly and race north along the west bank"),
             (5, "Ginger leads the chase through the grass, butterfly drifting ahead"),
             (11, "Butterfly crosses the river; Ginger stops at the edge, afraid of the water"),
             (13, "Smokey finds the stepping stones and hops across"),
             (16, "Ginger summons courage and bounds across the stones"),
             (20, "Butterfly lands on a pink flower; kittens creep up and sit"),
             (24, "Butterfly lifts off; the kittens chase it north up the bank"),
             (29, "Butterfly drifts away over the valley; the kittens sit and watch it go")],
      lighting="Golden hour, late afternoon, low warm sun from the west casting long soft shadows, cool blue river, gentle hazy sky.",
      assumptions=["Kittens made slightly large (0.18 x 0.4 x 0.28 m) so they read on camera",
                   "River about 4.6 m wide, built from stepped slabs; stepping stones 0.8 m wide spaced about 1.1 m",
                   "Mountains are cones ringing the valley, with the river exiting north between the two north peaks",
                   "Kittens run on separate lanes so they never pass through boulders or flowers"],
      story="Two kittens, bold Ginger and careful Smokey, chase a yellow butterfly through a green river valley. Ginger is frightened of the water, so Smokey finds the stepping stones and shows the way, and Ginger finally bounds across. The butterfly rests on a pink flower, the kittens creep up and sit beside it, then it flies off over the valley in the golden evening light while they chase a little way and sit to watch it go.")
```

## 11. Limits for this run
- No logic warnings left.
- Blocks show position, size, facing and timing - not body pose, faces or materials.
