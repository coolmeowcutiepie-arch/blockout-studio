import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import stage

GOOD = open(os.path.join(os.path.dirname(__file__), "..", "examples", "robot_delivery.py")).read()


def issues(code):
    return stage.run_script(code).check()


def has(code, kind, word=""):
    return any(i.startswith("[%s]" % kind) and word in i for i in issues(code))


class Good(unittest.TestCase):
    def test_good_story_has_no_issues(self):
        self.assertEqual(issues(GOOD), [])

    def test_plan_shape(self):
        p = stage.run_script(GOOD).to_plan()
        self.assertEqual(len(p["camera"]), p["frames"])
        for b in p["blocks"]:
            self.assertEqual(len(b["pose"]), p["frames"])

    def test_box_ends_on_table_b(self):
        p = stage.run_script(GOOD).to_plan()
        x, y, z, h = [b for b in p["blocks"] if b["name"] == "box"][0]["pose"][-1]
        self.assertAlmostEqual(z, 0.75, 2)
        self.assertLess(abs(x - 2), 0.4)
        self.assertLess(abs(y - 1.5), 0.4)

    def test_robot_faces_travel(self):
        p = stage.run_script(GOOD).to_plan()
        h = [b for b in p["blocks"] if b["name"] == "robot"][0]["pose"]
        self.assertAlmostEqual(h[30][3] % 360, 0, delta=5)  # walking north into the room


class Planted(unittest.TestCase):
    def test_overlap(self):
        self.assertTrue(has(GOOD + '\nblock("crate",(1,1,1),(-2,1.5))', "overlap", "crate"))

    def test_through_wall(self):
        self.assertTrue(has(GOOD + '\nblock("ghost",(0.5,0.5,1.7),(-3,-4),role="character")\nwalk("ghost",[(3,-3,-1)])', "wall", "ghost"))

    def test_narrow_door(self):
        self.assertTrue(has(GOOD.replace('("south", 0, 1.4)', '("south", 0, 0.4)'), "wall", "robot"))

    def test_tall_door(self):
        self.assertTrue(has(GOOD.replace('(0.6, 0.6, 1.2)', '(0.6, 0.6, 2.6)'), "wall", "too tall") or
                        has(GOOD.replace('(0.6, 0.6, 1.2)', '(0.6, 0.6, 2.6)'), "wall", "tall"))

    def test_sunk(self):
        self.assertTrue(has(GOOD + '\nblock("hole",(0.3,0.3,0.3),(0,0),z=-0.5)', "floor", "sunk"))

    def test_floating(self):
        self.assertTrue(has(GOOD + '\nblock("balloon",(0.3,0.3,0.3),(0,0),z=1.5)', "floor", "floats"))

    def test_flying_ok(self):
        self.assertEqual([i for i in issues(GOOD + '\nblock("bird",(0.3,0.3,0.3),(0,0),role="flying",z=1.5)') if "bird" in i], [])

    def test_speed(self):
        self.assertTrue(has(GOOD.replace("(2.5, 0, -1)", "(0.5, 0, -1)"), "speed", "robot"))

    def test_no_camera(self):
        self.assertTrue(has(GOOD.replace("length(11)", "length(14)"), "camera", "no camera"))

    def test_camera_outside_room(self):
        self.assertTrue(has(GOOD.replace("(0, -2.6, 2.4), (-1, 0.6, 0.6)", "(0, -6, 2.4), (-1, 0.6, 0.6)"), "camera", "outside the room"))

    def test_camera_inside_block(self):
        self.assertTrue(has(GOOD + '\nblock("pillar",(1,1,3),(0,-2.6))', "camera", "pillar"))

    def test_subject_out_of_frame(self):
        self.assertTrue(has(GOOD.replace('(0, 2.4, 1.8), (0, -1.5, 1.0)', '(0, 2.4, 1.8), (3, 2, 1.0)'), "frame", "robot"))

    def test_hidden_behind_block(self):
        code = GOOD + '\nblock("wall_slab",(3,0.3,2.5),(0,-1.2))\nshot(11,12,(0,-2.6,1.5),(0,-4,0.6),keep_in_frame=["robot"])'
        code = code.replace("length(11)", "length(12)")
        # robot is at (2,0.3) by now; look towards it with the slab in between
        code = code.replace('(0,-2.6,1.5),(0,-4,0.6)', '(2,-2.6,1.5),(2,0.3,0.6)')
        self.assertTrue(has(code, "frame", "hidden"))

    def test_too_far_to_pick_up(self):
        self.assertTrue(has(GOOD.replace('(-2, 0.3), (5.5', '(-2, 0.3), (5.5').replace('(4.5, -2, 0.3)', '(4.5, 3, -2)').replace('(5.5, -2, 0.3)]', '(5.5, 3, -2)]'), "carry", "away"))

    def test_carry_loop(self):
        with self.assertRaises(stage.ScriptError):
            stage.run_script(GOOD + '\ncarry("robot","box",1,2)')


class NewChecks(unittest.TestCase):
    def test_tiny_subject(self):
        self.assertTrue(has(GOOD.replace('"robot", (0.6, 0.6, 1.2)', '"robot", (0.1, 0.1, 0.15)').replace("(0.6, 0.6, 1.2), (0, -4)", "(0.1, 0.1, 0.15), (0, -4)"), "frame", "tiny"))

    def test_overlapping_shots(self):
        self.assertTrue(has(GOOD + '\nshot(1, 4, (0, 2.4, 1.8), (0, -1.5, 1.0), keep_in_frame=["robot"])', "camera", "overlap"))

    def test_notes_and_sheet(self):
        st = stage.run_script(GOOD + '\nnotes(beats=[(0, "enter")], lighting="soft", assumptions=["door 1.4 m"])')
        sh = st.sheet()
        self.assertEqual(sh["notes"]["beats"][0][1], "enter")
        self.assertEqual(stage.run_script(GOOD + '\nnotes(story="full story")').sheet()["notes"]["story"], "full story")
        self.assertEqual([a["name"] for a in sh["assets"]], ["table_a", "table_b", "box", "robot"])
        self.assertEqual(len(sh["cameras"]), 3)
        self.assertEqual(st.check(), [])

    def test_ease_off_is_constant_speed(self):
        code = GOOD.replace("length(11)", "length(13)\nshot(11, 13, (0, -2.6, 2.4), (0.5, 0.6, 0.6), lens=24, pos_end=(0, -2.6, 2.4), look_at_end=(2.5, 0.6, 0.6), ease=False)")
        st = stage.run_script(code)
        # halfway between 11 and 13 s the look point is exactly halfway
        c = st.cam[int(12 * 24)]
        self.assertAlmostEqual(c["look"][0], 1.5, 2)

    def test_isolated_kills_runaway(self):
        import time
        t = time.time()
        r = stage.run_isolated("room(4,4)\nx = 7**7**7**2", timeout=3)
        self.assertFalse(r["ok"])
        self.assertLess(time.time() - t, 8)

    def test_isolated_good_story(self):
        r = stage.run_isolated(GOOD)
        self.assertTrue(r["ok"])
        self.assertEqual(r["issues"], [])
        self.assertEqual(len(r["plan"]["camera"]), r["plan"]["frames"])

    def test_isolated_reports_script_errors(self):
        r = stage.run_isolated("import os")
        self.assertFalse(r["ok"])
        self.assertIn("not allowed", r["error"])


class Safety(unittest.TestCase):
    def bad(self, code):
        with self.assertRaises(stage.ScriptError):
            stage.run_script(code)

    def test_blocked(self):
        for c in ("import os", "open('x')", "x=().__class__", "while True: pass", "def f(): pass",
                  "eval('1')", "x=getattr(math,'pi')", "x='{0.__class__}'.format(1)"):
            self.bad(c)

    def test_runaway(self):
        self.bad("for i in range(5000):\n    for j in range(5000):\n        x=i*j")

    def test_error_has_line_and_name(self):
        with self.assertRaises(stage.ScriptError) as e:
            stage.run_script('room(4,4)\nwalk("nobody",[(1,0,0)])')
        self.assertIn("line 2", str(e.exception))
        self.assertIn("nobody", str(e.exception))

    def test_syntax(self):
        self.bad("room(4,")


if __name__ == "__main__":
    unittest.main()
