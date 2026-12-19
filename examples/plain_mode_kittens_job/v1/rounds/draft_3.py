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
