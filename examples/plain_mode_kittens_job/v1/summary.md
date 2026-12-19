# Director sheet - 2026-12-19_2040_two-kittens-running-in-a-valle - version 1

## 1. What you gave
- Story (what you typed): two kittens running in a valley with river
- Photos: none - text only
- Mode: Plain (built exactly what was typed)

## 2. The story Claude wrote (expanded from what you typed)
Two kittens, one orange and one grey, run playfully side by side along the bank of a river through a green valley, with hills and trees around them, the grey one chasing the orange one.

### The director's plan (written by Claude before any code)
**Plan:** I'm building a wide open valley floor with a blue river running north–south down the middle. Hills rise on both sides, with a few trees and rocks. Two kittens, one orange and one grey, race north along the west bank, with the grey one a little behind and weaving. A single side-tracking camera sits low on the west side. It moves north at about the kittens' speed and looks across at them, with the river and east hills behind.

## 3. What Claude understood
Environment: 50 x 40 m, open (no walls). Frame 1280x720, 10.0 s.

### Environment and assets
| Name | Role | Shape | Size (m) | Colour | Start (x, y, z) | Moves |
|---|---|---|---|---|---|---|
| river | scenery | box | 4.00 x 40.00 x 0.10 | #3366e6 | (1.0, 0.0, 0.0) | - |
| bank_w | scenery | box | 0.80 x 40.00 x 0.12 | #805433 | (-1.5, 0.0, 0.0) | - |
| hill_e1 | scenery | sphere | 10.00 x 16.00 x 9.00 | #2d6a2d | (20.0, -10.0, 0.0) | - |
| hill_e2 | scenery | sphere | 10.00 x 16.00 x 10.00 | #2d6a2d | (20.0, 10.0, 0.0) | - |
| hill_w1 | scenery | sphere | 10.00 x 16.00 x 8.00 | #2d6a2d | (-20.0, -10.0, 0.0) | - |
| hill_w2 | scenery | sphere | 10.00 x 16.00 x 8.00 | #2d6a2d | (-20.0, 10.0, 0.0) | - |
| trunk0 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (8.0, -12.0, 0.0) | - |
| crown0 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (8.0, -12.0, 1.5) | - |
| trunk1 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (9.0, -3.0, 0.0) | - |
| crown1 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (9.0, -3.0, 1.5) | - |
| trunk2 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (7.0, 5.0, 0.0) | - |
| crown2 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (7.0, 5.0, 1.5) | - |
| trunk3 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (10.0, 13.0, 0.0) | - |
| crown3 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (10.0, 13.0, 1.5) | - |
| trunk4 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (-11.0, -6.0, 0.0) | - |
| crown4 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (-11.0, -6.0, 1.5) | - |
| trunk5 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (-12.0, 4.0, 0.0) | - |
| crown5 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (-12.0, 4.0, 1.5) | - |
| trunk6 | scenery | cylinder | 0.30 x 0.30 x 1.50 | #805433 | (-11.0, 14.0, 0.0) | - |
| crown6 | scenery | cone | 1.80 x 1.80 x 2.80 | #2d6a2d | (-11.0, 14.0, 1.5) | - |
| rock1 | scenery | sphere | 0.80 x 0.60 x 0.50 | #999999 | (-2.5, -2.0, 0.0) | - |
| rock2 | scenery | sphere | 0.60 x 0.50 x 0.40 | #999999 | (-2.4, 5.0, 0.0) | - |
| kitten1 | character | box | 0.18 x 0.40 x 0.25 | #f2801a | (-4.0, -8.0, 0.0) | yes |
| kitten2 | character | box | 0.18 x 0.40 x 0.25 | #999999 | (-3.2, -9.0, 0.0) | yes |

### Assumptions Claude made
- Kitten about 0.4 m long and 0.25 m tall
- River 4 m wide with a flat bank on the west side
- Valley floor about 50 m wide, hills 8-10 m high at the edges
- Kittens run about 1.5 m/s

## 4. Story beats
| Time | What happens |
|---|---|
| 0.0 s | Two kittens start running north along the river bank |
| 4.0 s | They weave past rocks, grey one chasing orange |
| 8.0 s | They keep racing up the valley |
| 10.0 s | End as they run on ahead |

## 5. Camera
| Shot | Time | Lens | Position / movement | Looks at | Keeps in frame | Motion |
|---|---|---|---|---|---|---|
| 1 | 0.0-10.0 s | 28 mm | moves (-8.0, -8.5, 1.2) -> (-8.0, 6.5, 1.2) | (-3.5, -8.5, 0.3) -> (-3.5, 6.5, 0.3) | kitten1, kitten2 | constant speed |

## 6. Lighting (for the video prompt)
Bright late-morning sun from the south-east, soft shadows, fresh clear sky, cheerful mood. Note: the Blender blockout itself uses one neutral studio light; this lighting is NOT in the .blend.

## 7. What the code did
- Round 1: 1 problem(s) found: The script failed: line 10: unknown colour 'darkgreen' (use one of red, green, blue, yellow, orange, purple, pink, brown, grey, gray, white, black, tan, cyan or #rrggbb)
- Round 2: 17 problem(s) found: [overlap] 'river' and 'bank_w' are inside each other (t=0.0-10.0s); [overlap] 'river' and 'rock1' are inside each other (t=0.0-10.0s); [overlap] 'bank_w' and 'rock1' are inside each other (t=0.0-10.0s); [overlap] 'bank_w' and 'rock2' are inside each other (t=0.0-10.0s); [overlap] 'hill_e1' and 'hill_e2' are inside each other (t=0.0-10.0s); [overlap] 'hill_e1' and 'trunk1' are inside each other (t=0.0-10.0s); [overlap] 'hill_e1' and 'crown1' are inside each other (t=0.0-10.0s); [overlap] 'hill_e2' and 'trunk3' are inside each other (t=0.0-10.0s); [overlap] 'hill_e2' and 'crown3' are inside each
- Round 3: script ran and all logic checks passed
- Look 1: Claude was happy with the render and finished.
- Blender built the scene, rendered 1 preview stills and the video in 73 s.
- Claude tokens used: 25,874

## 8. What the pipeline produced
- Plan: 241 frames at 24 fps (10.0 s), 24 blocks, 1 camera shots, picture 1280x720
- Blender (headless, Workbench renderer) built the floor, walls and blocks, keyframed every block and the camera on every frame, saved scene.blend with block colours and the story camera on, rendered the preview stills and the video
- Files in this version: blockout.mp4, plan.json, rounds/draft_1.py, rounds/draft_2.py, rounds/draft_3.py, scene.blend, scene.blend1, script.py, stills/frame_0121.png, stills/overview.png, treatment.md

## 9. The script Claude wrote (final)
```python
frame(1280, 720)
room(50, 40, height=12, walls=False, color="green")
length(10)

# river down the middle of the valley (x -1..3)
block("river", (4, 40, 0.1), (1, 0), color="blue", shape="box", role="scenery")
# west bank strip (x -1.9..-1.1), separate from the river
block("bank_w", (0.8, 40, 0.12), (-1.5, 0), color="brown", shape="box", role="scenery")

# valley hills, resting on the floor, not overlapping each other
block("hill_e1", (10, 16, 9), (20, -10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_e2", (10, 16, 10), (20, 10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_w1", (10, 16, 8), (-20, -10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_w2", (10, 16, 8), (-20, 10), color="#2d6a2d", shape="sphere", role="scenery")

# trees on the valley floor, clear of the hills
tx = [(8, -12), (9, -3), (7, 5), (10, 13), (-11, -6), (-12, 4), (-11, 14)]
for i, p in enumerate(tx):
    block("trunk%d" % i, (0.3, 0.3, 1.5), p, color="brown", shape="cylinder", role="scenery")
    block("crown%d" % i, (1.8, 1.8, 2.8), p, color="#2d6a2d", shape="cone", role="scenery", z=1.5)

# rocks west of the bank
block("rock1", (0.8, 0.6, 0.5), (-2.5, -2), color="grey", shape="sphere", role="scenery")
block("rock2", (0.6, 0.5, 0.4), (-2.4, 5), color="grey", shape="sphere", role="scenery")

# kittens
block("kitten1", (0.18, 0.4, 0.25), (-4, -8), color="orange", role="character")
block("kitten2", (0.18, 0.4, 0.25), (-3.2, -9), color="grey", role="character")

walk("kitten1", [(0, -4, -8), (4, -4.5, -2), (8, -3.8, 4), (10, -4, 7)])
walk("kitten2", [(0, -3.2, -9), (4, -3.7, -3), (8, -3.4, 3), (10, -3.4, 6)])

# side-tracking camera, west of the kittens, moving north with them
shot(0, 10, (-8, -8.5, 1.2), (-3.5, -8.5, 0.3),
     lens=28, pos_end=(-8, 6.5, 1.2), look_at_end=(-3.5, 6.5, 0.3),
     keep_in_frame=("kitten1", "kitten2"), ease=False)

notes(
    beats=[(0, "Two kittens start running north along the river bank"),
           (4, "They weave past rocks, grey one chasing orange"),
           (8, "They keep racing up the valley"),
           (10, "End as they run on ahead")],
    lighting="Bright late-morning sun from the south-east, soft shadows, fresh clear sky, cheerful mood.",
    assumptions=["Kitten about 0.4 m long and 0.25 m tall",
                 "River 4 m wide with a flat bank on the west side",
                 "Valley floor about 50 m wide, hills 8-10 m high at the edges",
                 "Kittens run about 1.5 m/s"],
    story="Two kittens, one orange and one grey, run playfully side by side along the bank of a river through a green valley, with hills and trees around them, the grey one chasing the orange one."
)
```

## 10. What was sent to Claude
```python
ENVIRONMENT PHOTOS (0):
ASSET PHOTOS (0). The block name must be the asset name given:
STORY:
two kittens running in a valley with river

(plus the standing instructions and the list of stage functions: see SYSTEM in agent.py and API_DOC in stage.py)
```

### Draft 1 (round 1): 1 problem(s) found
```python
# Problems found with this draft:
# - The script failed: line 10: unknown colour 'darkgreen' (use one of red, green, blue, yellow, orange, purple, pink, brown, grey, gray, white, black, tan, cyan or #rrggbb)

frame(1280, 720)
room(50, 40, height=12, walls=False, color="green")
length(10)

# river down the middle of the valley
block("river", (5, 40, 0.1), (2, 0), color="blue", shape="box", role="scenery")
block("bank_w", (0.8, 40, 0.12), (-0.8, 0), color="brown", shape="box", role="scenery")

# valley hills
block("hill_e1", (16, 22, 9), (20, -8), color="darkgreen", shape="sphere", role="scenery", z=-3)
block("hill_e2", (16, 22, 10), (21, 10), color="darkgreen", shape="sphere", role="scenery", z=-3)
block("hill_w1", (14, 20, 8), (-22, -8), color="darkgreen", shape="sphere", role="scenery", z=-3)
block("hill_w2", (14, 20, 8), (-22, 10), color="darkgreen", shape="sphere", role="scenery", z=-3)

# trees
tx = [(11, -10), (12, -2), (10, 5), (13, 11), (-14, -6), (-13, 4), (-15, 12)]
for i, p in enumerate(tx):
    block("trunk%d" % i, (0.3, 0.3, 1.5), p, color="brown", shape="cylinder", role="scenery")
    block("crown%d" % i, (1.8, 1.8, 2.8), p, color="darkgreen", shape="cone", role="scenery", z=1.5)

# rocks near the river
block("rock1", (0.8, 0.6, 0.5), (-0.6, -2), color="grey", shape="sphere", role="scenery")
block("rock2", (0.6, 0.5, 0.4), (-1.0, 5), color="grey", shape="sphere", role="scenery")

# kittens
block("kitten1", (0.18, 0.4, 0.25), (-4, -8), color="orange", role="character")
block("kitten2", (0.18, 0.4, 0.25), (-3.2, -9), color="grey", role="character")

walk("kitten1", [(0, -4, -8), (4, -4.5, -2), (8, -3.8, 4), (10, -4, 7)])
walk("kitten2", [(0, -3.2, -9), (4, -3.7, -3), (8, -3.0, 3), (10, -3.4, 6)])

shot(0, 10, (-7.5, -9, 1.0), (-4, -7, 0.3),
     lens=35, pos_end=(-7.5, 4, 1.0), look_at_end=(-4, 6, 0.3),
     keep_in_frame=("kitten1", "kitten2"), ease=False)

notes(
    beats=[(0, "Two kittens start running north along the river bank"),
           (4, "They weave past rocks, grey one chasing orange"),
           (8, "They keep racing up the valley"),
           (10, "End as they run on ahead")],
    lighting="Bright late-morning sun from the south-east, soft shadows, fresh clear sky, cheerful mood.",
    assumptions=["Kitten about 0.4 m long and 0.25 m tall",
                 "River 5 m wide with flat bank on the west side",
                 "Valley floor about 50 m wide, hills 8-10 m high",
                 "Kittens run about 1.5 m/s"],
    story="Two kittens, one orange and one grey, run playfully side by side along the bank of a river through a green valley, with hills and trees around them, the grey one chasing the orange one."
)
```

### Draft 2 (round 2): 17 problem(s) found
```python
# Problems found with this draft:
# - [overlap] 'river' and 'bank_w' are inside each other (t=0.0-10.0s)
# - [overlap] 'river' and 'rock1' are inside each other (t=0.0-10.0s)
# - [overlap] 'bank_w' and 'rock1' are inside each other (t=0.0-10.0s)
# - [overlap] 'bank_w' and 'rock2' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_e1' and 'hill_e2' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_e1' and 'trunk1' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_e1' and 'crown1' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_e2' and 'trunk3' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_e2' and 'crown3' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_w1' and 'hill_w2' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_w2' and 'trunk6' are inside each other (t=0.0-10.0s)
# - [overlap] 'hill_w2' and 'crown6' are inside each other (t=0.0-10.0s)
# - [floor] 'hill_e1' is sunk 3.00 m below the floor (t=0.0-10.0s)
# - [floor] 'hill_e2' is sunk 3.00 m below the floor (t=0.0-10.0s)
# - [floor] 'hill_w1' is sunk 3.00 m below the floor (t=0.0-10.0s)
# - [floor] 'hill_w2' is sunk 3.00 m below the floor (t=0.0-10.0s)
# - [frame] shot 1: 'kitten2' is outside the picture (x=1.08 y=-0.20, must be within -1..1) (t=0.0-0.7s)

frame(1280, 720)
room(50, 40, height=12, walls=False, color="green")
length(10)

# river down the middle of the valley
block("river", (5, 40, 0.1), (2, 0), color="blue", shape="box", role="scenery")
block("bank_w", (0.8, 40, 0.12), (-0.8, 0), color="brown", shape="box", role="scenery")

# valley hills
block("hill_e1", (16, 22, 9), (20, -8), color="#2d6a2d", shape="sphere", role="scenery", z=-3)
block("hill_e2", (16, 22, 10), (21, 10), color="#2d6a2d", shape="sphere", role="scenery", z=-3)
block("hill_w1", (14, 20, 8), (-22, -8), color="#2d6a2d", shape="sphere", role="scenery", z=-3)
block("hill_w2", (14, 20, 8), (-22, 10), color="#2d6a2d", shape="sphere", role="scenery", z=-3)

# trees
tx = [(11, -10), (12, -2), (10, 5), (13, 11), (-14, -6), (-13, 4), (-15, 12)]
for i, p in enumerate(tx):
    block("trunk%d" % i, (0.3, 0.3, 1.5), p, color="brown", shape="cylinder", role="scenery")
    block("crown%d" % i, (1.8, 1.8, 2.8), p, color="#2d6a2d", shape="cone", role="scenery", z=1.5)

# rocks near the river
block("rock1", (0.8, 0.6, 0.5), (-0.6, -2), color="grey", shape="sphere", role="scenery")
block("rock2", (0.6, 0.5, 0.4), (-1.0, 5), color="grey", shape="sphere", role="scenery")

# kittens
block("kitten1", (0.18, 0.4, 0.25), (-4, -8), color="orange", role="character")
block("kitten2", (0.18, 0.4, 0.25), (-3.2, -9), color="grey", role="character")

walk("kitten1", [(0, -4, -8), (4, -4.5, -2), (8, -3.8, 4), (10, -4, 7)])
walk("kitten2", [(0, -3.2, -9), (4, -3.7, -3), (8, -3.0, 3), (10, -3.4, 6)])

shot(0, 10, (-7.5, -9, 1.0), (-4, -7, 0.3),
     lens=35, pos_end=(-7.5, 4, 1.0), look_at_end=(-4, 6, 0.3),
     keep_in_frame=("kitten1", "kitten2"), ease=False)

notes(
    beats=[(0, "Two kittens start running north along the river bank"),
           (4, "They weave past rocks, grey one chasing orange"),
           (8, "They keep racing up the valley"),
           (10, "End as they run on ahead")],
    lighting="Bright late-morning sun from the south-east, soft shadows, fresh clear sky, cheerful mood.",
    assumptions=["Kitten about 0.4 m long and 0.25 m tall",
                 "River 5 m wide with flat bank on the west side",
                 "Valley floor about 50 m wide, hills 8-10 m high",
                 "Kittens run about 1.5 m/s"],
    story="Two kittens, one orange and one grey, run playfully side by side along the bank of a river through a green valley, with hills and trees around them, the grey one chasing the orange one."
)
```

### Draft 3 (round 3): passed the checks
```python
frame(1280, 720)
room(50, 40, height=12, walls=False, color="green")
length(10)

# river down the middle of the valley (x -1..3)
block("river", (4, 40, 0.1), (1, 0), color="blue", shape="box", role="scenery")
# west bank strip (x -1.9..-1.1), separate from the river
block("bank_w", (0.8, 40, 0.12), (-1.5, 0), color="brown", shape="box", role="scenery")

# valley hills, resting on the floor, not overlapping each other
block("hill_e1", (10, 16, 9), (20, -10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_e2", (10, 16, 10), (20, 10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_w1", (10, 16, 8), (-20, -10), color="#2d6a2d", shape="sphere", role="scenery")
block("hill_w2", (10, 16, 8), (-20, 10), color="#2d6a2d", shape="sphere", role="scenery")

# trees on the valley floor, clear of the hills
tx = [(8, -12), (9, -3), (7, 5), (10, 13), (-11, -6), (-12, 4), (-11, 14)]
for i, p in enumerate(tx):
    block("trunk%d" % i, (0.3, 0.3, 1.5), p, color="brown", shape="cylinder", role="scenery")
    block("crown%d" % i, (1.8, 1.8, 2.8), p, color="#2d6a2d", shape="cone", role="scenery", z=1.5)

# rocks west of the bank
block("rock1", (0.8, 0.6, 0.5), (-2.5, -2), color="grey", shape="sphere", role="scenery")
block("rock2", (0.6, 0.5, 0.4), (-2.4, 5), color="grey", shape="sphere", role="scenery")

# kittens
block("kitten1", (0.18, 0.4, 0.25), (-4, -8), color="orange", role="character")
block("kitten2", (0.18, 0.4, 0.25), (-3.2, -9), color="grey", role="character")

walk("kitten1", [(0, -4, -8), (4, -4.5, -2), (8, -3.8, 4), (10, -4, 7)])
walk("kitten2", [(0, -3.2, -9), (4, -3.7, -3), (8, -3.4, 3), (10, -3.4, 6)])

# side-tracking camera, west of the kittens, moving north with them
shot(0, 10, (-8, -8.5, 1.2), (-3.5, -8.5, 0.3),
     lens=28, pos_end=(-8, 6.5, 1.2), look_at_end=(-3.5, 6.5, 0.3),
     keep_in_frame=("kitten1", "kitten2"), ease=False)

notes(
    beats=[(0, "Two kittens start running north along the river bank"),
           (4, "They weave past rocks, grey one chasing orange"),
           (8, "They keep racing up the valley"),
           (10, "End as they run on ahead")],
    lighting="Bright late-morning sun from the south-east, soft shadows, fresh clear sky, cheerful mood.",
    assumptions=["Kitten about 0.4 m long and 0.25 m tall",
                 "River 4 m wide with a flat bank on the west side",
                 "Valley floor about 50 m wide, hills 8-10 m high at the edges",
                 "Kittens run about 1.5 m/s"],
    story="Two kittens, one orange and one grey, run playfully side by side along the bank of a river through a green valley, with hills and trees around them, the grey one chasing the orange one."
)
```

## 11. Limits for this run
- No logic warnings left.
- Blocks show position, size, facing and timing - not body pose, faces or materials.
