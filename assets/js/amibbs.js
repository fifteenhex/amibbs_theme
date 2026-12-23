/* amibbs_theme: menu hotkeys, the online timer and logging off. */
(function () {
  "use strict";

  var timer = document.getElementById("bbs-timer");
  if (timer) {
    var start = Date.now();
    var tick = function () {
      var s = Math.floor((Date.now() - start) / 1000);
      var m = Math.floor(s / 60);
      s %= 60;
      timer.textContent = (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
    };
    tick();
    setInterval(tick, 1000);
  }

  var nocarrier = document.getElementById("nocarrier");

  function goodbye() {
    if (!nocarrier) return false;
    nocarrier.hidden = false;
    return true;
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-goodbye]");
    if (a && goodbye()) e.preventDefault();
  });

  document.addEventListener("keydown", function (e) {
    if (nocarrier && !nocarrier.hidden) {
      nocarrier.hidden = true;
      e.preventDefault();
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey || e.key.length !== 1) return;
    var t = e.target;
    if (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
    var k = e.key.toLowerCase();
    var a = document.querySelector('.bbs-menu a[data-key="' + (/^[a-z0-9]$/.test(k) ? k : "") + '"]');
    if (!a) return;
    e.preventDefault();
    if (a.hasAttribute("data-goodbye")) goodbye();
    else window.location.href = a.href;
  });
})();
