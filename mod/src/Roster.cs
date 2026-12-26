using UnityEngine; using UnityEngine.SceneManagement; using System; using System.IO; using System.Linq; using System.Text.RegularExpressions; using System.Collections; using System.Collections.Generic;
/// Legend of Chris roster for Electoral Carnage. Adds the fighters found in LegendOfChris/fighters to the offline character select
/// (player 1, player 2 and CPU). It never touches the game's own files, does nothing online, and leaves locked DLC slots alone.
public static class LegendBoot {
  [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
  static void Go() { var g = new GameObject("LegendOfChris"); UnityEngine.Object.DontDestroyOnLoad(g); g.AddComponent<LegendRoster>(); g.AddComponent<LegendStages>(); g.AddComponent<LegendTweaks>(); }
}
public class Legend {
  public string id, name, baseName, super, dir; public int col, row;             // col -1..5 (0..4 are the game's own columns), row 0..4
  public Dictionary<string, Sprite> art = new Dictionary<string, Sprite>(); public List<KeyValuePair<string, string[]>> map = new List<KeyValuePair<string, string[]>>();
  public CharacterPalette palette; public GameObject prefab; public readonly List<string> guessed = new List<string>(); public int dressed;
  public Sprite S(string f) => art.TryGetValue(f, out var s) ? s : null;
}
public class LegendRoster : MonoBehaviour {
  public static LegendRoster I; public readonly List<Legend> all = new List<Legend>(); public bool loaded, built; public string status = "loading"; public float loadSeconds;
  const string SELECT = "NetworkCharacterSelect 1"; string root; GameObject shelf; float waitUntil;
  readonly List<UnityEngine.Object> made = new List<UnityEngine.Object>(); readonly List<Action> undo = new List<Action>();
  public static void Log(string s) => Debug.Log("[Legend] " + s);
  void Awake() { I = this; root = Environment.GetEnvironmentVariable("LEGEND_DIR"); if (string.IsNullOrEmpty(root)) root = new[] { "LegendOfChris/fighters", "Resources/Data/LegendOfChris/fighters" }.Select(x => Path.Combine(Application.dataPath, x)).OrderByDescending(Directory.Exists).First(); /* Windows and Linux, then macOS */ shelf = new GameObject("LegendShelf"); shelf.SetActive(false); DontDestroyOnLoad(shelf); SceneManager.sceneLoaded += (s, m) => { if (m == LoadSceneMode.Single) { built = false; made.Clear(); undo.Clear(); waitUntil = 0; } }; StartCoroutine(Load()); }
  public static bool Online() { var v = GameObject.Find("VersionDecider"); var d = v ? v.GetComponent<VersionDecider>() : null; return d && (d.newOnline || d.server || d.client || d.host); }
  // ---- reading the fighters, a few pictures per frame so the title screen does not stutter
  IEnumerator Load() {
    float t0 = Time.realtimeSinceStartup; if (!Directory.Exists(root)) { status = "no fighters folder at " + root; Log(status); yield break; }
    foreach (var d in Directory.GetDirectories(root).OrderBy(x => x)) {
      Legend f = null; try { f = Read(d); } catch (Exception e) { Log("skipped " + Path.GetFileName(d) + ": " + e.Message); } if (f == null) continue;
      var cols = new HashSet<Color32>(); int n = 0;
      foreach (var p in Directory.GetFiles(d, "*.png")) {
        var name = Path.GetFileName(p); bool menu = name.StartsWith("menu_"); var t = new Texture2D(2, 2, TextureFormat.RGBA32, false); ImageConversion.LoadImage(t, File.ReadAllBytes(p)); t.filterMode = name == "menu_portrait.png" ? FilterMode.Bilinear : FilterMode.Point; t.wrapMode = TextureWrapMode.Clamp;
        var s = Sprite.Create(t, new Rect(0, 0, t.width, t.height), new Vector2(.5f, name == "menu_name.png" ? 1 : 0), 10, 0, SpriteMeshType.FullRect); s.name = "LOC_" + f.id + "_" + name.Substring(0, name.Length - 4); DontDestroyOnLoad(t); DontDestroyOnLoad(s); f.art[name] = s;
        if (!menu) foreach (var c in t.GetPixels32()) if (c.a > 127) cols.Add(new Color32(c.r, c.g, c.b, 255));
        if (++n % 8 == 0) yield return null;
      }
      var pal = ScriptableObject.CreateInstance<CharacterPalette>(); pal.name = f.id; pal.sourceColors = cols.ToList(); pal.replacementPalettes = null; DontDestroyOnLoad(pal); f.palette = pal; all.Add(f); yield return null;
    }
    LegendTweaks.Read(Path.GetDirectoryName(root)); foreach (var f in all) f.palette.replacementPalettes = LegendTweaks.Lists(f.id, f.palette.sourceColors);
    loaded = true; loadSeconds = Time.realtimeSinceStartup - t0; status = "loaded " + all.Count; Log("loaded " + all.Count + " fighters in " + loadSeconds.ToString("0.0") + "s: " + string.Join(", ", all.Select(f => f.id + "(" + f.palette.sourceColors.Count + " colours)")));
  }
  static Legend Read(string d) {
    var kv = new Dictionary<string, string>(); foreach (var l in File.ReadAllLines(Path.Combine(d, "fighter.txt"))) { int i = l.IndexOf('='); if (i > 0 && l[0] != '#') kv[l.Substring(0, i).Trim()] = l.Substring(i + 1).Trim(); }
    var f = new Legend { id = Path.GetFileName(d), dir = d, name = kv["name"], baseName = kv["base"], super = kv["super"], col = int.Parse(kv["column"]), row = int.Parse(kv["row"]) };
    foreach (var l in File.ReadAllLines(Path.Combine(d, "map.txt"))) { var q = l.Split('|'); if (q.Length == 2) f.map.Add(new KeyValuePair<string, string[]>(q[0], q[1].Split(','))); } return f;
  }
  // ---- putting them on the select screen
  void Update() {
    if (!loaded) return; bool here = SceneManager.GetActiveScene().name == SELECT;
    if (built && Online()) { Restore(); Log("online: roster removed"); return; }
    if (built || !here || Online() || Time.unscaledTime < waitUntil) return; waitUntil = Time.unscaledTime + .5f;
    try { if (Build()) { built = true; Log(status); } } catch (Exception e) { status = "could not add the fighters: " + e; Log(status); Restore(); waitUntil = float.MaxValue; }
  }
  void Restore() { for (int i = undo.Count - 1; i >= 0; i--) try { undo[i](); } catch { } foreach (var o in made) if (o) Destroy(o); undo.Clear(); made.Clear(); built = false; }
  T Copy<T>(T o, Transform parent) where T : UnityEngine.Object { var c = Instantiate(o, parent); made.Add(c is Component k ? (UnityEngine.Object)k.gameObject : c); return c; }
  static p1SelectorThrobber Cursor(GameObject opt) => opt.GetComponentInChildren<throbberHoverSetter>(true).selector;
  static GameObject Option(horizontalMenu m, string name) => m.verts.SelectMany(v => v.menuOptions).FirstOrDefault(o => o && o.name.Trim().StartsWith(name, StringComparison.OrdinalIgnoreCase) && o.GetComponent<menuCloseMenu>());
  bool Build() {
    var menus = Resources.FindObjectsOfTypeAll<horizontalMenu>().Where(m => m.gameObject.scene.IsValid() && m.verts != null && m.verts.Length == 5).ToList(); if (menus.Count == 0) return false;
    // banner tiles: one set, shared by every menu like the game's own
    var m0 = menus[0]; var tile0 = Cursor(Option(m0, "Obama")).transform.parent; var strip = tile0.parent.parent; Transform Col(int i) => Cursor(m0.verts[i].menuOptions[0]).transform.parent.parent;
    var ys = m0.verts[2].menuOptions.Select(o => Cursor(o).transform.parent.localPosition.y).ToArray(); float step = Col(1).localPosition.x - Col(0).localPosition.x; var columns = new Dictionary<int, Transform>(); for (int i = 0; i < 5; i++) columns[i] = Col(i);
    foreach (var c in new[] { -1, 5 }) { var g = new GameObject("LegendColumn" + c); made.Add(g); g.transform.SetParent(strip, false); g.transform.localPosition = columns[0].localPosition + new Vector3(step * c, 0, 0); columns[c] = g.transform; }
    var cursor = new Dictionary<Legend, p1SelectorThrobber>();
    foreach (var f in all) { var t = Copy(tile0.gameObject, columns[f.col]); t.name = f.id; t.transform.localPosition = new Vector3(tile0.localPosition.x, ys[f.row], tile0.localPosition.z); t.GetComponent<SpriteRenderer>().sprite = f.S("menu_tile.png"); t.SetActive(true); cursor[f] = t.GetComponentInChildren<p1SelectorThrobber>(true); }
    foreach (var m in menus) Fill(m, cursor);
    status = "added " + all.Count + " fighters to " + menus.Count + " menus"; return true;
  }
  void Fill(horizontalMenu m, Dictionary<Legend, p1SelectorThrobber> cursor) {
    var old = m.verts; var oldOpts = old.Select(v => v.menuOptions).ToArray(); int oldAt = m.currentVert; undo.Add(() => { m.verts = old; m.currentVert = Mathf.Clamp(oldAt, 0, 4); for (int i = 0; i < 5; i++) old[i].menuOptions = oldOpts[i]; });
    VerticalMenu Side(string n) { var v = Copy(old[0], old[0].transform.parent); v.name = n; v.gameObject.SetActive(false); v.currentSelection = 0; return v; }
    var left = Side(old[0].name + " Legend L"); var right = Side(old[0].name + " Legend R"); VerticalMenu V(int c) => c < 0 ? left : c > 4 ? right : old[c]; var face = Option(m, "Obama"); var slots = new Dictionary<int, GameObject[]>();
    foreach (var f in all) {
      var from = Option(m, f.baseName) ?? face; var cs0 = Pick(from).GetComponent<characterSelect>(); var sup0 = (Option(m, "Biden") ?? from).GetComponent<menuCloseMenu>().menuToOpen; var sel0 = sup0.GetComponentInChildren<menuSetSuper>(true).characterSelect; /* Biden's menu: one super to choose, like ours */ if (!bar) { var ob = Option(m, "Obama"); if (ob) obama = Pick(ob).GetComponent<characterSelect>().playerPrefab; if (obama) bar = obama.GetComponentsInChildren<healthBarPortrait>(true).Select(h => h.GetComponent<SpriteRenderer>()).Where(x => x && x.sprite).Select(x => x.sprite).FirstOrDefault(); } if (!f.prefab) MakePrefab(f, cs0.playerPrefab);
      var sel = Copy(sel0, sel0.transform.parent); sel.name = f.id + "Selected"; sel.SetActive(false); var cs = sel.GetComponent<characterSelect>(); cs.playerPrefab = f.prefab; cs.selector = cursor[f];
      var sup = Copy(sup0, sup0.transform.parent); sup.name = f.id + "Vertical"; sup.SetActive(false); var rd = sup.GetComponent<rselectDisplay>(); rd.superNames = rd.superNames.Select((x, i) => i == 0 ? f.super : x).ToArray(); foreach (var q in sup.GetComponentsInChildren<menuSetSuper>(true)) { q.characterSelect = sel; if (q.superInt == 1) q.superName = f.super; } foreach (var q in sup.GetComponentsInChildren<throbberHoverSetter>(true)) q.selector = cursor[f];
      var opt = Copy(face, V(f.col).transform); opt.name = f.id; var close = opt.GetComponent<menuCloseMenu>(); close.menuToOpen = sup; foreach (var q in opt.GetComponentsInChildren<throbberHoverSetter>(true)) q.selector = cursor[f]; var bo = opt.GetComponent<BasicMenuOption>(); if (bo.myMenu) bo.myMenu = V(f.col); bo.hovering = false;
      for (int i = 0; i < bo.hoverObjects.Length; i++) { var pa0 = bo.hoverObjects[i] ? bo.hoverObjects[i].GetComponent<PortraitActivate>() : null; if (!pa0) continue; var pa = Copy(pa0, pa0.transform.parent); pa.name = f.id + " portrait"; pa.gameObject.SetActive(false); pa.playerSprite = f.S("idle_0.png"); pa.characterPalette = f.palette; var pr = pa.GetComponent<SpriteRenderer>(); pr.sprite = Like(f, pr.sprite, "photo", 560); pa.transform.GetChild(0).GetComponent<SpriteRenderer>().sprite = f.S("menu_name.png"); bo.hoverObjects[i] = pa.gameObject; }
      if (!slots.TryGetValue(f.col, out var a)) slots[f.col] = a = new GameObject[5]; a[f.row] = opt;
    }
    foreach (var kv in slots) { var v = V(kv.Key); var o = kv.Key >= 0 && kv.Key < 5 ? (GameObject[])v.menuOptions.Clone() : new GameObject[5]; for (int i = 0; i < 5; i++) if (kv.Value[i]) o[i] = kv.Value[i]; for (int i = 1; i < 5; i++) if (!o[i]) o[i] = o[i - 1]; v.menuOptions = o; }     // a short column repeats its last fighter, as the game does
    m.verts = new[] { left }.Concat(old).Concat(new[] { right }).ToArray(); m.currentVert = oldAt + 1;
    foreach (var r in Resources.FindObjectsOfTypeAll<menuRandom>().Where(r => r.gameObject.scene.IsValid() && r.menu == m)) { var rr = r; rr.myX++; undo.Add(() => rr.myX--); }
  }
  /// our photo in place of the game's. Obama's photo, whose spot we borrow, hangs 42% off the bottom of the screen; ours is all bust, so it is
  /// sized to the visible 58% and lifted to stand on the screen's edge (full = the picture height that counts as life size, 0 = fit the frame)
  internal static Sprite Like(Legend f, Sprite old, string kind, float full) {
    var k = "like_" + kind; if (f.art.TryGetValue(k, out var s) && s) return s; var t = f.S("menu_portrait.png").texture; var b = old.bounds.size; float ppu = full > 0 ? full / (b.y * .584f) : Mathf.Max(t.height / b.y, t.width / b.x);
    s = Sprite.Create(t, new Rect(0, 0, t.width, t.height), new Vector2(old.pivot.x / old.rect.width, full > 0 ? -.713f * full / t.height : old.pivot.y / old.rect.height), ppu, 0, SpriteMeshType.FullRect); s.name = "LOC_" + f.id + "_" + kind; DontDestroyOnLoad(s); return f.art[k] = s; }
  // ---- turning a copy of an existing fighter into ours
  static bool Body(SpriteRenderer r, Transform mv) => r.transform.parent == mv && r.sprite && r.sprite.name != "WhiteSquare";
  static GameObject obama; static GameObject Pick(GameObject opt) => opt.GetComponent<menuCloseMenu>().menuToOpen.GetComponentInChildren<menuSetSuper>(true).characterSelect;
  static Sprite bar; // Obama's health-bar photo: every new fighter's is sized to it, because the originals differ a lot
  void MakePrefab(Legend f, GameObject src) {
    var g = Instantiate(src, shelf.transform); g.name = f.id; f.prefab = g; var pi = g.GetComponentInChildren<PlayerInfo>(true); pi.characterID = f.name; var moves = g.GetComponentsInChildren<Transform>(true).Where(t => t.GetComponent("Options")).ToList(); var done = new HashSet<Transform>();
    foreach (var kv in f.map) foreach (var mv in moves.Where(t => t.name == kv.Key)) { int k = 0; foreach (var sr in mv.GetComponentsInChildren<SpriteRenderer>(true).Where(r => Body(r, mv))) { var s = f.S(kv.Value[Mathf.Min(k++, kv.Value.Length - 1)]); if (s) sr.sprite = s; } done.Add(mv); f.dressed++; }
    // moves nobody has drawn yet: borrow the closest pose so the original fighter never shows through. Effects and full-screen art are left alone.
    var hit = Enumerable.Range(0, 5).Select(i => f.S("punch_" + i + ".png")).ToArray(); var air = Enumerable.Range(0, 4).Select(i => f.S("air_" + i + ".png")).ToArray();
    foreach (var mv in moves.Where(t => !done.Contains(t))) {
      var rs = mv.GetComponentsInChildren<SpriteRenderer>(true).Where(r => Body(r, mv) && r.sprite.rect.height >= 38 && r.sprite.rect.height <= 150 && r.sprite.rect.width <= 190).ToList(); if (rs.Count == 0) continue;
      bool hurt = Regex.IsMatch(mv.name, "grounded|stun|dizzy|grabbed|tumble|fly|freeze|shock", RegexOptions.IgnoreCase), up = Regex.IsMatch(mv.name, "idle|jump|fall", RegexOptions.IgnoreCase); var set = hurt ? new[] { f.S("reel_0.png") } : up ? air : hit;
      for (int i = 0; i < rs.Count; i++) { var s = set[rs.Count == 1 ? Mathf.Min(1, set.Length - 1) : Mathf.RoundToInt(i * (set.Length - 1f) / (rs.Count - 1))]; if (s) rs[i].sprite = s; } f.guessed.Add(mv.name);
    }
    foreach (var ps in g.GetComponentsInChildren<PaletteSwapTest>(true)) if (ps.characterPalette != null) ps.characterPalette = f.palette;
    foreach (var h in g.GetComponentsInChildren<healthBarPortrait>(true)) { var r = h.GetComponent<SpriteRenderer>(); if (r && r.sprite) { r.sprite = Like(f, bar ? bar : r.sprite, "bar", 0); } }
    if (obama) try { LegendSupers.Fit(f, g, pi, obama); } catch (Exception e) { Log(f.id + " keeps the " + f.baseName + " super: " + e.Message); }
    var v = Path.Combine(f.dir, "voice"); if (File.Exists(Path.Combine(v, "voice.txt"))) { var vb = pi.gameObject.AddComponent<VoiceBox>(); vb.folder = v; }
  }
}
