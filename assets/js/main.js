(function () {
  // Mobile menu
  var burger = document.querySelector('.burger');
  var menu = document.querySelector('.menu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      document.body.classList.toggle('menu-open', open);
    });
  }

  // Dropdowns: click to open, hover on desktop, Escape / outside click to close
  var dds = document.querySelectorAll('.has-dd');
  function closeAll(except) {
    dds.forEach(function (d) {
      if (d !== except) { d.classList.remove('open'); d.querySelector('.dd-btn').setAttribute('aria-expanded', 'false'); }
    });
  }
  var desktop = window.matchMedia('(min-width: 1081px)');
  dds.forEach(function (d) {
    var btn = d.querySelector('.dd-btn');
    btn.addEventListener('click', function (ev) {
      ev.stopPropagation();
      var open = !d.classList.contains('open');
      closeAll(d);
      d.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open);
    });
    var t;
    d.addEventListener('mouseenter', function () { if (!desktop.matches) return; clearTimeout(t); closeAll(d); d.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); });
    d.addEventListener('mouseleave', function () { if (!desktop.matches) return; t = setTimeout(function () { d.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }, 180); });
  });
  document.addEventListener('click', function (ev) { if (!ev.target.closest('.has-dd')) closeAll(); });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') {
      closeAll();
      if (menu && menu.classList.contains('open')) burger.click();
    }
  });

  // Mark the current page in the nav
  var here = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.menu a').forEach(function (a) {
    if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page');
  });

  // Tabs (home page)
  var tablist = document.querySelector('[role="tablist"]');
  if (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (ev) {
        var n = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
        if (n) { var nx = tabs[(i + n + tabs.length) % tabs.length]; select(nx); nx.focus(); }
      });
    });
  }

  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
