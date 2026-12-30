/* ============================================================
   青衿札记 · 轻量交互（无依赖）
   分类筛选 / 站内搜索 / 移动菜单 / 阅读进度
   ============================================================ */
(function () {
  'use strict';

  /* ---------- 移动菜单 ---------- */
  var menuToggle = document.querySelector('.menu-toggle');
  var navLinks = document.querySelector('.nav-links');
  if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', function () {
      navLinks.classList.toggle('open');
    });
    navLinks.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { navLinks.classList.remove('open'); });
    });
  }

  /* ---------- 搜索抽屉 ---------- */
  var searchToggle = document.querySelector('.search-toggle');
  var searchPanel = document.querySelector('.search-panel');
  var searchInput = document.querySelector('.search-input');
  var searchClose = document.querySelector('.search-close');

  function openSearch() {
    if (!searchPanel) return;
    searchPanel.classList.add('open');
    if (searchInput) searchInput.focus();
  }
  function closeSearch() {
    if (searchPanel) searchPanel.classList.remove('open');
    if (searchInput) searchInput.value = '';
    applyFilters();
  }
  if (searchToggle) searchToggle.addEventListener('click', function () {
    searchPanel.classList.toggle('open');
    if (searchPanel.classList.contains('open') && searchInput) searchInput.focus();
  });
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && searchPanel && searchPanel.classList.contains('open')) closeSearch();
  });

  /* ---------- 分类筛选 + 搜索 ---------- */
  var filterBtns = Array.prototype.slice.call(document.querySelectorAll('.filter-btn'));
  var items = Array.prototype.slice.call(document.querySelectorAll('.post-item'));
  var emptyState = document.querySelector('.empty-state');
  var activeCat = 'all';

  function applyFilters() {
    var q = searchInput ? searchInput.value.trim().toLowerCase() : '';
    var visible = 0;
    items.forEach(function (item) {
      var cat = item.getAttribute('data-category') || '';
      var text = (item.getAttribute('data-search') || item.textContent || '').toLowerCase();
      var catOk = activeCat === 'all' || cat === activeCat;
      var qOk = !q || text.indexOf(q) !== -1;
      var show = catOk && qOk;
      item.classList.toggle('hidden', !show);
      if (show) visible++;
    });
    if (emptyState) emptyState.classList.toggle('show', visible === 0);
  }

  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      filterBtns.forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');
      activeCat = btn.getAttribute('data-filter') || 'all';
      applyFilters();
    });
  });
  if (searchInput) searchInput.addEventListener('input', applyFilters);

  /* 从 URL 读取 ?q= 自动打开搜索（文章页搜索框跳回首页时用） */
  try {
    var params = new URLSearchParams(window.location.search);
    var qParam = params.get('q');
    if (qParam && searchInput) {
      openSearch();
      searchInput.value = qParam;
      applyFilters();
    }
  } catch (e) {}

  /* ---------- 阅读进度条 ---------- */
  var progress = document.querySelector('.progress');
  if (progress) {
    var update = function () {
      var h = document.documentElement;
      var scrollable = h.scrollHeight - h.clientHeight;
      var pct = scrollable > 0 ? (window.scrollY / scrollable) * 100 : 0;
      progress.style.width = Math.min(100, Math.max(0, pct)) + '%';
    };
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  }
})();
