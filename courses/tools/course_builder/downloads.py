"""Small ordinary links to external course downloads; never inline payloads."""

from __future__ import annotations

import html
from pathlib import Path
from .links import link_attributes


def dashboard_pointer() -> str:
    return '<p>可在 <a href="#course-downloads">课程实验结果 ZIP 包</a> 中找到此仪表盘。</p>'


def course_downloads(course: Path) -> str:
    slug = html.escape(course.name, quote=True)
    return (
        '<div id="course-downloads"><h3>下载实验结果</h3>'
        '<p><strong>下载全部实验结果：</strong><br>\n'
        f'<a class="course-download" download="{slug}-lab-results.zip" '
        f'data-asset="lab-results" {link_attributes(f"reference/{course.name}-lab-results.zip", download=True)}>'
        "Grafana 仪表盘、Small 与 Large 结果包</a></p>"
        '<p><strong>搭建实验环境：</strong><br>\n'
        f'<a {link_attributes("../lab-guide.html")}>实验环境搭建指南</a></p></div>'
    )


def lab_results_pointer(course: Path, lab: str) -> str:
    if not any(
        (course / "reference/lab-results" / lab / profile / "manifest.json").is_file()
        for profile in ("small", "large")
    ):
        return ""
    return '<p class="lab-results">Small 与 Large 参考结果均包含在 <a href="#course-downloads">课程实验结果 ZIP 包</a> 中。</p>'
