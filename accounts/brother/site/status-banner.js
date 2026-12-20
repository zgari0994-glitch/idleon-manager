// Loud failure banner (queue 91, T228, A: Zack T226 "124 and 5", layer 2).
// Reads status straight from the public repo (not from this deploy), so it still shows when a pull failed before publishing.
// Red when: the last pull failed, a due optimizer wrote nothing, or the daily optimizer run never landed for today's save.
// Also red when the pull's data check (snapshots/<save>/check.json) has fails: a mapped system missing from the save (T251 sweep).
// Daily optimizers run on the first pull of each ET day only (PLAN 5.7), so later pulls reading older results is normal: no banner.
(function () {
  var RAW = "https://raw.githubusercontent.com/zgari0994-glitch/idleon-manager/main/";
  // queue 100 (T256): results/ + snapshots/ are read from the data branch
  var GRACE_MIN = 75; // runner chain ~25-40 min, job limit 60; past this a missing daily run is a failure
  function get(p, json) {
    return fetch((/^(results|snapshots)\//.test(p) ? RAW.replace("/main/", "/data/") : RAW) + p + "?t=" + Date.now(), { cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error(p + " " + r.status); return json ? r.json() : r.text(); });
  }
  function etDay(iso) {
    return new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" }).format(new Date(iso));
  }
  function stampIso(s) { // snapshot name 20261219T1718 (UTC) -> ISO
    var m = /^(\d{4})(\d\d)(\d\d)T(\d\d)(\d\d)/.exec((s || "").trim());
    return m ? m[1] + "-" + m[2] + "-" + m[3] + "T" + m[4] + ":" + m[5] + ":00Z" : null;
  }
  function show(lines) {
    if (!lines.length) return;
    var d = document.createElement("div");
    d.id = "status-banner";
    d.setAttribute("style", "position:sticky;top:0;z-index:9999;background:#b00020;color:#fff;padding:10px 14px;" +
      "font:600 15px/1.35 system-ui,sans-serif;box-shadow:0 2px 6px rgba(0,0,0,.3)");
    d.innerHTML = lines.map(function (l) { return "<div>" + l + "</div>"; }).join("");
    document.body.insertBefore(d, document.body.firstChild);
  }
  function run() {
    var out = [];
    Promise.allSettled([get("state/pull-status.json", true), get("results/corgan/run-status.json", true), get("snapshots/LATEST", false)])
      .then(function (r) {
        var pull = r[0].value, rs = r[1].value, latest = r[2].value;
        if (!pull) out.push("Pull status missing: can't confirm the last pull worked.");
        else if (!pull.ok) out.push("Last pull FAILED (" + (pull.step || "see Actions") + "). Cards may be from an older save. Run " + pull.run_id + ".");
        if (!rs) out.push("Optimizer run status missing: can't confirm the daily run.");
        else if (rs.failed && rs.failed.length) out.push("Optimizer run on save " + rs.snapshot + " missing: " + rs.failed.join(", ") + ".");
        var li = stampIso(latest);
        if (rs && li && rs.save_utc && etDay(rs.save_utc) < etDay(li)) {
          var pulledAt = pull && pull.utc ? new Date(pull.utc) : new Date(li);
          if ((Date.now() - pulledAt) / 60000 > GRACE_MIN)
            out.push("Today's optimizer run never landed: results are from save " + rs.snapshot + ", latest save is " + latest.trim() + ".");
        }
        if (!latest) { show(out); return; }
        get("snapshots/" + latest.trim() + "/check.json", true).then(function (c) {
          if (c.fails && c.fails.length)
            out.push("Data check on save " + latest.trim() + ": " + c.fails.length + " missing (" +
              c.fails.slice(0, 3).map(function (f) { return f.split(":")[0]; }).join(", ") + "). Cards may skip those systems.");
        }).catch(function () { out.push("Data check missing for save " + latest.trim() + "."); })
          .then(function () { show(out); });
      });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
