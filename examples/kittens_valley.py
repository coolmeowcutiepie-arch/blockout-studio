# Assumptions: 44 x 34 m valley floor, a winding river 2.4-6 m wide running east-west to the sea, a 1.6 m wide footbridge in the middle,
# kittens ~0.2 x 0.4 x 0.25 m that can run about 5 m/s. Two hills close the valley sides, six trees.
frame(1280, 720)
room(44, 34, 12, walls=False, color="#5da04a")
# the river WINDS: a chain of angled segments, widest at the east end where it runs out to the sea (never one straight box)
bends = [(-22, -5.5, 2.4), (-14, -4, 2.6), (-7, -1.5, 3.0), (-2.2, 0, 3.0), (2.2, 0, 3.0), (7, 1.2, 3.4), (14, -0.5, 4.2), (22, -3.5, 6.0)]
for i in range(len(bends) - 1):
    x0, y0, w0 = bends[i]
    x1, y1, w1 = bends[i + 1]
    seg = math.hypot(x1 - x0, y1 - y0)
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0)) - 90
    block("river%d" % i, ((w0 + w1) / 2, seg - 0.2, 0.005), ((x0 + x1) / 2, (y0 + y1) / 2), color="blue", role="scenery", heading=ang)
block("bridge", (1.6, 4.4, 0.01), (0, 0), color="brown", role="scenery")
block("rail_left", (0.1, 4.4, 0.5), (-0.75, 0), color="brown", role="scenery", z=0.01)
block("hill_west", (16, 14, 7), (-19, 10), color="#2f7d32", role="scenery", shape="cone")
block("hill_east", (14, 16, 6), (19, -11), color="#2f7d32", role="scenery", shape="cone")
block("hill_far", (22, 8, 9), (6, 18), color="#2a6b2d", role="scenery", shape="cone")
for i, (x, y) in enumerate([(8, 5), (-10, 7), (8, -8), (-5, 11), (-8, -3), (-12, -8)]):
    block("trunk%d" % i, (0.3, 0.3, 1.2), (x, y), color="brown", role="scenery", shape="cylinder")
    block("crown%d" % i, (1.8, 1.8, 2.5), (x, y), color="green", role="scenery", shape="cone", z=1.2)
block("kitten_orange", (0.2, 0.4, 0.25), (-7, -6.5), color="orange", role="character", max_speed=5.5)
block("kitten_grey", (0.2, 0.4, 0.25), (-8.8, -7.4), color="grey", role="character", max_speed=5.5)

# orange leads: run to the bridge, cross, run to the big tree, circle it, then stop and look back
path = [(2.2, 0, -2.6), (3.6, 0, 2.6), (5.2, 4.5, 5.0)]
for k in range(1, 10):
    a = math.radians(180 + 40 * k)
    path.append((5.2 + 0.5 * k, 8 + 3.5 * math.cos(a), 5 + 3.5 * math.sin(a)))
walk("kitten_orange", path + [(11.1, 9.5, 2.5)])
walk("kitten_grey", [(t + 0.7, x, y) for t, x, y in path])
face("kitten_orange", 11.5, "kitten_grey")
face("kitten_grey", 11.5, "kitten_orange")
length(12)

# shots 1 and 2: wide establishing move, then a side view of the bridge crossing
shot(0, 2.2, (-10, -11, 3.2), (-7.5, -6.6, 0.1), lens=34, pos_end=(-8, -10, 2.5), look_at_end=(-3, -4, 0.3),
     keep_in_frame=["kitten_orange", "kitten_grey"])
shot(2.2, 3.8, (5.5, -0.5, 0.8), (0, 0, 0.3), lens=28, keep_in_frame=["kitten_orange", "kitten_grey"])
# shot 3: chase from the bridge to the big tree
shot(3.8, 5.2, (6, -3, 3.5), "kitten_orange", lens=35, pos_end=(9, -1, 3.5), keep_in_frame=["kitten_orange", "kitten_grey"])
# shot 4: while the orange kitten circles the tree (80 degrees per second, grey 0.7 s behind) the camera circles at
# radius 8 on the outside, always between the tree and the viewer's side of the kittens (so the crown never hides them)
for k in range(9):
    t0, t1 = 5.2 + 0.5 * k, 5.7 + 0.5 * k
    a0, a1 = math.radians(180 + 80 * (t0 - 5.2) - 28), math.radians(180 + 80 * (t1 - 5.2) - 28)
    shot(t0, t1, (8 + 8 * math.cos(a0), 5 + 8 * math.sin(a0), 3.2), (8 + 3.1 * math.cos(a0), 5 + 3.1 * math.sin(a0), 0.2),
         lens=24, ease=False, pos_end=(8 + 8 * math.cos(a1), 5 + 8 * math.sin(a1), 3.2),
         look_at_end=(8 + 3.1 * math.cos(a1), 5 + 3.1 * math.sin(a1), 0.2), keep_in_frame=["kitten_orange", "kitten_grey"])
# shot 5: the kittens settle and face each other
shot(9.7, 12, (7, -1.5, 2.4), (7, 3.8, 0.3), lens=26, keep_in_frame=["kitten_orange", "kitten_grey"])

notes(story="Two kittens, one orange and one grey, race through a sunny valley: they run to a footbridge, cross the river one after the other, "
      "then chase each other around the big tree on the far bank and finally stop and face each other. About 12 seconds.",
      beats=[(0, "The orange kitten runs from the south bank toward the footbridge, the grey kitten chases close behind"),
             (2.2, "Orange crosses the bridge, grey follows 0.7 s later"),
             (3.8, "Both race across the north bank to the big tree"),
             (5.2, "Orange circles the tree once with grey chasing on the same circle"),
             (9.7, "Orange breaks away to the east bank, grey stops under the tree"),
             (11.5, "They turn to face each other")],
      lighting="Late afternoon sun, low from the west-south-west, warm golden light, long soft shadows on the grass, "
               "cool blue shadows, pale sky, the river catching the sky",
      assumptions=["Valley floor 44 x 34 m, a winding river 2.4-6 m wide running east-west to the sea, footbridge 1.6 m wide in the middle",
                   "Kittens are about 0.2 x 0.4 x 0.25 m and can run up to 5.5 m/s",
                   "Hills and trees are rough cones: they set the scale and the horizon, not the final look"])
