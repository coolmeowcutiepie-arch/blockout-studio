"""app.py - the local website. Run: python app.py   then open http://127.0.0.1:8765"""
import base64
import binascii
import json
import mimetypes
import os
import subprocess
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import agent

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = os.path.join(HERE, "jobs")
MAX_BODY = 60_000_000
MAX_ENV, MAX_ASSETS, MAX_STORY = 8, 12, 8000
JOB_STATE = {}
LOCK = threading.Lock()
IMG_TYPES = {"image/png", "image/jpeg", "image/webp", "image/gif"}
ID_RE = r"[A-Za-z0-9_-]{3,90}"


def load_env():
    p = os.path.join(HERE, ".env")
    if os.path.exists(p):
        with open(p, encoding="utf-8-sig") as f:
            for line in f:
                if "=" in line and not line.startswith("#"):
                    k, v = line.strip().split("=", 1)
                    os.environ.setdefault(k, v.strip().strip('"'))


def decode(items, limit, what):
    if not isinstance(items, list) or len(items) > limit:
        raise ValueError("%s must be a list of at most %d images" % (what, limit))
    out = []
    for it in items:
        if not isinstance(it, dict) or not all(isinstance(it.get(k), str) for k in ("name", "type", "data")):
            raise ValueError("bad %s entry" % what)
        if it["type"] not in IMG_TYPES:
            raise ValueError("%s is not an image (png/jpeg/webp/gif)" % it["name"][:60])
        try:
            data = base64.b64decode(it["data"], validate=True)
        except (binascii.Error, ValueError):
            raise ValueError("%s could not be read" % it["name"][:60])
        if len(data) > agent.MAX_IMAGE:
            raise ValueError("%s is too big (max %.1f MB) - resize it" % (it["name"][:60], agent.MAX_IMAGE / 1e6))
        out.append((agent.clean_name(it["name"]), data, it["type"]))
    return out


def new_job_id(story):
    slug = re.sub(r"[^a-z0-9]+", "-", story.lower())[:30].strip("-") or "job"
    base = time.strftime("%Y-%m-%d_%H%M") + "_" + slug
    jid, n = base, 2
    while os.path.exists(os.path.join(JOBS, jid)):
        jid, n = "%s-%d" % (base, n), n + 1
    return jid


def work(jid, fn, *args):
    st = JOB_STATE[jid]

    t0 = time.time()

    def log(m):
        e = int(time.time() - t0)
        st["log"].append("[%d:%02d] %s" % (e // 60, e % 60, m))
    try:
        fn(os.path.join(JOBS, jid), *args, log=log)
        st["status"] = "done"
    except Exception as e:  # shown to the user
        st["status"], st["error"] = "error", str(e)
        log("Error: %s" % e)


def job_json(jid):
    p = os.path.join(JOBS, jid, "job.json")
    if os.path.isfile(p):
        try:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return None
    return None


PAGE = r"""<!doctype html><meta charset=utf-8><title>Blockout Studio</title>
<style>body{font:15px system-ui;max-width:920px;margin:30px auto;padding:0 16px;color:#222}
h1{margin-bottom:0}small{color:#666}label{display:block;margin:18px 0 4px;font-weight:600}
textarea{width:100%;height:120px}button{margin-top:12px;padding:9px 20px;font-size:15px}
#log{background:#111;color:#9f9;padding:10px;white-space:pre-wrap;font:13px monospace;max-height:240px;overflow:auto}
.row img{height:120px;margin:3px;border:1px solid #ccc}.warn{color:#a50}iframe{width:100%;height:560px;border:1px solid #ccc}
.box{border:1px solid #ccd;background:#f7f8ff;padding:10px 14px;margin:14px 0}</style>
<h1>Blockout Studio</h1><small>Photos + story in (choose Story or Plain mode), logical Blender file out. Every run is saved in the <b>jobs</b> folder.</small>
<p id=prev></p>
<label>1. Environment photos<br><small>(optional - leave empty to describe the place in the story)</small></label><input type=file id=env accept="image/*" multiple>
<label>2. Asset photos<br><small>(optional - each file name becomes the asset name, e.g. robot.png)</small></label><input type=file id=assets accept="image/*" multiple>
<label>3. Story<br><small>(a one-line idea is enough: Claude expands it into a full story. Leave it EMPTY if you add a photo: Claude then rebuilds the scene shown in the photo, seen from the photo's own viewpoint)</small></label>
<textarea id=story>Two kittens running in a valley with a river.</textarea>
<label>Mode</label><div><label><input type=radio name=mode value=story checked> <b>Story</b> - Claude invents the world, a small story and several camera shots</label><br><label><input type=radio name=mode value=plain> <b>Plain</b> - Claude builds exactly what you typed, nothing added</label></div>
<button id=go>Build the Blender scene</button>
<div id=out></div>
<script>
const $=id=>document.getElementById(id);
const H={'content-type':'application/json','X-Blockout':'1'};
async function prep(f){try{const b=await createImageBitmap(f);const s=Math.min(1,1568/Math.max(b.width,b.height));
  const c=document.createElement('canvas');c.width=Math.round(b.width*s);c.height=Math.round(b.height*s);
  const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(b,0,0,c.width,c.height);
  return{name:f.name.replace(/\.[^.]+$/,'')+'.jpg',type:'image/jpeg',data:c.toDataURL('image/jpeg',0.88).split(',')[1]}}
  catch(e){return await new Promise(r=>{const x=new FileReader();x.onload=()=>r({name:f.name,type:f.type,data:x.result.split(',')[1]});x.readAsDataURL(f)})}}
async function post(path,obj){const r=await fetch(path,{method:'POST',headers:H,body:JSON.stringify(obj)});return r.json()}
$('go').onclick=async()=>{
  if(!$('story').value.trim()&&!$('env').files.length&&!$('assets').files.length){alert('Write a story or add a photo first.');return}
  const env=await Promise.all([...$('env').files].map(prep)),assets=await Promise.all([...$('assets').files].map(prep));
  begin(await post('/start',{env,assets,story:$('story').value,mode:document.querySelector('input[name=mode]:checked').value}))};
function begin(j){if(j.error){$('out').innerHTML='<p class=warn>'+j.error+'</p>';return}
  $('go').disabled=true;$('out').innerHTML='<h3>Working...</h3><div id=log></div>';poll(j.id)}
async function poll(id){
  const s=await (await fetch('/status/'+id)).json();
  if($('log')){$('log').textContent=s.log.join('\n');$('log').scrollTop=1e9}
  if(s.status==='running'){setTimeout(()=>poll(id),2000);return}
  $('go').disabled=false;show(id,s)}
function show(id,s){
  const J=s.job,f=n=>'/files/'+id+'/'+n;let h='';
  if(s.status==='error')h+='<p class=warn>Failed: '+s.error+'</p>';
  if(J&&J.versions.length){const V=J.versions[J.versions.length-1];
    h+='<h3>'+id+' - version '+V.v+'</h3><p><a href="'+f(V.blend)+'">scene.blend</a> | '+(V.video?'<a href="'+f(V.video)+'">blockout.mp4</a> | ':'')
      +'<button id=ob data-v="'+V.v+'">Open in Blender (camera view, block colours)</button> | <a href="'+f(V.script)+'">script.py</a> | <a href="'+f(V.summary_md)+'">summary.md</a> | saved in <code>jobs/'+id+'/v'+V.v+'</code></p>';
    h+='<div class=row>'+V.stills.map(x=>'<a href="'+f(x)+'"><img src="'+f(x)+'"></a>').join('')+'</div>';
    h+='<h3>Director sheet</h3><iframe src="'+f(V.summary)+'"></iframe>';
    h+='<div class=box><b>Want a change?</b> Tell Claude what to fix and it re-shoots a new version (v'+(V.v+1)+') in the same folder.'
      +'<textarea id=fb placeholder="e.g. make shot 3 closer to the kittens; slow the robot down"></textarea><button id=re>Reshoot</button></div>';
    if(J.versions.length>1)h+='<p>Earlier versions: '+J.versions.slice(0,-1).map(v=>'<a href="'+f(v.summary)+'">v'+v.v+'</a>').join(' | ')+'</p>'}
  $('out').insertAdjacentHTML('beforeend',h);
  if($('ob'))$('ob').onclick=async()=>{const r=await post('/open',{id:id,v:+$('ob').dataset.v});if(r.error)alert(r.error)};
  if($('re'))$('re').onclick=async()=>{const t=$('fb').value.trim();if(!t)return;
    $('re').disabled=true;$('out').innerHTML='<h3>Re-shooting...</h3><div id=log></div>';begin(await post('/refine',{id:id,feedback:t}))}}
async function jobs(){const j=await (await fetch('/jobs')).json();if(!j.length)return;
  $('prev').innerHTML='Open an earlier job: <select id=sel><option value="">-</option>'+j.map(x=>'<option value="'+x.id+'">'+x.id+' ('+x.versions+' v)</option>').join('')+'</select>';
  $('sel').onchange=async e=>{if(e.target.value){$('out').innerHTML='';const s=await (await fetch('/status/'+e.target.value)).json();show(e.target.value,s)}}}
jobs();
</script>"""


class H(BaseHTTPRequestHandler):
    port = 0

    def send(self, code, body, ctype="application/json"):
        if not isinstance(body, bytes):
            body = (json.dumps(body) if ctype == "application/json" else body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def guard(self, post):
        """Only this browser tab on this PC may talk to the site (blocks other websites and DNS tricks)."""
        ok_host = ("127.0.0.1:%d" % H.port, "localhost:%d" % H.port)
        if self.headers.get("Host", "") not in ok_host:
            self.send(403, {"error": "bad Host header"})
            return False
        if post:
            origin = self.headers.get("Origin")
            if origin and origin not in ("http://" + h for h in ok_host):
                self.send(403, {"error": "request from another site was blocked"})
                return False
            if self.headers.get("X-Blockout") != "1" or not self.headers.get("Content-Type", "").startswith("application/json"):
                self.send(403, {"error": "missing X-Blockout header or JSON content type"})
                return False
        return True

    def do_GET(self):
        if not self.guard(False):
            return
        if self.path == "/":
            return self.send(200, PAGE, "text/html; charset=utf-8")
        if self.path == "/jobs":
            out = []
            for jid in sorted(os.listdir(JOBS) if os.path.isdir(JOBS) else [], reverse=True):
                j = job_json(jid) if re.fullmatch(ID_RE, jid) else None
                if j:
                    out.append({"id": jid, "story": j["story"][:80], "versions": len(j["versions"])})
            return self.send(200, out)
        m = re.fullmatch(r"/status/(%s)" % ID_RE, self.path)
        if m:
            jid = m.group(1)
            job = job_json(jid)
            if jid in JOB_STATE or job:
                st = JOB_STATE.get(jid) or {"status": "done", "log": [], "error": None}
                return self.send(200, {**st, "job": job})
        m = re.fullmatch(r"/files/(%s)/(.+)" % ID_RE, self.path)
        if m:
            base = os.path.realpath(os.path.join(JOBS, m.group(1)))
            p = os.path.realpath(os.path.join(base, m.group(2)))
            if p.startswith(base + os.sep) and os.path.isfile(p):
                with open(p, "rb") as f:
                    return self.send(200, f.read(), mimetypes.guess_type(p)[0] or "application/octet-stream")
        self.send(404, {"error": "not found"})

    def read_json(self):
        try:
            n = int(self.headers.get("Content-Length", 0))
        except ValueError:
            n = -1
        if n < 0 or n > MAX_BODY:
            self.send(413, {"error": "request too big (max %d MB)" % (MAX_BODY // 1000000)})
            return None
        try:
            d = json.loads(self.rfile.read(n))
        except (ValueError, UnicodeDecodeError):
            self.send(400, {"error": "request was not valid JSON"})
            return None
        if not isinstance(d, dict):
            self.send(400, {"error": "request must be a JSON object"})
            return None
        return d

    def start_thread(self, jid, fn, *args):
        with LOCK:
            if any(s["status"] == "running" for s in JOB_STATE.values()):
                return self.send(409, {"error": "a job is already running - wait for it to finish"})
            JOB_STATE[jid] = {"status": "running", "log": ["Job started."], "error": None}
        threading.Thread(target=work, args=(jid, fn) + args, daemon=True).start()
        self.send(200, {"id": jid})

    def do_POST(self):
        if not self.guard(True):
            return
        if self.path not in ("/start", "/refine", "/open"):
            return self.send(404, {"error": "not found"})
        d = self.read_json()
        if d is None:
            return
        if not os.environ.get("ANTHROPIC_API_KEY"):
            return self.send(400, {"error": "ANTHROPIC_API_KEY is not set (put it in .env)"})
        if self.path == "/open":
            return self.open_in_blender(d)
        try:
            if self.path == "/start":
                story = d.get("story", "")
                if not isinstance(story, str) or len(story) > MAX_STORY:
                    raise ValueError("the story must be text of at most %d characters" % MAX_STORY)
                envs = decode(d.get("env", []), MAX_ENV, "environment photos")
                assets = decode(d.get("assets", []), MAX_ASSETS, "asset photos")
                if not story.strip():
                    if not (envs or assets):
                        raise ValueError("write a story or add at least one photo")
                    story = agent.PHOTO_ONLY      # photo only: Claude rebuilds what the photo shows
                os.makedirs(JOBS, exist_ok=True)
                jid = new_job_id(story)
                mode = d.get("mode", "story")
                if mode not in agent.MODES:
                    raise ValueError("mode must be story or plain")
                return self.start_thread(jid, agent.run_job, envs, assets, story.strip(), mode)
            jid, fb = d.get("id"), d.get("feedback")
            if not isinstance(jid, str) or not re.fullmatch(ID_RE, jid) or not (job_json(jid) or {}).get("versions"):
                raise ValueError("unknown job")
            if not isinstance(fb, str) or not fb.strip() or len(fb) > 2000:
                raise ValueError("describe the change you want (1-2000 characters)")
            return self.start_thread(jid, agent.refine_job, fb.strip())
        except ValueError as e:
            self.send(400, {"error": str(e)})

    def open_in_blender(self, d):
        """Open a saved version in the user's Blender, already looking through the camera in block colours."""
        jid, v = d.get("id"), d.get("v")
        if not isinstance(jid, str) or not re.fullmatch(ID_RE, jid) or not isinstance(v, int) or isinstance(v, bool):
            return self.send(400, {"error": "unknown version"})
        blend = os.path.join(JOBS, jid, "v%d" % v, "scene.blend")
        if not os.path.isfile(blend):
            return self.send(400, {"error": "that version has no scene.blend"})
        try:
            subprocess.Popen([agent.find_blender(), blend, "--python", os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_view.py")])
        except (OSError, RuntimeError) as e:
            return self.send(500, {"error": "could not start Blender: %s" % e})
        self.send(200, {"ok": True})

    def log_message(self, *a):
        pass


def serve(port=8765):
    os.makedirs(JOBS, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    H.port = srv.server_port
    return srv


if __name__ == "__main__":
    load_env()
    port = int(os.environ.get("PORT", 8765))
    print("Blockout Studio on http://127.0.0.1:%d   (jobs are saved in %s)" % (port, JOBS))
    serve(port).serve_forever()
