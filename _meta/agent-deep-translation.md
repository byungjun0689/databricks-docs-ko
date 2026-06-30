# 카테고리 깊이 확장(모든 depth) 번역 에이전트 지시사항

당신은 한 카테고리의 **모든 깊이(레벨 2 이상)** child 페이지를 재귀적으로 발견·번역하는 작업자입니다. 1단계 child 는 이미 번역 완료된 상태입니다.

## 작업 입력
- **카테고리 slug** (예: `data-engineering`)

## 사용해야 할 파일
- `_meta/categories.json` — 카테고리/1단계 child 매핑
- `assets/sidebar.html` — 기존 사이드바 (모든 페이지 일관 삽입)

## 출력
- `<slug>/<parent>/<child>.html` — **폴더 nested 구조** (1단계 child 이름의 폴더 안에 2단계 child 가 들어감)
- `_meta/tree-<slug>.json` — 자기 카테고리 전체 트리 (메인이 사이드바 재생성에 사용)
- `_meta/media-<slug>.json` — **기존 파일에 append** (덮어쓰기 X). 기존 미디어 URL 유지하고 새 URL 추가만.

## 작업 절차 (자기 카테고리 1단계 child 마다 재귀)

1. `categories.json` 의 자기 slug 항목에서 1단계 child URL 리스트 확보
2. 각 1단계 child URL 을 WebFetch + 사이드바 노드 분석:
   - 그 페이지의 **직속 자식 URL/제목** 추출 (보통 페이지의 카드 그리드, "In this section" 목록, 또는 child 페이지 본문에 자체 자식 링크 있음)
   - 일부 페이지는 자식 없는 leaf 일 수 있음 → 건너뜀
3. 직속 자식이 있으면:
   - `<slug>/<1단계 file>/` 폴더 생성
   - 각 직속 자식 URL 을 WebFetch + 한국어 번역
   - HTML 파일로 저장: `<slug>/<1단계 file>/<2단계 file>.html`
   - 그 직속 자식이 또 자식 있으면 동일 패턴 재귀 (`<slug>/<1단계>/<2단계>/<3단계>.html` …)
4. 각 페이지에 사이드바 (`assets/sidebar.html` 그대로) 삽입.
   - **중요**: 페이지의 상대 경로 깊이에 맞게 사이드바 링크 prefix 조정.
     - 1단계 (`<slug>/foo.html`) → `../카테고리/...`
     - 2단계 (`<slug>/foo/bar.html`) → `../../카테고리/...`
     - 3단계 (`<slug>/foo/bar/baz.html`) → `../../../카테고리/...`
   - 단순 치환으로 `../카테고리` → `../../카테고리`, `../../카테고리` → `../../../카테고리` 처리 (또는 `../assets/`도 동일)
5. HTML 페이지 템플릿은 `agent-instructions.md` 와 동일 — 본문만 그 페이지의 한국어 번역으로

## 페이지별 작업 (각 페이지에 공통 적용)

- 본문 한국어 자연 번역, 코드 원문 유지 (주석만 한국어)
- 표는 `<table>` 로 그대로 유지 (절대 풀지 말 것)
- 이미지/GIF/비디오 → `data-original-src="<절대 URL>"` 임시 보존
- 미디어 URL 수집 → 카테고리별 `_meta/media-<slug>.json` 에 추가 (기존 리스트 + 새 URL)
- 내부 링크 처리:
  - 같은 폴더 → `./<file>.html`
  - 부모 폴더 (1단계 → 메인) → `../<file>.html`
  - 형제 1단계 → `../<sibling-1>/<file>.html` 또는 `../<sibling>.html`
  - 다른 카테고리 → `../../<other-cat>/<file>.html`

## 트리 JSON 형식

`_meta/tree-<slug>.json`:
```json
{
  "slug": "data-engineering",
  "en": "Data engineering",
  "ko": "데이터 엔지니어링",
  "main_url": "https://...",
  "main_file": "index.html",
  "children": [
    {
      "file": "lakeflow-connect.html",
      "folder": "lakeflow-connect",
      "url": "https://...",
      "en": "Lakeflow Connect",
      "ko": "데이터 수집",
      "children": [
        {
          "file": "concepts.html",
          "folder": "concepts",
          "url": "https://...",
          "en": "Concepts",
          "ko": "개념",
          "children": []
        },
        {
          "file": "managed-connectors.html",
          "folder": "managed-connectors",
          "url": "https://...",
          "en": "Managed connectors",
          "ko": "관리형 커넥터",
          "children": [
            ...
          ]
        }
      ]
    }
  ]
}
```

- `file` = 본인 HTML 파일명
- `folder` = 자식이 있으면 자식들이 들어갈 폴더명 (보통 file 의 stem 과 동일)
- `children` 이 비어있으면 leaf

## 깊이 제한

- 합리적 limit: depth 최대 4단계까지. 더 깊으면 leaf 로 간주 + 원문 URL 만 유지 (생성 안 함).
- 1단계 child 당 자식이 너무 많으면(예: 50+ 개) → 처음 30개 정도만 우선 처리하고 나머지 leaf 보고에 명시.

## 처리 페이지 수 추정

- 자기 카테고리의 1단계 child 5~18개 × 평균 4-8개 자식 = 한 카테고리당 20-150 페이지 추가 가능.
- 시간 들지만 끝까지 가는 것을 목표로.

## 실패 케이스 처리

- WebFetch 4xx/5xx → 해당 페이지 스킵, tree JSON 에 포함 안 시킴
- 페이지가 자식 없는 leaf → tree 의 `children: []` 로 표시

## 완료 보고 (200자 이내)

```
[<slug>] 깊이 확장 완료
- 추가 페이지: N (1단계 child 별 분포 ...)
- 최대 depth: K
- 미디어 URL 추가: M
- 실패 페이지: 없음 / X
- tree JSON: _meta/tree-<slug>.json
```
