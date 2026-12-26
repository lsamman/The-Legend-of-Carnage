# Installing on Windows and SteamOS

You need the Steam version of Electoral Carnage. On a Mac, see the [README](README.md#install) instead.

> **Heads up:** the mod was built and tested on a Mac. The installer passed its tests on mock Windows and SteamOS folders, but nobody has reported trying it on a real Windows PC or Steam Deck yet. If something goes wrong, removing the mod puts the game back as it was.

- [Windows](#windows)
- [SteamOS (Steam Deck and Steam Machine)](#steamos-steam-deck-and-steam-machine)
- [Check that it worked](#check-that-it-worked)
- [Change, update or remove it](#change-update-or-remove-it)
- [If something goes wrong](#if-something-goes-wrong)

## Windows

1. **Install Python 3** from [python.org/downloads](https://www.python.org/downloads/), if you don't have it. The standard options are fine.
2. **Download the mod:** [The-Legend-of-Carnage-main.zip](https://github.com/lsamman/The-Legend-of-Carnage/archive/refs/heads/main.zip) (about 170 MB).
3. **Extract it:** right-click the ZIP, choose **Extract All**, then open the folder that contains `Install-Windows.bat`. Don't run it from inside the ZIP.
4. **Close Electoral Carnage** if it's running.
5. **Double-click `Install-Windows.bat`.** It finds the game by itself, even on another drive. When it says `Installed 14 fighters and 8 stages`, you're done.

If you'd rather not run the `.bat` file, or Windows blocks it, click the folder's address bar, type `cmd`, press Enter and run this instead. It does the same thing:

```
py -3 mod\install.py
```

## SteamOS (Steam Deck and Steam Machine)

SteamOS runs the Windows version of the game through Proton. The mod goes into the game's own folder, so you don't need launch options, a different Proton version, a password or developer mode.

1. **Install the game** and start it once in Gaming Mode, then close it.
2. **Go to Desktop Mode:** press the **STEAM** button, then **Power** > **Switch to Desktop**.
3. **Download the mod** in a web browser: [The-Legend-of-Carnage-main.zip](https://github.com/lsamman/The-Legend-of-Carnage/archive/refs/heads/main.zip) (about 170 MB).
4. **Extract it:** open your Downloads folder, right-click the ZIP (**L2** on a Steam Deck) and extract it there.
5. **Open Konsole** from the application menu and run these two lines. **STEAM + X** opens the keyboard on a Steam Deck.

   ```
   cd ~/Downloads/The-Legend-of-Carnage-main
   ```

   ```
   python3 mod/install.py
   ```

   It finds the game by itself, even on an SD card. When it says `Installed 14 fighters and 8 stages`, you're done.
6. **Go back to Gaming Mode** with the **Return to Gaming Mode** icon on the desktop, and start the game as usual.

The same steps should work on other Linux computers that run the game through Steam.

## Check that it worked

Start the game from Steam and open the fighter select screen. Chris, Kanye West, Flowery and the others should be there, and the eight new stages come after the game's own.

**Play offline.** The mod is meant to switch itself off online, but that has never been tried in a real online match.

## Change, update or remove it

Close the game first each time.

| To do this | Windows | SteamOS |
| --- | --- | --- |
| Put the mod back after a Steam update | Double-click `Install-Windows.bat` | `python3 mod/install.py` |
| Change stats or skins | Edit `mod\tweaks.txt` or `mod\skins.txt`, then double-click `Install-Windows.bat` | Edit `mod/tweaks.txt` or `mod/skins.txt`, then `python3 mod/install.py` |
| Remove the mod | Double-click `Uninstall-Windows.bat` | `python3 mod/install.py --uninstall` |

Keep the extracted folder, because you need it for all of these. To get a newer version of the mod, download the ZIP again and run the install from the new folder.

## If something goes wrong

**"Electoral Carnage was not found"**
In Steam, right-click the game and choose **Manage** > **Browse local files**. Copy that folder's path and add it to the command:

```
py -3 mod\install.py --app "D:\SteamLibrary\steamapps\common\Electoral Carnage"
```

```
python3 mod/install.py --app "/path/to/Electoral Carnage"
```

**"Could not change …"**
The game is still open. Close it and try again.

**"This version of the game is built in a way the mod does not support"**
The game changed how it's put together, and the mod needs an update. Nothing was changed.

**"Python was not found" or "Python 3 is not installed" (Windows)**
Install Python from [python.org/downloads](https://www.python.org/downloads/), then try again.

**It says installed, but the new fighters aren't there**
Make sure you're offline, then run the install again. If that doesn't help, look in the game's log for lines that start with `[Legend]`:

- Windows: `%USERPROFILE%\AppData\LocalLow\BombSequiturGames\Electoral Carnage\Player.log`
- SteamOS: `~/.local/share/Steam/steamapps/compatdata/3706810/pfx/drive_c/users/steamuser/AppData/LocalLow/BombSequiturGames/Electoral Carnage/Player.log` (if the game is on an SD card, `steamapps` is on the card instead)

**The game won't start**
Remove the mod. If the game still won't start, right-click it in Steam and choose **Properties** > **Installed Files** > **Verify integrity of game files**.

**You use other mods**
This mod doesn't need a mod loader like BepInEx, and it hasn't been tested alongside one.
