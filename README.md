# Blockout Studio

**Type a story (or just a one-line idea), optionally add photos, and get back a logically correct Blender scene built from
simple coloured blocks, plus a director sheet.** Claude is the agent that does everything: it works out the place, the sizes,
how things move and where the camera goes. Blender is the logic layer, not a beauty renderer. Use the result as the layout
and camera reference for any AI video generator, so it can't "switch things around" between frames.

## Two modes

Pick one under the story box:

- **Plain** - Claude builds your idea with the building commands and nothing else added. It decides the details itself, but no one pushes it to invent.
- **Story** - the same, and Claude is also asked to invent the world, a small story, the camera shots and the lighting before it builds. The plan and the lighting notes appear on the director sheet.

Run both on the same idea to see what the extra invention adds. Example results for "two kittens running in a valley with a river" are in `examples/`: `plain_mode_kittens.blend` and `story_mode_kittens.blend` (open in Blender, press Numpad 0 and Space). `examples/website_story_mode_kittens.html` and `examples/website_plain_mode_kittens.html` are saved copies of the site page after a run (the preview pictures and director sheet are not included, so only the text and log show). Screenshots: `examples/images/story_mode_kittens_camera_view.png` and `story_mode_kittens_topdown.png` (Story mode) and `examples/images/plain_mode_kittens_overview.png` and `plain_mode_kittens_camera_view.png` (Plain mode). The sheet says which mode made it. Photos work the same in both modes.
Lighting is written as notes on the sheet (for the video generator); the Blender render itself uses flat block colours.

### Example: "Two kittens running in a valley with a river"

| | Top-down view | Camera view |
|---|---|---|
| **Plain** | ![Plain mode, top-down](examples/images/plain_mode_kittens_overview.png) | ![Plain mode, camera view](examples/images/plain_mode_kittens_camera_view.png) |
| **Story** | ![Story mode, top-down](examples/images/story_mode_kittens_topdown.png) | ![Story mode, camera view](examples/images/story_mode_kittens_camera_view.png) |

### What Story mode did with that one line

The only input was **"Two kittens running in a valley with a river."** (7 words). In Story mode Claude turned it into a full
director's script before building anything: named characters, a beginning, middle and end, the place and its landmarks, how
every object moves, **seven camera shots with lens, position and timing**, and the lighting. That is the same kind of
detailed script you would otherwise write by hand for a video generator, and it is saved with the job as
[`treatment.md`](examples/story_mode_kittens_job/v1/treatment.md) and on the director sheet. The same script drives the
Blender scene, so the camera moves in the video match it. Plain mode writes no such script: it builds only what the line says.

<details>
<summary>Read the full script Claude wrote from the one line</summary>

**Story: "The Stepping Stones"**
Two kittens live in a green valley split by a winding river: bold, orange **Ginger** and careful, grey **Smokey**. A yellow **Butterfly** drifts down the west bank and Ginger decides she must catch it. Both kittens race north along the bank after it.

- **Beginning:** the kittens tumble after the butterfly through the grass.
- **Middle:** the butterfly crosses the river. Ginger skids to a stop at the water's edge and hesitates. Smokey spots the line of stepping stones, hops across them one by one, and Ginger follows with a nervous bounding leap.
- **End:** the butterfly lands on a pink flower beside a boulder. The kittens creep up and sit side by side, watching it. It lifts off, they chase it a little way up the slope, then sit and watch it vanish over the hills in the golden evening light.

**Place and landmarks**
- The valley floor is green, with the river running north–south in a gentle S-curve through the middle. The river is built from five slightly rotated blue slabs.
- Domed hills (squashed spheres) close the valley on the west, east and north, leaving a gap where the river exits.
- There are cone-and-trunk pine trees on both banks and boulders on the banks and in the water.
- Four stepping stones cross at y≈2. The pink flower and boulder sit on the east bank at (6, 5.5).

**Movement**
- The kittens walk and hop (lift) on the stones. Ginger hesitates at the bank from t=11 to 15.
- The butterfly flies with changing heights, lands on the flower from t=20 to 24, then climbs away.

**Camera (kittens are small, so shots are close and low)**
1. 0–5 s: low, 28–30 mm, tracking the kittens' start through the grass.
2. 5–11 s: from the river side, 35 mm, tracking Ginger as she runs along the bank.
3. 11–16 s: from the west bank, 45 mm, Ginger hesitating while Smokey starts across.
4. 16–20 s: low, 26 mm, from the south, sliding along the stones as both cross.
5. 20–24 s: 40 mm over-the-shoulder from the south-east as the kittens creep up and the butterfly lands.
6. 24–28 s: 35 mm tracking the kittens' chase.
7. 28–32 s: a rising pull-back, 40 mm, showing the kittens small in the big valley.

**Lighting:** late-afternoon golden hour, low sun from the west, long soft shadows, warm light on the grass and cool blue water.

</details>

The full finished jobs, with the video (`blockout.mp4`), `scene.blend`, script, preview stills and director sheet, are in
`examples/plain_mode_kittens_job/` and `examples/story_mode_kittens_job/`.

```
your story (+ optional photos) -> Claude writes a short script -> logic checks fix mistakes
        -> Blender builds the blockout -> Claude looks at previews -> .blend + video + director sheet
```

![The results page](docs/images/results-page.png)
<!-- Add a screenshot of the finished results page here (the stills and director sheet). -->

---

> [!IMPORTANT]
> ## Opening the result in Blender: read this first
> The colours and the story camera are saved in `scene.blend`, but Blender's 3D viewport is a separate display with its own
> settings. If it shows everything **grey** and from some random angle (tiny dots far away), you are just looking at it the wrong
> way. The scene is fine.
>
> Files made by the current version open with block colours and the story camera already switched on. For older files, or if the
> viewport still looks grey:
> 1. Hover over the 3D viewport and press **Numpad 0** to look through the story camera
>    (no numpad: **View > Cameras > Active Camera**).
> 2. In the viewport's top right, open the **Viewport Shading** dropdown (small arrow beside the four sphere icons) and under
>    **Color** change **Material** to **Object**.
> 3. Press **Space** to play the animation.
>
> The picture you get from **Render > Render Animation**, from `blockout.mp4` and from the preview stills on the site always
> has the colours. A red message "Could not read asset listing 'Online Essentials'" is Blender failing to reach its online asset
> library. It is harmless.

![Viewport before and after](docs/images/viewport-before-after.png)
<!-- Add a before (grey) / after (coloured, camera view) screenshot here. -->

---

## What you give it, and what you get

| You give | You get (in `jobs/<date>_<story>/v1/`) |
|---|---|
| A story. A one-line idea is enough ("two kittens running in a valley, alongside a river"): Claude expands it into a full story and keeps everything you said | `scene.blend`: the blockout, animated, with the story camera |
| Optional photos of the place | `blockout.mp4`: a quick video of the blockout |
| Optional photos of characters and props (the file name becomes the asset name, e.g. `robot.png`) | Preview stills (one per camera shot) |
| | `script.py`: the script Claude wrote |
| | `summary.html` / `summary.md`: the **director sheet** (below) |

![A preview still](docs/images/preview-stills.png)
<!-- Add a screenshot of the preview stills here. -->

### The director sheet
Every version comes with a sheet that explains exactly what happened:
1. **What you gave**: your story word for word and the photo list (or "none - text only").
2. **The story Claude wrote**: the expanded story, shown next to what you typed (only when Claude changed it).
3. **What Claude understood**: every environment piece and asset with size, colour and start position, plus the assumptions it made.
4. **Story beats**: a timeline of what happens when.
5. **Camera**: every shot with time, lens, position/movement, what it looks at and which subjects it keeps in frame.
6. **Lighting**: notes for your video prompt. The Blender light itself is one neutral studio light.
7. **What the code did**: round by round, which logic problems were found and fixed, the preview check, Blender timing, tokens used.
8. **Limits for this run**: any warnings left over.

See `examples/kittens_valley_director_sheet.md` for a full example.

![The director sheet](docs/images/director-sheet.png)
<!-- Add a screenshot of the director sheet here. -->

---

## Install and run (Windows)

You need: **Python 3.12 or newer**, **Blender 4.x or 5.x**, and an **Anthropic API key with credit**.

1. **Python.** Install it from [python.org/downloads/windows](https://www.python.org/downloads/windows/). On the first screen tick
   **"Add python.exe to PATH"**, then open a *new* terminal and check `python --version`. (Blender's own Python is separate and does
   not need to match.) If `pip` or `python` is "not recognized", use `py -m pip ...` / `py app.py`, or turn off the two
   `python` entries under Settings > Apps > Advanced app settings > App execution aliases.
2. **Open a terminal in the project folder.** In File Explorer open the `blockout_studio` folder, click the address bar, type `cmd`, Enter.
3. **Install the one dependency:** `python -m pip install requests`
4. **Create your own `.env` file (it is not included in the download or on GitHub, on purpose, because it holds your secret key).** Get a key at the Anthropic console (Settings > API Keys > Create Key; add credit under Billing first).
   Then copy the template: `copy .env.example .env` and `notepad .env`. Make the first line `ANTHROPIC_API_KEY=` followed by your key
   (no spaces, no quotes), and save. Blender is found automatically; if not, add
   `BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`.
5. **Start the site:** `python app.py`, then open <http://127.0.0.1:8765> in your browser.
   (Restart it with Ctrl+C and `python app.py` whenever you change `.env`.)

Never share your key or commit `.env` (it is already in `.gitignore`).

## How to use it

1. **Photos are optional.** Leave both photo boxes empty and describe the place in the story, or add room photos and asset photos.
2. **Write the story.** A single sentence works; more detail gives you more control. Example:
   `two kittens running in a valley, alongside a river`
3. Click **Build the Blender scene** and watch the green log. A run takes a few minutes: Claude writes the script, the code checks it
   and sends problems back, Blender builds a preview, Claude looks at the preview frames, then the final video is rendered.
4. When it finishes you see the stills, the links (`scene.blend`, `blockout.mp4`, `script.py`, `summary.md`) and the director sheet.
5. **Want a change?** Type it in the box under the results ("make shot 3 closer to the kittens", "make the river wider") and click
   **Reshoot**. Claude revises and writes **v2** in the same job folder. Earlier versions are kept, and old jobs can be reopened
   from the dropdown at the top of the page.

![The reshoot box](docs/images/reshoot.png)
<!-- Add a screenshot of the reshoot box / version links here. -->

Using it with a video generator: send `blockout.mp4` as the layout and camera reference, the asset photos as the look, and the
director sheet's story and lighting notes as the prompt. Tell the generator what each block is ("the orange block is the orange
kitten in orange_kitten.png"). Whether to make it follow the blockout exactly or only keep its layout and camera is your choice in
the prompt.

---

## How it works

1. **Claude writes a short Python script** using a few building-block functions in `stage.py`
   (`room`, `block`, `walk`, `face`, `lift`, `carry`, `shot`, `notes`). Units are metres.
2. **The logic checks** run the script in a separate process (killed if it runs away) and look for: blocks inside each other, walking
   through walls, doors too narrow or low, floating or sunk blocks, impossible speeds, pick-ups from too far away, camera gaps and
   overlaps, a camera outside the room or inside a block, subjects out of frame, too small (under 3% of the picture width) or
   hidden behind something. Problems go back to Claude, up to 6 rounds. The best script is kept.
3. **`blender_build.py`** builds the scene in headless Blender (fast Workbench renderer) and renders preview stills.
4. **Claude looks at the stills** and approves or corrects the script.
5. The final `.blend`, video and director sheet are written to the job folder.

Files: `app.py` (the site), `agent.py` (the Claude loop and job folders), `stage.py` (building blocks and checks),
`blender_build.py` (runs inside Blender), `summary.py` (director sheet), `tests/`, `examples/`.

## Safety and cost
- The site only answers requests from its own page on this PC: other websites cannot start jobs on your key.
- Uploads are validated, resized in the browser (max 1568 px) and capped at 4.5 MB each.
- Photos are cached between Claude calls, and there is no token limit by default (set `MAX_TOKENS_PER_JOB` in `.env` if you want one). Claude's thinking is capped by `THINK_TOKENS` (default 100000, `0` turns it off).
- The script runner blocks imports and dangerous names, runs in its own process with a time limit (and a 1 GB memory limit on
  Linux/macOS, time limit only on Windows). It is **not a hard sandbox**: use your own key and your own photos.

## Troubleshooting
| Message | What to do |
|---|---|
| `'pip' is not recognized` | Use `python -m pip install requests` or `py -m pip ...`, or reinstall Python with "Add to PATH" ticked |
| `ANTHROPIC_API_KEY is not set` | `.env` is missing or misnamed (check it is not `.env.txt`); restart the site |
| `Claude API refused the key (401)` | Key is wrong, has stray spaces/quotes, or an old key is set in Windows; restart the site after editing `.env` |
| `Blender not found` | Add `BLENDER_BIN=...\blender.exe` to `.env` |
| Scene looks grey or from far away in Blender | See the highlighted box at the top |
| `Stopped: this job used its token budget` | Raise `MAX_TOKENS_PER_JOB` in `.env` |

## Honest limits
- Blocks show position, size, facing and timing, not body pose, faces or materials. Photos give sizes, layout and colours, not 3D models.
- Collision uses each block's footprint rectangle (cylinders and spheres are treated as boxes). The framing and hiding checks use each
  subject's centre point.
- The Blender light is one neutral light; lighting notes are for the video prompt only.
- Claude's story, sizes and camera choices vary from run to run. Use the reshoot box to steer it.
- Tested on Windows with Blender 5.3 and a real Claude key (text-only story), plus 39 automated tests using a mocked Claude and a fake
  Blender. Render times for long videos have not been measured, and Blender 4.x has not been tested.

## Tests
`python -m unittest discover tests` (logic checks, the whole loop with a mock Claude and fake Blender, reshoots, security).


## How Claude works on each job

Simple on purpose, and cheap:

1. **One prompt.** Your photo(s) and/or story go to Claude with a short instruction: build the scene in Blender. Claude writes a short plan and the script in one reply.
2. **Free checks.** This computer checks the script (overlaps, walls, speeds, camera, hidden or tiny subjects). If something is wrong, Claude is asked to fix it.
3. **Look at the render.** Blender renders a top-down map and previews, and Claude looks at them (next to your photo if you gave one). It either replies FINISH, or sends an improved script and looks again. Claude decides how many times; only its latest render stays in the conversation. (Quiet safety caps exist, far above normal use, and Claude isn't told about them.)
4. **Result:** `scene.blend`, the preview stills, the video and a director sheet (what is in it, how it was checked).

Typical job: a few minutes and a small number of Claude calls. Thinking is capped at `THINK_TOKENS` per answer (default 100000, `0` = off) and the whole job is not limited unless you set `MAX_TOKENS_PER_JOB`.
Run the tests with `python -m unittest discover tests` (44 tests, with a fake Claude and a fake Blender).

## Photo only: "make my scene look like this picture"

Leave the Story box empty and add a photo. Claude then rebuilds what the photo shows as a still scene: it estimates real sizes from familiar
objects, keeps the same left-to-right and near-to-far layout, picks a camera with the same height, direction and lens, and every time it sees a
render it compares it with your original photo and fixes the biggest differences. It is an approximation with blocks, not an exact copy: a
single photo can't show true sizes or what is hidden, so hidden parts are plausible guesses (listed in the assumptions on the sheet).
Add a short story later with the Reshoot box to make things move in the rebuilt scene.

## Opening the result in Blender

Click **Open in Blender (camera view, block colours)** on the results page. The site starts your Blender with the file and switches it to the
story camera (same as Numpad 0) in solid block colours, so you see what the preview stills show. If you double-click `scene.blend` instead and it looks
grey and far away, press Numpad 0 over the viewport and set Viewport Shading > Color to Object.
