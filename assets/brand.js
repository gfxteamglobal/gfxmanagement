/* GFX Trading: shared brand assets (logo, About photo, broker logo).
   Used by index.html and every legal page. Files live in the Images folder.

   If your file names differ from the ones searched below, set the exact path here
   (relative to the site root), e.g.  logo: "Images/Logo/gfx-logo.png"            */
(function () {
  var SET = {
    logo: "",    /* e.g. "Images/Logo/gfx-logo.png"   (empty = auto-detect) */
    photo: "",   /* e.g. "Images/Kaveeja/portrait.jpg" */
    broker: ""   /* e.g. "Images/JustMarkets.webp"     */
  };

  var root = document.documentElement.getAttribute("data-root") || "";
  var IMG = ["png", "webp", "svg", "jpg", "jpeg", "PNG", "JPG", "WEBP"];
  var PIC = ["jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG", "WEBP"];

  function probe(u) {
    return new Promise(function (r) {
      var i = new Image();
      i.onload = function () { r(true); };
      i.onerror = function () { r(false); };
      i.src = u;
    });
  }
  /* first existing file, in the order the candidates are listed */
  function find(explicit, names, exts) {
    if (explicit) return Promise.resolve(root + explicit);
    var urls = [];
    names.forEach(function (n) { exts.forEach(function (x) { urls.push(root + n + "." + x); }); });
    return Promise.all(urls.map(function (u) { return probe(u).then(function (ok) { return ok ? u : null; }); }))
      .then(function (l) { return l.filter(Boolean)[0] || null; });
  }

  /* ---- animated logo ---------------------------------------------------
     Layered artwork (g, f, xa, xb, xs, all .webp inside Images/Logo/) gets the
     original letter-by-letter animation. A single logo image gets the same
     entrance and shine as one piece. */
  var logos = (async function () {
    var els = document.querySelectorAll(".logo");
    if (!els.length) return;
    var dir = root + "Images/Logo/", K = ["g", "f", "xa", "xb", "xs"], layered = false, html;
    if (!SET.logo) {
      var hits = await Promise.all(K.concat("all").map(function (k) { return probe(dir + k + ".webp"); }));
      layered = hits.every(Boolean);
    }
    if (layered) {
      html = '<span class="gfx" style="--m:url(\'' + dir + 'all.webp\')">' +
        K.map(function (k) { return '<img class="' + k + '" src="' + dir + k + '.webp" alt="" draggable="false">'; }).join("") + "</span>";
    } else {
      var src = await find(SET.logo, ["Images/Logo", "Images/Logo/Logo", "Images/Logo/logo", "Images/logo"], IMG);
      html = src
        ? '<span class="gfx single" style="--m:url(\'' + src + '\')"><img src="' + src + '" alt="" draggable="false"></span>'
        : '<span class="gfx-text">GFX <b>Trading</b></span>';
    }
    els.forEach(function (a) { a.innerHTML = html; });
  })();

  /* ---- About photo ---- */
  var photo = (async function () {
    var img = document.getElementById("aboutPhoto");
    if (!img) return;
    var src = await find(SET.photo, ["Images/Kaveeja", "Images/Kaveeja/Kaveeja", "Images/Kaveeja/kaveeja", "Images/kaveeja"], PIC);
    if (src) img.src = src;
  })();

  /* ---- broker logo (falls back to a text wordmark if no file is found) ---- */
  var broker = (async function () {
    var img = document.getElementById("brokerLogo");
    if (!img) return;
    var src = await find(SET.broker, ["Images/JustMarkets", "Images/justmarkets", "Images/Broker", "Images/broker"], IMG);
    if (src) { img.src = src; img.hidden = false; }
  })();

  window.GFX = { logos: logos, photo: photo, broker: broker, probe: probe };
})();
