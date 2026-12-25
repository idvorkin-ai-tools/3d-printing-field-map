// Two drawings you can work. Without JS they are plain pictures.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function mover(ms, draw) {            // move from where it is to `to`, 0..1
    var at = 0, raf = 0;
    return function (to, done) {
      cancelAnimationFrame(raf);
      var from = at, t0 = performance.now(), dur = still ? 0 : ms * Math.abs(to - from);
      (function step(now) {
        var k = dur ? Math.min(1, Math.max(0, now - t0) / dur) : 1;
        at = from + (to - from) * k;
        draw(at);
        if (k < 1) raf = requestAnimationFrame(step); else if (done) done();
      })(t0);
    };
  }

  // The spring: a strip of fixed length between the wall (36,125) and the slider (180, 125 -+ 49).
  var snap = $('m-snap');
  if (snap) {
    var L = 163, down = false;
    var bow = function (k) {
      var u = -49 + 98 * k, y = 125 + u, dx = 144, c = Math.hypot(dx, u), lo = 0.001, hi = 1.6;
      for (var i = 0; i < 40; i++) { var m = (lo + hi) / 2; if (Math.sin(m) / m > c / L) lo = m; else hi = m; }
      var r = L / 2 / lo;
      $('m-bow').setAttribute('d', 'M36 125 A' + r + ' ' + r + ' 0 0 0 180 ' + y);
      $('m-ball').setAttribute('cy', y);
      $('m-slide').setAttribute('transform', 'translate(0 ' + (u + 49) + ')');
    };
    var goBow = mover(900, function (k) { bow(k < 0.5 ? 2 * k * k : 1 - 2 * (1 - k) * (1 - k)); });
    bow(0);
    snap.hidden = false;
    snap.addEventListener('click', function () { down = !down; goBow(down ? 1 : 0); });
  }

  // The pen: the bars move 20 units, the gear's working radius is 20.
  var press = $('m-press');
  if (press) {
    var held = false, placed = false, T = 26;
    var pen = function (k) {
      var d = T * k;
      $('m-down').setAttribute('transform', 'translate(0 ' + d + ')');
      $('m-top').setAttribute('transform', 'translate(0 ' + d * 0.7 + ')');
      $('m-up').setAttribute('transform', 'translate(0 ' + -d + ')');
      $('m-gear').setAttribute('transform', 'rotate(' + d / 20 * 180 / Math.PI + ')');
      if (!placed) $('m-new').setAttribute('transform', 'translate(0 ' + d * 37 / T + ')');
      if (k === 1) placed = true;
    };
    var goPen = mover(650, pen);
    var on = function () { if (held) return; held = true; if (placed) placed = false; goPen(1); };
    var off = function () { if (!held) return; held = false; goPen(0); };
    press.hidden = false;
    press.addEventListener('pointerdown', function (e) { press.setPointerCapture(e.pointerId); on(); });
    ['pointerup', 'pointercancel', 'blur'].forEach(function (n) { press.addEventListener(n, off); });
    press.addEventListener('contextmenu', function (e) { e.preventDefault(); });
    press.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); on(); } });
    press.addEventListener('keyup', function (e) { if (e.key === ' ' || e.key === 'Enter') off(); });
  }
})();
