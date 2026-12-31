(function () {
  // Finestra propria dei quattro blocchi: quella di «Perché Dmood Intelligence?» si apre deformando il riquadro.
  var B = __DATI__, FINE = __FINE__, H = document.documentElement;
  var mo, pn, bd, c, card, raf, chiude, chiusa = 0, fermo = matchMedia('(prefers-reduced-motion:reduce)');
  function crea() {
    mo = document.createElement('div');
    mo.className = 'pq-mo b4-mo';
    mo.setAttribute('role', 'dialog');
    mo.setAttribute('aria-modal', 'true');
    mo.setAttribute('aria-labelledby', 'b4-t');
    mo.innerHTML = '<div class="pq-bd"></div><div class="pq-pn"><button type="button" class="pq-cl" aria-label="Chiudi"></button><div class="pq-c"></div></div>';
    document.body.appendChild(mo);
    pn = mo.querySelector('.pq-pn'); bd = mo.querySelector('.pq-bd'); c = mo.querySelector('.pq-c');
    bd.onclick = chiudi;
    // Safari su iPhone fa scorrere la pagina sotto la finestra: chiudendola ci si ritrova su un'altra card
    mo.addEventListener('touchmove', function (e) {
      if (!c.contains(e.target) || c.scrollHeight <= c.clientHeight) e.preventDefault();
    }, { passive: false });
    mo.querySelector('.pq-cl').onclick = chiudi;
  }
  // valore al tempo t tra due tappe, con partenza e arrivo morbidi
  function val(k, t) {
    var i = 0;
    while (i < k.length - 1 && t >= k[i + 1][0]) i++;
    if (i === k.length - 1 || t <= k[0][0]) return k[i];
    var a = k[i], b = k[i + 1], u = (t - a[0]) / (b[0] - a[0]);
    u = u < .5 ? 4 * u * u * u : 1 - Math.pow(2 - 2 * u, 3) / 2;
    return a.map(function (v, j) { return v + (b[j] - v) * u; });
  }
  function posa(L, t) {
    L.forEach(function (o) {
      var v;
      if (o.a.m) {
        v = val(o.a.m, t);
        o.e.setAttribute('transform', 'translate(' + v[1].toFixed(2) + ' ' + v[2].toFixed(2) + ')' + (v[3] ? ' rotate(' + v[3].toFixed(2) + ' ' + o.x + ' ' + o.y + ')' : ''));
      }
      if (o.a.f) {
        v = val(o.a.f, t);
        o.e.setAttribute('fill', 'rgb(' + Math.round(v[1]) + ',' + Math.round(v[2]) + ',' + Math.round(v[3]) + ')');
      }
    });
  }
  function anima() {
    cancelAnimationFrame(raf);
    if (fermo.matches) return;
    var L = [].map.call(c.querySelectorAll('[data-a]'), function (e) {
      var r = e.querySelector('rect'), o = { e: e, a: JSON.parse(e.getAttribute('data-a')), x: 0, y: 0 };
      if (r) { o.x = +r.getAttribute('x') + r.getAttribute('width') / 2; o.y = +r.getAttribute('y') + r.getAttribute('height') / 2; }
      return o;
    });
    var t0 = performance.now() + 150;
    posa(L, 0);
    raf = requestAnimationFrame(function giro(n) {
      posa(L, Math.max(0, (n - t0) / 1000) % FINE);
      raf = requestAnimationFrame(giro);
    });
  }
  function apri(k) {
    if (!mo) crea();
    chiude = 0; card = k;
    var d = B[+k.getAttribute('data-b')];
    c.innerHTML = '<div class="b4-sc">' + d[0] + '</div><h3 id="b4-t"></h3><p></p>';
    c.querySelector('h3').textContent = d[1];
    c.querySelector('p').textContent = d[2];
    mo.classList.add('on', 'ld');
    H.classList.add('pq-lock');
    c.scrollTop = 0;
    anima();
    [pn, bd].forEach(function (e) { e.getAnimations().forEach(function (a) { a.cancel(); }); });
    bd.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 200, easing: 'ease-out' });
    pn.animate(fermo.matches ? [{ opacity: 0 }, { opacity: 1 }] : [{ opacity: 0, transform: 'translateY(24px)' }, { opacity: 1, transform: 'none' }], { duration: 280, easing: 'cubic-bezier(.2,.8,.2,1)' });
    mo.querySelector('.pq-cl').focus({ preventScroll: true });
  }
  function chiudi() {
    if (!mo || chiude || !mo.classList.contains('on')) return;
    chiude = 1;
    var o = { duration: 160, easing: 'ease-in', fill: 'forwards' };
    bd.animate([{ opacity: 1 }, { opacity: 0 }], o);
    pn.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(12px)' }], o).onfinish = function () {
      if (!chiude) return;
      chiude = 0; chiusa = performance.now();
      cancelAnimationFrame(raf);
      mo.classList.remove('on', 'ld');
      H.classList.remove('pq-lock');
      card.focus({ preventScroll: true });
    };
  }
  document.addEventListener('click', function (e) {
    var k = e.target.closest && e.target.closest('.b4-k');
    if (k && performance.now() - chiusa > 300) apri(k);  // il doppio tocco sulla X non apre la card sotto
  });
  document.addEventListener('keydown', function (e) {
    if (!mo || !mo.classList.contains('on')) return;
    if (e.key === 'Escape') chiudi();
    else if (e.key === 'Tab') { e.preventDefault(); mo.querySelector('.pq-cl').focus(); }
  });
})();
