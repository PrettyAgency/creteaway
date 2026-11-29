/* Preview only: on GitHub Pages there is no Shopify store, so carts and forms explain themselves instead of submitting. */
(function () {
  function note(form, text) {
    var box = form.parentElement.querySelector('.ca-preview-note');
    if (!box) { box = document.createElement('p'); box.className = 'ca-preview-note'; box.setAttribute('role', 'status'); form.insertAdjacentElement('afterend', box); }
    box.textContent = text;
  }
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (form.hasAttribute('data-ca-atc')) {
      e.preventDefault(); e.stopImmediatePropagation();
      note(form, 'Preview: on the live store this adds the item to the cart.');
    } else if (form.hasAttribute('data-ca-contact')) {
      var chips = form.querySelectorAll('[data-ca-chip]');
      if (chips.length && !Array.prototype.some.call(chips, function (c) { return c.checked; })) return;
      e.preventDefault(); e.stopImmediatePropagation();
      note(form, 'Preview: on the live store this form sends the enquiry to the team.');
    }
  }, true);
})();

/* Preview only: open the product page on the size in the link (?variant=), as Shopify does on the live store. */
window.addEventListener('load', function () {
  var m = location.search.match(/[?&]variant=(\d+)/);
  if (!m) return;
  var btn = document.querySelector('[data-ca-pack="' + m[1] + '"]') || document.querySelector('[data-ca-size="' + m[1] + '"]');
  if (btn) btn.click();
});
