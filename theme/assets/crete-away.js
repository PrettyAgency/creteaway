/* Crete-Away+ theme behaviour. Progressive enhancement: forms and links work without JavaScript. */
(function () {
  'use strict';

  var root = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || '/';

  /* Quantity steppers */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-ca-qty-step]');
    if (!btn) return;
    var input = btn.closest('.ca-qty').querySelector('input');
    var step = parseInt(btn.getAttribute('data-ca-qty-step'), 10) || 0;
    var min = parseInt(input.min, 10) || 1;
    input.value = Math.max(min, (parseInt(input.value, 10) || min) + step);
    input.dispatchEvent(new Event('change', { bubbles: true }));
  });

  /* Cart count in the header */
  function setCartCount(count) {
    document.querySelectorAll('[data-ca-cart-count]').forEach(function (el) {
      el.textContent = count;
      el.hidden = count < 1;
    });
    document.querySelectorAll('[data-ca-cart-link]').forEach(function (el) {
      el.setAttribute('aria-label', 'Cart, ' + count + (count === 1 ? ' item' : ' items'));
    });
  }

  /* AJAX add to cart, falling back to a normal form post */
  document.addEventListener('submit', function (e) {
    var form = e.target.closest('form[data-ca-atc]');
    if (!form || !window.fetch) return;
    e.preventDefault();
    var button = form.querySelector('[type="submit"]');
    var msg = form.parentElement.querySelector('[data-ca-cart-msg]');
    var label = button.textContent;
    button.disabled = true;
    button.textContent = 'Adding...';

    fetch(root + 'cart/add.js', { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) })
      .then(function (res) { return res.json().then(function (data) { return { ok: res.ok, data: data }; }); })
      .then(function (r) {
        if (!r.ok) throw new Error(r.data.description || r.data.message || 'Could not add to cart.');
        return fetch(root + 'cart.js', { headers: { Accept: 'application/json' } }).then(function (res) { return res.json(); });
      })
      .then(function (cart) {
        setCartCount(cart.item_count);
        if (msg) msg.innerHTML = 'Added to cart. <a href="' + root + 'cart">View cart</a>';
      })
      .catch(function (err) { if (msg) msg.textContent = err.message; })
      .finally(function () { button.disabled = false; button.textContent = label; });
  });

  /* Before / after slider */
  document.querySelectorAll('[data-ca-ba-range]').forEach(function (range) {
    var frame = range.closest('div').parentElement.querySelector('[data-ca-ba]') || document.querySelector('[data-ca-ba]');
    if (!frame) return;
    var update = function () { frame.style.setProperty('--pos', range.value + '%'); };
    range.addEventListener('input', update);
    update();
  });

  /* Mobile menu: close on link click and on Escape */
  document.querySelectorAll('[data-ca-menu]').forEach(function (menu) {
    menu.addEventListener('click', function (e) { if (e.target.closest('nav a')) menu.removeAttribute('open'); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.hasAttribute('open')) {
        menu.removeAttribute('open');
        menu.querySelector('summary').focus();
      }
    });
  });

  /* Demo form: at least one piece of equipment must be chosen */
  document.querySelectorAll('form[data-ca-contact]').forEach(function (form) {
    var chips = form.querySelectorAll('[data-ca-chip]');
    if (!chips.length) return;
    var note = form.querySelector('[data-ca-chip-msg]');
    form.addEventListener('submit', function (e) {
      var any = Array.prototype.some.call(chips, function (c) { return c.checked; });
      if (note) note.hidden = any;
      if (!any) { e.preventDefault(); chips[0].focus(); }
    });
  });

  /* Why Crete-Away+: acid cost calculator (uses only the visitor's own figures) */
  document.querySelectorAll('[data-ca-calc-total]').forEach(function (out) {
    var scope = out.closest('section') || document;
    var get = function (k) {
      var el = scope.querySelector('[data-ca-calc="' + k + '"]');
      return Math.max(0, Number(el && el.value) || 0);
    };
    var run = function () {
      var years = get('years');
      var total = get('trucks') * ((years > 0 ? get('repaint') / years : 0) + get('repairs') + get('days') * get('daily'));
      out.textContent = '$' + Math.round(total).toLocaleString('en-AU');
    };
    scope.querySelectorAll('[data-ca-calc]').forEach(function (el) { el.addEventListener('input', run); });
    run();
  });

  /* Product page: size switcher and gallery */
  document.querySelectorAll('[data-ca-pdp]').forEach(function (pdp) {
    var dataEl = document.querySelector('[data-ca-pdp-data]');
    if (!dataEl) return;
    var variants = JSON.parse(dataEl.textContent).variants;
    var main = pdp.querySelector('[data-ca-main]');
    var packThumb = pdp.querySelector('[data-ca-thumb-pack]');
    var q = function (sel) { return pdp.querySelector(sel); };
    var setPressed = function (list, el) { list.forEach(function (b) { b.setAttribute('aria-pressed', b === el ? 'true' : 'false'); }); };
    var thumbs = pdp.querySelectorAll('[data-ca-thumb]');
    var sizes = pdp.querySelectorAll('[data-ca-size]');

    var packs = pdp.querySelectorAll('[data-ca-pack]');
    var packBox = q('[data-ca-packs]');
    var byId = function (id) { return variants.filter(function (x) { return String(x.id) === String(id); })[0]; };

    var select = function (v) {
      if (!v) return;
      var pallet = /pallet/i.test(v.pack || '');
      var bulk = v.size === '200 L' || v.size === '1,000 L' || pallet;
      sizes.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-ca-size-name') === v.size ? 'true' : 'false'); });
      var sameSize = 0;
      packs.forEach(function (b) {
        var match = b.getAttribute('data-ca-pack-size') === v.size;
        b.hidden = !match;
        if (match) sameSize++;
        b.setAttribute('aria-pressed', b.getAttribute('data-ca-pack') === String(v.id) ? 'true' : 'false');
      });
      if (packBox) packBox.hidden = sameSize < 2;
      if (q('[data-ca-pack-label]')) q('[data-ca-pack-label]').textContent = v.pack || '';
      q('[data-ca-variant-id]').value = v.id;
      q('[data-ca-price]').textContent = v.price;
      q('[data-ca-price-note]').textContent = bulk ? 'inc. GST + freight' : 'inc. GST';
      var unit = q('[data-ca-unit]');
      if (unit) { unit.textContent = v.unit || ''; unit.hidden = !v.unit; }
      if (q('[data-ca-size-label]')) q('[data-ca-size-label]').textContent = v.size;
      if (q('[data-ca-size-use]')) q('[data-ca-size-use]').textContent = v.use;
      q('[data-ca-ship]').textContent = bulk ? 'Freight calculated at checkout' : 'Ships Australia-wide';
      q('[data-ca-quote]').hidden = !bulk;
      q('[data-ca-badge]').hidden = !(v.size === '20 L' && !pallet);
      var atc = q('[data-ca-atc-button]');
      atc.disabled = !v.available;
      atc.textContent = v.available ? 'Add to Cart' : 'Sold Out';
      if (v.img) {
        main.src = v.img;
        main.alt = main.alt.replace(/\S+ L$|[\d,]+ L$/, v.size);
        if (packThumb) { packThumb.setAttribute('data-ca-thumb', v.img); packThumb.querySelector('img').src = v.img; setPressed(thumbs, packThumb); }
      }
      try { history.replaceState({}, '', v.url); } catch (err) {}
    };

    sizes.forEach(function (btn) {
      btn.addEventListener('click', function () { select(byId(btn.getAttribute('data-ca-size'))); });
    });
    packs.forEach(function (btn) {
      btn.addEventListener('click', function () { select(byId(btn.getAttribute('data-ca-pack'))); });
    });

    thumbs.forEach(function (t) {
      t.addEventListener('click', function () {
        main.src = t.getAttribute('data-ca-thumb');
        setPressed(thumbs, t);
      });
    });
  });

  /* Leave room for the mobile buy bar */
  if (document.querySelector('.ca-mbar-wrap')) document.body.classList.add('ca-has-mbar');
})();
