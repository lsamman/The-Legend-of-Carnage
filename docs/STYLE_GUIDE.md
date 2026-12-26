# Making a new fighter for Electoral Carnage

Everything here was measured from the installed game (Unity 6000.4.0f1, Mono) or tested on a copy of it.
Times are in ticks: 60 ticks = 1 second.

## Drawing

| Rule | Value |
|---|---|
| Scale | 10 pixels per unit, pivot at bottom centre, lowest outline row on the ground line |
| Standing height | 62-66 px for most of the cast (Teddy 57, Taft 81, Lincoln 90 with hat). Ours: 66 |
| Width | 41-56 px typical, 33-73 px extremes |
| Colours | 12-40 per drawing, no semi-transparent pixels |
| Outline | pure black `#000000`, heavier outside than inside |
| Shading | 2-3 flat tones per material, hard edges, no gradients |
| Build | big head, chunky body, three-quarter view facing right |
| Energy effects | flat colour bands, **no** black outline |

`art/px.py` applies these rules; `art/heads.py` holds the heads as pixel maps; `art/fighters.py` holds bodies and poses.

### Bodies
Every fighter gets their own body: their own height, shoulders, limb lengths, stoop and poses. Never reuse another fighter's.
`art/body.py` is the pen, `art/human.py` handles two-legged fighters, `art/bodies.py` holds each fighter's real build and outline, and the poses are in `art/cast1.py`, `cast2.py` and `chris.py`.
Start from photos of the character and exaggerate what is really there: RFK is lean with creases, not bulky. Check the plain black silhouettes side by side (`python3 art/lineup.py out.png`); you should be able to name everyone.
Arms grow out of the torso: the shoulder is drawn as one shape with the body, with no outline across the joint.
Flowery and Spamton are the exception: they use their real Deltarune sprites (`art/flowery.py`, `art/spamton.py`).

## Animation timing

| Move | Drawings | Ticks per drawing |
|---|---|---|
| Idle | 4-5 | 8-10 (ours 9/9/9/9/9) |
| Run | 8 | 4-6 |
| Dash | 4 | 2/4/6/10 |
| Jump squat / landing | 2 | 1/2 and 2/1 |
| Jump (somersault) | 7 | 3/4/5/4/3/4/3 |
| Basic punch | 5 | 5/2/2/2/10: wind-up, **smear**, hold, hold, recover |

The smear is one stretched, flat-coloured shape. The hitbox switches on with that drawing.

## Supers

1. **Startup**, 15-43 ticks: a clear pose, often with a voice line.
2. **Flash**: freeze, music stops, shrinking star burst (one 5-tick blank, then 8 drawings at 3 ticks).
3. **Charge or cinematic**: a held pose, or full-screen art at 3-9 ticks per drawing in 2-4 flat colours.
4. **Hit or miss branch**: separate animations.
5. **Impact, then a win pose** that ends on a hold or a loop.

### How ours land
The ultimate is a real strike, checked by the game's own hit boxes while both fighters can move (`Strike` and `LegendReach` in `mod/src/Supers.cs`).

| Step | Ticks | What it means |
|---|---|---|
| Wind-up | about 16 | cannot be hit; the opponent can already move away |
| Flash | frozen | nobody moves |
| Strike | 1 + 10 | the fighter's own punch boxes, lunging forward 3.5 units; cannot be hit |
| Miss | 26, then about 11 to recover | wide open, and the meter is spent |

It reaches about 9 units from a standing start; a plain punch reaches about 6.5. An opponent at punch range who has not moved by the flash gets hit. One who jumps, dashes away or stands further off does not.
To tune it: `Lunge` (units per tick), the `10` active ticks and the `26` open ticks in `Strike`, and the wind-up line in `Fit`.
For comparison, Obama's own super is a low beam as long as the screen after 29 ticks, and he cannot be hit if it misses.

### The scenes
`art/supers1.py`, `supers2.py`, `supers3.py` and `dunk.py` draw the 14 scenes at 300x178, with sound from `art/sfx.py`. Rebuild one with `python3 supers1.py make HankHill`.
The opponent in a scene is never drawn in. The scene only stores a place, a pose and an angle, and the mod puts in the real opponent's pictures.
Flowery and Spamton use Deltarune's own lettering; everyone else has block letters.

Beam recipe (from Obama): ball, blob, stretch at 2 ticks each, then full-screen beam at 4 ticks per drawing,
three flat bands, with a splash at the muzzle that is redrawn every drawing. `art/supers.py` builds Steve Jobs'
Ibeam this way (33 drawings, 137 ticks).

Existing super costs run from 0 to 11, mostly 4-6. Super names and costs are plain text and numbers in the select menu.

## How a new fighter gets into the game
1. Draw the frames and run `python3 art/export_cast.py`. Each fighter lands in `art/out/<Name>` with a `map.txt` that says which game move uses which drawing.
2. Run `python3 art/menu.py <preview folder>` for the 34x102 banner, the name logo and the cutout photo.
3. Add a line for the fighter in `mod/pack.py`: name, base fighter, super name, column and row.
4. Give them a scene in one of the `art/supers*.py` files.
5. Run `sh mod/build.sh`, then `python3 mod/install.py`. Undo with `python3 mod/install.py --uninstall`.

The mod adds one DLL and one folder and registers the DLL in two startup lists, which it backs up first. The game's own code and pictures are not changed.
A Steam update or "verify files" removes it; run the installer again.

## Settings you can change
Close the game, edit the file, save, then run `python3 mod/install.py`.

| File | What it does |
|---|---|
| `mod/tweaks.txt` | health, damage, speed and jump height for all 24 fighters. It starts at the normal values |
| `mod/skins.txt` | extra colours, one skin per line. 43 to start with. In the game, pick them with left and right while choosing the ultimate |
| `audio/Flowery/voice.txt` | when Flowery talks. This one needs `sh mod/build.sh` first |

`python3 mod/skins.py` rewrites `skins.txt` from its colour lists, so change that file instead if you want your skins to survive it.

## Stages
Eight, on the stage menu after the game's own: The Projects, The 6 7 Casino, Freddy Fazbear's, Cyber City, The Shadow Realm, Galactic Senate, The Twelve Towers and The Court.
Each folder in `mod/stages` has a `stage.txt` (name, music, order) and a list of pictures with their depth. The music is the game's own. The art comes from `art/stages1.py`, `stages2.py` and `export_stages.py`.

Every layer is 950 x 525 pixels. The middle 750 is what you draw; `Layer.widen` adds 100 mirrored pixels on each side, with lettering turned back the right way. A widescreen window needs that much when the fighters are in opposite corners. Walls and hanging things must reach the top (`H`), or a gap shows when the camera pulls back.

## Checked on a copy of the game
- All 14 fighters can be picked and played, and Random includes them. The original fighters are still in their places.
- All 14 ultimates: hit from 5 to 7 units, play the full scene with the real opponent, and win the match. All 14 miss from 12 units.
- Against opponents who move: running away or jumping early escapes it, walking into it does not. Against live computer opponents at punch range, 5 of 6 first tries landed.
- A missed ultimate can be punished, and the next one still works. Player 2's side and starting in the air work too.
- The computer uses the ultimates itself, though in some matches it never does.
- Regular moves show only our drawings, and jumps match the original fighters exactly.
- Stats and skins work in the menu, in matches and in the scenes.
- With the game's online flag on, the fighters and stages remove themselves and come back afterwards.
- Uninstalling puts both startup lists back exactly as they were.

## Not done or not tested
- Specials use borrowed poses. Body hit boxes are the base fighter's, so tiny Plankton and Spamton can be hit above their heads.
- Second supers are only ideas (see FIGHTER_PLANS.md).
- No real online match was ever tried, only the flag. Play offline.
- All tests ran muted, so nobody has judged the sound by ear. That includes the trailer, whose sound was only measured.

## Trailer
`trailer/The Legend of Carnage.mp4`: 60 seconds, 1920 x 1080, 60 pictures a second. The fights and ultimates are filmed from the real mod in a copy of the game. The music is "GTA VI" by Yuno Miles, 163 beats a minute, and every cut lands on a beat. The song itself isn't in the project, so rebuilding needs your own copy.
- `trailer/cut.py <footage folder> <work folder> <song.wav>` writes the cut list, the lettering and the sound mix.
- `trailer/render.swift` (build with `swiftc -O`) turns those into the video.
- `trailer/film/` holds the filming code. Its paths point at a temporary copy of the game, so they need changing before it can film again.
