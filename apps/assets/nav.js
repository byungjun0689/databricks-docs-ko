// 사이드바 활성 페이지 + 계층형 토글 + 모바일 토글 + ToC 자동 생성
(function () {
  const path = location.pathname.split('/').pop() || 'index.html';

  // 1. 활성 페이지 하이라이트
  const allLinks = document.querySelectorAll('.sidebar .nav-item, .sidebar .nav-top, .sidebar .nav-group-header');
  let activeEl = null;
  allLinks.forEach((a) => {
    const href = a.getAttribute('href');
    if (href === path || (path === '' && href === 'index.html')) {
      a.classList.add('active');
      activeEl = a;
      // nav-group-header 가 active 면 부모 row 에도 active 클래스
      if (a.classList.contains('nav-group-header')) {
        const row = a.closest('.nav-group-row');
        if (row) row.classList.add('active');
      }
    }
  });

  // 2. 계층형 그룹: 헤더 클릭 토글 + 활성 그룹 자동 펼침 + localStorage 상태 유지
  const STORAGE_KEY = 'dbx-apps-docs-ko:sidebar';
  let stored = {};
  try {
    stored = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
  } catch (_) { stored = {}; }

  document.querySelectorAll('.sidebar .nav-group-expandable').forEach((group) => {
    const header = group.querySelector('.nav-group-header');
    const toggle = group.querySelector('.nav-group-toggle');
    const sub = group.querySelector('.nav-sub');
    if (!sub) return;

    const key = header ? header.textContent.trim() : ('group-' + Math.random());

    // 우선순위: 현재 페이지가 헤더 또는 자식이면 강제 펼침, 아니면 저장된 상태, 아니면 접힘
    const hasActiveChild = !!sub.querySelector('.nav-item.active');
    const headerActive = header && header.classList.contains('active');
    let collapsed;
    if (hasActiveChild || headerActive) collapsed = false;
    else if (typeof stored[key] === 'boolean') collapsed = stored[key];
    else collapsed = true;
    group.setAttribute('data-collapsed', collapsed ? 'true' : 'false');
    if (toggle) toggle.setAttribute('aria-expanded', collapsed ? 'false' : 'true');

    // 화살표 button 클릭 → 토글만 (헤더 a 의 페이지 이동은 막음)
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
        } catch (_) { /* localStorage 사용 불가 시 무시 */ }
      });
    }
  });

  // 3. 모바일 사이드바 토글
  const menuToggle = document.querySelector('.menu-toggle');
  const sidebar = document.querySelector('.sidebar');
  if (menuToggle && sidebar) {
    menuToggle.addEventListener('click', () => sidebar.classList.toggle('open'));
  }

  // 4. 본문 h2/h3 에 id 자동 부여 + ToC 자동 생성
  const tocList = document.querySelector('.toc ul');
  const content = document.querySelector('.main .content');
  if (tocList && content) {
    const headings = content.querySelectorAll('h2, h3');
    let idx = 0;
    headings.forEach((h) => {
      if (!h.id) {
        h.id = 'sec-' + (++idx);
      }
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
