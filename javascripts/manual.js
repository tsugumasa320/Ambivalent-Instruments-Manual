// 本文の記号・表の行と、パネル図の記号を連動して光らせる
(function () {
  function set(k, on) {
    document.querySelectorAll('[data-k="' + k + '"]').forEach(function (e) {
      e.classList.toggle("on", on);
      var tr = e.closest("tr"); if (tr) tr.classList.toggle("on", on);
    });
  }
  function key(e) {
    if (!(e.target instanceof Element)) return null;
    var m = e.target.closest("[data-k]"); if (m) return m.dataset.k;
    var tr = e.target.closest(".md-typeset tr"); m = tr && tr.querySelector("[data-k]");
    return m ? m.dataset.k : null;
  }
  var cur = null;
  document.addEventListener("pointerover", function (e) {
    var k = key(e); if (k === cur) return;
    if (cur) set(cur, false); cur = k; if (k) set(k, true);
  });
})();

// 図が画面からはみ出すときだけ「横に続きます」を出す
function scrollHints() {
  const ja = document.documentElement.lang === "ja";
  document.querySelectorAll(".figw, figure.patch").forEach(el => {
    let h = el.previousElementSibling;
    if (!h || !h.classList.contains("scrollhint")) {
      h = Object.assign(document.createElement("p"), { className: "scrollhint", textContent: ja ? "横に動かせます →" : "Scroll sideways →" });
      el.before(h);
    }
    h.classList.toggle("more", el.scrollWidth > el.clientWidth + 4);
  });
}
addEventListener("load", scrollHints);
addEventListener("resize", scrollHints);
