/* Testo "rolling" nell'header: al passaggio del mouse ogni lettera scorre verso l'alto
   e la copia sottostante (text-shadow) prende il suo posto, con un leggero ritardo a cascata.
   Ricavato dal componente Framer "Modern Navbar": durata 0,4 s, stagger 35%. */
(function () {
  var DURATION = 0.4;
  var STAGGER = 0.35;

  function split(el) {
    if (el.querySelector('.roll')) return;
    var text = el.textContent.trim();
    if (!text) return;
    var chars = Array.from(text);
    var roll = document.createElement('span');
    roll.className = 'roll';
    roll.setAttribute('aria-hidden', 'true');
    chars.forEach(function (ch, i) {
      var s = document.createElement('span');
      s.className = 'roll-c';
      s.textContent = ch === ' ' ? ' ' : ch;
      s.style.transitionDelay = (DURATION / chars.length * i * STAGGER).toFixed(3) + 's';
      roll.appendChild(s);
    });
    if (!el.hasAttribute('aria-label')) el.setAttribute('aria-label', text);
    el.textContent = '';
    el.appendChild(roll);
    el.classList.add('has-roll');
  }

  function init() {
    document.querySelectorAll('nav .nav-links a, nav .nav-contact-btn').forEach(split);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
