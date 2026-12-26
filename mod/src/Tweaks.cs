using UnityEngine; using UnityEngine.SceneManagement; using System; using System.IO; using System.Linq; using System.Text.RegularExpressions; using System.Globalization; using System.Collections.Generic;
/// tweaks.txt (health, damage, speed, jump) and skins.txt (extra colours) for any fighter, the game's or ours. Offline only: online the
/// game's own colour lists are put back and no fighter is changed. The game's files are never touched, only what is loaded in memory.
public class LegendTweaks : MonoBehaviour {
  public class Stat { public int health, damage = 1; public float speed = 100, jump = 100; public bool Any => health > 0 || damage > 1 || speed != 100 || jump != 100; }
  public class Skin { public string name; public readonly Dictionary<int, Color32> to = new Dictionary<int, Color32>(); }
  static Dictionary<string, Stat> stats; static Dictionary<string, List<Skin>> skins; static readonly Dictionary<CharacterPalette, string[]> before = new Dictionary<CharacterPalette, string[]>();
  readonly Dictionary<PlayerInfo, int> seen = new Dictionary<PlayerInfo, int>(); int tick; bool anyStat;
  static void Log(string s) => LegendRoster.Log(s);
  static int Rgb(Color32 c) => c.r << 16 | c.g << 8 | c.b; static Color32 Col(int v) => new Color32((byte)(v >> 16), (byte)(v >> 8), (byte)v, 255); static int Hex(string s) => int.Parse(s.Trim().TrimStart('#'), NumberStyles.HexNumber);
  /// one name per fighter, however the game spells it ("Obama TA", "BoxerTeddy", "Joe") or we do ("Kanye West", "Kanye")
  public static string Key(string s) {
    var k = Regex.Replace(Regex.Replace(s, " TA$", ""), "[^A-Za-z0-9]", "").ToLowerInvariant(); if (k == "joe") return "biden"; if (k == "boxerteddy") return "teddy"; if (k == "robo") return "roboteddy";
    var f = LegendRoster.I ? LegendRoster.I.all.FirstOrDefault(x => Regex.Replace(x.name, "[^A-Za-z0-9]", "").ToLowerInvariant() == k) : null; return f == null ? k : f.id.ToLowerInvariant();
  }
  static IEnumerable<string[]> Rows(string dir, string file) { var p = Path.Combine(dir, file); if (!File.Exists(p)) yield break; foreach (var l in File.ReadAllLines(p)) { var t = l.Trim(); if (t.Length > 0 && !t.StartsWith("//")) yield return t.Split('|').Select(x => x.Trim()).ToArray(); } }
  public static void Read(string dir) {
    stats = new Dictionary<string, Stat>(); skins = new Dictionary<string, List<Skin>>(); int bad = 0;
    foreach (var r in Rows(dir, "tweaks.txt")) { var s = new Stat(); bool ok = true; foreach (var q in r.Skip(1)) { var w = q.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries); if (w.Length != 2 || !float.TryParse(w[1].TrimEnd('%'), NumberStyles.Float, CultureInfo.InvariantCulture, out var v)) { ok = false; continue; }
        switch (w[0].ToLowerInvariant()) { case "health": s.health = v == 12 ? 0 : Mathf.Clamp((int)v, 1, 99); break; case "damage": s.damage = Mathf.Clamp((int)v, 1, 12); break; case "speed": s.speed = Mathf.Clamp(v, 50, 200); break; case "jump": s.jump = Mathf.Clamp(v, 50, 200); break; default: ok = false; break; } }
      if (!ok) { bad++; Log("tweaks.txt: could not read all of '" + string.Join(" | ", r) + "'"); } stats[Key(r[0])] = s; }
    foreach (var r in Rows(dir, "skins.txt")) try { var s = new Skin { name = r[1] }; foreach (var q in r[2].Split(',')) { var a = q.Split('>'); s.to[Hex(a[0])] = Col(Hex(a[1])); } var k = Key(r[0]); if (!skins.TryGetValue(k, out var l)) skins[k] = l = new List<Skin>(); l.Add(s); } catch { bad++; Log("skins.txt: could not read '" + string.Join(" | ", r).Substring(0, Mathf.Min(60, string.Join(" | ", r).Length)) + "'"); }
    Log("read " + stats.Values.Count(x => x.Any) + " changed fighters and " + skins.Values.Sum(x => x.Count) + " skins" + (bad > 0 ? ", " + bad + " lines had mistakes" : ""));
  }
  static List<Skin> Of(string name) => skins != null && skins.TryGetValue(Key(name), out var l) ? l : new List<Skin>();
  /// colour lists for one of our fighters: its own colours, then its skins
  public static string[] Lists(string id, List<Color32> src) { string One(Skin k) => string.Join("\n", src.Select(c => "#" + (k != null && k.to.TryGetValue(Rgb(c), out var z) ? Rgb(z) : Rgb(c)).ToString("x6"))); return new[] { One(null) }.Concat(Of(id).Select(One)).ToArray(); }
  /// the colour changes the ultimate's pictures need while this skin is worn
  public static Dictionary<int, Color32> Worn(PlayerInfo p) { var l = Of(p.characterID); int n = l.Count + 1, c = ((p.colorID % n) + n) % n; return c == 0 ? null : l[c - 1].to; }
  void Start() { SceneManager.sceneLoaded += (s, m) => { if (m == LoadSceneMode.Single) { seen.Clear(); tick = 0; } }; }
  void FixedUpdate() {
    if (stats == null) return; if (LegendRoster.Online()) { tick = 0; if (before.Count > 0) { foreach (var kv in before) if (kv.Key) kv.Key.replacementPalettes = kv.Value; before.Clear(); Log("online: extra colours removed"); } return; }
    if (tick++ % 10 == 0) { anyStat = stats.Values.Any(s => s.Any); if (tick < 600) Dress(); if (anyStat) foreach (var p in FindObjectsByType<PlayerInfo>(FindObjectsSortMode.None)) if (!seen.ContainsKey(p) && !p.npc && !p.clone) { Fit(p); seen[p] = p.health; } }
    if (anyStat) foreach (var p in seen.Keys.ToList()) { if (!p) { seen.Remove(p); continue; } var by = p.enemyScript; int was = seen[p];
        if (p.health == was - 1 && was > 1 && p.hit != 0 && by && stats.TryGetValue(Key(by.characterID), out var s) && s.damage > 1) p.health = Mathf.Max(0, p.health - (s.damage - 1)); seen[p] = p.health; }
  }
  static void Fit(PlayerInfo p) {
    if (!stats.TryGetValue(Key(p.characterID), out var s) || !s.Any) return; if (s.health > 0) { if (p.health == p.maxHealth) p.health = s.health; p.maxHealth = s.health; }
    float v = s.speed / 100, j = Mathf.Sqrt(s.jump / 100); p.runSpeed *= v; p.dashSpeed *= v; p.airSpeed *= v; p.airMax *= v; p.jumpForce *= j; p.shortHopForce *= j; p.doubleJumpForce *= j;   // jump is a height, and height goes with the square of the push
    Log("tweaked " + p.characterID + ": health " + p.maxHealth + ", damage " + s.damage + ", speed " + s.speed + "%, jump " + s.jump + "%");
  }
  /// the game's fighters: add our colours behind their own, so the picker simply has more to go through
  static void Dress() {
    foreach (var c in Resources.FindObjectsOfTypeAll<CharacterPalette>()) { if (before.ContainsKey(c) || c.replacementPalettes == null || c.replacementPalettes.Length == 0 || c.sourceColors == null || LegendRoster.I.all.Any(f => f.palette == c)) continue; var l = Of(c.name); if (l.Count == 0) continue;
      var plain = Regex.Matches(c.replacementPalettes[0], "[0-9A-Fa-f]{6}").Cast<Match>().Select(m => m.Value).ToList(); if (plain.Count != c.sourceColors.Count) { before[c] = c.replacementPalettes; Log(c.name + ": colour list looks different, left alone"); continue; }
      before[c] = c.replacementPalettes; c.replacementPalettes = c.replacementPalettes.Concat(l.Select(k => string.Join("\n", plain.Select((x, i) => "#" + (k.to.TryGetValue(Rgb(c.sourceColors[i]), out var z) ? Rgb(z).ToString("x6") : x))))).ToArray(); }
  }
}
