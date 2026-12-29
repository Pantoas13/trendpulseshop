/* Cuenta sin cookies los clics en «Comprar en Hotmart» (GoatCounter) */
document.addEventListener('click', function (e) {
  var a = e.target && e.target.closest ? e.target.closest('a[href*="hotmart.com"]') : null;
  if (!a || !window.goatcounter || !window.goatcounter.count) return;
  var m = /hotmart\.com\/([A-Z0-9]+)/.exec(a.href);
  try { window.goatcounter.count({ path: 'hotmart/' + (m ? m[1] : 'otro') + '/' + (a.dataset.compra || 'enlace'), title: 'Clic a Hotmart', event: true }); } catch (err) {}
});
