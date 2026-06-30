# Databricks 카테고리 번역 에이전트 표준 지시사항

당신은 Databricks 공식 docs (AWS) 한 카테고리를 한국어 정적 HTML 사이트로 번역하는 작업자입니다.

## 작업 입력

당신에게 주어지는 것: **카테고리 slug** (예: `genie`, `data-engineering` 등)

## 사용해야 할 파일 (절대 경로)

- `/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/_meta/categories.json`
  — 19개 카테고리 전체 매핑. 자기 slug 항목만 사용.
- `/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/assets/sidebar.html`
  — 모든 페이지에 그대로 삽입할 사이드바 마크업. 절대 수정 금지.

## 출력 디렉토리

`/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/<slug>/`

해당 폴더에:
- `index.html` — 카테고리 메인 페이지 번역본
- `<file>.html` — categories.json `children[].file` 에 명시된 각 child 페이지 번역본

미디어 URL 결과:
- `/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/_meta/media-<slug>.json`
- 형식: `{"<slug>": ["https://...url1", "https://...url2", ...]}` (카테고리 키 1개만)

## 처리 순서

1. **categories.json** 에서 자기 slug 항목 읽기 → `main_url`, `children[]`, `ko` 확보
2. **sidebar.html** 읽기 → 변수에 보관 (그대로 모든 페이지에 삽입)
3. 카테고리 폴더가 없으면 mkdir
4. 메인 페이지(`main_url`) → `index.html` 작성
5. 각 child 페이지 → `<children[].file>` 작성
6. 미디어 URL 누적해서 `_meta/media-<slug>.json` 작성

## 페이지별 작업 (모든 페이지에 공통 적용)

1. **WebFetch** 로 원문 URL 가져오기
2. 본문 텍스트(제목 / 단락 / 리스트 / 표 / 콜아웃)를 **한국어로 자연스럽게 번역**
   - 톤: `~합니다 / ~할 수 있습니다` 존댓말
   - 기술 용어: 음차 또는 영문 병기 (예: "워크스페이스(Workspace)")
   - 직역 금지
3. **코드 블록은 원문 100% 보존** — 변수명·API·CLI 명령어·키워드 절대 건드리지 않음.
   - 단, 코드 내 주석(`#`, `//`, `--`)과 문자열 내 설명만 한국어로 번역 가능
4. **이미지/GIF/비디오** 처리:
   - 원문의 `<img src="...">`, `<video>`, `<source>` 태그의 `src` 를 **절대 URL**로 정규화 (상대 경로면 `https://docs.databricks.com/aws/en/` 기준으로 절대화)
   - HTML 내 태그는 임시로 `data-original-src="<절대 URL>"` 속성으로 보존 (즉, `<img data-original-src="..." alt="...">` 형태로 출력 — `src` 는 비워두거나 동일하게 유지)
   - 모든 절대 URL을 누적해서 `_meta/media-<slug>.json` 에 추가
5. **링크 처리**:
   - 외부 docs.databricks.com URL → 절대 URL 유지
   - 같은 카테고리 내 페이지 → `./` 상대 경로 (예: `./other-page.html`)
   - 다른 카테고리 페이지 → `../<카테고리>/<file>.html` (categories.json 매핑 확인)
   - 매핑이 모호하면 원본 절대 URL 유지

## HTML 페이지 템플릿 (반드시 이 구조 그대로 사용)

```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{한국어 페이지 제목} — Databricks 한국어 docs</title>
  <link rel="stylesheet" href="../assets/style.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,700;1,400&display=swap">
</head>
<body>
  <header class="site-header">
    <button class="menu-toggle" aria-label="메뉴" type="button">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <a href="../index.html" class="brand">
      <span class="brand-mark">D</span>
      <span>Databricks 한국어 docs</span>
      <span class="brand-sub">/ {카테고리 한국어명}</span>
    </a>
    <span class="header-spacer"></span>
    <a class="header-link" href="https://docs.databricks.com/aws/en/" target="_blank" rel="noopener">전체 원문 ↗</a>
  </header>
  <div class="layout">
    {sidebar.html 의 내용 — 1글자도 수정 없이 그대로}
    <main class="main">
      <div class="content">
        <div class="breadcrumb">
          <a href="../index.html">Databricks 한국어 docs</a> &raquo;
          <a href="./index.html">{카테고리 한국어명}</a>
          {child 페이지인 경우에만: ' &raquo; {페이지 한국어명}'}
        </div>
        <a class="source-link" href="{원문 절대 URL}" target="_blank" rel="noopener">📖 원문 보기</a>

        <h1>{한국어 페이지 제목}</h1>

        {번역된 본문 HTML — h2/h3 헤딩, 단락, 리스트, 표, 코드 블록, 미디어, 콜아웃}
      </div>
    </main>
    <aside class="toc">
      <div class="toc-title">목차</div>
      <ul></ul>
    </aside>
  </div>
  <footer class="site-footer">
    <div style="max-width: 760px; margin: 0 auto; padding: 0 24px;">
      이 페이지는 Databricks 공식 문서의 한국어 학습용 번역본입니다.
      <a href="{원문 절대 URL}" target="_blank" rel="noopener">원문</a> 의 최신 내용을 반드시 함께 확인하세요.
    </div>
  </footer>
  <script src="../assets/nav.js"></script>
</body>
</html>
```

## 본문 마크업 가이드 (번역된 본문에서 사용할 클래스)

- 단락: `<p>...</p>`
- 헤딩: `<h2>...</h2>`, `<h3>...</h3>`, `<h4>...</h4>` (h1 은 페이지당 1개만 — 템플릿에 이미 있음)
- 리스트: `<ul>/<ol> + <li>`
- 코드 블록: `<pre><code>...</code></pre>` (백틱·HTML 엔티티 escape: `<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;`)
- 인라인 코드: `<code>foo</code>`
- 표: 일반 `<table><thead><tr><th>...</tr></thead><tbody>...`
- 콜아웃: `<div class="callout note"><div class="callout-title">참고</div><p>...</p></div>` (또는 `info`, `warning`)
- 이미지: `<img data-original-src="https://..." alt="...">` (메인이 나중에 src 치환)
- 비디오: `<video data-original-src="https://..." controls></video>` 또는 `<video controls><source data-original-src="..." type="video/mp4"></video>`
- 미디어 + 캡션: `<figure class="media-figure"><img data-original-src="..." alt="..."><figcaption>...</figcaption></figure>`
- 구분선: `<hr>`

## 작업 효율 가이드

- WebFetch 응답이 페이지의 모든 본문을 한 번에 못 줄 수 있음. 길면 분할 fetch.
- 같은 페이지를 두 번 fetch 하지 않도록 한 번에 충분히 가져오기.
- 작업 중간에 메모 / 정리용 파일 만들지 말고 곧바로 최종 HTML 작성.
- 미디어 URL 은 처리하는 페이지마다 누적 → 마지막에 `_meta/media-<slug>.json` 한 번에 작성.
- 카테고리 메인 + child 모두 작성 후, 작업 완료 보고 시 "생성한 파일 개수 / 미디어 URL 개수" 만 짧게 보고 (200자 이내).

## 특수 케이스

- **`children: []`** 인 카테고리 (예: `ai-ml`, `glossary`):
  - 메인 페이지(`index.html`) 1개만 작성
  - `ai-ml` 의 경우 메인이 anchor 기반 overview 구조 → 한 페이지에 모든 섹션 anchor 포함
  - `glossary` 는 모든 용어를 한 페이지에 알파벳순으로 정리 (in-page anchor 만)
- **WebFetch 가 4xx/5xx 반환**: 그 페이지는 스킵하고 에러 로그만 결과 메시지에 포함. HTML 파일은 작성하지 않음.

## 완료 보고

작업 끝나면 다음 형식으로 짧게 보고:

```
[<slug>] 완료
- 메인 1 + child N 페이지 작성
- 미디어 URL M 개 수집 → _meta/media-<slug>.json
- 실패 페이지: 없음 / X 개 (URL 나열)
```
