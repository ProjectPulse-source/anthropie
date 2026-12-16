/* suite-citations.js — rubrique « D'une citation à l'autre » (16/12/2026), shortcode suite-citations.
   Sans ce script, les citations et la lecture se lisent dans l'ordre, boutons masqués. Avec lui : la première citation
   seule, puis un bouton par citation suivante ; la lecture (data-suite-apres) paraît avec la dernière. Le focus passe
   à la citation découverte (clavier, lecteurs d'écran). */
(function () {
  document.querySelectorAll('[data-suite]').forEach(function (suite) {
    var cits = Array.prototype.slice.call(suite.querySelectorAll('.suite-citation'));
    var bts = Array.prototype.slice.call(suite.querySelectorAll('[data-suite-bouton]'));
    var apres = document.querySelector('[data-suite-apres]');
    if (cits.length < 2 || bts.length !== cits.length - 1) return;
    cits.slice(1).forEach(function (c) { c.hidden = true; });
    if (apres) apres.hidden = true;
    bts[0].hidden = false;
    function montrer(n) {  // découvre les citations jusqu'à la n-ième (0 = la première)
      for (var j = 1; j <= n; j++) { cits[j].hidden = false; bts[j - 1].hidden = true; }
      if (bts[n]) bts[n].hidden = false;
      else if (apres) apres.hidden = false;
    }
    var cible = location.hash ? cits.map(function (c) { return '#' + c.id; }).indexOf(location.hash) : -1;
    if (cible > 0) {  // arrivée par l'ancre d'une citation masquée : la découvrir, puis y aller sous l'en-tête collant
      montrer(cible);
      var aller = function () {
        var marge = parseFloat(getComputedStyle(cits[cible]).scrollMarginTop) || 96;
        window.scrollTo(0, cits[cible].getBoundingClientRect().top + window.pageYOffset - marge);
      };
      if (document.readyState === 'complete') aller(); else window.addEventListener('load', aller);
    }
    bts.forEach(function (b, i) {
      b.addEventListener('click', function () {
        var c = cits[i + 1];
        montrer(i + 1);
        c.setAttribute('tabindex', '-1');
        c.focus();
      });
    });
  });
})();
