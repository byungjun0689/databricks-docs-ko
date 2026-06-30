#!/usr/bin/env python3
"""마스터 사이드바(assets/sidebar.html)를 깊이별로 조정해 모든 페이지에 적용.

각 페이지의 <nav class="sidebar">...</nav> 블록을 깊이에 맞게 변환한 마스터로 교체.

규칙:
  마스터는 depth=1 기준 (href="../X"). 다른 깊이는 prefix 조정:
    depth 0 (index.html):           href="../" → href="./"
    depth 1 (data-engineering/X):   href="../"  그대로
    depth 2 (data-engineering/X/Y): href="../"  → "../../"
    depth 3:                        href="../"  → "../../../"

skip 대상:
  - assets/ 디렉토리 (템플릿 자체)
  - apps/ 디렉토리 (별도 mini-sidebar 사용)
  - _meta/ 디렉토리
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = (ROOT / 'assets' / 'sidebar.html').read_text(encoding='utf-8').strip()

NAV_PATTERN = re.compile(r'<nav class="sidebar">.*?</nav>', re.DOTALL)

def sidebar_for_depth(depth: int) -> str:
    if depth == 0:
        return MASTER.replace('href="../', 'href="./')
    if depth == 1:
        return MASTER
    extra = '../' * (depth - 1)
    return MASTER.replace('href="../', f'href="{extra}../')

def depth_of(p: Path) -> int:
    rel = p.relative_to(ROOT)
    return len(rel.parts) - 1

SKIP_DIRS = {'assets', '_meta'}

def should_skip(p: Path) -> bool:
    rel = p.relative_to(ROOT)
    return rel.parts[0] in SKIP_DIRS

def main() -> None:
    # depth-adjusted 템플릿 미리 캐시
    templates = {d: sidebar_for_depth(d) for d in range(0, 5)}

    # depth 별 미리 렌더한 sidebar-d*.html 도 갱신
    for d in range(0, 4):
        name = 'sidebar-root.html' if d == 0 else f'sidebar-d{d}.html'
        (ROOT / 'assets' / name).write_text(templates[d], encoding='utf-8')
    # sidebar-d3.html
    (ROOT / 'assets' / 'sidebar-d3.html').write_text(templates[3], encoding='utf-8')

    patched = 0
    no_nav = 0
    skipped = 0

    for f in ROOT.rglob('*.html'):
        if should_skip(f):
            skipped += 1
            continue
        text = f.read_text(encoding='utf-8')
        if '<nav class="sidebar">' not in text:
            no_nav += 1
            continue
        d = depth_of(f)
        new_sidebar = templates.get(d, sidebar_for_depth(d))
        new_text = NAV_PATTERN.sub(lambda _: new_sidebar, text, count=1)
        if new_text != text:
            f.write_text(new_text, encoding='utf-8')
            patched += 1

    print(f'Patched: {patched}')
    print(f'No nav (skipped): {no_nav}')
    print(f'Skipped (assets/_meta/apps): {skipped}')

if __name__ == '__main__':
    main()
