/* Galleria orizzontale: lo scroll verticale fa scorrere le foto da destra a sinistra.
   La foto al centro dello schermo è a piena grandezza, le altre più piccole, sempre attaccate tra loro. */
(function () {
  var MIN_SCALE = 0.5;   // grandezza delle foto lontane dal centro
  var STEP = 0.9;        // scroll verticale (in altezze schermo) per passare da una foto alla successiva

  function init(section) {
    var imgs = Array.prototype.slice.call(section.querySelectorAll('.hscroll-track img'));
    var n = imgs.length;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || n < 2) {
      section.classList.add('is-static');
      return;
    }

    var vw, vh, top, range, w = [], h = [], ticking = false;

    function ratio(img) {
      if (img.naturalWidth && img.naturalHeight) return img.naturalWidth / img.naturalHeight;
      var aw = +img.getAttribute('width'), ah = +img.getAttribute('height');
      return aw && ah ? aw / ah : 4 / 3;
    }

    function measure() {
      vw = window.innerWidth;
      vh = window.innerHeight;
      var maxW = vw <= 768 ? vw * 0.9 : vw * 0.75;
      var maxH = vh * 0.72;
      imgs.forEach(function (img, i) {
        var r = ratio(img);
        w[i] = Math.min(maxW, maxH * r);
        h[i] = w[i] / r;
        img.style.width = w[i] + 'px';
      });
      range = (n - 1) * STEP * vh;
      section.style.height = (range + vh) + 'px';
      top = section.getBoundingClientRect().top + window.scrollY;
      render();
    }

    function render() {
      ticking = false;
      var p = Math.min(Math.max((window.scrollY - top) / range, 0), 1);
      var u = p * (n - 1);
      var s = imgs.map(function (_, i) {
        var t = Math.min(Math.abs(i - u), 1);
        return 1 - (1 - MIN_SCALE) * t * t * (3 - 2 * t);
      });
      var k = Math.min(Math.floor(u), n - 2);
      var f = u - k;
      var left = [];
      left[k] = vw / 2 - f * (w[k] * s[k] + w[k + 1] * s[k + 1]) / 2 - w[k] * s[k] / 2;
      for (var i = k + 1; i < n; i++) left[i] = left[i - 1] + w[i - 1] * s[i - 1];
      for (var j = k - 1; j >= 0; j--) left[j] = left[j + 1] - w[j] * s[j];
      for (var m = 0; m < n; m++) {
        imgs[m].style.transform = 'translate3d(' + left[m].toFixed(2) + 'px,' +
          (-h[m] / 2).toFixed(2) + 'px,0) scale(' + s[m].toFixed(4) + ')';
      }
    }

    measure();
    section.classList.add('is-ready');
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(render); }
    }, { passive: true });
    window.addEventListener('resize', measure);
    window.addEventListener('load', measure);
    imgs.forEach(function (img) { if (!img.complete) img.addEventListener('load', measure); });
  }

  document.querySelectorAll('.hscroll').forEach(init);
})();
