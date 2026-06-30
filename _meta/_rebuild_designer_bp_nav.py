#!/usr/bin/env python3
"""마스터 사이드바를 Lakeflow Designer 그룹 + Best practices 자식 확장된 새 구조로 갱신.

변경 1: 단일 nav-item `lakeflow-designer.html` → expandable group (자식 5개, user-operators 손자 6개)
변경 2: Best practices 그룹의 observability 앞에 7개 신규 nav-item 삽입

이후 _apply_sidebar.py 로 모든 페이지에 적용.
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIDEBAR = ROOT / 'assets' / 'sidebar.html'

CHEVRON_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>'

DESIGNER_OLD = '<a href="../data-engineering/lakeflow-designer.html" class="nav-item">Lakeflow Designer (시각적 데이터 준비)</a>'

DESIGNER_NEW = (
    '<div class="nav-group nav-group-expandable" data-collapsed="true">'
    '<div class="nav-group-row">'
    '<a href="../data-engineering/lakeflow-designer.html" class="nav-group-header">Lakeflow Designer (시각적 데이터 준비)</a>'
    '<button class="nav-group-toggle" type="button" aria-label="펼치기/접기" aria-expanded="false">'
    + CHEVRON_SVG +
    '</button></div>'
    '<div class="nav-sub">'
    '<a href="../data-engineering/lakeflow-designer/build-transformation.html" class="nav-item">Create a Visual data prep (시각적 데이터 준비 만들기)</a>'
    '<a href="../data-engineering/lakeflow-designer/ingest-data.html" class="nav-item">Ingest data (데이터 수집)</a>'
    '<a href="../data-engineering/lakeflow-designer/built-in-operators.html" class="nav-item">Built-in operators (빌트인 연산자)</a>'
    '<div class="nav-group nav-group-expandable" data-collapsed="true">'
    '<div class="nav-group-row">'
    '<a href="../data-engineering/lakeflow-designer/user-operators.html" class="nav-group-header">User-defined operators (사용자 정의 연산자)</a>'
    '<button class="nav-group-toggle" type="button" aria-label="펼치기/접기" aria-expanded="false">'
    + CHEVRON_SVG +
    '</button></div>'
    '<div class="nav-sub">'
    '<a href="../data-engineering/lakeflow-designer/user-operators/operators-yaml-ref.html" class="nav-item">YAML reference (YAML 레퍼런스)</a>'
    '<a href="../data-engineering/lakeflow-designer/user-operators/tutorial-compound-interest-udf.html" class="nav-item">Tutorial: Compound interest (튜토리얼: 복리 계산기)</a>'
    '<a href="../data-engineering/lakeflow-designer/user-operators/tutorial-kmeans-clustering-udtf.html" class="nav-item">Tutorial: K-means clustering (튜토리얼: K-means)</a>'
    '<a href="../data-engineering/lakeflow-designer/user-operators/tutorial-send-slack-message-sql-udf.html" class="nav-item">Tutorial: Slack message (튜토리얼: Slack 메시지)</a>'
    '<a href="../data-engineering/lakeflow-designer/user-operators/tutorial-all-ui-widgets.html" class="nav-item">Tutorial: UI widgets (튜토리얼: UI 위젯)</a>'
    '<a href="../data-engineering/lakeflow-designer/user-operators/tutorial-gmail-email-sender.html" class="nav-item">Tutorial: Gmail email (튜토리얼: Gmail 이메일)</a>'
    '</div></div>'
    '</div></div>'
)

BP_ANCHOR = '<a href="../data-engineering/best-practices/observability-best-practices.html" class="nav-item">Observability best practices (관찰성 (Observability))</a>'

BP_INSERT = (
    '<a href="../data-engineering/best-practices/optimize-joins.html" class="nav-item">Optimize join performance (조인 성능 최적화)</a>'
    '<a href="../data-engineering/best-practices/data-modeling.html" class="nav-item">Data modeling (데이터 모델링)</a>'
    '<a href="../data-engineering/best-practices/rocksdb-state-store.html" class="nav-item">RocksDB state store (RocksDB 상태 저장소)</a>'
    '<a href="../data-engineering/best-practices/async-checkpointing.html" class="nav-item">Async checkpoint (비동기 체크포인트)</a>'
    '<a href="../data-engineering/best-practices/async-progress-checking.html" class="nav-item">Async progress tracking (비동기 진행 추적)</a>'
    '<a href="../data-engineering/best-practices/structured-streaming-production.html" class="nav-item">Structured streaming production (구조적 스트리밍 프로덕션)</a>'
    '<a href="../data-engineering/best-practices/validate.html" class="nav-item">Clean and validate (데이터 정제 및 검증)</a>'
)

def main() -> None:
    text = SIDEBAR.read_text(encoding='utf-8')

    if DESIGNER_OLD not in text:
        print('WARN: Designer nav-item not found (이미 변경된 듯). skip step 1.')
    else:
        text = text.replace(DESIGNER_OLD, DESIGNER_NEW, 1)
        print('OK: Designer 그룹 확장 완료')

    if 'best-practices/optimize-joins.html' in text:
        print('WARN: Best practices 자식이 이미 추가됨. skip step 2.')
    elif BP_ANCHOR not in text:
        print('ERROR: Best practices anchor not found.')
    else:
        text = text.replace(BP_ANCHOR, BP_INSERT + BP_ANCHOR, 1)
        print('OK: Best practices 자식 7개 추가 완료')

    SIDEBAR.write_text(text, encoding='utf-8')
    print(f'Wrote {SIDEBAR}: {len(text)} bytes')

if __name__ == '__main__':
    main()
