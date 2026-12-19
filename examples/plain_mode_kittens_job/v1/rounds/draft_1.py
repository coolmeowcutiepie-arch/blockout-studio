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
