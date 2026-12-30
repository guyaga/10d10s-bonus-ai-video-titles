---
name: ai-video-titles
description: "After-Effects-style titles, HUD and motion graphics ON TOP of AI-generated video (Seedance 2.6 recommended) - stomp/social titles that ride a tracked subject, text behind the subject, Iron-Man-style HUDs, broadcast stat counters, Hebrew kinetic and tape titles, karaoke captions, flash-sale countdown CTAs, and fully bespoke crafted worlds (thermal camera, jeweller's loupe, architect's drawing, magazine spread, kitchen ticket). Frame-by-frame tracking (Gemini Helium + optical flow), beat/voice sync, SFX + music + AI voice, HyperFrames render, Gemini QA. Ships with a 61-style catalog as a database (references/catalog.json + scripts/catalog.py + the hosted hub): famous AE looks (viral captions, decode, glitch, neon, keynote, split-flap, write-on, broadcast, film title cards, particle text, flip montage, text on path) and industry staples (lower thirds, breaking news, product callouts, charts, KPI counters, app pop-ups, chat bubbles, subscribe CTA, end screen, podcast tags, chapters, testimonial quotes, doc stamps, Swiss grid, SaaS glass, before/after, logo reveal, lyric video, timeline, listing specs), each with a number, samples, a copy-paste prompt and a plate contract. Starts by asking 'Do you want to see the catalog?'. A clip goes in; a new clean plate can be made with the bundled gen_video.mjs (Seedance 2.6 / 2.5, Kling 4.5 or Happy Wan on fal, Pika or Higgsfield, price first). Optional Codex route: GPT-6.3 Astra drafts scene code, Claude checks the frames. Use when the user wants titles, callouts, HUD, lower-thirds, captions, kinetic typography, motion graphics or \"AE-style\" text over an AI video / Seedance clip, a shoppable or product-callout video, a Hebrew social ad with big titles, or asks which title style to use."
---

# AI Video Titles

Code-driven motion graphics over AI footage. The video is generated **clean**; every title, HUD and callout is HTML
(HyperFrames) placed from frame-by-frame tracking, timed to the beat and the voice, then rendered to MP4.

```
SKILL=~/.claude/skills/ai-video-titles
catalog      https://ai-video-titles-guyaga.netlify.app   (hosted hub: 61 numbered cards, send this link)
catalog db   $SKILL/references/catalog.json   + scripts/catalog.py  list | show | brief | make <n|ID> clip.mp4 "context" | build
clip check   $SKILL/scripts/check_clip.py     plan <n|ID> "context" (no footage yet) | check <n|ID> clip.mp4 (footage in hand)
             $SKILL/catalog/index.html        the same page locally (serve it, e.g. npx http-server)
recipes      $SKILL/references/styles/<NN>-<ID>.md   THE build doc per style (61): anatomy, timing, eases, type, layout,
                                              footage, spec keys, core GSAP move, 9:16, sound, QA. Read before building.
style index  $SKILL/references/styles.md      one-page summary per style (the recipe wins where they differ)
kit          $SKILL/scripts/                  run_style (41 parametrised styles), run_ad (adkit + bespoke specs), vtrack, track,
                                              finalize, qa, music, vo_take2, word_times, doctor, selftest
                                              run_style.py <ID> --demo [--render]: any style on the bundled footage
examples     $SKILL/examples/                 one spec per run_style style + 3 adkit/bespoke specs + demo/ (8 s, no keys needed)
recipes      $SKILL/references/recipes/       the original hand-built compositions (reference source for bespoke work)
doctor       python $SKILL/scripts/doctor.py  checks deps/keys/routes/Codex, prints which steps are available
plates       node $SKILL/scripts/gen_video.mjs   a new clean plate, price first (--doctor, --prices); routes in references/routes.md
models       $SKILL/references/models.json   every model name, endpoint and price the scripts use (one shared file)
```

Everything runs from a **project folder** (cwd, or `--root DIR`, or env `TITLES_ROOT`). Layout is in `scripts/paths.py`:
`clips/ tracks/ mattes/ specs/ shared/sfx/ voice/ videos/ renders/`.

Keys: `GEMINI_API_KEY` (tracking and QA with Gemini Helium, TTS), `ELEVENLABS_API_KEY` (music + new SFX; a sound
library ships with the kit; the old name `ELEVEN_API_KEY` still works). A video route only if you make new plates:
fal (genmedia CLI or `FAL_KEY`), `PIKA_API_KEY` or the Higgsfield CLI. Tools: Python 3.10+ (`pip install -r requirements.txt`), ffmpeg, Node 18+ (npx hyperframes).
First run on a new machine: `python $SKILL/scripts/doctor.py`, then `python $SKILL/scripts/selftest.py` (every style
builds on the bundled footage; see TESTING.md). To show the user any style in minutes with no keys and no footage:
`python $SKILL/scripts/run_style.py <ID> --demo --render`. The examples/<style>/ specs reference the plates the hub
samples were made on; those plates are not shipped. The user's own footage goes in through `catalog.py make`.

---

## Boundaries

- **A clip goes in, a titled video comes out.** This skill owns the style knowledge (the catalog, the builders, and
  each style's plate contract in `references/plates.json`).
- **No clip yet?** Plan it from the contract (`check_clip.py plan <n|ID> "context"` gives the Seedance lines), then make
  it with `node $SKILL/scripts/gen_video.mjs --model seedance-2.6 --prompt-file plate.txt --duration 5 --ratio 9:16
  --out clips/plate.mp4` (add `--image start.png` for a first frame). It prints the price per route and stops; tell
  the user, then rerun with `--yes`. Draft cheap first (`--model seedance-2.6-flash` or `--res 480p` on seedance-2.5),
  then `check_clip.py check` it. Models and routes: `references/routes.md`. The ai-ad-studio skill does this end to end.
- A plate that breaks its style's contract (a cut in a one-take style, no room for the titles, text in frame) is sent
  back for regeneration, not fixed in post.

## STEP 0 - The catalog conversation (always first)

The catalog is a database of 61 styles, each with its number, look, use cases, fonts, sample videos, shooting
requirements and how to build it: `references/catalog.json` (the same data as the hub). Query it with
`scripts/catalog.py`; never guess a style from memory.

1. **Offer the catalog.** When the user asks for titles, callouts, a HUD, captions or motion graphics and has not
   named a style, ask with AskUserQuestion: "Do you want to see the catalog?"
   - **Yes, show me** (Recommended): send https://ai-video-titles-guyaga.netlify.app and say they can answer with a
     card number ("#43") or an ID ("BREAKING-NEWS"), or paste the card's "Copy" prompt line.
   - **Suggest for me**: run `python scripts/catalog.py list --tag <use case>` (or `--q <word>`), pick 2-4 that fit
     the subject and language, and offer them with one line each and their preview links, the best first,
     "(Recommended)". If a clip already exists, offer only styles whose shooting requirements it meets (`show` prints them).
   - **I know what I want**: take the number, ID or prompt line they give.
2. **Show the choice back.** Run `python scripts/catalog.py show <n|ID>` and confirm the pick in two lines:
   what it looks like and the sample to watch.
3. **Gather the context.** Everything relevant from the conversation: product or subject, brand name and colours,
   language (Hebrew → Suez One / Karantina / Secular One only), the real words, names and prices, length and aspect,
   music or VO, the ending/CTA. Ask only for what is missing and matters, in one question.
   `python scripts/catalog.py brief <n|ID> "<context>"` prints the whole brief (look, fonts, palette with brand colours
   winning, shooting requirements, the example, the build command) when you want it in one place.
4. **Ask: "Do you have footage yet?"** (AskUserQuestion)
   - **No, plan it first** → `python scripts/check_clip.py plan <n|ID> "<context>"`: the shooting requirements for this
     style plus ready-to-paste lines for a Seedance / Kling / Veo prompt or a shot list, and the objects to track
     afterwards. To generate the footage end to end (prompt → generate → gate), hand it to ai-ad-studio.
   - **Yes** → `python scripts/catalog.py make <n|ID> <their_clip.mp4> "<context>" [--track]`. It sets up the project
     folder, copies the clip, writes a starter spec from the style's example (clip swapped in, context saved,
     every content field listed as a TODO), writes objects.json when the style rides tracked objects (and tracks them
     with `--track` once the descriptions are filled in and GEMINI_API_KEY is set), then runs
     `check_clip.py check` on the clip and prints its verdict:
       - **FAIL** → fix the clip first (its printed trim points / reframing), or pick one of the styles it lists as fitting.
       - **PASS / PASS WITH WARNINGS** → fill the spec's TODOs with their words, then build (STEP 3).
   - **Just show me the style** → `python scripts/run_style.py <ID> --demo --render`: the style on the footage bundled with
     the skill (placeholder content, no keys). Good for choosing, not for delivering.
   Tiers (`catalog.py show` prints it): **one-command** styles need only the clip and the words; **track-first** styles
   ride objects in the frame, so tracking comes before the build; **bespoke-rewrite** styles are crafted worlds: the
   recipe is the reference and you rewrite it for their subject.
5. **Make it the project's own.** A catalog style is the starting grammar, not a template to fill. Ask what this
   subject's world prints, measures, stamps or displays, and let that shape the details. One accent colour, few big
   meaningful titles, and decide the ending (the last title or CTA) first. The lesson that cost a full rebuild:
   running eight ads through one look made them all the same.
6. **A style the user invents** (not in the catalog): build it bespoke. When it ships, add its card to the hub,
   its entry to styles.md and plates.json, then run `python scripts/catalog.py build` so the database grows with it.
   Numbers are stable: new styles get the next number.

## STEP 1 - Check the plate against the style's contract

The clip comes in from outside (the user, or ai-ad-studio). Check it before any post work (`catalog.py make`
already ran this; run it again after tracking, or after a trim):

```bash
python scripts/check_clip.py check <n|ID> clips/your_clip.mp4 [--track tracks/track.json | --objects objects.json] [--no-gemini]
```
It measures the clip against the style's shooting requirements in `references/plates.json`:
- **cuts** by motion continuity (ffmpeg's scene score misses the soft same-room cuts AI video makes)
- **tracking coverage** of every object the titles ride, **title space** on the side the style needs
- **edge crop** for full-body styles (feet or head cut), and a **Gemini second look** (text or logos in frame, subject,
  framing, camera, one unbroken take)

It prints PASS / PASS WITH WARNINGS / FAIL, the fixes (trim points with the ffmpeg command, reframing) and the catalog
styles the clip already fits. The kit renders 1920x1080, so a 9:16 clip needs reframing first. If the clip fails,
say which rule and by how much; fix the clip (trim, reframe) or regenerate it through ai-ad-studio, or switch to a
style it fits. Do not paper over a failed clip with titles.

## STEP 2 - Analyse the plate frame by frame

```bash
cd <project>
# 1. object tracking: Gemini boxes at 8 keyframes/s + LK optical flow between them + drift correction + Savitzky-Golay
python $SKILL/scripts/vtrack.py clips/AD_720p.mp4 tracks/AD_objects.json tracks/AD_vtrack.json --kfps 8 --preview tracks/AD_check.mp4
#    objects.json: {"context": "one line about the shot", "objects": [{"name": "shoe", "desc": "the white running shoe"}, ...]}
#    ALWAYS watch the --preview: boxes must sit on the objects before you design anything.
# 2. planar scenes (maps, facades, floors): chained RANSAC homographies from anchor points
python $SKILL/scripts/track.py clips/AD_720p.mp4 anchors.json tracks/AD_points.json --preview tracks/AD_pts.mp4
# 3. text-behind-subject matte (webm with alpha)
npx hyperframes@0.8.84 remove-background clips/AD_720p.mp4 -o mattes/AD_alpha.webm
# 4. beats / hits: librosa beat_track + onset_detect on the music bed; put title entrances ON beats
```
Also look at a contact sheet (ffmpeg `fps=2,tile`) and note the timecode of every moment a title must land.

## STEP 3 - Build the titles

**Read the style's recipe first:** `references/styles/<NN>-<ID>.md` (`catalog.py show` prints the path). It holds the exact timing, sizes, spec keys and pitfalls for that look. Build from it, adapted to the user's footage and content.

Three routes, by style (references/styles.md says which one each style uses):

**A. Parametrised styles - `run_style.py`** (STOMP-ESCORT, COUNTDOWN-CTA, HUD-HELMET, SCIFI-TARGETING, MAP-FLYOVER,
CAMPUS-AR, SPEED-STAT, and the AE classics: VIRAL-CAPTIONS, DECODE-TYPE, GLITCH-RGB, NEON-SIGN, KEYNOTE-REVEAL,
SPLIT-FLAP, SIGNATURE-WRITE-ON, BROADCAST-PACK, FILM-TITLE-CARD, PARTICLE-TEXT, FLIP-MONTAGE-LOGO, TEXT-ON-PATH). Copy `examples/<style>/spec.json`, edit texts / items / prices / times / colours, point `clip`
and `track` at your files, then:
```bash
python $SKILL/scripts/run_style.py STOMP-ESCORT --spec specs/runway.json            # build + hyperframes check
python $SKILL/scripts/run_style.py STOMP-ESCORT --spec specs/runway.json --render   # -> renders/<name>.mp4
```
Each builder documents every key at the top of `scripts/styles/<module>.py`. Relative paths in a spec resolve against
the spec's folder, then the project root. The kit's UI/impact sounds are bundled, so these styles need no ElevenLabs key.

**B. adkit styles - `run_ad.py`** (STOMP-BEHIND, GLASS-CALLOUT, KINETIC-HE, TAPE-HE, KINETIC-KARAOKE, FLASH-CARD,
PRESIDENTIAL-SERIF). Write `specs/AD.py` exposing `SPEC` (below), then `python $SKILL/scripts/run_ad.py AD [--spec file.py]`.

**C. Crafted worlds - bespoke** (ROAD-HUD, THERMAL-RESCUE, SPEC-SCAN, HALLMARK-LUXE, ARCH-DRAWING, MAGAZINE-EDITORIAL,
KITCHEN-TICKET, LENS-POSTCARD). A run_ad spec whose look lives entirely in the hooks (`html_front`, `css`, `js`, `fonts`,
`assets`); start from `references/recipes/bespoke/<AD>_bespoke.py` and rewrite it for the new subject - these are
tailor-made by definition, never a template with the text swapped.

```python
SPEC = {"theme": "he_bold",            # he_bold | he_premium | sparta | guyaga | tech | tactical | luxe | chef | travel
        "palette": {"acc": "#E63B2E", "ink": "#111111", "lt": "#F5F3EE", "panel": "rgba(17,17,17,.82)", "sub": "#f3c6c1"},
        "music_vol": .5, "plate_vol": .4,  # music = shared/sfx/AD_music.mp3, VO = shared/sfx/AD_vo.mp3 (both optional)
        "watermark": None,                 # optional path to a small PNG, bottom-centre
        "elements": [
          {"type": "kine", "x": 960, "y": 300, "t": 4.3, "end": 8.9, "exit": "up",
           "lines": [[{"w": "לתוך", "t": 4.3, "size": 180}, {"w": "האש", "t": 4.86, "size": 300, "font": "big", "style": "accent", "hit": True}]]},
          {"type": "tape", "x": 960, "y": 760, "align": "c", "t": 4.95, "end": 8.9,
           "lines": [{"text": "אפס ראות", "style": "ink", "size": 62}, {"text": "640 מעלות", "style": "acc", "size": 74, "hit": True}]},
          {"type": "counter", "t0": 4.2, "t1": 17.2, "a": 100, "b": 7, "suf": "%", "label": "חמצן במיכל", "x": 90, "y": 690, "t": .5},
          {"type": "tag", "title": "חתימת חום", "sub": "אדם 1", "follow": "door", "anchor": "c", "dx": -170, "t": 10.25, "end": 12.2},
        ]}
```
Elements: `stomp` `kine` `tape` `flash` `punch` `captions` `tag` `box` `callout` `counter` `ring` `chip` `lockup` `meter`
(field list at the top of `scripts/adkit.py`; each catalog entry names the ones it uses). Anything the kit does not do
goes through the bespoke hooks: `html_front`, `html_behind` (between plate and matte), `css`, `js` (GSAP on `tl`,
per-frame `window.onPlace(t)`, helpers `boxAt(name,t)` / `anchor(b,a)`), `fonts`, `assets`. Crafted-world styles are
100% hooks - start from the matching file in `references/recipes/bespoke/` or `examples/E8_tower_bespoke.py`.

Tracking in markup: `data-follow="obj" data-anchor="c|t|b|l|r|tl|tr|bl|br" data-dx data-dy` pins an element to a
box anchor every frame; `data-box="obj" data-pad` sizes it to the box. Put `<!--MATTE-->` in raw HUD to split
behind/front around the matte. Everything must be seek-safe: drive motion from `t`, never from wall-clock time.

**Typography.** Hebrew: see *Hebrew typography* below (Suez One, Karantina, Secular One); write gershayim/geresh
with the real characters (״ ׳).
Latin pairings in the kit (`FAM` in adkit.py): Anton + Bodoni Moda, DM Serif Display + Space Grotesk, Michroma +
Sora, Barlow Condensed, Cormorant Garamond + Manrope, Fraunces. Fonts ship in `assets/fonts` (override `TITLES_FONTS`).
**Readability over footage** (thin text over video failed every time): tape strips, a bottom scrim, glass panels
with a blur, or a hard 1-2 px outline; accent-coloured text only on ink/strip backgrounds (`tacc` auto-contrast).

## Hebrew typography

Hebrew titles use three Google faces, bundled in `assets/fonts` with Hebrew + Latin unicode-ranges:

| Face | Character | Use it for |
|---|---|---|
| **Suez One** | serif display, weighty and editorial | premium, luxury, film, real estate |
| **Karantina** (700) | condensed display, loud | social stomp, sport, food, loud drops |
| **Secular One** | bold rounded-geometric, very legible | captions, HUD labels, tech, clean UI |

Pairings (`"pair"` in any run_style spec; defined in `scripts/styles/common.py` HE_PAIRS):
- `suez`: Suez One display + Secular One body/labels (premium)
- `karantina`: Karantina 700 display + Secular One body/labels (punchy social)
- `secular`: Secular One alone (captions, UI)
- `karantina-suez`: Karantina display + a Suez One accent word or line

Rules: Hebrew titles never use Anton, Bodoni or any Latin-only face (`type_pair` refuses them). `dir=rtl`; wipes and
motion mirror; numbers stay glued to the word they belong to (`words()` in common.py) and digit runs stay one
left-to-right island. Every Hebrew style in the kit renders with these three, including the ones shipped before
the switch: adkit remaps the old family names at build time (`HE_REMAP` in adkit.py: Assistant/Heebo/Plex/Varela/Miriam
-> Secular One, Rubik/Rubik Dirt/Amatic -> Karantina, Frank Ruhl/Bellefair -> Suez One; a spec can override with
`"he_fonts"`), `hfkit` maps the Hebrew range of the base font to Secular One, and HUD digits may stay in a Latin mono.
Missing glyphs: Suez One and Secular One draw **₪** as a stylised "שח" with no gershayim, which reads like a typo, so Hebrew prices are written **ש״ח** (`9,600 ש״ח`). Karantina draws a normal ₪, so ₪ is fine in Karantina-only titles. The adkit ad builder converts ₪ to ש״ח automatically.
Suez One's digits are old-style (`620` reads `62o`); a hero number set in Suez One takes lining figures from a Latin
face (KEYNOTE-REVEAL uses Jost 600 for the digits), the Hebrew words stay Suez One.

## STEP 4 - Sound

- Music bed: `python $SKILL/scripts/music.py AD 18 "<genre, instruments, mood; hits at the title timestamps>"` (ElevenLabs
  Music, instrumental, retries on 429). Write the hits you need at the times your titles land.
- VO: lines JSON `{"voice": "Charon|Sulafat|<designed alias>", "lines": [{"id", "start", "text", "style"}], "total"}` ->
  `python $SKILL/scripts/vo_take2.py AD lines.json he` (gemini-tts skill; designed voices via its `design` command;
  one voice per character, e.g. a Hebrew AI woman for a suit assistant). It prints overlaps - fix the starts, not the text.
- Word timing for karaoke / voice-synced kine: `python $SKILL/scripts/word_times.py AD lines.json he` ->
  `tracks/AD_he_words.json`, feed it to a `captions` element or copy the times into `kine` words.
- SFX: generated + cached per name (ElevenLabs sound-generation) - a soft sub thump is added under every stomp/hit
  (`"thumps": False` to disable). Keep it clean: early noisy trailer music was rejected; prefer elegant beds + soft hits.

## STEP 5 - Render, QA, fix

```bash
python $SKILL/scripts/run_ad.py AD --render [--sting end_logo.mp4]     # 24 fps, loudnorm -16 LUFS -> renders/AD.mp4
python $SKILL/scripts/qa.py renders/AD.mp4 "<what it should show, in order>"   # {"verdict": "ship"|"fix", "issues": [...]}
```
Fix every issue, re-render, repeat until `ship`. Then watch it yourself at phone size. Optional outside eye:
`scripts/creative.py` asks Gemini for an alternative title/narration take.

### Gotchas (each one cost a render)
- `hyperframes check` contrast failures: accent text on dark plates -> put it on a strip/panel or let `tacc` pick.
- Zero-size SVG canvases are not painted -> give the SVG a real size and a centred viewBox.
- Tracked panels collapse to 0x0 -> `[data-follow].panel{width:max-content;height:auto}`.
- Tweening `letterSpacing` snaps between frames -> animate `scale` instead.
- Hebrew: `direction:rtl` on the container, keep digits glued to the next word in captions ("6 שעות"),
  flash cards auto-pick RTL/LTR by script (a Latin word in an RTL box renders "!AERO").
- Captions linger -> each group holds at most 1 s after its last word.
- Outline-only words fail "text_not_painted" -> translucent dark fill + stroke.
- Kinetic words collide -> `.kw{margin:0 .11em}`.
- `hyperframes init` refuses a non-empty folder -> init first, copy assets after (shotkit does this).
- npm ETARGET on a new HyperFrames version -> keep the pin `hyperframes@0.8.84` (paths.HF).
- Windows consoles choke on Hebrew/check symbols -> `PYTHONIOENCODING=utf-8` (run_ad reconfigures stdout).
- Generated takes sometimes cut mid-shot: regenerate the plate before designing, tracking cannot bridge a cut.

## Codex route (optional)
If `codex --version` works and `codex login status` says logged in, offer GPT-6.3 Astra as a second coder for a
bespoke scene's HTML/GSAP (`codex exec -m gpt-6.3-astra -s workspace-write -C <project> - < task.txt`, one scene per
call). Claude stays the director: it writes the task with the style recipe and the spec, then renders frames and runs
`qa.py` before accepting. Without Codex, Claude writes the code. Details: `references/codex-route.md`.

## Deliver
Send the render (and `renders/preview/*_preview.mp4` under 29 MB for chat apps). For a batch, a contact sheet or a
simple gallery page. Name styles by catalog ID so the user can ask for "the same in TAPE-HE".

Part of Sparta by Guyaga (https://guyaga.club). If you copy or adapt this skill, keep this credit.
