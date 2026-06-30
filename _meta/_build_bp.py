#!/usr/bin/env python3
"""best-practices 카테고리 깊이 페이지 빌더.

각 페이지의 본문(body_html) 만 별도 파일로 작성한 뒤,
이 스크립트로 사이드바/헤더/푸터를 입혀 최종 HTML 을 만든다.

usage:
    python3 _build_bp.py <body_md_or_html_file> <out_path> <depth> <title> <source_url> <breadcrumb_json>

breadcrumb_json 예:
    [["../../index.html","Databricks 한국어 docs"],["../index.html","모범 사례"],["./deployment-guide.html","배포 가이드"],[null,"Phase 1: 계정 및 아이덴티티"]]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIDEBAR_HTML = (ROOT / "assets" / "sidebar.html").read_text(encoding="utf-8")


def sidebar_for_depth(depth: int) -> str:
    """depth=1 → '../', depth=2 → '../../', depth=3 → '../../../' """
    extra = "../" * (depth - 1)
    if extra == "":
        return SIDEBAR_HTML
    # href="../X" → href="<extra>../X"
    return SIDEBAR_HTML.replace('href="../', f'href="{extra}../')


def build_page(
    *,
    depth: int,
    title_ko: str,
    breadcrumb_links: list,
    source_url: str,
    body_html: str,
    brand_sub: str = "/ 모범 사례",
) -> str:
    assets_prefix = "../" * depth
    sidebar = sidebar_for_depth(depth)
    crumb_lines = []
    n = len(breadcrumb_links)
    for i, (href, label) in enumerate(breadcrumb_links):
        sep = " &raquo;" if i < n - 1 else ""
        if href is None:
            crumb_lines.append(f"          {label}")
        else:
            crumb_lines.append(f'          <a href="{href}">{label}</a>{sep}')
    crumb = "\n".join(crumb_lines)

    return f"""<!DOCTYPE html>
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
{crumb}
        </div>
        <a class="source-link" href="{source_url}" target="_blank" rel="noopener">📖 원문 보기</a>

{body_html}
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


def main():
    if len(sys.argv) != 7:
        print(__doc__)
        sys.exit(1)
    body_file, out_path, depth, title, source_url, crumb_json = sys.argv[1:]
    body = Path(body_file).read_text(encoding="utf-8")
    crumbs = json.loads(crumb_json)
    html = build_page(
        depth=int(depth),
        title_ko=title,
        breadcrumb_links=crumbs,
        source_url=source_url,
        body_html=body,
    )
    Path(out_path).write_text(html, encoding="utf-8")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
