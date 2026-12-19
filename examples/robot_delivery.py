frame(1280, 720)
room(8, 6, 3, openings=[("south", 0, 1.4)], color="white")
block("table_a", (1.2, 0.7, 0.75), (-2, 1.5), color="brown", role="scenery")
block("table_b", (1.2, 0.7, 0.75), (2, 1.5), color="brown", role="scenery")
block("box", (0.3, 0.3, 0.3), (-2, 1.5), color="orange", z=0.75)
block("robot", (0.6, 0.6, 1.2), (0, -4), color="blue", role="character")
# enter through the south door, stop beside table_a
walk("robot", [(2.5, 0, -1), (4.5, -2, 0.3), (5.5, -2, 0.3)])
face("robot", 5.5, "table_a")
carry("box", "robot", 5.5, 9.5, offset=(0, 1.1, 0.9), put_z=0.75)
walk("robot", [(8.5, 2, 0.3), (9.5, 2, 0.3)])
face("robot", 9.5, "table_b")
# the carry ends once the robot is at table_b
carry_end = 9.5
length(11)
shot(0, 3, (0, 2.4, 1.8), (0, -1.5, 1.0), lens=28, keep_in_frame=["robot"])
shot(3, 7, (0, -2.6, 2.4), (-1, 0.6, 0.6), lens=24, keep_in_frame=["robot", "box"])
shot(7, 11, (0, -2.6, 2.4), (0.5, 0.6, 0.6), lens=24, keep_in_frame=["robot", "box"])
notes(story="A small blue robot enters a bright room through the south door, walks to the left table, picks up an orange box "
      "and carries it to the right table, sets it down and waits. About 11 seconds.",
      beats=[(0, "robot enters"), (5.5, "robot lifts the box"), (9.5, "robot puts the box on the right table")],
      lighting="soft daylight from the windows, even and bright", assumptions=["door 1.4 m", "tables 1.2 x 0.7 x 0.75 m"])
