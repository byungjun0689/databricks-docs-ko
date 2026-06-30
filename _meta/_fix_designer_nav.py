#!/usr/bin/env python3
"""Lakeflow Designer 사이드바 항목을 단일 nav-item 으로 변경.

자식 페이지가 없어 펼치기 토글이 비어 있는 문제를 해결한다.
이전: <div class="nav-group nav-group-expandable" ... >...<div class="nav-sub"></div></div>
이후: <a href="...lakeflow-designer.html" class="nav-item">Lakeflow Designer (시각적 데이터 준비)</a>
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 기존 expandable 그룹 패턴 (prefix 캡처)
OLD = re.compile(
    r'<div class="nav-group nav-group-expandable" data-collapsed="true">'
    r'<div class="nav-group-row">'
    r'<a href="([^"]*?)lakeflow-designer\.html" class="nav-group-header">Lakeflow Designer \(시각적 데이터 준비\)</a>'
    r'<button class="nav-group-toggle" type="button" aria-label="펼치기/접기" aria-expanded="false">'
    r'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2\.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>'
    r'</button></div>'
    r'<div class="nav-sub"></div></div>'
)

def patch(text: str) -> tuple[str, bool]:
    m = OLD.search(text)
    if not m:
        return text, False
    prefix = m.group(1)
    new = f'<a href="{prefix}lakeflow-designer.html" class="nav-item">Lakeflow Designer (시각적 데이터 준비)</a>'
    return OLD.sub(new, text, count=1), True

def main() -> None:
    patched = 0
    skipped = 0
    for f in ROOT.rglob('*.html'):
        text = f.read_text(encoding='utf-8')
        new_text, ok = patch(text)
        if ok:
            f.write_text(new_text, encoding='utf-8')
            patched += 1
        else:
            skipped += 1
    print(f'Patched: {patched}, Skipped: {skipped}')

if __name__ == '__main__':
    main()
