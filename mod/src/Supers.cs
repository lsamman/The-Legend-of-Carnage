using UnityEngine; using System; using System.IO; using System.Linq; using System.Reflection; using System.Collections; using System.Collections.Generic;
/// The new fighters' ultimates. The game's own rules decide everything that matters (cost, reach, who is hit, the knockout);
/// this file only puts our wind-up, our full-screen scene and our finish in place of Obama's.
///   wind-up -> freeze and portrait -> does it reach? -> yes: the scene, then the game's knockout / no: the game's miss, with our drawings
public static class LegendSupers {
  static Transform T2(GameObject g, string n) => Deep(g.transform, n);
  static Transform Deep(Transform r, string n) => r.GetComponentsInChildren<Transform>(true).FirstOrDefault(x => x.name == n);
  public static void Fit(Legend f, GameObject g, PlayerInfo pi, GameObject obama) {
    var root = Deep(g.transform, "Super 1"); if (!root || !Deep(root, "ObamaWiffOrHit")) root = Graft(g, pi, obama);
    Transform T(string n) => Deep(root, n) ?? throw new Exception("no '" + n + "' in the super of " + f.id);
    var start = T("SuperStart"); var wait = T("SuperStart (RollbackFrame)"); var charge = T("Super2"); var old = T("Super3"); var verdict = T("ObamaWiffOrHit").gameObject; var hit = T("Super4Hit"); var land = T("Super4Hit (paused)"); var miss = T("Super4Wiff"); var box = T("Obama Super Hitbox").gameObject;
    Dress(f, start, "squat_1", "squat_0", "idle_0", "win_0", "win_1", "win_1", "win_1"); Dress(f, wait, "win_1"); Dress(f, charge, "win_1", "squat_1", "punch_0"); Dress(f, land, "punch_1", "punch_2"); Dress(f, hit, "punch_2", "punch_3", "win_0", "win_1"); Dress(f, miss, "punch_1", "punch_2", "punch_3", "reel_0", "idle_0");
    foreach (var t in new[] { start, wait, charge, old, hit, land, miss }) Hush(t);                                     // no Obama voice
    foreach (var e in charge.GetComponents<enabler>()) e.enable = e.enable.Where(x => x && !x.name.EndsWith("CinemaBar")).ToArray();
    var blast = T("sprite_0").GetComponent<SpriteRenderer>(); blast.sprite = f.S("menu_hit.png");
    var flash = Deep(g.transform, "TeddySuperFlash").GetComponent<SpriteRenderer>(); if (flash.sprite) flash.sprite = LegendRoster.Like(f, flash.sprite, "flash", 0);
    var look = old.GetComponent<SpriteRenderer>(); var so = new GameObject("LegendScene"); so.SetActive(false); so.transform.SetParent(pi.transform, false); var r = so.AddComponent<SpriteRenderer>(); r.sharedMaterial = look.sharedMaterial; r.sortingLayerID = look.sortingLayerID; r.sortingOrder = look.sortingOrder + 1;
    var sc = so.AddComponent<LegendScene>(); sc.dir = Path.Combine(f.dir, "super"); sc.me = pi; sc.verdict = verdict; bool has = File.Exists(Path.Combine(sc.dir, "scene.txt"));
    Dress(f, T2(g, "SuperFall"), "air_2");
    // the strike: this fighter's own punch, thrown out of the flash with a short lunge. The game's hit boxes decide, while both fighters can move
    UnityEngine.Object.Destroy(box); LegendRange.TeachComputer(g); var strike = Strike(f, g, T("SuperWhiff RollBack Frame").gameObject);
    foreach (var a in start.GetComponent<Options>().frames) a.frames = 2;                                               // reach is short, so the wind-up is too (10 ticks; Obama's screen-long beam takes 23)
    foreach (var k in new[] { root, T2(g, "SuperFall") }) foreach (var r0 in k.GetComponentsInChildren<SpriteRenderer>(true)) if (r0.name.StartsWith("frame") && r0.sprite && !r0.sprite.name.StartsWith("LOC_") && r0.sprite.name != "WhiteSquare") { var s0 = f.S("idle_0.png"); if (s0) r0.sprite = s0; }      // the short in-between moves (after a miss, before landing) too
    var d = new GameObject("LegendReach"); d.SetActive(false); d.transform.SetParent(root, false); var dc = d.AddComponent<LegendReach>(); dc.me = pi; dc.strike = strike; dc.scene = has ? so : verdict; dc.off = new[] { wait.gameObject, T("Gray").gameObject, T("Gray2").gameObject };
    pi.gameObject.AddComponent<LegendFall>().me = pi;
    var ch = charge.GetComponent<justAnimateUI>(); ch.frames = ch.frames.Take(3).ToArray(); ch.next = d; if (has) { var wm = pi.gameObject.AddComponent<LegendWarm>(); wm.dir = sc.dir; wm.me = pi; }
  }
  /// a copy of the fighter's punch that counts as a super: 1 tick out, 10 ticks of lunging fist that cannot be hit back, then 26 ticks wide open
  const float Lunge = .35f;
  static GameObject Strike(Legend f, GameObject g, GameObject after) {
    var punch = g.GetComponentsInChildren<Transform>(true).First(t => t.name == "Punch" && t.GetComponent<Options>()); var s = UnityEngine.Object.Instantiate(punch.gameObject, punch.parent); s.name = "LegendStrike"; s.SetActive(false);
    var o = s.GetComponent<Options>(); o.next = after; var fist = o.frames.Where(a => a.spriteObject && a.spriteObject.GetComponentInChildren<hitbox>(true)).ToArray(); int first = Array.IndexOf(o.frames, fist[0]), done = Array.IndexOf(o.frames, fist[fist.Length - 1]);
    for (int i = 0; i < o.frames.Length; i++) { var a = o.frames[i]; a.frames = i < first ? 1 : i > done ? Mathf.Max(1, 26 / (o.frames.Length - 1 - done)) : 10 / fist.Length + (i == done ? 10 % fist.Length : 0); if (i > done || !a.spriteObject) continue; foreach (var h in a.spriteObject.GetComponentsInChildren<hurtbox>(true)) h.gameObject.SetActive(false); }
    if (first > 1) o.frames = o.frames.Skip(first - 1).ToArray();
    foreach (var a in fist) { var t = a.spriteObject.AddComponent<constantTraj>(); t.vector = new Vector3(Lunge, 0, 0); t.notAdditive = true; }
    foreach (var h in s.GetComponentsInChildren<HitBoxInterpreter>(true)) { h.strongHit = h.weakHit = false; h.hitID = 2; h.stunFrames = h.knockbackFrames = 0; }
    return s;
  }
  static void Dress(Legend f, Transform mv, params string[] pics) { var rs = mv.Cast<Transform>().Select(t => t.GetComponent<SpriteRenderer>()).Where(r => r && r.sprite && r.sprite.name != "WhiteSquare" && r.name != "sprite_0").ToList(); for (int i = 0; i < rs.Count; i++) { var s = f.S(pics[Mathf.Min(rs.Count <= pics.Length ? i : i * pics.Length / rs.Count, pics.Length - 1)] + ".png") ?? f.S("idle_0.png"); if (s) rs[i].sprite = s; } }
  static void Hush(Transform t) { foreach (var o in t.GetComponents<Options>()) foreach (var a in o.frames) a.sfx = new animSound[0]; foreach (var o in t.GetComponents<justAnimateUI>()) foreach (var a in o.frames) a.sfx = new animSound[0]; }
  // ---- a fighter built on someone else gets a copy of Obama's super to put ours into
  static Transform Graft(GameObject g, PlayerInfo pi, GameObject obama) {
    var from = Deep(obama.transform, "Super 1"); var home = Deep(g.transform, "Super (Parent) (1)"); var c = UnityEngine.Object.Instantiate(from.gameObject, home); c.name = "Super 1"; var opi = obama.GetComponentInChildren<PlayerInfo>(true);
    if (!Deep(home, "SuperFall")) { var sf = UnityEngine.Object.Instantiate(Deep(obama.transform, "SuperFall").gameObject, home); sf.name = "SuperFall"; }
    var mine = g.GetComponentsInChildren<Transform>(true).GroupBy(t => t.name).ToDictionary(k => k.Key, k => k.First());
    UnityEngine.Object Swap(UnityEngine.Object o) { var go = o as GameObject ?? (o as Component)?.gameObject; if (!go || !go.transform.IsChildOf(obama.transform)) return o; var t = go == opi.gameObject ? pi.transform : go.transform == obama.transform ? g.transform : mine.TryGetValue(go.name, out var q) ? q : null; return !t ? null : o is GameObject ? (UnityEngine.Object)t.gameObject : t.GetComponent(o.GetType()); }
    foreach (var k in new[] { c.transform, Deep(home, "SuperFall") }) foreach (var m in k.GetComponentsInChildren<MonoBehaviour>(true)) Rewire(m, Swap, 0);
    var first = Deep(c.transform, "SuperStart").gameObject; var was = Deep(g.transform, "BidenBlastDecider (Move)"); UnityEngine.Object Begin(UnityEngine.Object o) => o && was && o == was.gameObject ? first : o;
    foreach (var m in g.GetComponentsInChildren<OptionsReference>(true).Cast<MonoBehaviour>().Concat(g.GetComponentsInChildren<Options>(true))) Rewire(m, Begin, 0);
    pi.superCost = opi.superCost; return c.transform;
  }
  static void Rewire(object o, Func<UnityEngine.Object, UnityEngine.Object> swap, int depth) {
    if (o == null || depth > 5) return;
    foreach (var fi in o.GetType().GetFields(BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic)) { var ty = fi.FieldType;
      if (typeof(UnityEngine.Object).IsAssignableFrom(ty)) { var a = fi.GetValue(o) as UnityEngine.Object; if (a) { var b = swap(a); if (b != a) fi.SetValue(o, b); } }
      else if (ty.IsArray && typeof(UnityEngine.Object).IsAssignableFrom(ty.GetElementType())) { if (fi.GetValue(o) is Array ar) for (int i = 0; i < ar.Length; i++) { var a = ar.GetValue(i) as UnityEngine.Object; if (a) { var b = swap(a); if (b != a) ar.SetValue(b, i); } } }
      else if (ty.IsArray && ty.GetElementType().IsClass && ty.GetElementType().Assembly == typeof(PlayerInfo).Assembly) { if (fi.GetValue(o) is Array ar) foreach (var x in ar) Rewire(x, swap, depth + 1); }
      else if (ty.IsClass && ty.Assembly == typeof(PlayerInfo).Assembly) Rewire(fi.GetValue(o), swap, depth + 1); }
  }
}
/// The game chooses how a beaten opponent goes down by the winner's name, and it does not know ours. So we ask it for the reaction that
/// belongs to the super ours is built on (held in place while the hit lands, then knocked to the floor), once a frame, as it does itself.
public class LegendFall : MonoBehaviour {
  public PlayerInfo me; bool on; static readonly MethodInfo fall = typeof(PlayerInfo).GetMethod("ObamaSuperHit", BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic);
  public static void Go(PlayerInfo p) { var f = p.GetComponent<LegendFall>(); if (f) f.on = true; }
  void FixedUpdate() { if (!on) return; var foe = me.enemyScript; if (!foe || foe.hit != -2 || fall == null) { on = false; return; } try { fall.Invoke(foe, null); } catch (Exception e) { on = false; LegendRoster.Log("knock-down: " + (e.InnerException ?? e).Message); } }
}
public static class LegendRange {
  /// the computer starts its ultimate from the spot where it would throw a punch
  public static void TeachComputer(GameObject g) { foreach (var o in g.GetComponentsInChildren<cpuOption>(true).Where(o => o.commands != null && o.commands.Any(c => c != null && c.Super))) { var p = o.transform.parent.Cast<Transform>().FirstOrDefault(x => x.name.StartsWith("Punch") && x.GetComponent<cpuOption>() && x.GetComponent<cpuOption>().reverseMoveX == o.reverseMoveX); if (!p) continue; o.transform.localPosition = p.localPosition; o.transform.localScale = p.localScale; } }
}
/// After the flash the game runs again and the strike is thrown. If the fist touches the opponent the game marks them as hit by a super, and the scene
/// follows. If it does not - too far, jumped over, run away from, countered - there is no scene, and the fighter has to get out of the swing.
[DefaultExecutionOrder(1000)]
public class LegendReach : MonoBehaviour {
  public PlayerInfo me; public GameObject strike, scene; public GameObject[] off; public static string last = "";
  void OnEnable() { last = "strike"; foreach (var o in off) o.SetActive(false); strike.GetComponent<Options>().air = me.transform.position.y > .05f; me.currentAnim = strike; strike.SetActive(true); Time.timeScale = 1; }
  void FixedUpdate() {
    if (me.enemyScript && me.enemyScript.hit == -2) { last = "hit"; strike.SetActive(false); Time.timeScale = 1e-5f; scene.SetActive(true); gameObject.SetActive(false); }
    else if (!strike.activeSelf) { last = me.hit == 0 ? "miss" : "stopped"; me.blockSuper = false; gameObject.SetActive(false); }
  }
}
