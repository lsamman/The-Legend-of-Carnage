using UnityEngine; using UnityEngine.SceneManagement; using System; using System.IO; using System.Linq; using System.Collections; using System.Collections.Generic; using System.Reflection;
public static class SlotTest {
  [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
  static void Go() {
    AudioListener.volume = 0; AudioListener.pause = true; Application.runInBackground = true;
    // a stand-in SteamManager: the game's real one sees it and removes itself, so this copy never talks to Steam
    var d = new GameObject("NoSteam"); d.SetActive(false); var sm = d.AddComponent<SteamManager>(); UnityEngine.Object.DontDestroyOnLoad(d);
    typeof(SteamManager).GetField("s_instance", BindingFlags.Static | BindingFlags.NonPublic).SetValue(null, sm);
    var g = new GameObject("SlotRunner"); UnityEngine.Object.DontDestroyOnLoad(g); g.AddComponent<SlotRunner>();
  }
}
public class SlotRunner : MonoBehaviour {
  const string PSEP = "\n"; const string PHASH = "#"; string outDir; int errs; readonly Dictionary<string,int> seen = new Dictionary<string,int>(); string phase = "boot"; readonly Dictionary<string,int> errBy = new Dictionary<string,int>();
  void Awake() { outDir = Environment.GetEnvironmentVariable("SLOT_OUT"); Application.logMessageReceived += (m, st, t) => { if (t == LogType.Exception || t == LogType.Error) { errs++; errBy[phase] = (errBy.TryGetValue(phase, out var n) ? n : 0) + 1; var key = phase + ": " + m.Split('\n')[0].Split(':')[0] + " @ " + (st ?? "").Split('\n')[0].Split('(')[0]; seen[key] = (seen.TryGetValue(key, out var q) ? q : 0) + 1; } }; StartCoroutine(Guard()); }
  void LateUpdate() { AudioListener.volume = 0; AudioListener.pause = true; }
  static void L(string s) { Debug.Log("[Slot] " + s); }
  void Die(string why) { L("errors total=" + errs + " by phase: " + string.Join(", ", errBy.Select(k => k.Key + "=" + k.Value))); foreach (var e in seen.OrderByDescending(x => x.Value).Take(25)) L("  " + e.Value + "x " + e.Key); L("END " + why); System.Diagnostics.Process.GetCurrentProcess().Kill(); }
  IEnumerator Guard() { var r = Run(); while (true) { object cur; try { if (!r.MoveNext()) break; cur = r.Current; } catch (Exception e) { L("TEST FAILED in " + phase + ": " + e); break; } yield return cur; } Die("finished"); }
  static T F<T>(string n) where T : Component => Resources.FindObjectsOfTypeAll<T>().FirstOrDefault(x => x.name == n && x.gameObject.scene.IsValid());
  IEnumerator Frames(int n) { for (int i = 0; i < n; i++) yield return null; }
  Sprite Load(string f) { var t = new Texture2D(2, 2, TextureFormat.RGBA32, false); ImageConversion.LoadImage(t, File.ReadAllBytes(f)); t.filterMode = FilterMode.Point; return Sprite.Create(t, new Rect(0, 0, t.width, t.height), new Vector2(.5f, 0), 10); }
  void Shot(string n) { try { var cams = Camera.allCameras.OrderBy(c => c.depth).ToArray(); var rt = new RenderTexture(1280, 720, 24); foreach (var c in cams) { var o = c.targetTexture; c.targetTexture = rt; c.Render(); c.targetTexture = o; } RenderTexture.active = rt; var t = new Texture2D(1280, 720, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, 1280, 720), 0, 0); t.Apply(); File.WriteAllBytes(outDir + "/" + n + ".png", ImageConversion.EncodeToPNG(t)); RenderTexture.active = null; L("picture " + n + " cams=" + cams.Length); } catch (Exception e) { L("no picture: " + e.Message); } }
  IEnumerator Run() {
    yield return null; phase = "load"; Application.targetFrameRate = 60; L("scenes: " + string.Join(" | ", Enumerable.Range(0, SceneManager.sceneCountInBuildSettings).Select(i => i + " " + Path.GetFileNameWithoutExtension(SceneUtility.GetScenePathByBuildIndex(i)))));
    GameObject ll = null; float q0 = Time.realtimeSinceStartup, since = q0; string was = "";
    while (!ll && Time.realtimeSinceStartup - q0 < 45) { var sn = SceneManager.GetActiveScene().name; if (sn != was) { was = sn; since = Time.realtimeSinceStartup; L("now in scene " + sn + " t=" + since.ToString("0.0")); } if (Time.realtimeSinceStartup - since > 9) { L("nudging " + sn + " on to the title screen"); since = 1e9f; SceneManager.LoadScene(1); } ll = Resources.FindObjectsOfTypeAll<GameObject>().FirstOrDefault(x => x.name.StartsWith("LevelLoader (No Online)") && x.scene.IsValid()); yield return null; }
    if (!ll) { L("no offline loader found; roots: " + string.Join(",", SceneManager.GetActiveScene().GetRootGameObjects().Select(g => g.name).Take(40))); yield break; }
    yield return Frames(60); L("going in through the title screen's " + ll.name); for (var t = ll.transform; t; t = t.parent) t.gameObject.SetActive(true);
    float w0 = Time.realtimeSinceStartup; while (SceneManager.GetActiveScene().name != "NetworkCharacterSelect 1" && Time.realtimeSinceStartup - w0 < 15) yield return null; yield return Frames(60);
    phase = "select-before"; L("scene=" + SceneManager.GetActiveScene().name + " timeScale=" + Time.timeScale); yield return Frames(40);
    var p1 = F<horizontalMenu>("p1Menu"); var p2 = F<horizontalMenu>("p2Menu"); var big = F<bigEnabler>("BigEnabler"); L("columns before: p1=" + p1.verts.Length + " p2=" + p2.verts.Length);
    if (Environment.GetEnvironmentVariable("SLOT_CONTROL") == "1") { phase = "control-match"; var c0 = F<characterSelect>("P1ObamaSelected"); L("CONTROL run, no new slot"); F<horizontalMenu>("p1Menu").gameObject.SetActive(true); yield return Frames(200); big.p1Super = 1; c0.gameObject.SetActive(true); yield return Frames(20); F<characterSelect>("P2LincolnSelected").gameObject.SetActive(true); yield return Frames(20); F<doEnabling>("doEnable").gameObject.SetActive(true); float c1 = Time.realtimeSinceStartup; while (Time.realtimeSinceStartup - c1 < 10) yield return null; L("RESULT control spawn: " + string.Join(" vs ", FindObjectsByType<PlayerInfo>(FindObjectsSortMode.None).Select(x => x.characterID + " p" + x.player + " hp=" + x.health + " at " + x.transform.position))); Shot("control_match"); yield break; }
    phase = "build-slot";
    var obSel = F<characterSelect>("P1ObamaSelected"); var holder = new GameObject("RosterTemplates"); holder.SetActive(false); DontDestroyOnLoad(holder);
    var fighter = Instantiate(obSel.playerPrefab, holder.transform); fighter.name = "Kanye"; var pi = fighter.GetComponentInChildren<PlayerInfo>(true); pi.characterID = "Kanye";
    var idle = fighter.GetComponentsInChildren<Transform>(true).First(t => t.name == "Idle"); int fi = 0; Sprite face = null;
    foreach (var sr in idle.GetComponentsInChildren<SpriteRenderer>(true).Where(s => s.transform.parent == idle)) { var s = Load(Environment.GetEnvironmentVariable("SLOT_ART") + "/idle_" + (fi % 5) + ".png"); s.name = "kanye_idle_" + fi; sr.sprite = s; face = face ?? s; fi++; }
    var punch = fighter.GetComponentsInChildren<Transform>(true).First(t => t.name == "Punch"); int pj = 0; foreach (var sr in punch.GetComponentsInChildren<SpriteRenderer>(true).Where(x => x.transform.parent == punch)) { var s = Load(Environment.GetEnvironmentVariable("SLOT_ART") + "/punch_" + (pj % 5) + ".png"); s.name = "kanye_punch_" + pj++; sr.sprite = s; }
    // own palette: our colours in, our colours out (more rows = more skins)
    var cols = new HashSet<Color32>(); foreach (var f in Directory.GetFiles(Environment.GetEnvironmentVariable("SLOT_ART"), "*.png")) foreach (var c in Load(f).texture.GetPixels32()) if (c.a == 255) cols.Add(c);
    var pal = ScriptableObject.CreateInstance<CharacterPalette>(); pal.name = "Kanye"; pal.sourceColors = cols.ToList(); var row = string.Join(PSEP, cols.Select(c => PHASH + ColorUtility.ToHtmlStringRGB(c).ToLower())); pal.replacementPalettes = Enumerable.Repeat(row, 6).ToArray();
    int np = 0; foreach (var ps in fighter.GetComponentsInChildren<PaletteSwapTest>(true)) if (ps.characterPalette != null) { ps.characterPalette = pal; np++; } L("own palette: " + cols.Count + " colours on " + np + " swappers, punch drawings replaced: " + pj);
    L("fighter template made from " + obSel.playerPrefab.name + ", idle drawings replaced: " + fi);
    // who gets picked, the super menu, the cursor tile, then the column itself
    var sel = Instantiate(obSel.gameObject, obSel.transform.parent); sel.name = "P1KanyeSelected"; sel.GetComponent<characterSelect>().playerPrefab = fighter;
    var om = F<VerticalMenu>("ObamaVerticalP1"); var sup = Instantiate(om.gameObject, om.transform.parent); sup.name = "KanyeVerticalP1"; sup.GetComponent<rselectDisplay>().superNames[0] = "Ultralight Beam";
    foreach (var m in sup.GetComponentsInChildren<menuSetSuper>(true)) { m.characterSelect = sel; m.superName = "Ultralight Beam"; }
    var src = p1.verts[1]; var col = Instantiate(src.gameObject, src.transform.parent); col.name = "P1Vert5"; var vm = col.GetComponent<VerticalMenu>(); var opt = vm.menuOptions[0]; opt.name = "Kanye"; for (int i = 0; i < vm.menuOptions.Length; i++) vm.menuOptions[i] = opt;
    opt.GetComponent<menuCloseMenu>().menuToOpen = sup; var bo = opt.GetComponent<BasicMenuOption>();
    var last = p1.verts[4].menuOptions[0].GetComponentInChildren<throbberHoverSetter>(true).selector; var prev = p1.verts[3].menuOptions[0].GetComponentInChildren<throbberHoverSetter>(true).selector; float step = Mathf.Abs(last.transform.position.x - prev.transform.position.x);
    var tile = Instantiate(last.gameObject, last.transform.parent); tile.name = "KanyeSelector"; tile.transform.position = last.transform.position + new Vector3(step, 0, 0); var th = tile.GetComponent<p1SelectorThrobber>();
    foreach (var t in col.GetComponentsInChildren<throbberHoverSetter>(true)) t.selector = th; foreach (var t in sup.GetComponentsInChildren<throbberHoverSetter>(true)) t.selector = th; sel.GetComponent<characterSelect>().selector = th;
    for (int i = 0; i < bo.hoverObjects.Length; i++) { var pa = bo.hoverObjects[i].GetComponent<PortraitActivate>(); if (pa == null) continue; var h = Instantiate(pa.gameObject, pa.transform.parent); h.name = "Kanye portrait"; h.GetComponent<PortraitActivate>().playerSprite = face; h.GetComponent<PortraitActivate>().characterPalette = pal; bo.hoverObjects[i] = h; }
    p1.verts = p1.verts.Concat(new[] { vm }).ToArray(); L("columns after: p1=" + p1.verts.Length + ", new column at " + tile.transform.position + " step=" + step);
    // drive it with the game's own input fields, one fixed step per press
    phase = "cursor"; L("inputs: " + string.Join(",", FindObjectsByType<ReceiveInputs>(FindObjectsSortMode.None).Select(x => x.name)) + " newOnline=" + GameObject.Find("VersionDecider")?.GetComponent<VersionDecider>().newOnline); var rx = GameObject.Find("P1InputReceiver").GetComponent<ReceiveInputs>(); rx.enabled = false; Array.Clear(rx.holding, 0, 4); Array.Clear(rx.TRUEholding, 0, 4); rx.holdingAttack = rx.TRUEholdingAttack = rx.holdingSpecial = rx.TRUEholdingSpecial = 0;
    Time.timeScale = 1; p1.gameObject.SetActive(true); yield return Frames(20); L("cursor starts in column " + p1.currentVert);
    for (int i = 0; i < 8 && p1.currentVert < 5; i++) { yield return new WaitForFixedUpdate(); rx.holding[3] = 3; yield return new WaitForFixedUpdate(); rx.holding[3] = 0; yield return Frames(6); L("  pressed right -> column " + p1.currentVert); }
    for (int i = 0; i < 2; i++) { yield return new WaitForFixedUpdate(); rx.holding[3] = 3; yield return new WaitForFixedUpdate(); rx.holding[3] = 0; yield return Frames(6); } L("  pressed right twice more -> still column " + p1.currentVert);
    yield return Frames(30); L("RESULT hover: column=" + p1.currentVert + " option=" + vm.menuOptions[vm.currentSelection].name + " hovering=" + bo.hovering); Shot("1_select");
    phase = "pick"; yield return Press(rx); L("RESULT super menu open=" + sup.activeInHierarchy + " name=" + sup.GetComponent<rselectDisplay>().superNames[0]); yield return Frames(20); Shot("2_super");
    yield return Press(rx); L("RESULT picked: p1asset=" + (big.p1asset ? big.p1asset.name : "none") + " super=" + big.p1Super);
    phase = "opponent"; F<characterSelect>("P2LincolnSelected").gameObject.SetActive(true); yield return Frames(10); L("p2asset=" + (big.p2asset ? big.p2asset.name : "none") + " stage menu open=" + F<VerticalMenu>("StageSelectMenu").gameObject.activeInHierarchy);
    phase = "match"; F<doEnabling>("doEnable").gameObject.SetActive(true); float t0 = Time.realtimeSinceStartup; PlayerInfo k = null;
    while (Time.realtimeSinceStartup - t0 < 12) { k = FindObjectsByType<PlayerInfo>(FindObjectsSortMode.None).FirstOrDefault(x => x.characterID == "Kanye"); if (k) break; yield return null; }
    if (!k) { L("RESULT spawn: NO fighter called Kanye in the match"); yield break; }
    float t1 = Time.realtimeSinceStartup; while (Time.realtimeSinceStartup - t1 < 2.5f) yield return null;
    var names = new HashSet<string>(); Vector3 a = k.transform.position; for (int i = 0; i < 400 && names.Count < 5; i++) { foreach (var sr in k.GetComponentsInChildren<SpriteRenderer>()) if (sr.enabled && sr.sprite && sr.sprite.name.StartsWith("kanye")) { if (names.Count == 0) Shot("3_match"); names.Add(sr.sprite.name); } yield return null; }
    L("RESULT spawn: " + string.Join(" vs ", FindObjectsByType<PlayerInfo>(FindObjectsSortMode.None).Select(x => x.characterID + " p" + x.player + " hp=" + x.health + "/" + x.maxHealth + " super=" + x.superID + " at " + x.transform.position)));
    L("RESULT our drawings shown in the match: " + names.Count + " (" + string.Join(",", names.OrderBy(x => x)) + ") timeScale=" + Time.timeScale);
  }
  IEnumerator Press(ReceiveInputs rx) { yield return new WaitForFixedUpdate(); rx.holdingAttack = 2; yield return new WaitForFixedUpdate(); rx.holdingAttack = 0; yield return Frames(10); }
}
