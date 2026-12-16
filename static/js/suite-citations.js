/* suite-citations.js — rubrique « D'une citation à l'autre » (16/12/2026), shortcode suite-citations.
   Sans ce script, les citations, la lecture et le bloc du livre se lisent dans l'ordre, boutons masqués. Avec lui : la
   première citation seule, « Lire la citation suivante » et « Tout afficher » ; la lecture et le bloc du livre
   (data-suite-apres) paraissent avec la dernière citation, jamais avant (vérification du 16/12 : le bloc du livre
   annonçait la suite avant Verlaine). Le focus passe à la citation découverte (clavier, lecteurs d'écran). */
(function () {
  document.querySelectorAll('[data-suite]').forEach(function (suite) {
    var cits = Array.prototype.slice.call(suite.querySelectorAll('.suite-citation'));
    var bts = Array.prototype.slice.call(suite.querySelectorAll('[data-suite-bouton]'));
    var ligne = suite.querySelector('[data-suite-ligne]');
    var tout = suite.querySelector('[data-suite-tout]');
    var apres = document.querySelector('[data-suite-apres]');
    if (cits.length < 2 || bts.length !== cits.length - 1) return;
    cits.slice(1).forEach(function (c) { c.hidden = true; });
    if (apres) apres.hidden = true;
    if (ligne) ligne.hidden = false;
    bts[0].hidden = false;
    if (tout) tout.hidden = false;
    function montrer(n) {  // découvre les citations jusqu'à la n-ième (0 = la première)
      for (var j = 1; j <= n; j++) { cits[j].hidden = false; bts[j - 1].hidden = true; }
      if (n >= 1) { if (tout) tout.hidden = true; if (ligne) ligne.hidden = true; }
      if (bts[n]) bts[n].hidden = false;
      else if (apres) apres.hidden = false;
    }
    function aller(c) { c.setAttribute('tabindex', '-1'); c.focus(); }
    var cible = location.hash ? cits.map(function (c) { return '#' + c.id; }).indexOf(location.hash) : -1;
    if (cible > 0) {  // arrivée par l'ancre d'une citation masquée : la découvrir, puis y aller sous l'en-tête collant
      montrer(cible);
      var defiler = function () {
        var marge = parseFloat(getComputedStyle(cits[cible]).scrollMarginTop) || 96;
        window.scrollTo(0, cits[cible].getBoundingClientRect().top + window.pageYOffset - marge);
      };
      if (document.readyState === 'complete') defiler(); else window.addEventListener('load', defiler);
    }
    bts.forEach(function (b, i) {
      b.addEventListener('click', function () { montrer(i + 1); aller(cits[i + 1]); });
    });
    if (tout) tout.addEventListener('click', function () { montrer(cits.length - 1); aller(cits[1]); });
  });
})();
