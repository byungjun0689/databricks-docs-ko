#!/usr/bin/env python3
"""Lakeflow Designer + Best practices 자식 페이지 17개 stub 생성.

각 stub 은:
  - 헤더 + 깊이 맞춘 사이드바 (assets/sidebar.html 마스터에서 깊이 변환)
  - breadcrumb
  - "📖 원문 보기" 링크
  - 본문: "본문은 학습 진행에 따라 채워집니다." 한 줄
  - 푸터
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = (ROOT / 'assets' / 'sidebar.html').read_text(encoding='utf-8').strip()

def sidebar_for_depth(depth: int) -> str:
    if depth == 0:
        return MASTER.replace('href="../', 'href="./')
    if depth == 1:
        return MASTER
    extra = '../' * (depth - 1)
    return MASTER.replace('href="../', f'href="{extra}../')

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_ko} — Databricks 한국어 docs</title>
  <link rel="stylesheet" href="{assets_prefix}assets/style.css">
  <link rel="stylesheet" href="https://rsms.me/inter/inter.css">
</head>
<body>
  <header class="site-header">
    <button class="menu-toggle" aria-label="메뉴" type="button">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <a href="{assets_prefix}index.html" class="brand">
      <span class="brand-mark">D</span>
      <span>Databricks 한국어 docs</span>
      <span class="brand-sub">{brand_sub}</span>
    </a>
    <span class="header-spacer"></span>
    <a class="header-link" href="https://docs.databricks.com/aws/en/" target="_blank" rel="noopener">전체 원문 ↗</a>
  </header>
  <div class="layout">
    {sidebar}
    <main class="main">
      <div class="content">
        <div class="breadcrumb">
{breadcrumb}
        </div>
        <a class="source-link" href="{source_url}" target="_blank" rel="noopener">📖 원문 보기</a>

<h1>{title_ko}</h1>

<p><em>본문은 학습 진행에 따라 채워집니다. 현재는 원문 링크만 연결되어 있습니다.</em></p>

<p>👉 <a href="{source_url}" target="_blank" rel="noopener">원문 보기 ↗</a></p>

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
      <a href="{source_url}" target="_blank" rel="noopener">원문</a> 의 최신 내용을 반드시 함께 확인하세요.
    </div>
  </footer>
  <script src="{assets_prefix}assets/nav.js"></script>
</body>
</html>
"""

# (out_path, title_ko, source_url, brand_sub, breadcrumb_lines)
# breadcrumb_lines 는 ("href_or_None", "label") 의 리스트
PAGES = [
    # Lakeflow Designer 자식 4개 (depth 2: data-engineering/lakeflow-designer/X.html)
    ("data-engineering/lakeflow-designer/build-transformation.html",
     "시각적 데이터 준비 만들기 (Create a Visual data prep)",
     "https://docs.databricks.com/aws/en/designer/build-transformation",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 시각적 데이터 준비 만들기",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../lakeflow-designer.html", "Lakeflow Designer"),
      (None, "시각적 데이터 준비 만들기")]),
    ("data-engineering/lakeflow-designer/ingest-data.html",
     "Lakeflow Designer 데이터 수집 (Ingest data)",
     "https://docs.databricks.com/aws/en/designer/ingest-data",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 데이터 수집",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../lakeflow-designer.html", "Lakeflow Designer"),
      (None, "데이터 수집")]),
    ("data-engineering/lakeflow-designer/built-in-operators.html",
     "빌트인 연산자 (Built-in operators)",
     "https://docs.databricks.com/aws/en/designer/built-in-operators",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 빌트인 연산자",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../lakeflow-designer.html", "Lakeflow Designer"),
      (None, "빌트인 연산자")]),
    ("data-engineering/lakeflow-designer/user-operators.html",
     "사용자 정의 연산자 (User-defined operators)",
     "https://docs.databricks.com/aws/en/designer/user-operators",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../lakeflow-designer.html", "Lakeflow Designer"),
      (None, "사용자 정의 연산자")]),
    # user-operators 손자 6개 (depth 3: data-engineering/lakeflow-designer/user-operators/X.html)
    ("data-engineering/lakeflow-designer/user-operators/operators-yaml-ref.html",
     "User-defined operator YAML 레퍼런스",
     "https://docs.databricks.com/aws/en/designer/operators-yaml-ref",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / YAML 레퍼런스",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "YAML 레퍼런스")]),
    ("data-engineering/lakeflow-designer/user-operators/tutorial-compound-interest-udf.html",
     "튜토리얼: 복리 계산기 연산자",
     "https://docs.databricks.com/aws/en/designer/tutorial-compound-interest-udf",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / 튜토리얼: 복리 계산기",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "튜토리얼: 복리 계산기")]),
    ("data-engineering/lakeflow-designer/user-operators/tutorial-kmeans-clustering-udtf.html",
     "튜토리얼: K-means 클러스터링",
     "https://docs.databricks.com/aws/en/designer/tutorial-kmeans-clustering-udtf",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / 튜토리얼: K-means",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "튜토리얼: K-means")]),
    ("data-engineering/lakeflow-designer/user-operators/tutorial-send-slack-message-sql-udf.html",
     "튜토리얼: Slack 메시지 전송",
     "https://docs.databricks.com/aws/en/designer/tutorial-send-slack-message-sql-udf",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / 튜토리얼: Slack",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "튜토리얼: Slack 메시지")]),
    ("data-engineering/lakeflow-designer/user-operators/tutorial-all-ui-widgets.html",
     "튜토리얼: UI 위젯 데모",
     "https://docs.databricks.com/aws/en/designer/tutorial-all-ui-widgets",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / 튜토리얼: UI 위젯",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "튜토리얼: UI 위젯")]),
    ("data-engineering/lakeflow-designer/user-operators/tutorial-gmail-email-sender.html",
     "튜토리얼: Gmail 이메일 발송",
     "https://docs.databricks.com/aws/en/designer/tutorial-gmail-email-sender",
     "/ 데이터 엔지니어링 / Lakeflow Designer / 사용자 정의 연산자 / 튜토리얼: Gmail",
     [("../../../index.html", "Databricks 한국어 docs"),
      ("../../index.html", "데이터 엔지니어링"),
      ("../../lakeflow-designer.html", "Lakeflow Designer"),
      ("../user-operators.html", "사용자 정의 연산자"),
      (None, "튜토리얼: Gmail 이메일")]),
    # Best practices 자식 7개 (depth 2)
    ("data-engineering/best-practices/optimize-joins.html",
     "조인 성능 최적화 (Optimize join performance)",
     "https://docs.databricks.com/aws/en/transform/optimize-joins",
     "/ 데이터 엔지니어링 / 모범 사례 / 조인 성능 최적화",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "조인 성능 최적화")]),
    ("data-engineering/best-practices/data-modeling.html",
     "데이터 모델링 (Data modeling)",
     "https://docs.databricks.com/aws/en/transform/data-modeling",
     "/ 데이터 엔지니어링 / 모범 사례 / 데이터 모델링",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "데이터 모델링")]),
    ("data-engineering/best-practices/rocksdb-state-store.html",
     "RocksDB 상태 저장소 구성 (RocksDB state store)",
     "https://docs.databricks.com/aws/en/structured-streaming/rocksdb-state-store",
     "/ 데이터 엔지니어링 / 모범 사례 / RocksDB 상태 저장소",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "RocksDB 상태 저장소")]),
    ("data-engineering/best-practices/async-checkpointing.html",
     "비동기 상태 체크포인트 (Async checkpoint)",
     "https://docs.databricks.com/aws/en/structured-streaming/async-checkpointing",
     "/ 데이터 엔지니어링 / 모범 사례 / 비동기 체크포인트",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "비동기 체크포인트")]),
    ("data-engineering/best-practices/async-progress-checking.html",
     "비동기 진행 추적 (Async progress tracking)",
     "https://docs.databricks.com/aws/en/structured-streaming/async-progress-checking",
     "/ 데이터 엔지니어링 / 모범 사례 / 비동기 진행 추적",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "비동기 진행 추적")]),
    ("data-engineering/best-practices/structured-streaming-production.html",
     "구조적 스트리밍 프로덕션 고려사항",
     "https://docs.databricks.com/aws/en/structured-streaming/production",
     "/ 데이터 엔지니어링 / 모범 사례 / 구조적 스트리밍 프로덕션",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "구조적 스트리밍 프로덕션")]),
    ("data-engineering/best-practices/validate.html",
     "데이터 정제 및 검증 (Clean and validate)",
     "https://docs.databricks.com/aws/en/transform/validate",
     "/ 데이터 엔지니어링 / 모범 사례 / 데이터 정제 및 검증",
     [("../../index.html", "Databricks 한국어 docs"),
      ("../index.html", "데이터 엔지니어링"),
      ("../best-practices.html", "모범 사례"),
      (None, "데이터 정제 및 검증")]),
]


def build_breadcrumb(parts):
    n = len(parts)
    lines = []
    for i, (href, label) in enumerate(parts):
        sep = " &raquo;" if i < n - 1 else ""
        if href is None:
            lines.append(f"          {label}")
        else:
            lines.append(f'          <a href="{href}">{label}</a>{sep}')
    return "\n".join(lines)


def main() -> None:
    created = 0
    skipped = 0
    for (out_path, title_ko, source_url, brand_sub, crumb_parts) in PAGES:
        full = ROOT / out_path
        if full.exists():
            print(f'SKIP (exists): {out_path}')
            skipped += 1
            continue
        full.parent.mkdir(parents=True, exist_ok=True)
        depth = len(Path(out_path).parts) - 1
        sidebar = sidebar_for_depth(depth)
        assets_prefix = "../" * depth
        html = PAGE_TEMPLATE.format(
            title_ko=title_ko,
            source_url=source_url,
            brand_sub=brand_sub,
            sidebar=sidebar,
            breadcrumb=build_breadcrumb(crumb_parts),
            assets_prefix=assets_prefix,
        )
        full.write_text(html, encoding='utf-8')
        created += 1
        print(f'CREATED: {out_path}')
    print(f'\nCreated: {created}, Skipped: {skipped}')


if __name__ == '__main__':
    main()
