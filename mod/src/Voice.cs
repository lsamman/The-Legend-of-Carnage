using UnityEngine; using System; using System.IO; using System.Linq; using System.Collections.Generic;
/// Voice lines for one fighter. Sits on the fighter, watches which move is playing and says a line from voice.txt.
/// It only listens: it never changes the fight. It stays silent in online matches.
public class VoiceBox : MonoBehaviour {
  internal class Line { public float chance; public int prio; public List<AudioClip> clips = new List<AudioClip>(); public AudioClip last; }
  public class Bank { internal Dictionary<string, Line> lines = new Dictionary<string, Line>(); public float cooldown = 2; public int clipCount; public List<string> missing = new List<string>(); public IEnumerable<string> Events => lines.Keys; }
  static readonly Dictionary<string, Bank> banks = new Dictionary<string, Bank>();
  public string folder; public Action<string, AudioClip> said;   // said: for tests
  Bank bank; AudioSource src; PlayerInfo me; GameObject move; int hp = -1, prio; float quietUntil, idleSince; bool lowSaid, wonSaid, introSaid, deadSaid;
  public static Bank Load(string dir) {
    if (banks.TryGetValue(dir, out var b)) return b; b = new Bank(); var clips = new Dictionary<string, AudioClip>();
    foreach (var raw in File.ReadAllLines(Path.Combine(dir, "voice.txt"))) {
      var s = raw.Trim(); if (s.Length == 0 || s[0] == '#') continue; var c = s.Split('|').Select(x => x.Trim()).ToArray();
      if (c[0] == "cooldown") { b.cooldown = float.Parse(c[1], System.Globalization.CultureInfo.InvariantCulture); continue; }
      if (c.Length < 4) continue; var l = new Line { chance = float.Parse(c[1], System.Globalization.CultureInfo.InvariantCulture) / 100f, prio = int.Parse(c[2]) };
      foreach (var n in c[3].Split(',').Select(x => x.Trim()).Where(x => x.Length > 0)) {
        if (!clips.TryGetValue(n, out var a)) { var f = Path.Combine(dir, n + ".wav"); a = File.Exists(f) ? Wav(f, n) : null; clips[n] = a; if (!a) b.missing.Add(n); }
        if (a) l.clips.Add(a);
      }
      if (l.clips.Count > 0) b.lines[c[0]] = l;
    }
    b.clipCount = clips.Values.Count(x => x); return banks[dir] = b;
  }
  /// plain 16-bit PCM WAV -> clip
  public static AudioClip Wav(string path, string name) {
    var d = File.ReadAllBytes(path); if (d.Length < 44 || d[0] != 'R' || d[8] != 'W') return null; int ch = 0, rate = 0, bits = 0;
    for (int i = 12; i + 8 <= d.Length;) { int n = BitConverter.ToInt32(d, i + 4); var id = "" + (char)d[i] + (char)d[i + 1] + (char)d[i + 2];
      if (id == "fmt") { if (BitConverter.ToInt16(d, i + 8) != 1) return null; ch = BitConverter.ToInt16(d, i + 10); rate = BitConverter.ToInt32(d, i + 12); bits = BitConverter.ToInt16(d, i + 22); }
      if (id == "dat") { if (bits != 16 || ch < 1) return null; n = Mathf.Min(n, d.Length - i - 8); var f = new float[n / 2]; for (int k = 0; k < f.Length; k++) f[k] = BitConverter.ToInt16(d, i + 8 + k * 2) / 32768f;
        var a = AudioClip.Create(name, f.Length / ch, ch, rate, false); a.SetData(f, 0); return a; }
      i += 8 + n + (n & 1); }
    return null;
  }
  void Awake() { me = GetComponentInChildren<PlayerInfo>(true); }
  void Start() { if (string.IsNullOrEmpty(folder) || !me) { enabled = false; return; } bank = Load(folder); src = new GameObject("Voice").AddComponent<AudioSource>(); src.transform.SetParent(transform, false); src.spatialBlend = 0; src.playOnAwake = false; idleSince = Time.time; }
  static bool Online() => LegendRoster.Online();
  public bool Say(string ev) {
    if (bank == null || !bank.lines.TryGetValue(ev, out var l) || UnityEngine.Random.value > l.chance) return false;
    if (src.isPlaying && l.prio <= prio && !(l.prio == 2 && ev != "intro")) return false; if (l.prio == 0 && Time.time < quietUntil) return false;
    var pool = l.clips.Count > 1 ? l.clips.Where(c => c != l.last).ToList() : l.clips; var clip = pool[UnityEngine.Random.Range(0, pool.Count)]; l.last = clip;
    src.Stop(); src.clip = clip; src.volume = PlayerPrefs.GetInt("SFX Vol", 100) / 100f; src.Play(); prio = l.prio; quietUntil = Time.time + clip.length + bank.cooldown; said?.Invoke(ev, clip); return true;
  }
  void Update() {
    if (bank == null || Online()) return; if (Time.timeScale == 0) return;
    if (!introSaid) { introSaid = true; hp = me.health; Say("intro"); }
    var foe = me.enemyScript;
    if (me.health < hp) { bool big = hp - me.health >= me.maxHealth / 5; hp = me.health; if (hp <= 0) { if (!deadSaid) { deadSaid = true; Say("dead"); } } else if (!lowSaid && hp <= me.maxHealth / 4) { lowSaid = true; Say("lowhp"); } else Say(big ? "launched" : "hurt"); }
    else if (me.health > hp) { hp = me.health; deadSaid = false; if (hp > me.maxHealth / 4) lowSaid = false; }
    if (foe && foe.health > 0) wonSaid = false; if (foe && foe.maxHealth > 0 && foe.health <= 0 && hp > 0 && !wonSaid) { wonSaid = true; Say("win"); }
    var now = me.currentAnim; if (now == move) { if (Time.time - idleSince > 9 && now && now.name == "Idle") { idleSince = Time.time; Say("idle"); } return; }
    move = now; idleSince = Time.time; if (now) { var e = EventFor(now.name, foe); if (e != null) Say(e); }
  }
  /// move name -> event. Set per fighter by the roster; these are the names shared by every fighter.
  public Dictionary<string, string> extra = new Dictionary<string, string>();
  string EventFor(string n, PlayerInfo foe) {
    if (extra.TryGetValue(n, out var e)) { if (e == "super1" && foe && foe.maxHealth > 0 && foe.health > 0 && foe.health <= foe.maxHealth / 4) return "finisher"; return e; }
    switch (n) { case "Dash": case "Reverse Dash": return "walk"; case "Run": return "run"; case "Jump": return "jump"; case "DoubleJump": return "kickflip"; case "Punch": return "attack"; case "JFK L": return "launched"; case "Win": return "win"; }
    return null;
  }
}
