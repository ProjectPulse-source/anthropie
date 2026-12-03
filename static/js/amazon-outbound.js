// Comptage des clics sortants vers Amazon via GoatCounter (déjà chargé en prod).
// Événement par format (kindle/broché) et par page d'origine — baseline avant
// Amazon Attribution (sept. 2026). Aucune donnée personnelle, aucun cookie.
(function () {
  'use strict';
  // `auxclick` (03/12/2026) : le clic du milieu ouvre un onglet sans déclencher `click` ; il échappait au compte
  // (audit de la mesure, 06_PROMOTION/TRANSPOSITION_RESSOURCES_2026-12-03/AUDIT_MESURE_PASSAGES_LIVRES.md).
  function compter(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = e.target && e.target.closest && e.target.closest('a[href*="amazon."]');
    if (!a) return;
    if (!window.goatcounter || typeof window.goatcounter.count !== 'function') return;
    // ASIN Kindle = B0…, broché = ISBN-10 numérique
    var format = /\/dp\/B0/.test(a.href) ? 'kindle' : 'broche';
    window.goatcounter.count({
      path: 'ext-amazon-' + format + '-' + location.pathname,
      title: a.href,
      event: true
    });
  }
  document.addEventListener('click', compter);
  document.addEventListener('auxclick', compter);
})();
