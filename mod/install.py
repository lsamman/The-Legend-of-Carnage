#!/usr/bin/env python3
"""Install or remove The Legend of Carnage on Windows, SteamOS, Linux or macOS.

    python3 install.py                  install, or update after changing tweaks.txt or skins.txt
    python3 install.py --uninstall      remove the mod
    python3 install.py --app "<path>"   use this copy of the game (its folder, its .exe or its .app)

It adds one DLL and one folder to the game, and registers the DLL in two startup lists that it backs up first.
Run it again if a Steam update removes the mod."""
import argparse, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DLL = 'LegendOfChris.dll'
LISTS = ('ScriptingAssemblies.json', 'RuntimeInitializeOnLoads.json')
GAME = 'Electoral Carnage'
INSIDE = (GAME + '_Data', os.path.join(GAME + '.app', 'Contents', 'Resources', 'Data'))      # Windows and SteamOS, then macOS


def steam_folders():
    """Every place Steam itself may be installed on this computer."""
    home = os.path.expanduser('~')
    if sys.platform == 'win32':
        import winreg
        found = []
        for root, key, name in ((winreg.HKEY_CURRENT_USER, r'Software\Valve\Steam', 'SteamPath'),
                                (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\WOW6432Node\Valve\Steam', 'InstallPath')):
            try:
                with winreg.OpenKey(root, key) as k: found.append(winreg.QueryValueEx(k, name)[0])
            except OSError: pass
        return found + [r'C:\Program Files (x86)\Steam', r'C:\Program Files\Steam']
    if sys.platform == 'darwin': return [os.path.join(home, 'Library/Application Support/Steam')]
    return [os.path.join(home, p) for p in ('.local/share/Steam', '.steam/steam', '.steam/root',
                                            '.var/app/com.valvesoftware.Steam/.local/share/Steam')]


def libraries():
    """Steam's own folder plus every extra library: other drives, SD cards."""
    seen = []
    for steam in steam_folders():
        extra = []
        try:
            with open(os.path.join(steam, 'steamapps', 'libraryfolders.vdf'), encoding='utf-8', errors='replace') as f:
                extra = [p.replace('\\\\', '\\') for p in re.findall(r'"path"\s+"([^"]+)"', f.read())]
        except OSError: pass
        for p in [steam] + extra:
            p = os.path.realpath(p)
            if p not in seen: seen.append(p)
    return seen


def data_folder(path):
    """The game's data folder, from its folder, its .exe, its .app or the data folder itself."""
    path = os.path.normpath(os.path.expanduser(path.strip().strip('"')))
    spots = [path, os.path.join(path, 'Contents', 'Resources', 'Data')] + [os.path.join(b, d) for b in (path, os.path.dirname(path)) for d in INSIDE]
    return next((p for p in spots if os.path.isfile(os.path.join(p, LISTS[0]))), None)


def find_game(app):
    if app:
        return data_folder(app) or sys.exit('Electoral Carnage was not found at ' + app)
    looked = [os.path.join(lib, 'steamapps', 'common', GAME) for lib in libraries()]
    for p in looked:
        if os.path.isdir(p) and data_folder(p): return data_folder(p)
    sys.exit('Electoral Carnage was not found. I looked in:\n  ' + '\n  '.join(looked) +
             '\nIn Steam, right-click the game, choose Manage > Browse local files, then run this again with\n  --app "<that folder>"')


def read(path):
    with open(path, encoding='utf-8') as f: return json.load(f)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--app', help="the game's folder, .exe or .app, if it isn't found by itself")
    a.add_argument('--uninstall', action='store_true', help='remove the mod')
    o = a.parse_args()
    data = find_game(o.app); managed = os.path.join(data, 'Managed'); lists = [os.path.join(data, j) for j in LISTS]; mod = os.path.join(data, 'LegendOfChris')
    if not all(map(os.path.isfile, lists)) or not os.path.isfile(os.path.join(managed, 'Assembly-CSharp.dll')):
        sys.exit('This version of the game is built in a way the mod does not support:\n  ' + data)
    print('Game found:', data)
    names, starts = map(read, lists); had = DLL in names['names']
    if not had and not o.uninstall:
        for x in lists: shutil.copy2(x, x + '.before-legend')
    if had:
        i = names['names'].index(DLL); del names['names'][i]; del names['types'][i]
    starts['root'] = [x for x in starts['root'] if x['assemblyName'] != 'LegendOfChris']
    if not o.uninstall:
        names['names'].append(DLL); names['types'].append(16)
        starts['root'].append({'assemblyName': 'LegendOfChris', 'nameSpace': '', 'className': 'LegendBoot', 'methodName': 'Go', 'loadTypes': 1, 'isUnityClass': False})
        shutil.copy2(os.path.join(HERE, 'build', DLL), os.path.join(managed, DLL))            # Windows refuses this while the game is open, before anything else changed
        if os.path.isdir(mod): shutil.rmtree(mod)
        for k in ('fighters', 'stages'): shutil.copytree(os.path.join(HERE, k), os.path.join(mod, k))
        for k in ('tweaks.txt', 'skins.txt'): shutil.copy2(os.path.join(HERE, k), mod)
    elif os.path.exists(os.path.join(managed, DLL)): os.remove(os.path.join(managed, DLL))
    for x, v in zip(lists, (names, starts)):
        with open(x + '.tmp', 'w', encoding='utf-8') as f: json.dump(v, f, separators=(',', ':'))
        os.replace(x + '.tmp', x)
    if o.uninstall:
        shutil.rmtree(mod, ignore_errors=True)
        for x in lists:
            b = x + '.before-legend'
            if os.path.exists(b):
                if read(b) == read(x): os.replace(b, x)                                      # same content: put the exact original file back
                else: os.remove(b)                                                           # the game was updated since: keep its newer list
        print('The mod is removed.')
    else:
        count = lambda k: len([d for d in os.listdir(os.path.join(HERE, k)) if d[0] != '.'])
        print('Installed', count('fighters'), 'fighters and', count('stages'), 'stages. Start the game from Steam as usual, and play offline.')


if __name__ == '__main__':
    try: main()
    except PermissionError as e: sys.exit('Could not change ' + str(e.filename) + '\nClose Electoral Carnage, then try again.')
