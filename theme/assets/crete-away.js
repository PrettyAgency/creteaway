/* Crete-Away+ theme behaviour. Progressive enhancement: every form still works without JavaScript. */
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
    var next = Math.max(min, (parseInt(input.value, 10) || min) + step);
    input.value = next;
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

    fetch(root + 'cart/add.js', {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: new FormData(form)
    })
      .then(function (res) { return res.json().then(function (data) { return { ok: res.ok, data: data }; }); })
      .then(function (r) {
        if (!r.ok) throw new Error(r.data.description || r.data.message || 'Could not add to cart.');
        return fetch(root + 'cart.js', { headers: { 'Accept': 'application/json' } }).then(function (res) { return res.json(); });
      })
      .then(function (cart) {
        setCartCount(cart.item_count);
        if (msg) {
          msg.classList.remove('ca-cart-msg--error');
          msg.innerHTML = 'Added to cart. <a href="' + root + 'cart">View cart</a>';
        }
        document.dispatchEvent(new CustomEvent('ca:cart-updated', { detail: cart }));
      })
      .catch(function (err) {
        if (msg) {
          msg.classList.add('ca-cart-msg--error');
          msg.textContent = err.message;
        }
      })
      .finally(function () {
        button.disabled = false;
        button.textContent = label;
      });
  });

  /* Before / after slider */
  document.querySelectorAll('[data-ca-ba]').forEach(function (wrap) {
    var frame = wrap.querySelector('.ca-ba__frame');
    var range = wrap.querySelector('input[type="range"]');
    if (!frame || !range) return;
    var update = function () { frame.style.setProperty('--pos', range.value + '%'); };
    range.addEventListener('input', update);
    update();
  });

  /* Mobile menu: close on link click and on Escape */
  document.querySelectorAll('[data-ca-menu]').forEach(function (menu) {
    menu.addEventListener('click', function (e) {
      if (e.target.closest('.ca-menu__panel a')) menu.removeAttribute('open');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.hasAttribute('open')) {
        menu.removeAttribute('open');
        menu.querySelector('summary').focus();
      }
    });
  });

  /* Buttons such as "Enquire About Trade & Bulk Supply" preselect the matching enquiry type on the form */
  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-ca-enquiry]');
    if (!link) return;
    var wanted = link.getAttribute('data-ca-enquiry');
    document.querySelectorAll('[data-ca-enquiry-select]').forEach(function (select) {
      for (var i = 0; i < select.options.length; i++) {
        if (select.options[i].text === wanted) select.selectedIndex = i;
      }
    });
  });

  /* Leave room for the mobile sticky bar */
  if (document.querySelector('.ca-mbar')) document.body.classList.add('ca-has-mbar');
})();
