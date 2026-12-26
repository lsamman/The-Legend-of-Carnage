using UnityEngine; using System; using System.IO; using System.Linq; using System.Globalization; using System.Collections; using System.Collections.Generic;
/// A scene is a list of drawings. Each drawing is a stack of steps: our pictures, and slots where the opponent goes. The slots are
/// filled while the scene plays with the sprites of whoever you are really fighting, in the colours they are wearing.
public class Pic { public Color32[] px; public int x, y, w, h; public bool? solid; }     // rows from the top, empty edges cut away
public class Step { public char kind; public Pic pic; public float[] n; public string pose; public int fr; public Color32? rim, solid, mix; }
public class SceneArt {
  public const int W = 300, H = 178;
  public readonly List<Step[]> shots = new List<Step[]>(); public readonly List<int> ticks = new List<int>(); public AudioClip sound; public bool ready; IEnumerator job; static readonly List<KeyValuePair<string, SceneArt>> kept = new List<KeyValuePair<string, SceneArt>>();
  public static SceneArt Get(string dir) { int i = kept.FindIndex(k => k.Key == dir); if (i >= 0) { var k = kept[i]; kept.RemoveAt(i); kept.Add(k); return k.Value; } while (kept.Count >= 3) { if (kept[0].Value.sound) UnityEngine.Object.Destroy(kept[0].Value.sound); kept.RemoveAt(0); } var a = new SceneArt(); a.job = a.Read(dir); kept.Add(new KeyValuePair<string, SceneArt>(dir, a)); return a; }
  public bool Step() { if (!ready && !job.MoveNext()) ready = true; return ready; }
  static float F(string s) => float.Parse(s, CultureInfo.InvariantCulture);
  static Color32? C(string s) => s == "-" ? (Color32?)null : Hex(s);
  static Color32 Hex(string s) { int v = int.Parse(s, NumberStyles.HexNumber); return new Color32((byte)(v >> 16), (byte)(v >> 8), (byte)v, 255); }
  IEnumerator Read(string dir) {
    var seen = new Dictionary<string, Pic>(); var t = new Texture2D(2, 2, TextureFormat.RGBA32, false);
    foreach (var l in File.ReadAllLines(Path.Combine(dir, "scene.txt"))) {
      if (l.StartsWith("sound=")) { var w = Path.Combine(dir, l.Substring(6).Trim()); if (File.Exists(w)) { sound = VoiceBox.Wav(w, "LOC_scene"); if (sound) UnityEngine.Object.DontDestroyOnLoad(sound); } yield return null; continue; }
      var q = l.Split(';'); if (q.Length < 2 || !int.TryParse(q[0], out var n)) continue; var steps = new List<Step>();
      for (int i = 1; i < q.Length; i++) { var a = q[i].Substring(2).Split(','); var s = new Step { kind = q[i][0] };
        if (s.kind == 'i' || s.kind == 't') { if (!seen.TryGetValue(a[0], out s.pic)) { ImageConversion.LoadImage(t, File.ReadAllBytes(Path.Combine(dir, a[0]))); seen[a[0]] = s.pic = Cut(t.GetPixels32(), t.width, t.height); yield return null; } if (s.kind == 't') { s.rim = C(a[2]); s.n = new[] { a[1] }.Concat(a.Skip(3)).Select(F).ToArray(); } }
        else if (s.kind == 'f') { s.n = new[] { F(a[0]), F(a[1]), F(a[2]), F(a[3]), F(a[9]), F(a[10]) }; s.pose = a[4]; s.fr = int.Parse(a[5]); s.rim = C(a[6]); s.solid = C(a[7]); s.mix = C(a[8]); }
        else if (s.kind == 'm') { s.rim = C(a[0]); s.solid = C(a[1]); s.n = new[] { F(a[2]) }; }
        else s.n = a.Select(F).ToArray(); steps.Add(s); }
      shots.Add(steps.ToArray()); ticks.Add(n);
    }
    UnityEngine.Object.Destroy(t);
  }
  static Pic Cut(Color32[] p, int w, int h) { int x0 = w, x1 = -1, y0 = h, y1 = -1; for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) if (p[(h - 1 - y) * w + x].a > 127) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } if (x1 < 0) return new Pic { px = new Color32[0] }; var o = new Pic { x = x0, y = y0, w = x1 - x0 + 1, h = y1 - y0 + 1 }; o.px = new Color32[o.w * o.h]; for (int y = 0; y < o.h; y++) Array.Copy(p, (h - 1 - y0 - y) * w + x0, o.px, y * o.w, o.w); return o; }
}
/// the opponent's own drawings, read out of the running match: standing, struck, hit and lying down
public class FoePose { public Color32[] px; public int w, h; public float left, top, unit, cx, foot; public float Wide => (float)w / h; }
public class FoeArt {
  public FoePose[] guard; public FoePose awe, fall, lie; public string from; static readonly Dictionary<string, FoeArt> kept = new Dictionary<string, FoeArt>();
  const float Ours = .1f;          // one of our pixels, in the fighter's own units
  public static FoeArt Of(PlayerInfo foe) { var k = foe.GetInstanceID() + "/" + foe.colorID; if (kept.TryGetValue(k, out var a)) return a; if (kept.Count > 6) kept.Clear(); return kept[k] = new FoeArt(foe); }
  public FoePose this[string pose, int n] => pose == "guard" ? guard[(n % guard.Length + guard.Length) % guard.Length] : pose == "awe" ? awe : pose == "lie" ? lie : fall;
  FoeArt(PlayerInfo foe) {
    var dye = Dye(foe); var moves = foe.transform.root.GetComponentsInChildren<Transform>(true).Where(t => t.GetComponent<Options>() || t.GetComponent<justAnimateUI>()).ToList();
    FoePose[] Of(string n, int most) { foreach (var mv in moves.Where(t => t.name == n)) { var rs = mv.Cast<Transform>().Select(t => t.GetComponent<SpriteRenderer>()).Where(r => r && r.sprite && r.sprite.name != "WhiteSquare").ToArray(); if (rs.Length > most) rs = Enumerable.Range(0, most).Select(i => rs[i * rs.Length / most]).ToArray(); var o = rs.Select(r => Shot(r, foe.transform, dye)).Where(p => p != null).ToArray(); if (o.Length > 0) return o; } return new FoePose[0]; }
    guard = Of("Idle", 8); if (guard.Length == 0) guard = foe.GetComponentsInChildren<SpriteRenderer>().Where(r => r.sprite && r.sprite.name != "WhiteSquare").OrderByDescending(r => r.sprite.rect.height).Take(1).Select(r => Shot(r, foe.transform, dye)).Where(p => p != null).ToArray(); if (guard.Length == 0) throw new Exception("no standing picture of " + foe.characterID);
    float mid = guard[0].left + guard[0].cx * guard[0].unit; foreach (var g in guard) g.cx = (mid - g.left) / g.unit;                         // breathe on the spot instead of wobbling
    awe = Of("TestFlyBack", 1).FirstOrDefault(); fall = Of("Hit", 1).FirstOrDefault(); awe = awe ?? fall ?? guard[0]; fall = fall ?? awe;
    var down = new[] { "JFK L", "NonLethalAnim (no automatic enemy win pose)", "Dead" }.SelectMany(n => Of(n, 12).Reverse()).ToArray(); lie = down.FirstOrDefault(p => p.Wide > 1.25f) ?? down.OrderByDescending(p => p.Wide).FirstOrDefault(); if (lie == null || lie.Wide < 1) lie = OnBack(fall);
    from = foe.characterID + ": " + guard.Length + " standing, " + (lie.unit > 0 ? "lying " + lie.w + "x" + lie.h : "") + ", pixel " + (guard[0].unit / Ours).ToString("0.00");
  }
  static FoePose OnBack(FoePose p) { var o = new FoePose { w = p.h, h = p.w, unit = p.unit, cx = p.h / 2f, foot = p.w }; o.px = new Color32[p.px.Length]; for (int y = 0; y < p.h; y++) for (int x = 0; x < p.w; x++) o.px[(p.w - 1 - x) * o.w + y] = p.px[y * p.w + x]; return o; }
  /// the skin colours the match is showing this fighter in
  static Func<Color32, Color32> Dye(PlayerInfo foe) {
    var b = new MaterialPropertyBlock(); foreach (var p in foe.transform.root.GetComponentsInChildren<PaletteSwapTest>(true)) { var r = p.GetComponent<SpriteRenderer>(); if (!r) continue; r.GetPropertyBlock(b); int n = b.GetInt("_ReplacementCount"); if (n <= 0) continue; var f = b.GetVectorArray("_SourceColors"); var t = b.GetVectorArray("_ReplacementColors"); if (f == null || t == null) continue; n = Mathf.Min(n, f.Length, t.Length);
      var known = new Dictionary<int, Color32>(); return c => { int k = c.r << 16 | c.g << 8 | c.b; if (known.TryGetValue(k, out var o)) return o; float best = .1f; int at = -1; for (int i = 0; i < n; i++) { float d = Mathf.Abs(f[i].x - c.r / 255f) + Mathf.Abs(f[i].y - c.g / 255f) + Mathf.Abs(f[i].z - c.b / 255f); if (d < best) { best = d; at = i; } } o = at < 0 ? c : (Color32)new Color(t[at].x, t[at].y, t[at].z, 1); return known[k] = o; }; }
    return c => c;
  }
  static FoePose Shot(SpriteRenderer r, Transform root, Func<Color32, Color32> dye) {
    var s = r.sprite; var tex = s.texture; var uv = s.uv; var vs = s.vertices; if (uv.Length == 0) return null; float u0 = uv.Min(q => q.x), u1 = uv.Max(q => q.x), v0 = uv.Min(q => q.y), v1 = uv.Max(q => q.y); int x0 = Mathf.RoundToInt(u0 * tex.width), x1 = Mathf.RoundToInt(u1 * tex.width), y0 = Mathf.RoundToInt(v0 * tex.height), y1 = Mathf.RoundToInt(v1 * tex.height), w = x1 - x0, h = y1 - y0; if (w < 2 || h < 2) return null;
    var rt = RenderTexture.GetTemporary(tex.width, tex.height, 0, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB); var was = RenderTexture.active; Graphics.Blit(tex, rt); RenderTexture.active = rt; var t = new Texture2D(w, h, TextureFormat.RGBA32, false); t.ReadPixels(new Rect(x0, y0, w, h), 0, 0); RenderTexture.active = was; RenderTexture.ReleaseTemporary(rt); var p = t.GetPixels32(); UnityEngine.Object.Destroy(t);
    var m = root.worldToLocalMatrix * r.transform.localToWorldMatrix; Vector2 a = m.MultiplyPoint3x4(new Vector3(vs.Min(q => q.x), vs.Min(q => q.y))), b = m.MultiplyPoint3x4(new Vector3(vs.Max(q => q.x), vs.Max(q => q.y))); bool fl = a.x > b.x != r.flipX;
    int bx0 = w, bx1 = -1, by0 = h, by1 = -1; for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) if (p[(h - 1 - y) * w + (fl ? w - 1 - x : x)].a > 127) { if (x < bx0) bx0 = x; if (x > bx1) bx1 = x; if (y < by0) by0 = y; if (y > by1) by1 = y; } if (bx1 < 0) return null;
    var o = new FoePose { w = bx1 - bx0 + 1, h = by1 - by0 + 1, unit = Mathf.Abs(b.x - a.x) / w }; o.left = Mathf.Min(a.x, b.x) + bx0 * o.unit; o.top = Mathf.Max(a.y, b.y) - by0 * o.unit; o.cx = o.w / 2f; o.foot = o.h; o.px = new Color32[o.w * o.h];
    for (int y = 0; y < o.h; y++) for (int x = 0; x < o.w; x++) { var c = p[(h - 1 - by0 - y) * w + (fl ? w - 1 - bx0 - x : bx0 + x)]; if (c.a > 127) { c = dye(new Color32(c.r, c.g, c.b, 255)); c.a = 255; o.px[y * o.w + x] = c; } }
    return o;
  }
  // ---- the same drawing rules as art/slot.py
  public static void Draw(Color32[] B, Step s, FoePose p, int[] mark, int stamp) {
    const int W = SceneArt.W, H = SceneArt.H; float ox = s.n[0], oy = s.n[1], k = s.n[2] * p.unit / Ours, a = s.n[3] * Mathf.Deg2Rad, cs = Mathf.Cos(a), sn = Mathf.Sin(a), fl = s.pose == "lie" ? 1 : -1, R = Mathf.Sqrt(Mathf.Pow(Mathf.Max(p.cx, p.w - p.cx), 2) + p.h * p.h) * k + 2; int dis = (int)s.n[5];
    int X0 = Mathf.Max(0, (int)(ox - R)), X1 = Mathf.Min(W, (int)(ox + R)), Y0 = Mathf.Max(0, (int)(oy - R)), Y1 = Mathf.Min(H, (int)(oy + R));
    for (int Y = Y0; Y < Y1; Y++) for (int X = X0; X < X1; X++) { float dx = X + .5f - ox, dy = Y + .5f - oy; int sx = Mathf.FloorToInt(p.cx + (dx * cs + dy * sn) / k * fl), sy = Mathf.FloorToInt(p.foot + (-dx * sn + dy * cs) / k); if (sx < 0 || sy < 0 || sx >= p.w || sy >= p.h || (X * 7 + Y * 13) % 17 < dis) continue; var c = p.px[sy * p.w + sx]; if (c.a < 128) continue; if (s.solid != null) c = s.solid.Value; else if (s.mix != null) { c = Color32.Lerp(c, s.mix.Value, s.n[4]); c.a = 255; } B[Y * W + X] = c; mark[Y * W + X] = stamp; }
    if (s.rim == null) return; var e = s.rim.Value; void Edge(int X, int Y) { if (X >= 0 && Y >= 0 && X < W && Y < H && mark[Y * W + X] != stamp) B[Y * W + X] = e; }
    for (int Y = Y0; Y < Y1; Y++) for (int X = X0; X < X1; X++) if (mark[Y * W + X] == stamp) { Edge(X + 1, Y); Edge(X - 1, Y); Edge(X, Y - 1); Edge(X, Y + 1); }
  }
}
/// reads the scene and the opponent's pictures a little per frame while the match gets going
public class LegendWarm : MonoBehaviour {
  public string dir; public PlayerInfo me; SceneArt a; int wait = 30;
  void Start() { try { a = SceneArt.Get(dir); } catch (Exception e) { Off("scene " + dir + ": " + e.Message); } }
  void Off(string why) { LegendRoster.Log(why); enabled = false; }
  void Update() { try { if (!a.Step() || wait-- > 0) return; enabled = false; if (me.enemyScript) FoeArt.Of(me.enemyScript); } catch (Exception e) { Off("scene " + dir + ": " + e.Message); } }
}
/// plays the scene over the whole screen, at the game's 60 ticks a second, never mirrored; then hands back to the game's own finish
public class LegendScene : MonoBehaviour {
  public string dir; public PlayerInfo me; public GameObject verdict; public static int shown, total, faces; public static string foeArt = ""; SceneArt a; FoeArt foe; static Dictionary<int, Color32> worn; SpriteRenderer r; AudioSource src; float t; int at, stamp;
  const int W = SceneArt.W, H = SceneArt.H; Texture2D tex; Sprite pic; readonly Color32[] B = new Color32[W * H], up = new Color32[W * H]; Color32[] keep; readonly int[] mark = new int[W * H];
  void OnEnable() {
    r = GetComponent<SpriteRenderer>(); t = 0; at = 0; faces = 0; foe = null; foeArt = "none"; try { a = SceneArt.Get(dir); while (!a.Step()) { } } catch (Exception e) { LegendRoster.Log("scene " + dir + ": " + e.Message); a = null; } if (a == null || a.shots.Count == 0) { Done(); return; }
    try { foe = FoeArt.Of(me.enemyScript); foeArt = foe.from; } catch (Exception e) { LegendRoster.Log("opponent's pictures: " + e.Message); }
    worn = LegendTweaks.Worn(me); if (!tex) { tex = new Texture2D(W, H, TextureFormat.RGBA32, false) { filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Clamp }; pic = Sprite.Create(tex, new Rect(0, 0, W, H), new Vector2(.5f, .5f), 10, 0, SpriteMeshType.FullRect); pic.name = "LOC_scene"; }
    total = a.shots.Count; shown = 0; Paint(0); r.sprite = pic; Place(); if (a.sound) { if (!src) { src = gameObject.AddComponent<AudioSource>(); src.spatialBlend = 0; src.playOnAwake = false; } src.clip = a.sound; src.volume = PlayerPrefs.GetInt("SFX Vol", 100) / 100f; src.Play(); }
  }
  void OnDestroy() { if (pic) Destroy(pic); if (tex) Destroy(tex); }
  void Update() { if (a == null || at >= a.shots.Count) return; if (Time.timeScale == 0) { if (src && src.isPlaying) src.Pause(); return; } if (src && !src.isPlaying && src.time > 0) src.UnPause(); t += Mathf.Min(Time.unscaledDeltaTime, .05f) * 60; int was = at; while (at < a.shots.Count && t >= a.ticks[at]) { t -= a.ticks[at]; at++; } if (at >= a.shots.Count) { Done(); return; } shown = at; if (at != was) Paint(at); }
  void LateUpdate() => Place();
  void Place() { var c = Camera.main; if (!c || !r.sprite) return; const float far = 17; transform.position = c.transform.position + c.transform.forward * far; transform.rotation = c.transform.rotation; float h = 2 * far * Mathf.Tan(c.fieldOfView * Mathf.Deg2Rad / 2), w = h * c.aspect, k = Mathf.Max(w / r.sprite.bounds.size.x, h / r.sprite.bounds.size.y); var p = transform.parent.lossyScale; transform.localScale = new Vector3(k / p.x, k / p.y, 1); }
  void Done() { if (me.enemyScript) me.enemyScript.hit = -2; LegendFall.Go(me); verdict.SetActive(true); gameObject.SetActive(false); }
  void Paint(int n) {
    Array.Clear(B, 0, B.Length);
    foreach (var s in a.shots[n]) switch (s.kind) {
      case 'i': if (worn == null) Lay(s.pic, B); else Lay(Dyed(s.pic), B); break;
      case 'f': if (foe != null) { FoeArt.Draw(B, s, foe[s.pose, s.fr >= 0 ? s.fr : n / 2], mark, ++stamp); faces++; } break;
      case 'm': { var hi = s.rim.Value; var lo = s.solid.Value; for (int i = 0; i < B.Length; i++) { var c = B[i]; B[i] = (c.r * 3 + c.g * 6 + c.b) / 10f > s.n[0] ? hi : lo; } break; }
      case 'j': Crush(s.n); break;
      case 't': Tear(s); break; }
    for (int y = 0; y < H; y++) Array.Copy(B, y * W, up, (H - 1 - y) * W, W); tex.SetPixels32(up); tex.Apply(false);
  }
  /// a scene picture in the skin its fighter is wearing
  static Pic Dyed(Pic p) { var q = new Pic { w = p.w, h = p.h, x = p.x, y = p.y, px = new Color32[p.px.Length] }; for (int i = 0; i < p.px.Length; i++) { var c = p.px[i]; q.px[i] = c.a > 127 && worn.TryGetValue(c.r << 16 | c.g << 8 | c.b, out var z) ? z : c; } return q; }
  static void Lay(Pic p, Color32[] to) { if (p.w == W && p.h == H && p.px[0].a > 0 && p.px.Length == to.Length) { bool full = p.solid ?? (p.solid = p.px.All(c => c.a > 127)).Value; if (full) { Array.Copy(p.px, to, to.Length); return; } } for (int y = 0; y < p.h; y++) for (int x = 0, i = y * p.w, o = (p.y + y) * W + p.x; x < p.w; x++, i++, o++) if (p.px[i].a > 127) to[o] = p.px[i]; }
  void Crush(float[] q) {      // heavy JPEG saving: whole blocks collapse to a flat tint or a ramp
    int x0 = (int)q[0], y0 = (int)q[1], x1 = (int)q[2], y1 = (int)q[3], b = (int)q[5], z = (int)q[7], st = Mathf.Max(1, b / 4); var R = new System.Random((int)q[6]);
    for (int by = y0 / b * b; by < y1; by += b) for (int bx = x0 / b * b; bx < x1; bx += b) { double g = R.NextDouble(); int nr = R.Next(-z, z + 1), ng = R.Next(-z, z + 1) / 2, nb = R.Next(-z, z + 1), w = R.Next(3), ax = w == 0 ? 1 : 0, ay = w == 1 ? 1 : 0; if (g >= q[4]) continue; int r_ = 0, g_ = 0, b_ = 0, c_ = 0;
        for (int x = bx; x < bx + b; x += st) for (int y = by; y < by + b; y += st) { c_++; if (x < W && y < H) { var c = B[y * W + x]; r_ += c.r; g_ += c.g; b_ += c.b; } }
        for (int y = Mathf.Max(by, y0); y < Mathf.Min(by + b, Mathf.Min(y1, H)); y++) for (int x = Mathf.Max(bx, x0); x < Mathf.Min(bx + b, Mathf.Min(x1, W)); x++) { int d = ((x - bx) * ax + (y - by) * ay) * 14 / b - 7 * (ax + ay); byte V(int v) => (byte)(Mathf.Clamp(v + d, 0, 255) / 8 * 8); B[y * W + x] = new Color32(V(r_ / c_ + nr), V(g_ / c_ + ng), V(b_ / c_ + nb), 255); } }
  }
  void Tear(Step s) {          // the picture so far is cut along the lines and the pieces drift apart over what is behind it
    if (keep == null) keep = new Color32[W * H]; Array.Copy(B, keep, B.Length); Array.Clear(B, 0, B.Length); Lay(s.pic, B); float d = s.n[0] * .35f; var ln = s.rim.Value; int m = (s.n.Length - 1) / 4;
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { float dx = 0, dy = 0; bool on = false; for (int i = 0; i < m; i++) { float ax = s.n[1 + i * 4], ay = s.n[2 + i * 4], ux = s.n[3 + i * 4] - ax, uy = s.n[4 + i * 4] - ay, L = Mathf.Sqrt(ux * ux + uy * uy), v = (ux * (y - ay) - uy * (x - ax)) / L, g = v > 0 ? 1 : -1; dx += -uy / L * g * d; dy += ux / L * g * d; on |= Mathf.Abs(v) < 1.2f; } int X = Mathf.RoundToInt(x + dx), Y = Mathf.RoundToInt(y + dy); if (X >= 0 && Y >= 0 && X < W && Y < H) B[Y * W + X] = on ? ln : keep[y * W + x]; }
  }
}
