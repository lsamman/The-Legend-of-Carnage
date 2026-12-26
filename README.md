# The Legend of Carnage

A mod for [Electoral Carnage](https://store.steampowered.com/app/3706810/) that adds the cast and places of the [Legend of Chris](https://lsamman.github.io/legend-of-chris-wiki/index.html) story.

![The eight stages](docs/ingame/stages.png)

- **14 fighters:** Chris, Kanye West, Steve Jobs, RFK, Hank Hill, FS Martin Genius, Claude, Flowery, Plankton, Boe Jiden, Spamton, Tung Tung Tung Sahur, Lil Jokez and Dracula Flow
- **14 ultimates,** each with its own scene. They only land from about punch range, and you can dodge them.
- **8 stages:** The Projects, The 6 7 Casino, Freddy Fazbear's, Cyber City, The Shadow Realm, Galactic Senate, The Twelve Towers and The Court
- **Adjustable stats and skins** for the new fighters and the game's own

Trailer: [1080p](trailer/The%20Legend%20of%20Carnage.mp4) or [720p](trailer/The%20Legend%20of%20Carnage%20%28small%29.mp4). It has fast cuts and bright flashes.

## Install
**Windows, Steam Deck and other SteamOS devices:** follow the [step-by-step guide](INSTALL.md).

**Mac:** you need the Steam version of Electoral Carnage and Python 3. Close the game, then run this in the downloaded folder:

```
python3 mod/install.py
```

- Run it again if a Steam update removes the mod.
- To remove the mod, run `python3 mod/install.py --uninstall`.
- To change stats or skins, edit `mod/tweaks.txt` or `mod/skins.txt` and run the install again.
- If the game isn't found, add `--app "/path/to/Electoral Carnage.app"`.

**Play offline.** The mod is meant to switch itself off online, but that has never been tried in a real online match.

## What's in here
| Folder | What it holds |
| --- | --- |
| `mod` | The finished mod, its code (`mod/src`) and the installer |
| `art` | The scripts that draw the fighters, ultimates and stages, and make the sounds |
| `audio` | Flowery's voice lines and when he says them |
| `docs` | [How it all works](docs/STYLE_GUIDE.md) and the [fighter plans](docs/FIGHTER_PLANS.md) |
| `tools` | Small programs used to study and test the game |
| `trailer` | The trailer and the scripts that build it |

The guide mentions a `study` folder. It holds pictures and data from the game itself, so it isn't included.

## Credits
- Electoral Carnage belongs to its developers. This is an unofficial fan mod and needs your own copy of the game.
- Flowery, Spamton, the other flowers, Flowery's voice clips and the lettering in their ultimates come from Deltarune by Toby Fox, by way of the [Deltarune Wiki](https://deltarune.wiki).
- Characters, story and portraits come from the Legend of Chris wiki.
- The trailer's music is "GTA VI" by Yuno Miles.
