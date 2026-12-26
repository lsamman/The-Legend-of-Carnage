using UnityEngine; using System; using System.IO;
public static class RosterProbe {
  [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
  static void Go() {
    try {
      Debug.Log("[Probe] mod code is running, unity " + Application.unityVersion);
      Debug.Log("[Probe] sees game types: " + typeof(PlayerInfo).Assembly.GetName().Name + " / " + typeof(PlayerInfo).GetFields().Length + " PlayerInfo fields");
      foreach (var f in Directory.GetFiles(Environment.GetEnvironmentVariable("PROBE_ART"), "idle_0.png", SearchOption.AllDirectories)) {
        var t = new Texture2D(2, 2, TextureFormat.RGBA32, false); bool ok = ImageConversion.LoadImage(t, File.ReadAllBytes(f)); t.filterMode = FilterMode.Point;
        var s = Sprite.Create(t, new Rect(0, 0, t.width, t.height), new Vector2(.5f, 0), 10);
        Debug.Log("[Probe] " + Path.GetFileName(Path.GetDirectoryName(f)) + " png=" + ok + " " + t.width + "x" + t.height + " units=" + s.bounds.size + " pivot=" + s.pivot);
      }
      var g = new GameObject("clone source"); g.SetActive(false); g.AddComponent<SpriteRenderer>(); g.AddComponent<PlayerInfo>().characterID = "Kanye"; var c = UnityEngine.Object.Instantiate(g); Debug.Log("[Probe] cloned a fighter object: " + c.GetComponent<PlayerInfo>().characterID);
    } catch (Exception e) { Debug.Log("[Probe] FAILED " + e); }
    Debug.Log("[Probe] done"); System.Diagnostics.Process.GetCurrentProcess().Kill();   // stop before any scene or Steam code runs
  }
}
