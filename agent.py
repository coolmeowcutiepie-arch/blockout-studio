"""agent.py - Claude reads the photos and/or story and writes a short Blender script. The script is checked for free on this
computer (fixes asked for if needed), Blender renders it, Claude looks at the render (next to your photo if you gave one) and
either says FINISH or sends an improved script, as often as it likes. Every run is a "job" folder with versions (v1, v2...).

Needs: ANTHROPIC_API_KEY. Optional: CLAUDE_MODEL, THINK_TOKENS (thinking budget per answer, default 100000, 0 = off),
ANTHROPIC_BASE_URL, BLENDER_BIN, MAX_TOKENS_PER_JOB (default: no limit).
"""
import base64
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

import requests

import stage
import summary

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_LOOKS = 12         # silent safety net only: Claude decides when it is done (replies FINISH). It is never told this number.
FIX_ROUNDS = 6         # silent safety net for fixing checker problems in one script
MAX_IMAGE = 4_500_000  # bytes per image sent to Claude

SYSTEM = """You build a rough 3D "blockout" of a scene in Blender out of coloured blocks, by writing a short Python script with the
functions below. It is a logic layer (positions, sizes, movement, camera), not a beauty render.

If you are given a photo, rebuild what it shows: estimate real sizes from familiar objects (a door is about 2.1 m, a chair seat
0.45 m, a table 0.75 m), keep every object in the same place and the same left-to-right and near-to-far order, match the camera
height, direction and lens of the photo, and use one still shot. If you are given only a story, invent a rich, specific, good-looking
scene and direct it well. Nothing natural is a single straight box. Do not be lazy with a short idea: it is only a seed. Invent the world, a small story with feeling and surprises nobody asked for (characters playing, chasing, crossing, discovering), and shoot it like a movie director with several moving camera shots.

Before the script, think it through out loud in your plan (plain text): the story and the characters (what they want, a beginning,
middle and end), how every object behaves and moves, the place and its landmarks, the camera (each shot: lens, position, why) and the
lighting. Then build exactly that. Reply with the plan and one ```python block. Your script is checked and rendered and you
will be shown the real pictures. Then send a full improved script, or reply FINISH when you are done.

""" + stage.API_DOC
def plain_system(text):
    """Plain mode: build exactly what was typed. Drop the 'invent' and 'think out loud' reminders, keep everything else."""
    i = text.index("If you are given only a story")
    j = text.index("Then build exactly that.")
    k = text.index("Reply with the plan and one")
    return text[:i].rstrip() + "\n\nReply with a short plan and one" + text[k + len("Reply with the plan and one"):]


SYSTEM_PLAIN = plain_system(SYSTEM)
MODES = ("story", "plain")



class Budget:
    """Counts Claude tokens for one job and stops it at a limit."""
    def __init__(self, limit=None):
        self.limit = limit or int(os.environ.get("MAX_TOKENS_PER_JOB", 0))      # 0 = no limit
        self.used = 0

    def check(self):
        if self.limit and self.used >= self.limit:
            raise RuntimeError("Stopped: this job used its token budget (%s). Raise MAX_TOKENS_PER_JOB to allow more." % format(self.limit, ","))


PHOTO_ONLY = ("[photo only] No story was typed. Rebuild the scene shown in the photo(s) as faithfully as possible, as a still scene "
              "seen from the photo's own camera viewpoint.")

REVIEW = """These are the real renders of your latest script: the top-down map (north is up), then the previews%s.
Send a full improved script, or reply FINISH when you are done."""


def log_noop(msg):
    pass


# ---------- talking to Claude ----------
THINKING = {"on": True, "max": None, "mode": "enabled", "why": ""}   # the site adapts these by itself to what the model accepts


def think_tokens():
    try:
        return max(0, int(os.environ.get("THINK_TOKENS", "100000")))   # 0 turns thinking off
    except ValueError:
        return 100000


def thinking_status():
    """Plain words for the log and the director sheet: is Claude really thinking?"""
    if think_tokens() == 0:
        return "off (THINK_TOKENS=0)"
    if not THINKING["on"]:
        return "OFF - the model refused the thinking setting (%s)" % (THINKING["why"] or "no reason given")
    if THINKING["mode"] == "adaptive":
        return "on (adaptive: the model decides how long to think)"
    return "on (up to %d tokens per answer)" % (THINKING["max"] or think_tokens())


def ask(messages, budget, system=SYSTEM, max_tokens=10000):
    """One call to Claude, streamed so a long think never times out. It is NOT restarted once Claude has begun answering:
    only a refusal before any answer (rate limit, overload) or a failed connection is tried again."""
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")
    budget.check()
    base = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com").rstrip("/")
    msgs = list(messages)  # cache the first message (the photos) so later rounds are cheap
    first = msgs[0]
    if isinstance(first["content"], list) and first["content"]:
        blocks = list(first["content"])
        blocks[-1] = {**blocks[-1], "cache_control": {"type": "ephemeral"}}
        msgs[0] = {"role": first["role"], "content": blocks}
    last = msgs[-1]
    if len(msgs) > 1:                                  # second cache point: everything so far (cheap to re-read on the next step)
        lb = [{"type": "text", "text": last["content"]}] if isinstance(last["content"], str) else list(last["content"])
        lb[-1] = {**lb[-1], "cache_control": {"type": "ephemeral"}}
        msgs[-1] = {"role": last["role"], "content": lb}
    body = {"model": os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5"), "max_tokens": max_tokens, "stream": True,
            "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}], "messages": msgs}
    think = min(think_tokens(), THINKING["max"] or think_tokens())
    if THINKING["on"] and think_tokens() > 0:
        if THINKING["mode"] == "adaptive":
            body["thinking"] = {"type": "adaptive"}
            body["max_tokens"] = max_tokens + 32000
        elif think >= 1024:
            body["thinking"] = {"type": "enabled", "budget_tokens": think}
            body["max_tokens"] = max_tokens + think
    for attempt in range(12):
        try:
            r = requests.post(base + "/v1/messages", json=body, stream=True, timeout=(15, 600), headers={
                "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
        except requests.RequestException:
            if attempt >= 3:
                raise
            time.sleep(2 ** attempt)
            continue
        if r.status_code in (401, 403):
            raise RuntimeError("Claude API refused the key (%s) - check ANTHROPIC_API_KEY" % r.status_code)
        if r.status_code == 400 and "thinking" in body and ("thinking" in r.text.lower() or "max_tokens" in r.text.lower()):
            txt = r.text.lower()
            if body["thinking"]["type"] == "enabled":
                half = body["thinking"]["budget_tokens"] // 2
                if ("max_tokens" in txt or "budget" in txt) and half >= 1024 and "adaptive" not in txt:
                    THINKING["max"] = half           # asked for more than the model allows: try half (remembered)
                    body["thinking"]["budget_tokens"] = half
                    body["max_tokens"] = max_tokens + half
                else:                                # this model may want the newer "adaptive" thinking instead
                    THINKING["mode"] = "adaptive"
                    body["thinking"] = {"type": "adaptive"}
                    body["max_tokens"] = max_tokens + 32000
            else:
                THINKING.update(on=False, why=r.text[:160].replace("\n", " "))     # no thinking setting works: carry on without
                del body["thinking"]
                body["max_tokens"] = max_tokens
            continue
        if r.status_code == 429 or r.status_code >= 500:
            if attempt >= 3:
                raise RuntimeError("Claude API error %s: %s" % (r.status_code, r.text[:200]))
            time.sleep(2 ** attempt * 2)
            continue
        if r.status_code != 200:
            raise RuntimeError("Claude API error %s: %s" % (r.status_code, r.text[:300]))
        return read_stream(r, budget)


def read_stream(r, budget):
    """Collect the text of a streamed reply (thinking is skipped) and count its tokens as they arrive."""
    text, out_tokens = [], 0
    for line in r.iter_lines(decode_unicode=True):
        if not line or not line.startswith("data:"):
            continue
        try:
            ev = json.loads(line[5:].strip())
        except ValueError:
            continue
        t = ev.get("type")
        if t == "content_block_delta" and ev.get("delta", {}).get("type") == "text_delta":
            text.append(ev["delta"].get("text", ""))
        elif t == "message_start":
            u = (ev.get("message") or {}).get("usage") or {}
            budget.used += sum(int(u.get(k, 0) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        elif t == "message_delta":
            out_tokens = int((ev.get("usage") or {}).get("output_tokens", 0) or 0)
        elif t == "error":
            raise RuntimeError("Claude API error: %s" % (ev.get("error") or {}).get("message", ev))
    budget.used += out_tokens
    return "".join(text)


def image_block(data, mime):
    return {"type": "image", "source": {"type": "base64", "media_type": mime, "data": base64.b64encode(data).decode()}}


def extract_code(text):
    m = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    return m[-1].strip() if m else None


# ---------- Blender ----------
def find_blender():
    for c in (os.environ.get("BLENDER_BIN"), shutil.which("blender")):
        if c and os.path.exists(c):
            return c
    for pat in (r"C:\Program Files\Blender Foundation\Blender *\blender.exe",
                "/Applications/Blender.app/Contents/MacOS/Blender", "/usr/bin/blender", "/snap/bin/blender"):
        hits = sorted(glob.glob(pat))
        if hits:
            return hits[-1]
    raise RuntimeError("Blender not found - set BLENDER_BIN to the full path of blender.exe")


def build_in_blender(plan, out_dir, mode, timeout=1500):
    os.makedirs(out_dir, exist_ok=True)
    plan_path = os.path.join(out_dir, "plan.json")
    with open(plan_path, "w") as f:
        json.dump(plan, f)
    try:
        p = subprocess.run([find_blender(), "-b", "--factory-startup", "-P", os.path.join(HERE, "blender_build.py"),
                            "--", plan_path, out_dir, mode], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError("Blender took longer than %d s and was stopped" % timeout)
    line = [l for l in p.stdout.splitlines() if l.startswith("RESULT:")]
    if p.returncode != 0 or not line:
        raise RuntimeError("Blender failed (exit %s): %s" % (p.returncode, (p.stderr or p.stdout)[-600:]))
    return json.loads(line[0][7:])


# ---------- job files ----------
def clean_name(n):
    return re.sub(r"[^\w.\- ]", "_", os.path.basename(n))[:60] or "file"


def read_job(job_dir):
    with open(os.path.join(job_dir, "job.json")) as f:
        return json.load(f)


def write_job(job_dir, job):
    tmp = os.path.join(job_dir, "job.json.tmp")      # write a temp file, then swap it in, so a reader never sees half a file
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(job, f, indent=1)
    os.replace(tmp, os.path.join(job_dir, "job.json"))


def save_inputs(job_dir, envs, assets, story):
    d = os.path.join(job_dir, "inputs")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "story.txt"), "w", encoding="utf-8") as f:
        f.write(story)
    saved = []
    for role, items in (("environment", envs), ("asset", assets)):
        for i, (name, data, mime) in enumerate(items, 1):
            fn = "%s_%d_%s" % (role, i, clean_name(name))
            with open(os.path.join(d, fn), "wb") as f:
                f.write(data)
            saved.append({"role": role, "name": clean_name(name), "file": "inputs/" + fn})
    return saved


# ---------- the loop ----------
def first_message(envs, assets, story):
    c = [{"type": "text", "text": "ENVIRONMENT PHOTOS (%d):" % len(envs)}]
    for name, data, mime in envs:
        c += [{"type": "text", "text": name}, image_block(data, mime)]
    c.append({"type": "text", "text": "ASSET PHOTOS (%d). The block name must be the asset name given:" % len(assets)})
    for name, data, mime in assets:
        c += [{"type": "text", "text": "asset name: " + re.sub(r"\W+", "_", name.rsplit(".", 1)[0]).strip("_").lower()},
              image_block(data, mime)]
    c.append({"type": "text", "text": "STORY:\n" + story})
    return {"role": "user", "content": c}


def read_stills(vdir, stills, limit=4, overview=None):
    blocks = []
    if len(stills) > limit:                       # evenly spaced, so every part of the film is still covered
        stills = [stills[round(i * (len(stills) - 1) / (limit - 1))] for i in range(limit)]
    if overview:
        with open(os.path.join(vdir, overview), "rb") as f:
            blocks += [{"type": "text", "text": "Top-down overview map (north is up):"}, image_block(f.read(), "image/png")]
    for s in stills[:limit]:
        with open(os.path.join(vdir, s["file"]), "rb") as f:
            data = f.read()
        if len(data) <= MAX_IMAGE:
            blocks += [{"type": "text", "text": "Preview at t=%.1fs:" % s["t"]}, image_block(data, "image/png")]
    return blocks


def prompt_text(content):
    """The text part of the first message sent to Claude (photos shown as [photo])."""
    if isinstance(content, str):
        return content
    return "\n".join(b["text"] if b["type"] == "text" else "[photo sent here]" for b in content)


def input_photo_blocks(job_dir, job, limit=3):
    """The user's own photos again (from the job's inputs folder), labelled, so Claude can compare its render with them."""
    blocks = []
    for i in job["inputs"][:limit]:
        p = os.path.join(job_dir, i["file"])
        try:
            with open(p, "rb") as f:
                data = f.read()
        except OSError:
            continue
        if len(data) <= MAX_IMAGE:
            mime = "image/png" if p.lower().endswith(".png") else "image/jpeg"
            blocks += [{"type": "text", "text": "ORIGINAL PHOTO (%s: %s). Compare your render with it:" % (i["role"], i["name"])}, image_block(data, mime)]
    return blocks


def make_version(job_dir, job, messages, feedback, log, budget):
    sysm = SYSTEM_PLAIN if job.get("mode") == "plain" else SYSTEM
    """Produce the next version folder (v1, v2...). One prompt, free checks, at most MAX_LOOKS looks at the render."""
    v = len(job["versions"]) + 1
    vdir = os.path.join(job_dir, "v%d" % v)
    os.makedirs(vdir, exist_ok=True)
    first_prompt = messages[0]["content"]
    history, visual, blender_secs = [], [], 0.0

    def settle(reply):
        """Check Claude's script on this computer (free). If it has problems, ask for fixes a few times. Returns the best script."""
        found = None
        for i in range(FIX_ROUNDS + 1):
            messages.append({"role": "assistant", "content": reply})
            code = extract_code(reply)
            problem = ["Your reply had no ```python code block."]
            if code:
                r = stage.run_isolated(code)
                problem = ["The script failed: %s" % r["error"]] if not r["ok"] else r["issues"]
                if r["ok"] and (found is None or len(problem) <= len(found["issues"])):
                    found = {"code": code, "plan": r["plan"], "sheet": r["sheet"], "issues": problem}
            history.append({"round": len(history) + 1, "problems": problem, "code": code})
            if not problem or i == FIX_ROUNDS:
                break
            log("%d problem(s) found, asking Claude to fix: %s" % (len(problem), "; ".join(problem)[:200]))
            messages.append({"role": "user", "content": "Fix these problems and send the full corrected script:\n- " + "\n- ".join(problem)})
            reply = ask(messages, budget, sysm)
        return found

    log("Claude is planning and writing the script...")
    reply = ask(messages, budget, sysm)
    log("Thinking: " + thinking_status())
    if not THINKING["on"] and think_tokens() > 0:
        visual.append("Thinking was OFF for this run: " + thinking_status())
    treatment = None
    if feedback is None and "```" in reply:                  # the short plan Claude wrote before its script
        treatment = reply[:reply.index("```")].strip() or None
        if treatment:
            job["treatment"] = treatment
            write_job(job_dir, job)
    best = settle(reply)
    if best is None:
        raise RuntimeError("Claude could not produce a working script: " + "; ".join(history[-1]["problems"])[:400])
    render_at = None
    for look in range(1, MAX_LOOKS + 1):
        log("Building a preview in Blender (look %d)..." % look)
        t = time.time()
        res = build_in_blender(best["plan"], vdir, "stills")
        blender_secs += time.time() - t
        if render_at is not None:                     # Claude only needs the latest pictures: drop the old ones
            messages[render_at]["content"] = [b for b in messages[render_at]["content"] if b["type"] == "text"
                                              and not b["text"].startswith(("Preview at", "Top-down"))][-1:]
        compare = " (your original photo(s) are in the first message)" if job["inputs"] else ""
        messages.append({"role": "user", "content": read_stills(vdir, res["stills"], overview=res.get("overview")) +
                         [{"type": "text", "text": REVIEW % compare}]})
        render_at = len(messages) - 1
        log("Claude is looking at the render...")
        reply = ask(messages, budget, sysm)
        if not extract_code(reply):
            messages.append({"role": "assistant", "content": reply})
            visual.append("Look %d: Claude was happy with the render and finished." % look)
            break
        new = settle(reply)
        if new and not new["issues"]:
            best = new
            visual.append("Look %d: Claude saw the render and improved the script." % look)
        else:
            visual.append("Look %d: Claude's improved script had problems, so the previous checked version was kept." % look)
            break
    log("Rendering the final blockout video...")
    t = time.time()
    res = build_in_blender(best["plan"], vdir, "video")
    blender_secs += time.time() - t
    with open(os.path.join(vdir, "script.py"), "w", encoding="utf-8") as f:
        f.write(best["code"] + "\n")
    if treatment:
        with open(os.path.join(vdir, "treatment.md"), "w", encoding="utf-8") as f:
            f.write(treatment + "\n")
    prompt = prompt_text(first_prompt)
    plan = best["plan"]
    for i, h in enumerate([h for h in history if h.get("code")], 1):
        os.makedirs(os.path.join(vdir, "rounds"), exist_ok=True)
        with open(os.path.join(vdir, "rounds", "draft_%d.py" % i), "w", encoding="utf-8") as f:
            f.write(h["code"] + "\n")
    files = sorted(os.path.relpath(os.path.join(d, fn), vdir).replace(os.sep, "/") for d, _, fs in os.walk(vdir) for fn in fs)
    pipeline = {"frames": plan["frames"], "fps": plan["fps"], "length": plan["length"], "blocks": len(plan["blocks"]),
                "shots": len(best["sheet"]["cameras"]), "size": [plan["width"], plan["height"]], "files": files}
    title = "Director sheet - %s - version %d" % (job["id"], v)
    secs = summary.sections({"story": job["story"], "mode": job.get("mode", "story"), "inputs": job["inputs"], "feedback": feedback, "sheet": best["sheet"],
                             "history": history, "visual": visual, "issues": best["issues"], "tokens": budget.used,
                             "seconds": blender_secs, "stills": len(res["stills"]), "version": v,
                             "script": best["code"], "prompt": prompt, "pipeline": pipeline, "treatment": treatment})
    with open(os.path.join(vdir, "summary.md"), "w", encoding="utf-8") as f:
        f.write(summary.to_md(title, secs))
    with open(os.path.join(vdir, "summary.html"), "w", encoding="utf-8") as f:
        f.write(summary.to_html(title, secs))
    rec = {"v": v, "feedback": feedback, "issues": best["issues"], "tokens": budget.used,
           "blend": "v%d/scene.blend" % v, "video": "v%d/%s" % (v, res["video"]) if res.get("video") else None,
           "script": "v%d/script.py" % v, "summary": "v%d/summary.html" % v, "summary_md": "v%d/summary.md" % v,
           "stills": ["v%d/%s" % (v, s["file"]) for s in res["stills"]]}
    job["versions"].append(rec)
    write_job(job_dir, job)
    return rec


def run_job(job_dir, envs, assets, story, mode="story", log=log_noop):
    """envs/assets = [(filename, bytes, mime)]. Creates version 1 of a new job. Returns the job dict."""
    os.makedirs(job_dir, exist_ok=True)
    job = {"id": os.path.basename(job_dir), "created": time.strftime("%Y-%m-%d %H:%M"), "story": story, "mode": mode if mode in MODES else "story",
           "inputs": save_inputs(job_dir, envs, assets, story), "versions": []}
    write_job(job_dir, job)
    budget = Budget()
    make_version(job_dir, job, [first_message(envs, assets, story)], None, log, budget)
    return job


def refine_job(job_dir, feedback, log=log_noop):
    """The user looked at the latest version and wants changes. Claude revises and writes the next version."""
    job = read_job(job_dir)
    last = job["versions"][-1]
    with open(os.path.join(job_dir, last["script"]), encoding="utf-8") as f:
        script = f.read()
    stills = []
    for s in last["stills"]:
        fn = s.split("/", 1)[1]
        m = re.search(r"frame_(\d+)", fn)
        stills.append({"file": fn, "t": (int(m.group(1)) - 1) / stage.FPS if m else 0.0})
    content = [{"type": "text", "text": "This is the current blockout (version %d).\nSTORY:\n%s\n\nCURRENT SCRIPT:\n```python\n%s```\n\n"
                "Preview frames of it follow. The user asks for this change:\n%s\n\nSend the full updated script. Keep everything that "
                "works and change only what the request needs. The same checks apply." % (last["v"], job["story"], script, feedback)}]
    vdir = os.path.join(job_dir, "v%d" % last["v"])
    content += input_photo_blocks(job_dir, job) + read_stills(vdir, stills, limit=4)
    make_version(job_dir, job, [{"role": "user", "content": content}], feedback, log, Budget())
    return job


if __name__ == "__main__":
    # command line: python agent.py out_dir story.txt env1.jpg env2.jpg -- asset1.png asset2.png
    out, story_file, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    sep = rest.index("--") if "--" in rest else len(rest)

    def load(f):
        with open(f, "rb") as fh:
            return (os.path.basename(f), fh.read(), "image/png" if f.lower().endswith(".png") else "image/jpeg")
    with open(story_file, encoding="utf-8") as fh:
        story = fh.read()
    print(json.dumps(run_job(out, [load(f) for f in rest[:sep]], [load(f) for f in rest[sep + 1:]], story, log=print), indent=2))
