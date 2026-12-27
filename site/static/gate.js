/* Gate runner: local-only. No network, no account, no key.
   State lives in localStorage under one key per language; export produces Markdown. */
(function () {
  var L = (document.documentElement.lang || "zh").slice(0, 2);
  if (!/^(zh|en|de)$/.test(L)) L = "en";
  var KEY = "aisec-gate-v0.1" + (L === "zh" ? "" : "-" + L);

  var T = {
  de: {
    start: "Nicht begonnen",
    nogo: "NO-GO · ",
    goCond: "GO (bedingt) · P2 × ",
    progress: "Läuft · keine Blocker",
    go: "GO",
    resetConfirm: "Alle Antworten dieser Prüfung löschen?",
    reportTitle: "# AI Launch Gate — Bewertung",
    generated: "Erstellt: ",
    thead: ["| ID | Urteil | Stufe | Kontrolle | Beleg |", "|---|---|---|---|---|"],
    pass: "Erfüllt", fail: "Nicht erfüllt", na: "Nicht zutreffend",
    verdict: "## Urteil",
    nogoLine: function (n) { return "NO-GO: " + n + " P0/P1-Kontrolle(n) noch offen."; },
    okLine: "Kein offenes P0/P1. P2 braucht Eigentümer und Datum."
  },
  en: {
    start: "Not started",
    nogo: "NO-GO · ",
    goCond: "GO (conditional) · P2 × ",
    progress: "In progress · no blockers",
    go: "GO",
    resetConfirm: "Clear every answer in this assessment?",
    reportTitle: "# AI Launch Gate — assessment",
    generated: "Generated: ",
    thead: ["| ID | Verdict | Sev. | Control | Evidence |", "|---|---|---|---|---|"],
    pass: "Pass", fail: "Fail", na: "N/A",
    verdict: "## Verdict",
    nogoLine: function (n) { return "NO-GO: " + n + " P0/P1 control(s) still open."; },
    okLine: "No open P0/P1. P2 items need an owner and a date."
  },
  zh: {
    start: "未开始",
    nogo: "NO-GO · ",
    goCond: "GO（有条件）· P2 × ",
    progress: "进行中 · 无阻断项",
    go: "GO",
    resetConfirm: "清空本次自评的全部状态？",
    reportTitle: "# AI Launch Gate — 自评结果",
    generated: "生成时间：",
    thead: ["| 编号 | 判定 | 级别 | 检查项 | 证据 |", "|---|---|---|---|---|"],
    pass: "符合", fail: "不符合", na: "不适用",
    verdict: "## 结论",
    nogoLine: function (n) { return "NO-GO：仍有 " + n + " 项 P0/P1 未关闭。"; },
    okLine: "无 P0/P1 阻断项；P2 需有负责人与日期。"
  }
  }[L];

  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }

  var items = [].slice.call(document.querySelectorAll(".item"));
  var bar = document.querySelector("progress.bar");
  var verdictEl = document.querySelector(".verdict");
  var countEl = document.querySelector(".count");

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
  }

  function levelOf(el) { return el.getAttribute("data-level"); }

  function render() {
    var done = 0, failP0 = 0, failP1 = 0, failP2 = 0;
    items.forEach(function (el) {
      var id = el.getAttribute("data-id");
      var v = state[id] || "";
      [].slice.call(el.querySelectorAll(".seg button")).forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === v));
      });
      var note = el.querySelector(".note-input");
      if (note) note.value = (state[id + ":note"] || "");
      if (v) done++;
      if (v === "fail") {
        var lv = levelOf(el);
        if (lv === "P0") failP0++;
        else if (lv === "P1") failP1++;
        else if (lv === "P2") failP2++;
      }
    });
    var pct = items.length ? Math.round((done / items.length) * 100) : 0;
    if (bar) bar.value = pct;
    if (countEl) countEl.textContent = done + " / " + items.length;

    if (verdictEl) {
      verdictEl.className = "verdict";
      if (done === 0) {
        verdictEl.textContent = T.start;
        verdictEl.classList.add("pending");
      } else if (failP0 > 0) {
        verdictEl.textContent = T.nogo + "P0 × " + failP0;
        verdictEl.classList.add("nogo");
      } else if (failP1 > 0) {
        verdictEl.textContent = T.nogo + "P1 × " + failP1;
        verdictEl.classList.add("nogo");
      } else if (failP2 > 0) {
        verdictEl.textContent = T.goCond + failP2;
        verdictEl.classList.add("pending");
      } else if (done < items.length) {
        verdictEl.textContent = T.progress;
        verdictEl.classList.add("pending");
      } else {
        verdictEl.textContent = T.go;
        verdictEl.classList.add("go");
      }
    }
    save();
  }

  document.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest(".seg button") : null;
    if (!b) return;
    var el = b.closest(".item");
    var id = el.getAttribute("data-id");
    var v = b.getAttribute("data-v");
    if (state[id] === v) { delete state[id]; } else { state[id] = v; }
    render();
  });

  document.addEventListener("input", function (ev) {
    var t = ev.target;
    if (!t.classList || !t.classList.contains("note-input")) return;
    var el = t.closest(".item");
    state[el.getAttribute("data-id") + ":note"] = t.value;
    save();
  });

  var reset = document.querySelector("[data-action='reset']");
  if (reset) reset.addEventListener("click", function () {
    if (!confirm(T.resetConfirm)) return;
    state = {}; render();
  });

  var exp = document.querySelector("[data-action='export']");
  if (exp) exp.addEventListener("click", function () {
    var lines = [T.reportTitle, "", T.generated + new Date().toISOString(), ""].concat(T.thead);
    items.forEach(function (el) {
      var id = el.getAttribute("data-id");
      var v = state[id];
      if (!v) return;
      var name = el.querySelector(".name").textContent.trim();
      var note = (state[id + ":note"] || "").replace(/\|/g, "\\|").replace(/\n/g, " ");
      var label = v === "pass" ? T.pass : v === "fail" ? T.fail : T.na;
      lines.push("| " + id + " | " + label + " | " + levelOf(el) + " | " + name + " | " + note + " |");
    });
    var open = items.filter(function (el) {
      return state[el.getAttribute("data-id")] === "fail" && /P0|P1/.test(levelOf(el));
    });
    lines.push("", T.verdict, "");
    lines.push(open.length ? T.nogoLine(open.length) : T.okLine);
    var blob = new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "launch-gate-report.md";
    a.click();
    URL.revokeObjectURL(a.href);
  });

  render();
})();
