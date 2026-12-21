/* Gate runner: local-only. No network, no account, no key.
   State lives in localStorage under a single key; export produces Markdown. */
(function () {
  var KEY = "aisec-gate-v0.1";
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }

  var items = [].slice.call(document.querySelectorAll(".item"));
  var fill = document.querySelector(".bar-fill");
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
    if (fill) fill.style.width = pct + "%";
    if (countEl) countEl.textContent = done + " / " + items.length;

    if (verdictEl) {
      verdictEl.className = "verdict";
      if (done === 0) {
        verdictEl.textContent = "未开始";
        verdictEl.classList.add("pending");
      } else if (failP0 > 0) {
        verdictEl.textContent = "NO-GO · P0 × " + failP0;
        verdictEl.classList.add("nogo");
      } else if (failP1 > 0) {
        verdictEl.textContent = "NO-GO · P1 × " + failP1;
        verdictEl.classList.add("nogo");
      } else if (failP2 > 0) {
        verdictEl.textContent = "GO（有条件）· P2 × " + failP2;
        verdictEl.classList.add("pending");
      } else if (done < items.length) {
        verdictEl.textContent = "进行中 · 无阻断项";
        verdictEl.classList.add("pending");
      } else {
        verdictEl.textContent = "GO";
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
    if (!confirm("清空本次自评的全部状态？")) return;
    state = {}; render();
  });

  var exp = document.querySelector("[data-action='export']");
  if (exp) exp.addEventListener("click", function () {
    var lines = ["# AI Launch Gate — 自评结果", "", "生成时间：" + new Date().toISOString(), "", "| 编号 | 判定 | 级别 | 检查项 | 证据 |", "|---|---|---|---|---|"];
    items.forEach(function (el) {
      var id = el.getAttribute("data-id");
      var v = state[id];
      if (!v) return;
      var name = el.querySelector(".name").textContent.trim();
      var note = (state[id + ":note"] || "").replace(/\|/g, "\\|").replace(/\n/g, " ");
      var label = v === "pass" ? "符合" : v === "fail" ? "不符合" : "不适用";
      lines.push("| " + id + " | " + label + " | " + levelOf(el) + " | " + name + " | " + note + " |");
    });
    var open = items.filter(function (el) { return state[el.getAttribute("data-id")] === "fail" && /P0|P1/.test(levelOf(el)); });
    lines.push("", "## 结论", "");
    lines.push(open.length ? "NO-GO：仍有 " + open.length + " 项 P0/P1 未关闭。" : "无 P0/P1 阻断项；P2 需有负责人与日期。");
    var blob = new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "launch-gate-report.md";
    a.click();
    URL.revokeObjectURL(a.href);
  });

  render();
})();