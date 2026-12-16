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
    var retour = document.querySelector('.ressource-retour');  // « Toutes les ressources » : après la lecture, pas avant Verlaine (16/12)
    if (cits.length < 2 || bts.length !== cits.length - 1) return;
    cits.slice(1).forEach(function (c) { c.hidden = true; });
    if (apres) apres.hidden = true;
    if (retour) retour.hidden = true;
    if (ligne) ligne.hidden = false;
    bts[0].hidden = false;
    if (tout) tout.hidden = false;
    function montrer(n) {  // découvre les citations jusqu'à la n-ième (0 = la première)
      for (var j = 1; j <= n; j++) { cits[j].hidden = false; bts[j - 1].hidden = true; }
      if (n >= 1) { if (tout) tout.hidden = true; if (ligne) ligne.hidden = true; }
      if (bts[n]) bts[n].hidden = false;
      else { if (apres) apres.hidden = false; if (retour) retour.hidden = false; }
    }
    function aller(c) { c.setAttribute('tabindex', '-1'); c.focus(); }
    function defiler(el) {  // sous l'en-tête collant, après chargement complet
      var go = function () {
        var marge = parseFloat(getComputedStyle(el).scrollMarginTop) || 96;
        window.scrollTo(0, el.getBoundingClientRect().top + window.pageYOffset - marge);
      };
      if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
    }
    // Arrivée par une ancre masquée (citation suivante, lecture, sources, volet), à l'ouverture ou après (hashchange) :
    // découvrir ce qu'il faut, puis y aller (vérification du 16/12 : #lecture et #sources restaient masqués).
    function cibler() {
      var id = location.hash ? decodeURIComponent(location.hash.slice(1)) : '';
      var el = id && document.getElementById(id);
      if (!el) return;
      var k = cits.indexOf(el);
      if (k > 0) montrer(k);
      else if (apres && apres.contains(el)) montrer(cits.length - 1);
      else return;
      defiler(el);
    }
    cibler();
    window.addEventListener('hashchange', cibler);
    bts.forEach(function (b, i) {
      b.addEventListener('click', function () { montrer(i + 1); aller(cits[i + 1]); });
    });
    if (tout) tout.addEventListener('click', function () { montrer(cits.length - 1); aller(cits[1]); });
  });
})();
