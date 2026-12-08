/* Scroll fluido con inerzia (Lenis). Disattivato se l'utente preferisce meno animazioni. */
// Abilita l'animazione del bottone tema solo dopo il caricamento
window.addEventListener('load', function () {
  setTimeout(function () { document.documentElement.classList.add('tt-ready'); }, 100);
});

(function () {
  if (!window.Lenis || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var style = document.createElement('style');
  style.textContent =
    'html.lenis, html.lenis body { height: auto; }' +
    '.lenis.lenis-smooth { scroll-behavior: auto !important; }' +
    '.lenis.lenis-smooth [data-lenis-prevent] { overscroll-behavior: contain; }' +
    '.lenis.lenis-stopped { overflow: clip; }' +
    '.lenis.lenis-smooth iframe { pointer-events: none; }';
  document.head.appendChild(style);

  var lenis = new Lenis({
    lerp: 0.1,
    wheelMultiplier: 1,
    autoRaf: true,
    anchors: { offset: -80 }
  });
  window.lenis = lenis;

  // Blocca lo scroll quando il menu mobile è aperto
  new MutationObserver(function () {
    if (document.body.classList.contains('menu-open')) lenis.stop();
    else lenis.start();
  }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
})();
