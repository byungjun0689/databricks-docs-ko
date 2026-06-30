#!/usr/bin/env python3
"""사이드바에 Lakeflow Designer 항목을 일괄 추가한다.

모든 HTML 파일에서 SFTP servers nav-item 의 닫는 </div></div> 직후에
새 nav-group(Lakeflow Designer) 을 삽입한다.

이미 lakeflow-designer.html 항목이 포함된 파일은 skip 한다.
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def new_group_html(prefix: str) -> str:
    return (
        '<div class="nav-group nav-group-expandable" data-collapsed="true">'
        '<div class="nav-group-row">'
        f'<a href="{prefix}lakeflow-designer.html" class="nav-group-header">Lakeflow Designer (시각적 데이터 준비)</a>'
        '<button class="nav-group-toggle" type="button" aria-label="펼치기/접기" aria-expanded="false">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>'
        '</button></div>'
        '<div class="nav-sub"></div></div>'
    )

PATTERN = re.compile(
    r'(<a href="([^"]*?)lakeflow-connect/sftp\.html" class="nav-item">SFTP servers \(SFTP 서버에서 파일 수집\)</a></div></div>)'
)

def patch_text(text: str) -> tuple[str, bool]:
    if 'lakeflow-designer.html' in text:
        return text, False
    m = PATTERN.search(text)
    if not m:
        return text, False
    prefix = m.group(2)  # 예: "../data-engineering/" 또는 "./data-engineering/"
    new_html = new_group_html(prefix)
    return PATTERN.sub(m.group(1) + new_html, text, count=1), True

def main() -> None:
    patched = 0
    skipped = 0
    no_match = 0
    for f in ROOT.rglob('*.html'):
        text = f.read_text(encoding='utf-8')
        if 'lakeflow-designer.html' in text:
            # 새 페이지 자체나 placeholder 가진 페이지
            # placeholder만 가진 페이지는 별도 처리
            if 'SIDEBAR_PLACEHOLDER' in text:
                # 사이드바 채우기는 다른 스크립트에서 처리
                skipped += 1
                continue
            skipped += 1
            continue
        new_text, ok = patch_text(text)
        if ok:
            f.write_text(new_text, encoding='utf-8')
            patched += 1
        else:
            no_match += 1
    print(f'Patched: {patched}')
    print(f'Skipped (already has designer): {skipped}')
    print(f'No SFTP match (skipped): {no_match}')

if __name__ == '__main__':
    main()
