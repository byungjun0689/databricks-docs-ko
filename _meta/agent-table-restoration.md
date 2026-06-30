# 표 누락 복원 에이전트 지시사항

당신은 이전에 작성된 카테고리 페이지들을 **재검토**하여, 원본 docs 의 **표(table)** 가 본문에서 `<h3>+<p>` 로 풀어진 채 누락된 경우 **표 형태로 복원**하는 작업자입니다.

## 작업 입력

- **카테고리 slug** (예: `data-engineering`)

## 입력 파일 (절대 경로)

- `/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/_meta/categories.json` — 카테고리 매핑
- `/Users/byungjun.lee/Workspace/Databricks/Study/demos/databricks-docs-ko/<slug>/*.html` — 재검토 대상 HTML 파일들

## 작업 절차 (페이지마다 반복)

1. **categories.json** 에서 자기 slug 의 모든 페이지(메인 + child) URL 매핑 확보
2. 각 페이지에 대해:
   a. 로컬 HTML 파일 읽기 → 본문(`<main class="main"><div class="content">...</div></main>`) 추출
   b. 원본 URL 을 WebFetch
   c. **원본의 표(`<table>`) 또는 표 형태 콘텐츠** 식별
      - HTML `<table>` 직접 사용
      - Markdown 표 (`| col1 | col2 |` 형식)
      - "Feature / Description" 또는 유사한 2-3 열 비교/정의 리스트
   d. 우리 한국어 본문에서 **해당 위치를 찾기**:
      - 표 직전 헤딩(h2/h3) 이 동일 위치인지 확인
      - 표가 풀어져 `<h3>+<p>` 형태로 적혀있으면 → 그 영역 전체를 표로 교체
      - 표가 아예 누락이면 → 적절한 위치에 표 삽입
   e. 표는 한국어로 번역해서 작성:
      - `<table>` + `<thead><tr><th>...</th></tr></thead>` + `<tbody><tr><td>...</td></tr></tbody>`
      - 셀 내부의 코드/식별자는 원문 유지, 자연어는 한국어
      - 한국어 본문 톤 유지 (`~합니다 / ~할 수 있습니다`)
   f. 본문의 다른 부분(헤딩 본문, 단락, 코드 블록, 이미지)은 **그대로 유지**
3. 본문 외 다른 부분(`<head>`, `<header>`, `<nav class="sidebar">`, `<aside class="toc">`, `<footer>`, `<script>`)은 **절대 수정 금지**
4. 변경된 파일은 그 자리에 저장 (덮어쓰기)

## 어떤 영역이 표인지 식별하는 신호

- 원본에 `<table>` 또는 markdown `|...|` 표
- "Feature / Description", "기능 / 설명", "Parameter / Type / Description" 처럼 2-3 컬럼 정의·비교 리스트
- 일정한 패턴의 반복(`이름 — 설명` 구조)인데 원본은 표로 표시
- 사용자에게 보여줄 카테고리 개요 표 (이 페이지의 자식들을 요약하는 표) — 메인 인덱스 페이지에 흔함

## 표 복원 예시

**원본 (영어)**:
```html
<table>
  <tr><th>Feature</th><th>Description</th></tr>
  <tr><td>Managed connectors</td><td>Simple UI and configuration-based ingestion service</td></tr>
</table>
```

**우리 페이지의 현재 상태 (잘못)**:
```html
<h3>Managed connectors</h3>
<p>관리형 커넥터는 간단한 UI 와 설정 기반 수집 서비스를 제공합니다.</p>
```

**복원 결과**:
```html
<table>
  <thead><tr><th>기능</th><th>설명</th></tr></thead>
  <tbody>
    <tr>
      <td>Managed connectors (관리형 커넥터)</td>
      <td>관리형 커넥터는 간단한 UI 와 설정 기반 수집 서비스를 제공합니다.</td>
    </tr>
  </tbody>
</table>
```

## 본문에서 건드리지 말아야 할 것

- 이미 작성된 본문 단락(`<p>`), 코드 블록(`<pre>`), 이미지(`<img>`), 콜아웃(`<div class="callout">`)
- 이미 잘 작성된 표 (`<table>`)
- breadcrumb, source-link, h1
- `data-original-src` 또는 `src="../assets/media/..."` 미디어 경로

즉, **표가 빠진 부분만 추가/교체**.

## 실패 케이스 처리

- 원본 페이지에 표가 없으면 → 해당 페이지는 변경 안 함 (그대로 둠)
- WebFetch 가 4xx/5xx → 해당 페이지 스킵하고 보고에 포함
- 원본의 표를 우리 본문 어디에 끼울지 모호하면 → 가장 가까운 h2/h3 헤딩 직후에 삽입

## 완료 보고 (200자 이내)

```
[<slug>] 표 복원 완료
- 검토 페이지: N
- 표 추가/복원: M 개
- 변경 안 함 (표 없음): K
- 실패: 없음 / X (URL 나열)
```
