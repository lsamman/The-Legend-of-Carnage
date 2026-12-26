using UnityEngine; using UnityEngine.SceneManagement; using System; using System.IO; using System.Linq; using System.Globalization; using System.Collections; using System.Collections.Generic;
/// Legend of Chris stages. Adds the stages found in LegendOfChris/stages to the offline stage menu and to Random. Same rules as the fighters:
/// nothing of the game's own is changed, everything is taken away again online.
public class LegendStage { public string id, name, music; public int order; public readonly List<(Sprite s, float z)> layers = new List<(Sprite, float)>(); public readonly List<(Sprite[] f, float z, float x, float y, float fps, float drift, float bob)> fx = new List<(Sprite[], float, float, float, float, float, float)>(); }
public class LegendStages : MonoBehaviour {
  public static LegendStages I; public readonly List<LegendStage> all = new List<LegendStage>(); public bool loaded, built; public string status = "loading"; string root;
  const string SELECT = "NetworkCharacterSelect 1"; readonly List<UnityEngine.Object> made = new List<UnityEngine.Object>(); readonly List<Action> undo = new List<Action>(); bool gaveUp;
  static void Log(string s) => LegendRoster.Log(s);
  void Awake() { I = this; root = new[] { "LegendOfChris/stages", "Resources/Data/LegendOfChris/stages" }.Select(x => Path.Combine(Application.dataPath, x)).OrderByDescending(Directory.Exists).First();
    SceneManager.sceneLoaded += (s, m) => { if (m != LoadSceneMode.Single) return; built = gaveUp = false; made.Clear(); undo.Clear(); if (s.name == SELECT) Try(); };       // at once: a rematch looks its stage up by number on the first frame
    StartCoroutine(Load()); }
  /// size and height that keep a layer filling the screen however far the camera pulls back
  public static float Scale(float z) => 1.03f + .0275f * z; public static float Bottom(float z) => -2.09f - .577f * z;
  static float N(string s) => float.Parse(s, CultureInfo.InvariantCulture);
  static Sprite Pic(string p, string n) { var t = new Texture2D(2, 2, TextureFormat.RGBA32, false); ImageConversion.LoadImage(t, File.ReadAllBytes(p), true); t.filterMode = FilterMode.Point; t.wrapMode = TextureWrapMode.Clamp; var s = Sprite.Create(t, new Rect(0, 0, t.width, t.height), Vector2.zero, 10, 0, SpriteMeshType.FullRect); s.name = n; DontDestroyOnLoad(t); DontDestroyOnLoad(s); return s; }
  IEnumerator Load() {
    if (!Directory.Exists(root)) { status = "no stages folder"; yield break; }
    foreach (var d in Directory.GetDirectories(root)) {
      string[] text; var g = new LegendStage { id = Path.GetFileName(d) }; try { text = File.ReadAllLines(Path.Combine(d, "stage.txt")); } catch (Exception e) { Log("skipped stage " + g.id + ": " + e.Message); continue; } bool ok = true;
      foreach (var l in text) { int i = l.IndexOf('='); if (i < 1 || l[0] == '#') continue; var k = l.Substring(0, i).Trim(); var v = l.Substring(i + 1).Trim(); var q = v.Split('|');
        try { if (k == "name") g.name = v; else if (k == "music") g.music = v; else if (k == "order") g.order = int.Parse(v); else if (k == "layer") g.layers.Add((Pic(Path.Combine(d, q[0]), "LOC_" + g.id + "_" + q[0]), N(q[1]))); else if (k == "fx") g.fx.Add((Enumerable.Range(0, int.Parse(q[1])).Select(n => Pic(Path.Combine(d, q[0] + "_" + n + ".png"), "LOC_" + g.id + "_" + q[0] + n)).ToArray(), N(q[2]), N(q[3]), N(q[4]), N(q[5]), N(q[6]), N(q[7]))); }
        catch (Exception e) { Log("skipped stage " + g.id + " at '" + l + "': " + e.Message); ok = false; break; } if (k == "layer") yield return null; }
      if (ok && g.name != null && g.layers.Count > 0) all.Add(g);
    }
    all.Sort((a, b) => a.order.CompareTo(b.order)); loaded = true; status = "loaded " + all.Count; Log("loaded " + all.Count + " stages: " + string.Join(", ", all.Select(x => x.name)));
  }
  void Update() { if (built && LegendRoster.Online()) { Restore(); Log("online: stages removed"); } else if (!built) Try(); }
  void Try() {
    if (!loaded || gaveUp || all.Count == 0 || SceneManager.GetActiveScene().name != SELECT || LegendRoster.Online()) return;
    try { Build(); built = true; status = "added " + all.Count + " stages"; Log(status); } catch (Exception e) { status = "could not add the stages: " + e; Log(status); Restore(); gaveUp = true; }
  }
  void Restore() { for (int i = undo.Count - 1; i >= 0; i--) try { undo[i](); } catch { } foreach (var o in made) if (o) Destroy(o); undo.Clear(); made.Clear(); built = false; }
  GameObject Copy(GameObject o) { var c = Instantiate(o, o.transform.parent); made.Add(c); return c; }
  void Build() {
    var par = Resources.FindObjectsOfTypeAll<setStageForRematch>().First(x => x.gameObject.scene.IsValid() && x.name == "Oval Office").transform.parent; var rnd = Resources.FindObjectsOfTypeAll<stageLoader>().First(x => x.gameObject.scene.IsValid());
    var menu = Resources.FindObjectsOfTypeAll<VerticalMenu>().First(x => x.name == "StageSelectMenu" && x.gameObject.scene.IsValid()); var opts0 = menu.menuOptions; var rnd0 = rnd.stages; undo.Add(() => { menu.menuOptions = opts0; menu.currentSelection = Mathf.Min(menu.currentSelection, opts0.Length - 1); rnd.stages = rnd0; });
    var words = menu.GetComponentsInChildren<UnityEngine.UI.Text>(true).Where(t => t.name.StartsWith("Text")).OrderByDescending(t => t.transform.position.y).ToList(); var hov = opts0.Select(o => o.GetComponent<BasicMenuOption>().hoverObjects[0]).ToList(); if (words.Count != opts0.Length) throw new Exception("stage menu has " + words.Count + " lines for " + opts0.Length + " options");
    var opts = opts0.ToList(); var pool = rnd0.ToList(); var lines = words.Select(w => w.transform).ToList(); var bars = hov.Select(h => h.transform).ToList();
    foreach (var g in all) {
      var stage = Make(g, par, ""); pool.Add(Make(g, par, " (1)"));                                             // Random keeps its own copies, as the game does
      var o = Copy(opts0[1]); o.name = g.id; var w = Copy(words[1].gameObject); w.name = "Text " + g.id; w.GetComponent<UnityEngine.UI.Text>().text = g.name; var h = Copy(hov[1]); h.name = "Hover " + g.id; h.SetActive(false);
      var b = o.GetComponent<BasicMenuOption>(); b.hovering = false; b.hoverObjects = new[] { h, stage }; if (b.myMenu) b.myMenu = menu; opts.Add(o); lines.Add(w.transform); bars.Add(h.transform);
    }
    // fourteen lines on the same sheet of paper: closer together, same letters
    float top = 5.55f, step = Mathf.Min(1.34f, 11.8f / (lines.Count - 1));
    for (int i = 0; i < lines.Count; i++) { var t = lines[i]; var r = bars[i]; if (i < words.Count) { var p0 = t.position; var q0 = r.position; var s0 = r.localScale; undo.Add(() => { t.position = p0; r.position = q0; r.localScale = s0; }); } float y = top - i * step; t.position = new Vector3(t.position.x, y, t.position.z); r.position = new Vector3(r.position.x, y + .03f, r.position.z); r.localScale = new Vector3(r.localScale.x * 1.06f, r.localScale.y * step / 1.1f, r.localScale.z); }
    menu.menuOptions = opts.ToArray(); rnd.stages = pool.ToArray();
  }
  GameObject Make(LegendStage g, Transform par, string tail) {
    var src = par.Find(g.music) ?? par.Find("Oval Office"); var c = Instantiate(src.gameObject, par); c.SetActive(false); made.Add(c); c.name = g.name + tail; var mat = src.GetComponentInChildren<SpriteRenderer>(true).sharedMaterial;
    foreach (var t in c.transform.Cast<Transform>().ToList()) if (!t.GetComponent<AudioSource>()) DestroyImmediate(t.gameObject);
    SpriteRenderer Put(string n, Sprite s, float z, float x, float y, int up) { var o = new GameObject(n); o.transform.SetParent(c.transform, false); float k = Scale(z); o.transform.localScale = new Vector3(k / c.transform.lossyScale.x, k / c.transform.lossyScale.y, 1); o.transform.position = new Vector3((x - 375) / 10 * k, Bottom(z) + y / 10 * k, z); var r = o.AddComponent<SpriteRenderer>(); r.sprite = s; r.sharedMaterial = mat; r.sortingLayerName = z <= 0 ? "Background" : "Below Background 5"; r.sortingOrder = up - (int)(z * 10); return r; }
    foreach (var l in g.layers) Put("Layer " + l.z, l.s, l.z, (750 - l.s.rect.width) / 2, 0, 0);          // layers may be wider than the 750 the stage is measured in
    foreach (var f in g.fx) { var r = Put(f.f[0].name, f.f[0], f.z, f.x, f.y, 1); if (f.f.Length > 1 || f.drift != 0 || f.bob != 0) { var a = r.gameObject.AddComponent<StageBit>(); a.frames = f.f; a.fps = f.fps; a.drift = f.drift; a.bob = f.bob / 10 * Scale(f.z); a.edge = 50 * Scale(f.z); } }
    return c;
  }
}
/// a small moving part of a stage: flips through its pictures, drifts sideways and comes round again, bobs up and down
public class StageBit : MonoBehaviour {
  public Sprite[] frames; public float fps, drift, bob, edge; SpriteRenderer r; Vector3 home; float w;
  void Awake() { r = GetComponent<SpriteRenderer>(); home = transform.position; }
  void Update() { float t = Time.time; if (frames.Length > 1) r.sprite = frames[(int)(t * fps) % frames.Length]; if (drift == 0 && bob == 0) return; if (w == 0) w = r.bounds.size.x; float x = home.x; if (drift != 0) x = Mathf.Repeat(home.x + drift * t + edge + w, 2 * edge + w) - edge - w; transform.position = new Vector3(x, home.y + bob * Mathf.Sin(t * 1.6f + home.x), home.z); }
}
