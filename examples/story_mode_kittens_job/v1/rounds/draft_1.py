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
