/* Homepage logo intro: decide before first paint whether it plays.
   Plays on a fresh open of the homepage (typed, bookmarked, a link from another
   site, a new or reopened tab). Skipped on a reload, when arriving from another page
   of this site, and with reduced motion. /assets/intro.js does the rest; if it never
   runs, the page shows itself after 9 seconds. Loaded as a blocking script in <head>
   because the site's Content-Security-Policy does not allow inline scripts. */
(function () {
  try {
    var P = performance;
    var nav = P.getEntriesByType && P.getEntriesByType('navigation')[0];
    var type = nav ? nav.type : (P.navigation && P.navigation.type === 1 ? 'reload' : 'navigate');
    var ref = document.referrer;
    var fromThisSite = !!ref && ref.indexOf(location.origin + '/') === 0;
    if (location.pathname === '/' && type !== 'reload' && !fromThisSite &&
        !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      document.documentElement.classList.add('intro-pending');
      window.__introFailsafe = setTimeout(function () {
        document.documentElement.classList.remove('intro-pending');
      }, 9000);
    }
  } catch (e) {}
})();
