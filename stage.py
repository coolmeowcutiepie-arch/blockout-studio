"""stage.py - the building blocks Claude's script calls, plus the logic checks.

Claude writes a short script that calls room(), block(), walk(), carry(), shot() ...
run_script() runs it, bakes every frame, and check() lists anything illogical.
to_plan() turns the result into plain JSON for the Blender builder.

Units: metres. FPS 24. Heading 0 faces +Y, 90 faces -X.
"""
import ast
import math
import os
import sys
import time

FPS = 24
DOOR_H = 2.1
EASE = 0.5            # seconds to pick up / put down
TURN_RATE = 240.0     # degrees per second
ROLE_SPEED = {"character": 2.2, "vehicle": 12.0, "prop": 3.0, "flying": 15.0, "scenery": 0.0}
SHAPES = ("box", "cylinder", "sphere", "cone")
WALLS = ("north", "south", "east", "west")
COLORS = {
    "red": (0.85, 0.15, 0.15), "green": (0.2, 0.7, 0.25), "blue": (0.2, 0.4, 0.9),
    "yellow": (0.95, 0.85, 0.2), "orange": (0.95, 0.5, 0.1), "purple": (0.55, 0.3, 0.8),
    "pink": (0.95, 0.5, 0.7), "brown": (0.5, 0.33, 0.2), "grey": (0.6, 0.6, 0.6),
    "gray": (0.6, 0.6, 0.6), "white": (0.95, 0.95, 0.95), "black": (0.1, 0.1, 0.1),
    "tan": (0.8, 0.7, 0.5), "cyan": (0.2, 0.8, 0.85),
}

API_DOC = """\
You write a short Python script. Only these functions exist (plus math and range/len/min/max/abs/round/zip/enumerate/sum/sorted).
No imports, no def/class/while/lambda. Units are metres, time is seconds.
Directions: north=+y, south=-y, east=+x, west=-x. The room is centred on (0,0).
Heading in degrees: 0 faces north (+y), 90 faces west (-x), 180 south, 270 east.

frame(w, h)                      output size in pixels, e.g. frame(1280, 720)
room(width, depth, height=3, openings=[], walls=True, color="white")
    width = east-west size, depth = north-south size. openings = [(wall, offset, width)]
    wall is "north"/"south"/"east"/"west"; offset = centre of the door along that wall
    (x for north/south, y for east/west; 0 = middle). Doors are 2.1 m high.
block(name, size, pos, color="grey", shape="box", role="prop", z=0, heading=0, max_speed=None)
    size = (x, y, z) in metres (x = width, y = front-to-back, z = height).
    pos = (x, y) of the block's centre. z = height of its BOTTOM (0 = floor; 0.75 = on a 0.75 m table).
    shape: box / cylinder / sphere / cone. role: character / vehicle / prop / flying / scenery.
    Real-world size matters: a person is about (0.5, 0.3, 1.7), a door is 0.9 wide, a table top is 0.75 high.
    Characters and vehicles automatically turn to face where they walk.
walk(name, [(t, x, y), ...])     be at (x, y) at time t. Before the first point the block stands at its start pos
    (it starts moving at once to reach the first point). Times must increase. To wait, repeat a point.
face(name, t, toward)            be facing `toward` (a block name or (x, y)) by time t, if standing still
lift(name, [(t, z), ...])        move the bottom height over time (flying things, jumps, lifting)
carry(name, by, t0, t1, offset=(0, 0.8, 0.9), put_z=0)
    `by` picks `name` up during t0 (taking 0.5 s), carries it at offset (right, forward, up) relative to `by`,
    and puts it down at t1 (0.5 s) at height put_z (use a table's height when putting it on a table).
    `up` is measured from the bottom of `by`, so it must be higher than the surface the thing is lifted from.
shot(t0, t1, pos, look_at, lens=35, pos_end=None, look_at_end=None, keep_in_frame=(), ease=True)
    Camera for t0..t1. pos = (x, y, z). look_at = (x, y, z) or a block name. If pos_end / look_at_end are given the camera moves
    smoothly between them. lens in mm (24 wide, 35 normal, 85 close). keep_in_frame = block names that must stay visible.
    The camera must be inside the room (if it has walls) and shots must cover the whole story with no gaps.
    ease=False makes a constant-speed move (use it when chaining several short shots into one long move).
    Subjects named in keep_in_frame must also be big enough: at least 3% of the picture width.
length(seconds)                  total length; every second 0..length needs a camera shot.
notes(beats=[(t, "what happens")], lighting="...", assumptions=["..."], story="...")
    Call once. story = the full story you are building (if the user gave only a short idea, write it out as a complete story
    that keeps everything they said). beats = the story as a timeline. lighting = how the scene should be lit for the final video
    (time of day, sun direction, mood). assumptions = sizes and layout you guessed. These go into the director sheet.
"""


class StageError(Exception):
    pass


class ScriptError(Exception):
    pass


def _smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _interp(pts, t):
    """pts = [(t, v1, v2...)] sorted. Linear, held outside the range."""
    if t <= pts[0][0]:
        return list(pts[0][1:])
    if t >= pts[-1][0]:
        return list(pts[-1][1:])
    for a, b in zip(pts, pts[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 1.0
            return [a[k] + (b[k] - a[k]) * u for k in range(1, len(a))]
    return list(pts[-1][1:])


def _right(h):
    r = math.radians(h)
    return (math.cos(r), math.sin(r))


def _fwd(h):
    r = math.radians(h)
    return (-math.sin(r), math.cos(r))


def _corners(x, y, sx, sy, h):
    rx, ry = _right(h)
    fx, fy = _fwd(h)
    out = []
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        out.append((x + a * sx / 2 * rx + b * sy / 2 * fx, y + a * sx / 2 * ry + b * sy / 2 * fy))
    return out


def _rects_hit(p, q, eps):
    """p, q = (x, y, sx, sy, h). True when the footprints overlap by more than eps (separating axis)."""
    cp, cq = _corners(*p), _corners(*q)
    for h in (p[4], p[4] + 90, q[4], q[4] + 90):
        ax = _right(h)
        pa = [c[0] * ax[0] + c[1] * ax[1] for c in cp]
        pb = [c[0] * ax[0] + c[1] * ax[1] for c in cq]
        if min(max(pa), max(pb)) - max(min(pa), min(pb)) <= eps:
            return False
    return True


def _seg_hits_box(a, b, blk, pose):
    """Does segment a->b (x,y,z) pass through the block? Slab test in the block's own frame."""
    x, y, z, h = pose
    sx, sy, sz = blk["size"]
    rx, ry = _right(h)
    fx, fy = _fwd(h)

    def local(p):
        dx, dy = p[0] - x, p[1] - y
        return (dx * rx + dy * ry, dx * fx + dy * fy, p[2])
    la, lb = local(a), local(b)
    lo = (-sx / 2, -sy / 2, z)
    hi = (sx / 2, sy / 2, z + sz)
    t0, t1 = 0.0, 1.0
    for k in range(3):
        d = lb[k] - la[k]
        if abs(d) < 1e-9:
            if la[k] < lo[k] or la[k] > hi[k]:
                return False
        else:
            u0, u1 = (lo[k] - la[k]) / d, (hi[k] - la[k]) / d
            if u0 > u1:
                u0, u1 = u1, u0
            t0, t1 = max(t0, u0), min(t1, u1)
            if t0 > t1:
                return False
    return True


def _vec_sub(a, b):
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _norm(v):
    n = math.sqrt(sum(c * c for c in v)) or 1e-9
    return [c / n for c in v]


def project(cam, lens, aspect, p):
    """Where does point p land in the picture? Returns (ndc_x, ndc_y, depth, forward_z). ndc within -1..1 is in frame."""
    pos, look = cam
    f = _norm(_vec_sub(look, pos))
    r = _cross(f, [0, 0, 1])
    r = _norm(r) if math.hypot(r[0], r[1]) > 1e-6 else [1, 0, 0]
    u = _cross(r, f)
    d = _vec_sub(p, pos)
    dx = sum(a * b for a, b in zip(d, r))
    dy = sum(a * b for a, b in zip(d, u))
    dz = sum(a * b for a, b in zip(d, f))
    if dz <= 0.05:
        return (None, None, dz, f[2])
    th = 18.0 / lens  # tan(hfov/2), 36 mm sensor
    return (dx / dz / th, dy / dz / (th / aspect), dz, f[2])


class Stage:
    def __init__(self):
        self.w, self.h = 1280, 720
        self.room_ = None
        self.blocks = {}
        self.order = []
        self.walks = {}
        self.lifts = {}
        self.faces = {}
        self.carries = {}
        self.shots = []
        self.len_ = None
        self.poses = {}
        self.carried = {}   # name -> [carrier name or None per frame]
        self.cam = []
        self.n = 0
        self.notes_ = {"beats": [], "lighting": "", "assumptions": [], "story": ""}

    # ---------- the functions Claude's script calls ----------
    def frame(self, w, h):
        if not (160 <= w <= 3840 and 90 <= h <= 2160):
            raise StageError("frame(): size must be between 160x90 and 3840x2160")
        self.w, self.h = int(w), int(h)

    def room(self, width, depth, height=3, openings=(), walls=True, color="white"):
        if self.room_:
            raise StageError("room() was called twice")
        if width <= 0 or depth <= 0 or height <= 0:
            raise StageError("room(): width, depth and height must be positive")
        ops = []
        for o in openings:
            if len(o) != 3 or o[0] not in WALLS:
                raise StageError("room(): each opening is (wall, offset, width) with wall one of %s" % (WALLS,))
            ops.append({"wall": o[0], "offset": float(o[1]), "width": float(o[2]), "height": DOOR_H})
        self.room_ = {"width": float(width), "depth": float(depth), "height": float(height),
                      "openings": ops, "walls": bool(walls), "color": self._color(color)}

    def block(self, name, size, pos, color="grey", shape="box", role="prop", z=0, heading=0, max_speed=None):
        if name in self.blocks:
            raise StageError("block name '%s' used twice" % name)
        if len(size) != 3 or min(size) <= 0:
            raise StageError("block '%s': size must be 3 positive numbers (x, y, z)" % name)
        if shape not in SHAPES:
            raise StageError("block '%s': shape must be one of %s" % (name, SHAPES))
        if role not in ROLE_SPEED:
            raise StageError("block '%s': role must be one of %s" % (name, tuple(ROLE_SPEED)))
        if len(pos) == 3:
            pos, z = pos[:2], pos[2]
        self.blocks[name] = {"name": name, "size": [float(s) for s in size], "pos": [float(pos[0]), float(pos[1])],
                             "z": float(z), "heading": float(heading), "shape": shape, "role": role,
                             "color": self._color(color),
                             "max_speed": float(max_speed) if max_speed else ROLE_SPEED[role]}
        self.order.append(name)
        return name

    def walk(self, name, points):
        self._need(name)
        pts = [(float(t), float(x), float(y)) for t, x, y in points]
        self.walks.setdefault(name, []).extend(pts)

    def lift(self, name, points):
        self._need(name)
        self.lifts.setdefault(name, []).extend((float(t), float(z)) for t, z in points)

    def face(self, name, t, toward):
        self._need(name)
        if isinstance(toward, str):
            self._need(toward)
        self.faces.setdefault(name, []).append((float(t), toward))

    def carry(self, name, by, t0, t1, offset=(0, 0.8, 0.9), put_z=0):
        self._need(name)
        self._need(by)
        if name == by:
            raise StageError("carry(): a block cannot carry itself")
        if t1 <= t0:
            raise StageError("carry(): t1 must be later than t0")
        self.carries.setdefault(name, []).append(
            {"by": by, "t0": float(t0), "t1": float(t1), "off": [float(o) for o in offset], "put_z": float(put_z)})

    def shot(self, t0, t1, pos, look_at, lens=35, pos_end=None, look_at_end=None, keep_in_frame=(), ease=True):
        if t1 <= t0:
            raise StageError("shot(): t1 must be later than t0")
        if isinstance(keep_in_frame, str):
            keep_in_frame = (keep_in_frame,)
        for nm in keep_in_frame:
            self._need(nm)
        for la in (look_at, look_at_end):
            if isinstance(la, str):
                self._need(la)
        if len(pos) != 3:
            raise StageError("shot(): pos must be (x, y, z)")
        self.shots.append({"t0": float(t0), "t1": float(t1), "pos": [float(c) for c in pos],
                           "look": look_at if isinstance(look_at, str) else [float(c) for c in look_at],
                           "pos_end": [float(c) for c in pos_end] if pos_end else None,
                           "look_end": (look_at_end if isinstance(look_at_end, str) or look_at_end is None
                                        else [float(c) for c in look_at_end]),
                           "lens": float(lens), "keep": list(keep_in_frame), "ease": bool(ease)})

    def notes(self, beats=(), lighting="", assumptions=(), story=""):
        self.notes_ = {"beats": [(float(t), str(x)[:300]) for t, x in beats], "lighting": str(lighting)[:1000],
                       "assumptions": [str(a)[:300] for a in assumptions], "story": str(story)[:4000]}

    def length(self, seconds):
        if seconds <= 0 or seconds > 120:
            raise StageError("length(): seconds must be between 0 and 120")
        self.len_ = float(seconds)

    # ---------- helpers ----------
    def _need(self, name):
        if name not in self.blocks:
            raise StageError("unknown block '%s' (blocks so far: %s)" % (name, ", ".join(self.order) or "none"))

    def _color(self, c):
        if isinstance(c, str):
            if c in COLORS:
                return list(COLORS[c])
            if c.startswith("#") and len(c) == 7:
                return [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            raise StageError("unknown colour '%s' (use one of %s or #rrggbb)" % (c, ", ".join(COLORS)))
        if len(c) == 3:
            return [float(v) for v in c]
        raise StageError("bad colour %r" % (c,))

    def total(self):
        if self.len_:
            return self.len_
        ends = [s["t1"] for s in self.shots]
        for pts in list(self.walks.values()) + list(self.lifts.values()):
            ends += [p[0] for p in pts]
        for cl in self.carries.values():
            ends += [c["t1"] + EASE for c in cl]
        return max(ends) if ends else 0.0

    # ---------- baking ----------
    def bake(self):
        self.n = int(round(self.total() * FPS)) + 1
        self.poses, self.carried = {}, {}
        for name in self.order:
            self._bake(name, ())
        self._bake_camera()

    def _bake(self, name, stack):
        if name in self.poses:
            return
        if name in stack:
            raise StageError("carry loop: " + " -> ".join(stack + (name,)))
        b, n, dt = self.blocks[name], self.n, 1.0 / FPS
        carries = sorted(self.carries.get(name, []), key=lambda c: c["t0"])
        for c in carries:
            self._bake(c["by"], stack + (name,))
        # base path
        wp = sorted(self.walks.get(name, []))
        path = [(0.0, b["pos"][0], b["pos"][1])] + wp if wp and wp[0][0] > 0 else (wp or [(0.0, b["pos"][0], b["pos"][1])])
        lp = sorted(self.lifts.get(name, []))
        zpath = [(0.0, b["z"])] + lp if lp and lp[0][0] > 0 else (lp or [(0.0, b["z"])])
        xy = [_interp(path, i * dt) for i in range(n)]
        zs = [_interp(zpath, i * dt)[0] for i in range(n)]
        # heading: auto-face travel for characters/vehicles, plus face() requests
        moving = []
        for i in range(n):
            j = i + 1 if i + 1 < n else i
            i0 = i if j != i else max(0, i - 1)
            moving.append(math.hypot(xy[j][0] - xy[i0][0], xy[j][1] - xy[i0][1]) / dt > 0.1)
        auto = b["role"] in ("character", "vehicle")
        hs, h, last_move = [], b["heading"], -1.0
        faces = sorted(self.faces.get(name, []), key=lambda f: f[0])
        for i in range(n):
            t = i * dt
            target = None
            if moving[i]:
                last_move = t
                if auto:
                    j = min(i + 1, n - 1)
                    i0 = i if j != i else i - 1
                    dx, dy = xy[j][0] - xy[i0][0], xy[j][1] - xy[i0][1]
                    target = math.degrees(math.atan2(-dx, dy))
            else:
                for ft, toward in faces:
                    if ft - 0.6 <= t and ft >= last_move:
                        if isinstance(toward, str):
                            k = self.blocks[toward]["pos"]
                            wpt = self.walks.get(toward)
                            tp = _interp(([(0.0, k[0], k[1])] + sorted(wpt)) if wpt and sorted(wpt)[0][0] > 0
                                         else (sorted(wpt) if wpt else [(0.0, k[0], k[1])]), t)
                        else:
                            tp = toward
                        dx, dy = tp[0] - xy[i][0], tp[1] - xy[i][1]
                        if math.hypot(dx, dy) > 1e-6:
                            target = math.degrees(math.atan2(-dx, dy))
            if target is not None:
                diff = (target - h + 180) % 360 - 180
                step = TURN_RATE * dt
                h += max(-step, min(step, diff))
            hs.append(h)
        pose = [[xy[i][0], xy[i][1], zs[i], hs[i]] for i in range(n)]
        carrier = [None] * n
        # carrying
        for c in carries:
            cp = self.poses[c["by"]]
            i0 = min(n - 1, int(round(c["t0"] * FPS)))
            rest = list(pose[i0])

            def target(i, c=c, cp=cp):
                p = cp[i]
                rx, ry = _right(p[3])
                fx, fy = _fwd(p[3])
                return (p[0] + c["off"][0] * rx + c["off"][1] * fx,
                        p[1] + c["off"][0] * ry + c["off"][1] * fy,
                        p[2] + c["off"][2])
            i1 = min(n - 1, int(round(c["t1"] * FPS)))
            hold = target(i1)
            for i in range(i0, n):
                t = i * dt
                if t <= c["t1"]:
                    w = _smooth((t - c["t0"]) / EASE)
                    tx, ty, tz = target(i)
                    pose[i][0] = rest[0] + (tx - rest[0]) * w
                    pose[i][1] = rest[1] + (ty - rest[1]) * w
                    pose[i][2] = rest[2] + (tz - rest[2]) * w
                    carrier[i] = c["by"]
                else:
                    w = _smooth((t - c["t1"]) / EASE)
                    pose[i][0], pose[i][1] = hold[0], hold[1]
                    pose[i][2] = hold[2] + (c["put_z"] - hold[2]) * w
                    if t <= c["t1"] + EASE:
                        carrier[i] = c["by"]
                pose[i][3] = rest[3]
        self.poses[name], self.carried[name] = pose, carrier

    def _look_point(self, spec, i):
        if isinstance(spec, str):
            p = self.poses[spec][i]
            return [p[0], p[1], p[2] + self.blocks[spec]["size"][2] / 2]
        return list(spec)

    def _bake_camera(self):
        self.cam = []
        for i in range(self.n):
            t = i / FPS
            shot = None
            for s in self.shots:
                if s["t0"] - 1e-6 <= t <= s["t1"] + 1e-6:
                    shot = s
            if shot is None:
                self.cam.append(None)
                continue
            u = (t - shot["t0"]) / (shot["t1"] - shot["t0"])
            u = max(0.0, min(1.0, u))
            ue = _smooth(u) if shot["ease"] else u
            pos = list(shot["pos"])
            if shot["pos_end"]:
                pos = [a + (b - a) * ue for a, b in zip(shot["pos"], shot["pos_end"])]
            look = self._look_point(shot["look"], i)
            if shot["look_end"] is not None:
                le = self._look_point(shot["look_end"], i)
                look = [a + (b - a) * ue for a, b in zip(look, le)]
            self.cam.append({"pos": pos, "look": look, "lens": shot["lens"], "shot": self.shots.index(shot)})

    # ---------- the logic checks ----------
    def check(self):
        found = {}

        def note(kind, key, i, text):
            t = i / FPS
            if key in found:
                found[key][3] = t
            else:
                found[key] = [kind, text, t, t]

        n, R = self.n, self.room_
        if not R:
            return ["[room] no room() call - every story needs a room"]
        if n < 2:
            return ["[length] the story has no length - add walk/shot times or call length()"]
        W, D, H = R["width"], R["depth"], R["height"]

        def fp(name, i):
            p = self.poses[name][i]
            s = self.blocks[name]["size"]
            return (p[0], p[1], s[0], s[1], p[3])

        names = self.order
        # overlap + support
        for i in range(n):
            for a in range(len(names)):
                for b in range(a + 1, len(names)):
                    A, B = names[a], names[b]
                    if self.carried[A][i] == B or self.carried[B][i] == A:
                        continue
                    pa, pb = self.poses[A][i], self.poses[B][i]
                    ha, hb = self.blocks[A]["size"][2], self.blocks[B]["size"][2]
                    if pa[2] < pb[2] + hb - 0.01 and pb[2] < pa[2] + ha - 0.01 and _rects_hit(fp(A, i), fp(B, i), 0.01):
                        note("overlap", ("overlap", A, B), i, "'%s' and '%s' are inside each other" % (A, B))
        for name in names:
            b = self.blocks[name]
            zs = self.poses[name]
            for i in range(n):
                x, y, z, h = zs[i]
                if abs(x) <= W / 2 and abs(y) <= D / 2 and z < -0.02:
                    note("floor", ("sunk", name), i, "'%s' is sunk %.2f m below the floor" % (name, -z))
                if z > 0.02 and b["role"] != "flying" and self.carried[name][i] is None:
                    j = min(i + 1, n - 1)
                    if abs(zs[j][2] - z) > 1e-6 or abs(zs[max(0, i - 1)][2] - z) > 1e-6:
                        continue  # being lifted on purpose
                    held = False
                    for o in names:
                        if o == name:
                            continue
                        po, so = self.poses[o][i], self.blocks[o]["size"]
                        if abs(po[2] + so[2] - z) <= 0.03 and _rects_hit(fp(name, i), fp(o, i), 0.0):
                            held = True
                            break
                    if not held:
                        note("floor", ("float", name), i, "'%s' floats %.2f m above the floor with nothing under it" % (name, z))
        # speed
        for name in names:
            b, ps = self.blocks[name], self.poses[name]
            lim, worst = b["max_speed"], {}
            for i in range(n - 1):
                if self.carried[name][i] or self.carried[name][i + 1]:
                    continue
                d = math.dist(ps[i][:3], ps[i + 1][:3]) * FPS
                if d > lim + 0.05:
                    worst[0] = max(worst.get(0, 0), d)
                    note("speed", ("speed", name), i, "")
            if worst:
                found[("speed", name)][1] = "'%s' moves too fast for a %s (limit %.1f m/s, reaches %.1f m/s)" % (
                    name, b["role"], lim, worst[0])
        # pick-up distance
        for name, cl in self.carries.items():
            for c in cl:
                i0 = min(n - 1, int(round(c["t0"] * FPS)))
                a, bb = self.poses[c["by"]][i0], self.poses[name][i0]
                sa, sb = self.blocks[c["by"]]["size"], self.blocks[name]["size"]
                gap = math.hypot(a[0] - bb[0], a[1] - bb[1]) - max(sa[0], sa[1]) / 2 - max(sb[0], sb[1]) / 2
                if gap > 1.5:
                    note("carry", ("far", name, c["t0"]), i0,
                         "'%s' picks up '%s' at t=%.1f but is %.1f m away from it" % (c["by"], name, c["t0"], gap))
        # walls
        if R["walls"]:
            for name in names:
                b = self.blocks[name]
                for i in range(n):
                    x, y, z, h = self.poses[name][i]
                    if z >= H:
                        continue
                    top = z + b["size"][2]
                    ins = lambda px, py: abs(px) <= W / 2 and abs(py) <= D / 2
                    cin = ins(x, y)
                    for (cx, cy) in _corners(x, y, b["size"][0], b["size"][1], h):
                        if ins(cx, cy) == cin:
                            continue
                        out = (cx, cy) if cin else (x, y)
                        if abs(out[0]) > W / 2 and (abs(out[0]) - W / 2 >= abs(out[1]) - D / 2 or abs(out[1]) <= D / 2):
                            wall = "east" if out[0] > 0 else "west"
                            wx = W / 2 if out[0] > 0 else -W / 2
                            u = (wx - x) / (cx - x) if abs(cx - x) > 1e-9 else 0
                            coord = y + (cy - y) * u
                            need = abs(math.sin(math.radians(h))) * b["size"][0] + abs(math.cos(math.radians(h))) * b["size"][1]
                        else:
                            wall = "north" if out[1] > 0 else "south"
                            wy = D / 2 if out[1] > 0 else -D / 2
                            u = (wy - y) / (cy - y) if abs(cy - y) > 1e-9 else 0
                            coord = x + (cx - x) * u
                            need = abs(math.cos(math.radians(h))) * b["size"][0] + abs(math.sin(math.radians(h))) * b["size"][1]
                        ops = [o for o in R["openings"] if o["wall"] == wall]
                        hit = [o for o in ops if abs(coord - o["offset"]) <= o["width"] / 2 + 0.01]
                        if not hit:
                            if ops:
                                o = min(ops, key=lambda o: abs(o["offset"] - coord))
                                note("wall", ("wall", name, wall), i,
                                     "'%s' (about %.2f m wide) does not fit through the %s opening (%.2f m wide) / goes through the %s wall beside it"
                                     % (name, need, wall, o["width"], wall))
                            else:
                                note("wall", ("wall", name, wall), i, "'%s' goes through the %s wall where there is no opening" % (name, wall))
                        elif top > DOOR_H:
                            note("wall", ("tall", name, wall), i, "'%s' is %.2f m tall but the %s door is only %.1f m high" % (name, top, wall, DOOR_H))
        # camera
        asp = self.w / self.h
        for i in range(n):
            c = self.cam[i]
            if c is None:
                note("camera", ("nocam",), i, "no camera shot covers this time")
                continue
            pos, look = c["pos"], c["look"]
            if R["walls"] and (abs(pos[0]) > W / 2 - 0.1 or abs(pos[1]) > D / 2 - 0.1):
                note("camera", ("camout", c["shot"]), i, "shot %d: camera is outside the room (or in a wall)" % (c["shot"] + 1))
            if pos[2] < 0.2 or (R["walls"] and pos[2] > H - 0.05):
                note("camera", ("camz", c["shot"]), i, "shot %d: camera height %.2f m is outside 0.2..%.2f" % (c["shot"] + 1, pos[2], H - 0.05))
            f = _norm(_vec_sub(look, pos))
            if abs(f[2]) > 0.985:
                note("camera", ("camdown", c["shot"]), i, "shot %d: camera points straight up/down - tilt it a little" % (c["shot"] + 1))
            for name in names:
                if _seg_hits_box(pos, pos, self.blocks[name], self.poses[name][i]):
                    note("camera", ("caminside", c["shot"], name), i, "shot %d: camera is inside '%s'" % (c["shot"] + 1, name))
            for subj in self.shots[c["shot"]]["keep"]:
                p = self.poses[subj][i]
                ctr = [p[0], p[1], p[2] + self.blocks[subj]["size"][2] / 2]
                nx, ny, dz, _ = project((pos, look), c["lens"], asp, ctr)
                if nx is None:
                    note("frame", ("behind", c["shot"], subj), i, "shot %d: '%s' is behind the camera" % (c["shot"] + 1, subj))
                elif abs(nx) > 1.0 or abs(ny) > 1.0:
                    note("frame", ("out", c["shot"], subj), i, "shot %d: '%s' is outside the picture (x=%.2f y=%.2f, must be within -1..1)"
                         % (c["shot"] + 1, subj, nx, ny))
                else:
                    frac = max(self.blocks[subj]["size"]) / dz / (2 * 18.0 / c["lens"])
                    if frac < 0.03:
                        note("frame", ("tiny", c["shot"], subj), i,
                             "shot %d: '%s' is tiny in the picture (%.1f%% of the width, needs 3%%) - move the camera closer or use a longer lens"
                             % (c["shot"] + 1, subj, frac * 100))
                    for o in names:
                        if o in (subj, self.carried[subj][i]) or self.carried[o][i] == subj:
                            continue
                        if _seg_hits_box(pos, ctr, self.blocks[o], self.poses[o][i]):
                            note("frame", ("hidden", c["shot"], subj, o), i,
                                 "shot %d: '%s' is hidden behind '%s'" % (c["shot"] + 1, subj, o))
                            break
        for x in range(len(self.shots)):
            for y in range(x + 1, len(self.shots)):
                a, b = self.shots[x], self.shots[y]
                lo, hi = max(a["t0"], b["t0"]), min(a["t1"], b["t1"])
                if hi - lo > 0.05:
                    note("camera", ("overlap", x, y), int(round(lo * FPS)), "shots %d and %d overlap in time" % (x + 1, y + 1))
                    note("camera", ("overlap", x, y), int(round(hi * FPS)), "")
        out = []
        for kind, text, a, b in sorted(found.values(), key=lambda v: v[2]):
            out.append("[%s] %s (t=%.1f-%.1fs)" % (kind, text, a, b))
        return out[:40]

    def sheet(self):
        hx = lambda c: "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in c)
        assets = []
        for nm in self.order:
            b = self.blocks[nm]
            assets.append({"name": nm, "role": b["role"], "shape": b["shape"], "size": b["size"], "color": hx(b["color"]),
                           "start": [round(self.poses[nm][0][0], 2), round(self.poses[nm][0][1], 2), round(self.poses[nm][0][2], 2)],
                           "moves": bool(self.walks.get(nm) or self.lifts.get(nm) or self.carries.get(nm))})
        cams = [{"n": i + 1, "t0": s["t0"], "t1": s["t1"], "lens": s["lens"], "pos": s["pos"], "pos_end": s["pos_end"],
                 "look": s["look"], "look_end": s["look_end"], "keep": s["keep"], "ease": s["ease"]}
                for i, s in enumerate(self.shots)]
        R = self.room_ or {}
        return {"room": {k: R.get(k) for k in ("width", "depth", "height", "walls", "openings")}, "length": self.total(),
                "frame": [self.w, self.h], "assets": assets, "cameras": cams, "notes": self.notes_}

    # ---------- output ----------
    def to_plan(self):
        r4 = lambda v: round(v, 4)
        last = next((c for c in self.cam if c), None)
        cams = []
        for c in self.cam:
            last = c or last
            cams.append({"pos": [r4(v) for v in last["pos"]], "look": [r4(v) for v in last["look"]], "lens": last["lens"],
                         "shot": last["shot"]})
        return {"fps": FPS, "width": self.w, "height": self.h, "length": self.total(), "frames": self.n,
                "room": self.room_,
                "blocks": [{"name": nm, "size": self.blocks[nm]["size"], "color": self.blocks[nm]["color"],
                            "shape": self.blocks[nm]["shape"], "role": self.blocks[nm]["role"],
                            "pose": [[r4(v) for v in p] for p in self.poses[nm]]} for nm in self.order],
                "camera": cams}


# ---------- safe-ish script runner ----------
_BAD_NODES = (ast.Import, ast.ImportFrom, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda,
              ast.While, ast.Try, ast.With, ast.Global, ast.Nonlocal, ast.Await, ast.Yield, ast.YieldFrom,
              ast.AsyncFor, ast.AsyncWith, ast.Raise)
_BAD_NAMES = {"eval", "exec", "open", "compile", "getattr", "setattr", "delattr", "globals", "locals", "vars",
              "input", "breakpoint", "type", "dir", "object", "super", "memoryview", "__import__"}
_BAD_ATTRS = {"format", "format_map"}
MAX_SCRIPT = 30000
TIME_LIMIT = 3.0


def _safe_range(*a):
    r = range(*[int(x) for x in a])
    if len(r) > 5000:
        raise StageError("range() too long (max 5000)")
    return r


def _validate(tree):
    for node in ast.walk(tree):
        if isinstance(node, _BAD_NODES):
            raise ScriptError("line %s: '%s' is not allowed - use only the stage functions, for-loops and plain maths"
                              % (getattr(node, "lineno", "?"), type(node).__name__))
        if isinstance(node, ast.Name) and (node.id in _BAD_NAMES or node.id.startswith("__")):
            raise ScriptError("line %s: name '%s' is not allowed" % (node.lineno, node.id))
        if isinstance(node, ast.Attribute) and (node.attr.startswith("_") or node.attr in _BAD_ATTRS):
            raise ScriptError("line %s: attribute '%s' is not allowed" % (node.lineno, node.attr))


def run_script(code):
    """Run Claude's script. Returns a baked Stage. Raises ScriptError with a message Claude can act on."""
    if len(code) > MAX_SCRIPT:
        raise ScriptError("script too long (max %d characters)" % MAX_SCRIPT)
    try:
        tree = ast.parse(code, "<script>")
    except SyntaxError as e:
        raise ScriptError("syntax error on line %s: %s" % (e.lineno, e.msg))
    _validate(tree)
    st = Stage()
    ns = {"__builtins__": {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k)
                           for k in ("len", "min", "max", "abs", "round", "int", "float", "str", "list", "tuple", "dict",
                                     "zip", "enumerate", "sum", "sorted", "bool", "reversed", "set", "print", "True", "False", "None")},
          "range": _safe_range, "math": math}
    for fn in ("frame", "room", "block", "walk", "face", "lift", "carry", "shot", "length", "notes"):
        ns[fn] = getattr(st, fn)
    deadline = time.time() + TIME_LIMIT

    def tracer(frame, event, arg):
        if time.time() > deadline:
            raise ScriptError("script ran longer than %.0f s" % TIME_LIMIT)
        return tracer
    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        exec(compile(tree, "<script>", "exec"), ns)
    except (ScriptError, StageError) as e:
        raise ScriptError("%s%s" % (_line(), e))
    except Exception as e:
        raise ScriptError("%s%s: %s" % (_line(), type(e).__name__, e))
    finally:
        sys.settrace(old)
    try:
        st.bake()
    except StageError as e:
        raise ScriptError(str(e))
    return st


def _line():
    tb = sys.exc_info()[2]
    ln = None
    while tb:
        if tb.tb_frame.f_code.co_filename == "<script>":
            ln = tb.tb_lineno
        tb = tb.tb_next
    return "line %d: " % ln if ln else ""


# ---------- run in a separate process (a runaway script can be killed) ----------
def run_isolated(code, timeout=20):
    """Run + check the script in a child process. Returns {"ok":True,"plan","issues","sheet"} or {"ok":False,"error"}."""
    import json
    import subprocess
    try:
        p = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), "--child"], input=code, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "the script took longer than %d s or used too much memory (is a huge number or loop in it?)" % timeout}
    try:
        return json.loads(p.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"ok": False, "error": "the script crashed (%s)" % (p.stderr.strip().splitlines() or ["no message"])[-1][:200]}


def _child():
    import json
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))  # 1 GB (Linux/macOS)
    except Exception:
        pass
    try:
        st = run_script(sys.stdin.read())
        out = {"ok": True, "plan": st.to_plan(), "issues": st.check(), "sheet": st.sheet()}
    except ScriptError as e:
        out = {"ok": False, "error": str(e)}
    except MemoryError:
        out = {"ok": False, "error": "the script used too much memory"}
    print(json.dumps(out))


if __name__ == "__main__" and "--child" in sys.argv:
    _child()
