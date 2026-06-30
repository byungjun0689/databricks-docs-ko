// Databricks 통합 한국어 docs — nested 사이드바 (활성 + 토글 + localStorage + 모바일 + ToC)
(function () {
  const fullPath = location.pathname;
  const baseUrl = new URL(location.href);

  // 1. 활성 페이지 하이라이트 (현재 페이지와 매칭되는 모든 사이드바 링크)
  const allLinks = document.querySelectorAll('.sidebar .nav-item, .sidebar .nav-top, .sidebar .nav-group-header');
  let activeEl = null;
  allLinks.forEach((a) => {
    const href = a.getAttribute('href');
    if (!href || href.startsWith('#')) return;
    try {
      const resolved = new URL(href, baseUrl);
      if (resolved.pathname === fullPath) {
        a.classList.add('active');
        activeEl = a;
        if (a.classList.contains('nav-group-header')) {
          const row = a.closest('.nav-group-row');
          if (row) row.classList.add('active');
        }
      }
    } catch (_) { /* ignore */ }
  });

  // 2. 활성 노드의 모든 ancestor 그룹 자동 펼침
  if (activeEl) {
    let current = activeEl.parentElement;
    while (current && !current.classList.contains('sidebar')) {
      if (current.classList.contains('nav-group-expandable')) {
        current.setAttribute('data-collapsed', 'false');
        // 직속 toggle 만
        const row = current.children && current.children.length
          ? Array.from(current.children).find((c) => c.classList && c.classList.contains('nav-group-row'))
          : null;
        if (row) {
          const toggle = Array.from(row.children).find((c) => c.classList && c.classList.contains('nav-group-toggle'));
          if (toggle) toggle.setAttribute('aria-expanded', 'true');
        }
      }
      current = current.parentElement;
    }
  }

  // 3. 계층형 그룹: 토글 + localStorage 영속화 (직속 child 만 처리)
  const STORAGE_KEY = 'dbx-docs-ko:sidebar';
  let stored = {};
  try {
    stored = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
  } catch (_) { stored = {}; }

  // 직속 자식만 안전하게 찾기 (querySelector 가 nested 의 첫 매칭 잡는 문제 회피)
  function directChild(parent, className) {
    if (!parent || !parent.children) return null;
    for (let i = 0; i < parent.children.length; i++) {
      const c = parent.children[i];
      if (c.classList && c.classList.contains(className)) return c;
    }
    return null;
  }

  document.querySelectorAll('.sidebar .nav-group-expandable').forEach((group) => {
    const row = directChild(group, 'nav-group-row');
    const sub = directChild(group, 'nav-sub');
    const header = row ? directChild(row, 'nav-group-header') : null;
    const toggle = row ? directChild(row, 'nav-group-toggle') : null;
    if (!sub) return;

    // 키: href (절대 URL) 사용 — nested 에서도 unique 보장
    let key = null;
    if (header) {
      const href = header.getAttribute('href');
      if (href) {
        try { key = new URL(href, baseUrl).pathname; } catch (_) { key = href; }
      } else {
        key = header.textContent.trim();
      }
    } else {
      key = 'group-' + Math.random();
    }

    // 우선순위:
    //   1) 자기 또는 자손에 active 가 있으면 강제 펼침
    //   2) localStorage 에 저장된 상태
    //   3) 기본 접힘
    const hasActiveDescendant = !!group.querySelector('.active');
    let collapsed;
    if (hasActiveDescendant) {
      collapsed = false;
    } else if (typeof stored[key] === 'boolean') {
      collapsed = stored[key];
    } else {
      collapsed = true;
    }
    group.setAttribute('data-collapsed', collapsed ? 'true' : 'false');
    if (toggle) toggle.setAttribute('aria-expanded', collapsed ? 'false' : 'true');

    if (toggle) {
      toggle.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        const cur = group.getAttribute('data-collapsed') === 'true';
        const next = !cur;
        group.setAttribute('data-collapsed', next ? 'true' : 'false');
        toggle.setAttribute('aria-expanded', next ? 'false' : 'true');
        try {
          const map = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
          map[key] = next; // true = 접힘, false = 펼침
          localStorage.setItem(STORAGE_KEY, JSON.stringify(map));
        } catch (_) { /* ignore */ }
      });
    }
  });

  // 4. 모바일 사이드바 토글
  const menuToggle = document.querySelector('.menu-toggle');
  const sidebar = document.querySelector('.sidebar');
  if (menuToggle && sidebar) {
    menuToggle.addEventListener('click', () => sidebar.classList.toggle('open'));
  }

  // 5. 활성 노드를 사이드바 viewport 안으로 스크롤 (긴 사이드바에서 안 보이는 문제 회피)
  if (activeEl && sidebar) {
    try {
      const ar = activeEl.getBoundingClientRect();
      const sr = sidebar.getBoundingClientRect();
      if (ar.top < sr.top || ar.bottom > sr.bottom) {
        activeEl.scrollIntoView({ block: 'center', behavior: 'auto' });
      }
    } catch (_) { /* ignore */ }
  }

  // 6. ToC 자동 생성 (h2/h3)
  const tocList = document.querySelector('.toc ul');
  const content = document.querySelector('.main .content');
  if (tocList && content) {
    const headings = content.querySelectorAll('h2, h3');
    let idx = 0;
    headings.forEach((h) => {
      if (!h.id) h.id = 'sec-' + (++idx);
      const li = document.createElement('li');
      li.className = 'toc-' + h.tagName.toLowerCase();
      const a = document.createElement('a');
      a.href = '#' + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      tocList.appendChild(li);
    });
    if (headings.length === 0) {
      const wrap = document.querySelector('.toc');
      if (wrap) wrap.style.display = 'none';
    }
  }
})();
