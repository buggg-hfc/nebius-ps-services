"""Shared static page framing and navigation."""

from __future__ import annotations
import html
from .config import CATALOG_ENTRIES, GUIDE_TITLE, LICENSE_PATH, catalog_destination
from .links import link_attributes


def license_footer() -> str:
    """Keep the complete license with each independently saved HTML document."""
    license_text = html.escape(LICENSE_PATH.read_text(encoding="utf-8"))
    return f"""<footer class="license-footer">
<small>© 2026 Nebius B.V. 原文基于 <a href="#license">Apache License 2.0</a> 免费提供用于学习与教育；本页面为中文翻译版本。<br>
第三方资料保留其原有许可。</small>
<details id="license"><summary>许可证与声明</summary>
<pre class="license-text" tabindex="0">{license_text}</pre></details>
</footer>"""


def course_switcher(course_name: str, metadata: dict[str, dict]) -> str:
    if course_name not in CATALOG_ENTRIES:
        raise ValueError(f"unknown catalog resource: {course_name}")
    prefix = "" if course_name == "lab-guide" else "../"
    items = []
    for name in CATALOG_ENTRIES:
        title = html.escape(
            GUIDE_TITLE if name == "lab-guide" else metadata[name]["title"]
        )
        if name == course_name:
            kind = "guide" if name == "lab-guide" else "course"
            kind_zh = "当前指南" if name == "lab-guide" else "当前课程"
            item = f'<span aria-current="page" data-{kind}="{name}">{title}<span class="current-label">{kind_zh}</span></span>'
        else:
            item = f'<a {link_attributes(prefix + catalog_destination(name))}>{title}</a>'
        items.append(f"<li>{item}</li>")
    return f"""<div class="catalog-navigation">
<a class="catalog-home" {link_attributes(prefix + "index.html")}>← 课程总目录</a>
<details class="course-switcher"><summary>全部课程与指南</summary>
<ul>{"".join(items)}</ul></details></div>"""


def page_head(title: str, css: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><link rel="icon" href="data:,"><style>{css}</style></head>"""
