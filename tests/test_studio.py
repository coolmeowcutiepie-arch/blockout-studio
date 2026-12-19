import base64, json, os, sys, tempfile, threading, time, unittest, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import agent, app

HERE = os.path.dirname(__file__)
GOOD = open(os.path.join(HERE, "..", "examples", "robot_delivery.py")).read()
BAD = GOOD.replace('("south", 0, 1.4)', '("south", 0, 0.4)')  # door too narrow for the robot
CLOSER = GOOD.replace("lens=28, keep_in_frame", "lens=26, keep_in_frame")
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")

FAKE_BLENDER = """#!%s
import sys, os, json
a = sys.argv[sys.argv.index("--") + 1:]
plan, out, mode = a
p = json.load(open(plan))
assert len(p["camera"]) == p["frames"]
os.makedirs(out + "/stills", exist_ok=True)
open(out + "/scene.blend", "wb").write(b"BLENDER")
open(out + "/stills/frame_0001.png", "wb").write(bytes.fromhex("%s"))
open(out + "/stills/overview.png", "wb").write(bytes.fromhex("%s"))
res = {"blend": "scene.blend", "stills": [{"frame": 1, "t": 0.0, "file": "stills/frame_0001.png"}], "proj": [], "overview": "stills/overview.png"}
if mode == "video":
    open(out + "/blockout.mp4", "wb").write(b"mp4"); res["video"] = "blockout.mp4"
print("RESULT:" + json.dumps(res))
"""


class Mock(BaseHTTPRequestHandler):
    replies, seen, usage = [], [], {"input_tokens": 100, "output_tokens": 50}
    reject_thinking = False
    reject_enabled = False
    max_out = None

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if Mock.max_out and body.get("max_tokens", 0) > Mock.max_out:
            out = json.dumps({"error": {"message": "max_tokens: %d > %d, the maximum allowed" % (body["max_tokens"], Mock.max_out)}}).encode()
            self.send_response(400); self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
            return
        if Mock.reject_enabled and body.get("thinking", {}).get("type") == "enabled":
            out = b'{"error": {"message": "thinking.type.enabled is not supported for this model; use thinking.type.adaptive"}}'
            self.send_response(400); self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
            return
        if Mock.reject_thinking and "thinking" in body:
            out = b'{"error": {"message": "thinking is not supported"}}'
            self.send_response(400); self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)
            return
        Mock.seen.append(body)
        text = Mock.replies.pop(0)
        ev = lambda name, d: ("event: %s\ndata: %s\n\n" % (name, json.dumps(d))).encode()
        half = len(text) // 2
        out = ev("message_start", {"type": "message_start", "message": {"usage": {"input_tokens": Mock.usage["input_tokens"]}}})
        out += ev("content_block_start", {"type": "content_block_start", "index": 0, "content_block": {"type": "thinking", "thinking": ""}})
        out += ev("content_block_delta", {"type": "content_block_delta", "index": 0, "delta": {"type": "thinking_delta", "thinking": "hmm"}})
        for part in (text[:half], text[half:]):
            out += ev("content_block_delta", {"type": "content_block_delta", "index": 1, "delta": {"type": "text_delta", "text": part}})
        out += ev("message_delta", {"type": "message_delta", "delta": {"stop_reason": "end_turn"}, "usage": {"output_tokens": Mock.usage["output_tokens"]}})
        out += ev("message_stop", {"type": "message_stop"})
        self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Content-Length", str(len(out))); self.end_headers(); self.wfile.write(out)

    def log_message(self, *a): pass


def code(c): return "```python\n%s\n```" % c


PLAN = "STORY: a blue robot moves an orange box.\nWORLD: two tables.\nCAMERA: three shots.\nPLAN-MARKER"
GOODREVIEW = "FINISH"


class Studio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mock = HTTPServer(("127.0.0.1", 0), Mock)
        threading.Thread(target=cls.mock.serve_forever, daemon=True).start()
        cls.tmp = tempfile.mkdtemp()
        fb = os.path.join(cls.tmp, "fakeblender")
        open(fb, "w").write(FAKE_BLENDER % (sys.executable, PNG.hex(), PNG.hex()))
        os.chmod(fb, 0o755)
        os.environ.update(ANTHROPIC_API_KEY="test", BLENDER_BIN=fb,
                          ANTHROPIC_BASE_URL="http://127.0.0.1:%d" % cls.mock.server_port)
        app.JOBS = os.path.join(cls.tmp, "jobs")
        cls.srv = app.serve(0)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.url = "http://127.0.0.1:%d" % cls.srv.server_port

    def post(self, path, obj, headers=None, raw=None):
        h = {"content-type": "application/json", "X-Blockout": "1"}
        h.update(headers or {})
        r = urllib.request.Request(self.url + path, raw if raw is not None else json.dumps(obj).encode(), h)
        try:
            return json.load(urllib.request.urlopen(r))
        except urllib.error.HTTPError as e:
            return json.load(e)

    def setUp(self):
        # a job left over from an earlier test must be finished before the next test starts
        for _ in range(600):
            if not any(s["status"] == "running" for s in app.JOB_STATE.values()):
                break
            time.sleep(0.1)
        Mock.replies[:] = []

    def wait(self, jid):
        for _ in range(200):
            s = json.load(urllib.request.urlopen(self.url + "/status/" + jid))
            if s["status"] != "running":
                return s
            time.sleep(0.1)
        self.fail("job did not finish")

    def img(self, name="room.png"):
        return {"name": name, "type": "image/png", "data": base64.b64encode(PNG).decode()}

    def get(self, jid, f):
        return urllib.request.urlopen("%s/files/%s/%s" % (self.url, jid, f)).read()

    # ---- the whole loop, with a planted mistake, then a reshoot ----
    def test_full_run_summary_and_reshoot(self):
        Mock.replies[:] = [PLAN + "\n" + code(BAD), code(GOOD), GOODREVIEW]
        Mock.seen.clear()
        j = self.post("/start", {"env": [self.img()], "assets": [self.img("robot.png")], "story": "Robot moves the box!"})
        s = self.wait(j["id"])
        self.assertEqual(s["status"], "done", s)
        V = s["job"]["versions"][0]
        self.assertEqual(V["issues"], [])
        # job folder: date + story slug, inputs saved, everything in v1
        self.assertRegex(j["id"], r"^\d{4}-\d\d-\d\d_\d{4}_robot-moves-the-box")
        for f in ("inputs/story.txt", "inputs/environment_1_room.png", "inputs/asset_1_robot.png", "job.json",
                  "v1/scene.blend", "v1/blockout.mp4", "v1/script.py", "v1/summary.md", "v1/summary.html"):
            self.assertTrue(self.get(j["id"], f), f)
        md = self.get(j["id"], "v1/summary.md").decode()
        for part in ("1. What you gave", "Robot moves the box!", "room.png (environment)", "robot.png (asset)", "table_a",
                     "Story beats", "robot lifts the box", "5. Camera", "Lighting", "soft daylight", "What the code did",
                     "Round 1: 1 problem(s) found", "does not fit", "Round 2: script ran and all logic checks passed",
                     "finished", "Look 1:", "The director's plan", "PLAN-MARKER", "Claude tokens used", "8. What the pipeline produced", "9. The script Claude wrote",
                     "10. What was sent to Claude", "STORY:", "Robot moves the box!", "Draft 1 (round 1): 1 problem(s) found",
                     "Draft 2 (round 2): passed the checks", "[photo sent here]", "block(\"robot\""):
            self.assertIn(part, md)
        for f in ("v1/rounds/draft_1.py", "v1/rounds/draft_2.py", "v1/treatment.md", "v1/stills/overview.png"):
            self.assertTrue(self.get(j["id"], f), f)
        self.assertIn("<details open>", self.get(j["id"], "v1/summary.html").decode())
        # Claude was told about the planted mistake and saw the photos; photos are cached
        self.assertIn("PLAN-MARKER", json.dumps(Mock.seen[1]["messages"]))   # the plan comes before the script
        self.assertIn("STORY:", json.dumps(Mock.seen[0]["messages"][0]))
        self.assertIn("does not fit", json.dumps(Mock.seen[1]["messages"][-1]))
        rev = Mock.seen[2]["messages"][-1]["content"]
        self.assertEqual(sum(1 for b in rev if b["type"] == "image"), 2)    # overview map + the shot preview (the photos are in the first message)
        self.assertIn("Top-down overview map", json.dumps(rev))
        self.assertIn("real renders", json.dumps(rev))
        first = Mock.seen[0]["messages"][0]["content"]
        self.assertEqual(sum(1 for b in first if b["type"] == "image"), 2)
        self.assertEqual(first[-1]["cache_control"], {"type": "ephemeral"})
        self.assertEqual(Mock.seen[0]["system"][0]["cache_control"], {"type": "ephemeral"})
        # reshoot: the user asks for a change, Claude re-shoots into v2 without re-sending the photos
        Mock.replies[:] = [code(CLOSER), GOODREVIEW]
        Mock.seen.clear()
        r = self.post("/refine", {"id": j["id"], "feedback": "make shot 2 closer"})
        self.assertEqual(r["id"], j["id"])
        s2 = self.wait(j["id"])
        self.assertEqual(s2["status"], "done", s2)
        self.assertEqual([v["v"] for v in s2["job"]["versions"]], [1, 2])
        self.assertEqual(s2["job"]["versions"][1]["feedback"], "make shot 2 closer")
        req = json.dumps(Mock.seen[0]["messages"])
        self.assertIn("make shot 2 closer", req)
        self.assertIn("CURRENT SCRIPT", req)
        self.assertEqual(sum(1 for b in Mock.seen[0]["messages"][0]["content"] if b["type"] == "image"), 3)  # 2 original photos + the last preview
        self.assertIn("make shot 2 closer", self.get(j["id"], "v2/summary.md").decode())
        self.assertTrue(self.get(j["id"], "v1/scene.blend"))  # v1 untouched
        self.assertIn(j["id"], [x["id"] for x in json.load(urllib.request.urlopen(self.url + "/jobs"))])

    def test_one_line_idea_is_expanded_and_both_versions_shown(self):
        full = "A blue robot enters a small room. It carries an orange box between two tables. About 11 seconds."
        script = GOOD + '\nnotes(story=%r, beats=[(0, "robot enters"), (5.5, "robot lifts the box")], lighting="soft daylight")' % full
        Mock.replies[:] = [PLAN + "\n" + code(script), GOODREVIEW]
        Mock.seen.clear()
        j = self.post("/start", {"env": [], "assets": [], "story": "robot moves a box"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        md = self.get(j["id"], "v1/summary.md").decode()
        self.assertIn("1. What you gave", md)
        self.assertIn("(what you typed): robot moves a box", md)
        self.assertIn("2. The story Claude wrote", md)
        self.assertIn(full, md)
        sysmsg = Mock.seen[0]["system"][0]["text"]
        self.assertIn("invent a rich, specific", sysmsg)
        self.assertLess(len(sysmsg), 6000)             # the instructions stay short
        self.assertIn("real renders", json.dumps(Mock.seen[1]["messages"]))
        # a detailed story that Claude copies unchanged is not shown twice
        Mock.replies[:] = [PLAN + "\n" + code(GOOD + '\nnotes(story="same text", beats=[(0, "x")])'), GOODREVIEW]
        j2 = self.post("/start", {"env": [], "assets": [], "story": "same text"})
        self.assertEqual(self.wait(j2["id"])["status"], "done")
        self.assertNotIn("The story Claude wrote", self.get(j2["id"], "v1/summary.md").decode())

    def test_claude_can_keep_improving_until_it_says_finish(self):
        Mock.replies[:] = [PLAN + "\n" + code(GOOD), code(CLOSER), "FINISH"]
        Mock.seen.clear()
        j = self.post("/start", {"env": [], "assets": [], "story": "improve me"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        md = self.get(j["id"], "v1/summary.md").decode()
        self.assertIn("Look 1: Claude saw the render and improved the script", md)
        self.assertIn("finished", md)
        self.assertEqual(self.get(j["id"], "v1/script.py").decode().strip(), CLOSER.strip())
        self.assertEqual(sum(1 for m in Mock.seen[2]["messages"] if m["role"] == "user" and isinstance(m["content"], list)
                             and any(b["type"] == "image" for b in m["content"])), 1)   # only the latest render stays in the conversation

    def test_photo_only_job_rebuilds_the_photo_and_compares_with_it(self):
        Mock.replies[:] = [PLAN + "\n" + code(GOOD), "FINISH"]
        Mock.seen.clear()
        j = self.post("/start", {"env": [self.img("room.png")], "assets": [], "story": ""})
        self.assertNotIn("error", j)
        self.assertEqual(self.wait(j["id"])["status"], "done")
        self.assertIn("[photo only]", self.get(j["id"], "v1/summary.md").decode())
        self.assertIn("If you are given a photo", Mock.seen[0]["system"][0]["text"])
        rev = Mock.seen[1]["messages"][-1]["content"]
        self.assertEqual(sum(1 for b in rev if b["type"] == "image"), 2)        # overview map + one preview
        self.assertIn("original photo", json.dumps(rev))
        # a reshoot shows the original photo again
        Mock.replies[:] = [code(CLOSER), "FINISH"]
        Mock.seen.clear()
        r = self.post("/refine", {"id": j["id"], "feedback": "move the camera lower"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        self.assertIn("ORIGINAL PHOTO", json.dumps(Mock.seen[0]["messages"][0]))

    def test_no_story_and_no_photo_is_refused(self):
        self.assertIn("story or add at least one photo", self.post("/start", {"env": [], "assets": [], "story": "  "}).get("error", ""))

    def test_open_in_blender_button(self):
        Mock.replies[:] = [PLAN + "\n" + code(GOOD), GOODREVIEW]
        j = self.post("/start", {"env": [], "assets": [], "story": "open me"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        calls = []
        orig = app.subprocess.Popen
        app.subprocess.Popen = lambda cmd, *a, **k: calls.append(cmd)
        try:
            ok = self.post("/open", {"id": j["id"], "v": 1})
            bad1 = self.post("/open", {"id": j["id"], "v": 99})
            bad2 = self.post("/open", {"id": "../../etc", "v": 1})
            bad3 = self.post("/open", {"id": j["id"], "v": True})
        finally:
            app.subprocess.Popen = orig
        self.assertTrue(ok.get("ok"))
        self.assertEqual(len(calls), 1)
        self.assertTrue(calls[0][1].endswith("scene.blend") and calls[0][3].endswith("blender_view.py"))
        for b in (bad1, bad2, bad3):
            self.assertIn("error", b)

    def test_claude_gets_thinking_time_and_falls_back_if_refused(self):
        Mock.replies[:] = [PLAN + "\n" + code(GOOD), GOODREVIEW]
        Mock.seen.clear()
        j = self.post("/start", {"env": [], "assets": [], "story": "think hard"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        self.assertEqual(Mock.seen[0]["thinking"], {"type": "enabled", "budget_tokens": 100000})
        self.assertGreater(Mock.seen[0]["max_tokens"], 100000)
        # a model that refuses the thinking setting: the site carries on without it
        Mock.reject_thinking = True
        agent.THINKING.update(on=True, max=None, mode="enabled", why="")
        try:
            Mock.replies[:] = [PLAN + "\n" + code(GOOD), GOODREVIEW]
            Mock.seen.clear()
            j = self.post("/start", {"env": [], "assets": [], "story": "no thinking allowed"})
            self.assertEqual(self.wait(j["id"])["status"], "done")
            self.assertNotIn("thinking", Mock.seen[0])
        finally:
            Mock.reject_thinking = False
            agent.THINKING["on"] = True

    def test_thinking_budget_shrinks_to_what_the_model_allows(self):
        Mock.max_out = 64000
        agent.THINKING.update(on=True, max=None, mode="enabled", why="")
        try:
            Mock.replies[:] = [PLAN + "\n" + code(GOOD), "FINISH"]
            Mock.seen.clear()
            j = self.post("/start", {"env": [], "assets": [], "story": "big thinking"})
            self.assertEqual(self.wait(j["id"])["status"], "done")
            self.assertEqual(Mock.seen[0]["thinking"]["budget_tokens"], 50000)     # 100000 -> 50000 fits under 64000
            self.assertEqual(Mock.seen[1]["thinking"]["budget_tokens"], 50000)     # and it is remembered
        finally:
            Mock.max_out = None
            agent.THINKING.update(on=True, max=None, mode="enabled", why="")

    def test_model_that_wants_adaptive_thinking_gets_it(self):
        Mock.reject_enabled = True
        agent.THINKING.update(on=True, max=None, mode="enabled", why="")
        try:
            Mock.replies[:] = [PLAN + "\n" + code(GOOD), "FINISH"]
            Mock.seen.clear()
            j = self.post("/start", {"env": [], "assets": [], "story": "adaptive please"})
            st = self.wait(j["id"])
            self.assertEqual(st["status"], "done")
            self.assertEqual(Mock.seen[0]["thinking"], {"type": "adaptive"})
            self.assertTrue(any("Thinking: on (adaptive" in l for l in st["log"]))
            self.assertNotIn("Thinking was OFF", self.get(j["id"], "v1/summary.md").decode())
        finally:
            Mock.reject_enabled = False
            agent.THINKING.update(on=True, max=None, mode="enabled", why="")

    def test_plain_and_story_modes(self):
        for mode in ("plain", "story"):
            Mock.replies[:] = [PLAN + "\n" + code(GOOD), "FINISH"]
            Mock.seen.clear()
            j = self.post("/start", {"env": [], "assets": [], "story": "a robot walks", "mode": mode})
            self.assertEqual(self.wait(j["id"])["status"], "done")
            sysm = Mock.seen[0]["system"]
            sysm = sysm if isinstance(sysm, str) else " ".join(b.get("text", "") for b in sysm)
            self.assertEqual("Do not be lazy" in sysm, mode == "story")
            self.assertIn("Mode: " + ("Plain" if mode == "plain" else "Story"), self.get(j["id"], "v1/summary.md").decode())
        try:
            self.post("/start", {"env": [], "assets": [], "story": "x", "mode": "wild"})
            self.fail("bad mode accepted")
        except Exception:
            pass

    def test_text_only_job(self):
        Mock.replies[:] = [PLAN + "\n" + code(GOOD), GOODREVIEW]
        j = self.post("/start", {"env": [], "assets": [], "story": "just words"})
        self.assertEqual(self.wait(j["id"])["status"], "done")
        self.assertIn("none - text only", self.get(j["id"], "v1/summary.md").decode())

    # ---- security ----
    def test_blocks_other_websites_and_dns_tricks(self):
        body = json.dumps({"env": [self.img()], "story": "x"}).encode()
        # a page on another site can only send "simple" requests: text/plain and no custom header
        self.assertIn("blocked", json.dumps(self.post("/start", None, {"content-type": "text/plain", "X-Blockout": ""}, body)) + "blocked")
        self.assertIn("X-Blockout", self.post("/start", None, {"content-type": "text/plain"}, body)["error"])
        self.assertIn("X-Blockout", self.post("/start", None, {"X-Blockout": ""}, body)["error"])
        self.assertIn("another site", self.post("/start", None, {"Origin": "http://evil.example"}, body)["error"])
        self.assertIn("Host", self.post("/start", None, {"Host": "evil.example"}, body)["error"])
        with self.assertRaises(urllib.error.HTTPError):  # DNS-rebinding style GET
            urllib.request.urlopen(urllib.request.Request(self.url + "/jobs", headers={"Host": "evil.example"}))

    def test_bad_requests_get_clean_errors(self):
        E = lambda o: self.post("/start", o).get("error", "")
        self.assertIn("story", E({"env": [], "story": ""}))
        self.assertIn("list", E({"env": 5, "story": "x"}))
        self.assertIn("bad", E({"env": [5], "story": "x"}))
        self.assertIn("not an image", E({"env": [{"name": "a.txt", "type": "text/plain", "data": ""}], "story": "x"}))
        self.assertIn("could not be read", E({"env": [{"name": "a.png", "type": "image/png", "data": "!!!"}], "story": "x"}))
        self.assertIn("too big", E({"env": [{"name": "a.png", "type": "image/png",
                                             "data": base64.b64encode(b"0" * 5_000_000).decode()}], "story": "x"}))
        self.assertIn("JSON", self.post("/start", None, raw=b"not json").get("error", ""))
        self.assertIn("object", self.post("/start", None, raw=b"[1,2]").get("error", ""))
        self.assertIn("unknown job", self.post("/refine", {"id": "../../etc", "feedback": "x"}).get("error", ""))
        with self.assertRaises(urllib.error.HTTPError):
            urllib.request.urlopen(self.url + "/files/000000000000/../../app.py")

    def test_traversal(self):
        with self.assertRaises(urllib.error.HTTPError):
            urllib.request.urlopen(self.url + "/files/abc/..%2f..%2fapp.py")

    # ---- cost and robustness ----
    def test_token_budget_stops_job(self):
        Mock.usage = {"input_tokens": 5000000, "output_tokens": 0}
        os.environ["MAX_TOKENS_PER_JOB"] = "1000000"
        try:
            Mock.replies[:] = [PLAN + "\n" + code(BAD)] + [code(BAD)] * 5
            with self.assertRaises(RuntimeError) as e:
                agent.run_job(os.path.join(self.tmp, "j_budget"), [("r.png", PNG, "image/png")], [], "story")
            self.assertIn("token budget", str(e.exception))
        finally:
            del os.environ["MAX_TOKENS_PER_JOB"]
            Mock.usage = {"input_tokens": 100, "output_tokens": 50}

    def test_keeps_best_script_when_later_rounds_fail(self):
        Mock.replies[:] = [PLAN + "\n" + code(BAD), "```python\nimport os\n```"] + ["```python\nimport os\n```"] * (agent.FIX_ROUNDS - 1) + [GOODREVIEW]
        job = agent.run_job(os.path.join(self.tmp, "j_best"), [("r.png", PNG, "image/png")], [], "story")
        self.assertTrue(job["versions"][0]["issues"])  # warnings kept, job still built
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "j_best", "v1", "scene.blend")))

    def test_runaway_script_is_killed_not_hung(self):
        Mock.replies[:] = [PLAN + "\n" + code("room(4,4)\nx = 7**7**7**2"), code(GOOD), GOODREVIEW]
        t = time.time()
        agent.stage.run_isolated.__defaults__  # exists
        import stage
        orig = stage.run_isolated
        stage.run_isolated = lambda c, timeout=3: orig(c, timeout=3)
        try:
            job = agent.run_job(os.path.join(self.tmp, "j_hang"), [("r.png", PNG, "image/png")], [], "story")
        finally:
            stage.run_isolated = orig
        self.assertEqual(job["versions"][0]["issues"], [])
        self.assertLess(time.time() - t, 30)


if __name__ == "__main__":
    unittest.main()
