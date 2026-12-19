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
