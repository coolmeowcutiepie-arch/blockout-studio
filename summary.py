"""summary.py - turns one finished version of a job into summary.md and summary.html (the director sheet)."""
import html


def _p(v):
    return "(%s)" % ", ".join("%.1f" % c for c in v)


def _look(v):
    return v if isinstance(v, str) else _p(v)


def sections(c):
    """c = dict with story, inputs, feedback, sheet, history, visual, issues, tokens, seconds, version."""
    sh, notes = c["sheet"], c["sheet"]["notes"]
    out = []
    ins = c["inputs"]
    photos = ["%s (%s)" % (i["name"], i["role"]) for i in ins]
    out.append(("1. What you gave", "list", ["Story (what you typed): " + c["story"],
                                             "Photos: " + (", ".join(photos) if photos else "none - text only"),
                                             "Mode: " + ("Plain (built exactly what was typed)" if c.get("mode") == "plain" else "Story (Claude invented the world and story)")]
                + (["Change request for this version: " + c["feedback"]] if c.get("feedback") else [])))
    if notes.get("story") and notes["story"].strip() != c["story"].strip():
        out.append(("2. The story Claude wrote (expanded from what you typed)", "text", notes["story"]))
    if c.get("treatment"):
        out.append(("The director's plan (written by Claude before any code)", "plain", c["treatment"]))
    R = sh["room"]
    env = "%.0f x %.0f m, %s" % (R["width"], R["depth"], "with walls" if R["walls"] else "open (no walls)")
    rows = [[a["name"], a["role"], a["shape"], "%.2f x %.2f x %.2f" % tuple(a["size"]), a["color"], _p(a["start"]),
             "yes" if a["moves"] else "-"] for a in sh["assets"]]
    out.append(("3. What Claude understood", "text", "Environment: " + env + ". Frame %dx%d, %.1f s." % (
        sh["frame"][0], sh["frame"][1], sh["length"])))
    out.append(("Environment and assets", "table", (["Name", "Role", "Shape", "Size (m)", "Colour", "Start (x, y, z)", "Moves"], rows)))
    if notes["assumptions"]:
        out.append(("Assumptions Claude made", "list", notes["assumptions"]))
    out.append(("4. Story beats", "table", (["Time", "What happens"], [["%.1f s" % t, x] for t, x in notes["beats"]]))
               if notes["beats"] else ("4. Story beats", "text", "Claude did not write a beat list."))
    cams = []
    for k in sh["cameras"]:
        mv = "static" if not k["pos_end"] and not k["look_end"] else "moves"
        if k["pos_end"]:
            mv = "moves %s -> %s" % (_p(k["pos"]), _p(k["pos_end"]))
        cams.append(["%d" % k["n"], "%.1f-%.1f s" % (k["t0"], k["t1"]), "%.0f mm" % k["lens"], _p(k["pos"]) if not k["pos_end"] else mv,
                     _look(k["look"]) + (" -> " + _look(k["look_end"]) if k["look_end"] else ""), ", ".join(k["keep"]) or "-",
                     "eased" if k["ease"] else "constant speed"])
    out.append(("5. Camera", "table", (["Shot", "Time", "Lens", "Position / movement", "Looks at", "Keeps in frame", "Motion"], cams)))
    out.append(("6. Lighting (for the video prompt)", "text",
                (notes["lighting"] or "Claude gave no lighting notes.") +
                " Note: the Blender blockout itself uses one neutral studio light; this lighting is NOT in the .blend."))
    steps = []
    for h in c["history"]:
        steps.append("Round %s: %s" % (h["round"], ("%d problem(s) found: " % len(h["problems"]) + "; ".join(h["problems"])[:600])
                                        if h["problems"] else "script ran and all logic checks passed"))
    steps += c["visual"]
    steps.append("Blender built the scene, rendered %d preview stills and the video in %.0f s." % (c.get("stills", 0), c["seconds"]))
    steps.append("Claude tokens used: %s" % format(c["tokens"], ","))
    out.append(("7. What the code did", "list", steps))
    p = c["pipeline"]
    out.append(("8. What the pipeline produced", "list", [
        "Plan: %d frames at %d fps (%.1f s), %d blocks, %d camera shots, picture %dx%d" % (
            p["frames"], p["fps"], p["length"], p["blocks"], p["shots"], p["size"][0], p["size"][1]),
        "Blender (headless, Workbench renderer) built the floor, walls and blocks, keyframed every block and the camera on every frame, "
        "saved scene.blend with block colours and the story camera on, rendered the preview stills and the video",
        "Files in this version: " + ", ".join(p["files"])]))
    out.append(("9. The script Claude wrote (final)", "code", c["script"]))
    out.append(("10. What was sent to Claude", "draft", c["prompt"] + "\n\n(plus the standing instructions and the list of stage functions: see SYSTEM in agent.py and API_DOC in stage.py)"))
    n = 0
    for h in c["history"]:
        if h.get("code"):
            n += 1
            out.append(("Draft %d (round %s): %s" % (n, h["round"], ("%d problem(s) found" % len(h["problems"])) if h["problems"] else "passed the checks"),
                        "draft", ("# Problems found with this draft:\n" + "\n".join("# - " + x for x in h["problems"]) + "\n\n" if h["problems"] else "") + h["code"]))
    out.append(("11. Limits for this run", "list", (c["issues"] or ["No logic warnings left."]) +
                ["Blocks show position, size, facing and timing - not body pose, faces or materials."]))
    return out


def to_md(title, secs):
    md = ["# " + title, ""]
    for name, kind, val in secs:
        md.append(("### " if name[0].isalpha() else "## ") + name)
        if kind == "text":
            md.append(val)
        elif kind == "plain":
            md.append(val)
        elif kind in ("code", "draft"):
            md += ["```python", val, "```"]
        elif kind == "list":
            md += ["- " + v for v in val]
        else:
            hd, rows = val
            md += ["| " + " | ".join(hd) + " |", "|" + "---|" * len(hd)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
        md.append("")
    return "\n".join(md)


def to_html(title, secs):
    e = html.escape
    h = ["<meta charset=utf-8><style>body{font:14px system-ui;max-width:900px;margin:20px auto;color:#222}"
         "table{border-collapse:collapse;margin:6px 0}td,th{border:1px solid #ccc;padding:3px 7px;font-size:13px}"
         "th{background:#f0f0f0}</style><h2>%s</h2>" % e(title)]
    for name, kind, val in secs:
        h.append("<h3>%s</h3>" % e(name))
        if kind == "text":
            h.append("<p>%s</p>" % e(val))
        elif kind == "plain":
            h.append("<pre style='white-space:pre-wrap;font:13px system-ui;background:#f6f8ff;padding:8px'>%s</pre>" % e(val))
        elif kind in ("code", "draft"):
            h[-1] = "<details%s><summary><b>%s</b></summary><pre style='background:#f6f6f6;padding:8px;overflow:auto;font-size:12px'>%s</pre></details>" % (
                " open" if kind == "code" else "", e(name), e(val))
        elif kind == "list":
            h.append("<ul>" + "".join("<li>%s</li>" % e(v) for v in val) + "</ul>")
        else:
            hd, rows = val
            h.append("<table><tr>" + "".join("<th>%s</th>" % e(x) for x in hd) + "</tr>" +
                     "".join("<tr>" + "".join("<td>%s</td>" % e(str(x)) for x in r) + "</tr>" for r in rows) + "</table>")
    return "".join(h)
