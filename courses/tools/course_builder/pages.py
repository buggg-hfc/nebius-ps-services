"""Compose the catalog, shared guide and declared course profiles."""

from __future__ import annotations
from pathlib import Path
import html
import json
import re
from .markdown import block, markdown_heading_id, slug
from .code import render_code, source_language
from .metadata import (
    catalog_metadata,
    course_metadata,
    executable_sources,
    external_lab_guides,
    lab_guides,
    parse_course,
    parse_references,
    parse_text_course,
    parse_visuals,
    shared_guide_source,
    valid_lesson_fields,
)
from .visuals import detailed_diagram_markup, detailed_visuals, diagram, passive_svg
from .content import (
    course_glossary_markup,
    diagram_block,
    guide_id,
    guide_markup,
    lab_markup,
    lesson_markup,
    next_steps_markup,
    shared_guide_links,
)
from .downloads import course_downloads
from .links import link_attributes
from .shell import course_switcher, license_footer, page_head
from .config import (
    CATALOG_COPY,
    CATALOG_ENTRIES,
    CATALOG_GROUPS,
    COMMON_GUIDES,
    COURSES,
    FIELD_CLASSES,
    FIELD_DISPLAY_LABELS,
    GUIDE_LABELS,
    GUIDE_TITLE,
    LAB_SECTIONS,
    ROOT,
    SHARED_GUIDE_DISPLAY_LABELS,
    SUPPORTING_GUIDES,
    catalog_destination,
)


def supporting_guides_toc(guides: tuple[str, ...]) -> str:
    return "".join(
        f'<li><a href="#{guide_id(path)}">{GUIDE_LABELS[path]}</a></li>'
        for path in guides
        if path != "GLOSSARY.md"
    )


def render_lab_course(course: Path, metadata: dict) -> str:
    # Reuse the same rendering functions; this profile deliberately has no lessons.
    if (course / "COURSE.md").read_text().splitlines()[0] != "# " + metadata["title"]:
        raise ValueError("course title must match canonical metadata")
    guides = lab_guides(course, metadata, 0)
    supporting = COMMON_GUIDES + SUPPORTING_GUIDES.get(course.name, ())
    references = list(
        dict.fromkeys(
            parse_references(course / "RESOURCES.md")
            + [
                item
                for guide in guides
                for item in parse_references(guide["guide_path"])
            ]
            + [
                item
                for name in supporting + ("NEXT-STEPS.md",)
                for item in parse_references(course / name)
            ]
        )
    )
    links = {url: f"#reference-{n}" for n, (_, url) in enumerate(references, 1)}
    links.update({name: "#" + guide_id(name) for name in supporting})
    links["NEXT-STEPS.md"] = "#next-steps"
    links.update(shared_guide_links())
    links.update(
        {
            "reference/labs/" + g["source"].stem + ".md": "#lab-"
            + slug(g["source"].stem)
            for g in guides
        }
    )
    figures = {}
    for entry in json.loads((course / "reference/visual-manifest.json").read_text())[
        "diagrams"
    ]:
        if (
            set(entry) != {"path", "title", "lab", "after"}
            or entry["lab"] not in {g["source"].stem for g in guides}
            or entry["after"] not in LAB_SECTIONS
        ):
            raise ValueError("invalid laboratory diagram ownership")
        path = course / entry["path"]
        if (
            path.is_symlink()
            or not path.resolve().is_relative_to(
                (course / "reference/diagrams").resolve()
            )
            or path.suffix != ".svg"
        ):
            raise ValueError("unsafe laboratory diagram source")
        _, description = passive_svg(course, path)
        entry = dict(
            entry,
            svg=path.read_text(),
            id="detail-" + slug(path.stem),
            description=description,
        )
        figures.setdefault(entry["lab"], {}).setdefault(entry["after"], []).append(
            dict(
                path="../diagrams/" + path.name,
                title=entry["title"],
                markup=detailed_diagram_markup(entry),
            )
        )
    toc = "".join(
        f'<li><a href="#lab-{slug(g["source"].stem)}">{html.escape(g["title"])}</a></li>'
        for g in guides
    )
    body = "".join(
        lab_markup(course, g, [], links, figures.get(g["source"].stem)) for g in guides
    )
    helpers = "".join(
        f'<details><summary>{html.escape(str(p.relative_to(course)))}</summary><pre tabindex="0"><code data-source="{html.escape(str(p.relative_to(course)))}">{render_code(p.read_text(), source_language(str(p)), source=f"{course.name}/{p.relative_to(course)}")}</code></pre></details>'
        for p in sorted((course / "labs").glob("*.py"))
        if not re.match(r"^[0-9]+_", p.name)
    )
    supporting_html = "".join(
        guide_markup(course, name, links, supporting)
        for name in supporting
        if name != "GLOSSARY.md"
    )
    glossary_html = course_glossary_markup(course)
    refs = "".join(
        f'<li id="reference-{n}"><a {link_attributes(url)}>{html.escape(label)}</a></li>'
        for n, (label, url) in enumerate(references, 1)
    )
    title = metadata["title"]
    intro = (course / "COURSE.md").read_text().split("\n", 1)[1]
    css = (ROOT / "tools/course.css").read_text()
    return f"""{page_head(title, css)}
<body class="lab-course"><a class="skip-link" href="#main">跳过导航，直达课程</a><header><h1>{html.escape(title)}</h1><p class="guided-hours">预计引导学习时长：{metadata["estimated_guided_hours"]} 小时</p></header>
<div class="course-layout"><aside><nav id="course-contents" aria-label="课程目录">{course_switcher(course.name, catalog_metadata())}<details open><summary>目录</summary><ul class="section-links"><li><a href="#course-overview">课程概览</a></li></ul><h2>实操实验</h2><ul>{toc}</ul><ul class="section-links"><li><a href="#runtime-sources">完整运行时支持</a></li><li><a href="#supporting-guides">课程指南</a><ul>{supporting_guides_toc(supporting)}</ul></li><li><a href="#next-steps">后续学习方向</a></li><li><a href="#guide-glossary">术语表</a></li><li><a href="#official-references">官方参考资料</a></li></ul></details></nav></aside>
<main id="main"><section id="course-overview"><h2>课程概览</h2>{block(intro, links, source=f"{course.name}/COURSE.md", context="Course overview")}</section><section id="labs"><h2>实操实验</h2>{course_downloads(course)}{body}</section><section id="runtime-sources"><h2>完整运行时支持</h2>{helpers}</section><section id="supporting-guides"><h2>课程指南</h2>{supporting_html}</section>{next_steps_markup(course, links)}{glossary_html}<section id="official-references"><h2>官方参考资料</h2><ol>{refs}</ol></section>{license_footer()}</main></div></body></html>"""


def render_text_course(course: Path, metadata: dict) -> str:
    title, preamble, lessons = parse_text_course(
        course / "COURSE.md", metadata["profile"]
    )
    figures = (
        detailed_visuals(course, len(lessons))
        if metadata["profile"] in ("reference-only", "lessons-only")
        else []
    )
    identities = [
        {"id": n, "title": lesson["title"]} for n, lesson in enumerate(lessons, 1)
    ]
    if metadata["profile"] == "lessons-only" and (
        any(entry["home"] != "lesson" or len(entry["lessons"]) != 1 for entry in figures)
        or {entry["lessons"][0] for entry in figures} != set(range(1, len(lessons) + 1))
    ):
        raise ValueError("lessons-only course needs a primary contextual diagram in every lesson")
    if title != metadata["title"] or identities != metadata["lessons"]:
        raise ValueError(
            "text title and lesson identities must match canonical metadata"
        )
    links = {"NEXT-STEPS.md": "#next-steps"}
    links.update(
        {
            "#"
            + markdown_heading_id(
                f"{n}. {lesson['title']}"
            ): f"#lesson-{n}-{slug(lesson['title'])}"
            for n, lesson in enumerate(lessons, 1)
        }
    )
    lesson_toc, lesson_html = [], []
    for number, lesson in enumerate(lessons, 1):
        anchor = f"lesson-{number}-{slug(lesson['title'])}"
        heading = html.escape(lesson["title"])
        lesson_toc.append(f'<li><a href="#{anchor}">{heading}</a></li>')
        sections = "".join(
            f'<div class="{FIELD_CLASSES[field]}"><h3>{html.escape(FIELD_DISPLAY_LABELS.get(field, field))}</h3>'
            + (
                diagram_block(
                    lesson[field],
                    [
                        dict(
                            path=entry["path"],
                            title=entry["title"],
                            markup=detailed_diagram_markup(entry),
                        )
                        for entry in figures
                        if entry["lessons"][0] == number and entry["after"] == field
                    ],
                    links,
                    source=f"{course.name}/COURSE.md",
                    context=f"lesson {number}: {lesson['title']} / {field}",
                    prefix=f"lesson-{number}-",
                    heading_offset=0,
                )
                if figures
                else block(
                    lesson[field], links, source=f"{course.name}/COURSE.md",
                    context=f"lesson {number}: {lesson['title']} / {field}",
                    heading_offset=0,
                )
            )
            + "</div>"
            for field in lesson
            if field != "title"
        )
        lesson_html.append(
            f'<section class="lesson" id="{anchor}"><h2>{number}. {heading}</h2>{sections}</section>'
        )
    references = parse_references(course / "RESOURCES.md")
    refs = "".join(
        f'<li id="reference-{n}"><a {link_attributes(url)}>{html.escape(label)}</a></li>'
        for n, (label, url) in enumerate(references, 1)
    )
    guide_toc = (
        '<li><a href="#next-steps">后续学习方向</a></li>'
        '<li><a href="#guide-glossary">术语表</a></li>'
        '<li><a href="#official-references">官方参考资料</a></li>'
    )
    guide_html = (
        next_steps_markup(course, shared_guide_links())
        + course_glossary_markup(course)
        + '<section id="official-references"><h2>官方参考资料</h2><ol>'
        + refs
        + "</ol></section>"
    )
    css = (ROOT / "tools/course.css").read_text(encoding="utf-8")
    return f"""{page_head(title, css)}
<body class="text-course"><a class="skip-link" href="#main">跳过导航，直达课程</a>
<header><h1>{html.escape(title)}</h1><p class="guided-hours">预计引导学习时长：{metadata["estimated_guided_hours"]} 小时</p></header>
<div class="course-layout"><aside><nav id="course-contents" aria-label="课程目录">{course_switcher(course.name, catalog_metadata())}<details open><summary>目录</summary>
<ul class="section-links"><li><a href="#course-overview">课程概览</a></li></ul><h2>课程列表</h2><ol>{"".join(lesson_toc)}</ol>
<h2>参考与延伸阅读</h2><ul class="section-links">{guide_toc}</ul></details></nav></aside>
<main id="main"><section id="course-overview"><h2>课程概览</h2>{block(preamble, source=f"{course.name}/COURSE.md", context="Course overview")}</section>
{"".join(lesson_html)}{guide_html}{license_footer()}</main></div></body></html>"""


def render_shared_guide() -> str:
    text = shared_guide_source()
    # README-only navigation and attribution have their own HTML presentation.
    # Match only these exact boundaries so instructional prose is preserved.
    text = re.sub(
        r"(## How to set up the lab\n\n)\[[^\]]+\]\(https://(?:nebius|buggg-hfc)\.github\.io/nebius-ps-services/courses/lab-guide\.html\)[。.]?\n\n",
        r"\1",
        text,
        count=1,
    )
    text = re.sub(
        r"\n\n© 2026 Nebius B\.V\.[^\n]*\[Apache License 2\.0\]\(\.\./LICENSE\)[。.]?$",
        "",
        text,
    )
    _, _, rest = text.partition("\n")
    chunks = re.split(r"^## (.+)\n", rest, flags=re.MULTILINE)
    links = {name + "/README.md": name + "/index.html" for name in COURSES}
    links["lab-guide.html"] = "#main"
    for name in COURSES:
        course = ROOT / name
        for heading in re.findall(
            r"^#{2,3} (.+)$", (course / "README.md").read_text(), re.M
        ):
            anchor = slug(heading)
            links[f"{name}/README.md#{anchor}"] = (
                f"{name}/index.html#guide-readme-{anchor}"
            )
        for source in executable_sources(course) if (course / "labs").is_dir() else ():
            links[f"{name}/reference/labs/{source.stem}.md"] = (
                f"{name}/index.html#lab-{slug(source.stem)}"
            )
    links["skills/run-labs/SKILL.md"] = (
        "https://github.com/nebius/nebius-ps-services/blob/main/courses/skills/run-labs/SKILL.md"
    )
    links["../LICENSE"] = "#license"
    body = block(chunks[0], links, source="README.md", context="Introduction", images=True)
    toc = ""
    for heading, content in zip(chunks[1::2], chunks[2::2], strict=True):
        anchor = slug(heading)
        display_heading = SHARED_GUIDE_DISPLAY_LABELS.get(heading, heading)
        rendered = block(content, links, source="README.md", context=heading, images=True)
        # Standalone guide headings retain their authored levels.
        rendered = re.sub(
            r"<(/?)h([5-6])(?=[ >])", lambda m: f"<{m[1]}h{int(m[2]) - 2}", rendered
        )
        # Read actual rendered headings so fenced examples cannot become TOC links.
        subsections = "".join(
            f'<li><a href="#{target}">{title}</a></li>'
            for target, title in re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', rendered)
        )
        children = f"<ul>{subsections}</ul>" if subsections else ""
        toc += f'<li><a href="#{anchor}">{html.escape(display_heading)}</a>{children}</li>'
        body += f'<section id="{anchor}"><h2>{html.escape(display_heading)}</h2>{rendered}</section>'
    css = (ROOT / "tools/course.css").read_text(encoding="utf-8")
    return f"""{page_head(GUIDE_TITLE + " | GPU 性能工程系列课程", css)}
<body class="text-course"><a class="skip-link" href="#main">跳过导航，直达指南</a><header><h1>{GUIDE_TITLE}</h1></header>
<div class="course-layout"><aside><nav aria-label="实验指南目录">{course_switcher("lab-guide", catalog_metadata())}<details open><summary>目录</summary><ul>{toc}</ul></details></nav></aside><main id="main">{body}{license_footer()}</main></div></body></html>"""


def render_catalog() -> str:
    metadata = catalog_metadata()
    cards = {}
    path_groups = []
    collection_groups = []
    for number, name in enumerate(CATALOG_ENTRIES, 1):
        guide = name == "lab-guide"
        title = html.escape(GUIDE_TITLE if guide else metadata[name]["title"])
        hours = (
            "共享指南"
            if guide
            else f"预计 {metadata[name]['estimated_guided_hours']} 小时引导学习"
        )
        eyebrow, introduction, outcomes, tags = CATALOG_COPY[name]
        prerequisite = (
            "从这里开始 · 需具备基础 Linux 知识；无需集群环境"
            if name == "soperator"
            else "运行实验前请先阅读；仅阅读课程无需搭建环境"
            if guide
            else "完整路线：GPU 基础 + 性能优化 + 对应的训练或推理基础（或同等水平）。GPU 基础第 12 课：先做实验 02，再做实验 08。两者均需 16 张 H100 GPU"
            if name == "advanced-gpu-communication"
            else "建议在进入 GPU 基础与实操实验前阅读；无需集群环境"
            if name == "gpu-performance-tools"
            else "需具备基础 Python 知识；建议在学习 GPU 基础前阅读；无需 GPU"
            if name == "pytorch-gpu-performance-engineering"
            else "建议在开始实验前先阅读《GPU 性能工具参考》和《PyTorch GPU 性能工程基础》"
            if name == "gpu-fundamentals"
            else "前置要求：GPU 基础"
            if name == "gpu-optimizations"
            else "前置要求：GPU 基础 + GPU 性能优化"
        )
        outcome_items = "".join(f"<li>{html.escape(item)}</li>" for item in outcomes)
        tag_items = "".join(f"<span>{html.escape(tag)}</span>" for tag in tags)
        cards[name] = f"""<article class="course-card resource-{name}" id="{name}">
<div class="card-top"><span class="course-number">{number:02d}</span><span class="course-hours">{hours}</span></div>
<p class="card-eyebrow">{html.escape(eyebrow)}</p><h3>{title}</h3>
<p class="course-description">{html.escape(introduction)}</p>
<ul class="course-outcomes">{outcome_items}</ul>
<div class="course-tags" aria-label="主题标签">{tag_items}</div>
<div class="card-bottom"><p class="prerequisite">{prerequisite}</p>
<a class="course-link" {link_attributes(catalog_destination(name))} aria-label="阅读 {title}">{"阅读指南" if guide else "进入课程"} <span aria-hidden="true">↗</span></a></div>
</article>"""
    path_labels = {
        "soperator": "Soperator",
        "lab-guide": GUIDE_TITLE,
        "advanced-gpu-communication": "高级通信实验",
    }
    for group_number, (label, description, grid_class, names) in enumerate(
        CATALOG_GROUPS, 1
    ):
        path_items = []
        for name in names:
            number = CATALOG_ENTRIES.index(name) + 1
            title = html.escape(
                path_labels[name] if name in path_labels else metadata[name]["title"]
            )
            purpose = html.escape(CATALOG_COPY[name][0])
            path_items.append(
                f'<li value="{number}"><span class="path-step" aria-hidden="true">{number:02d}</span><a href="#{name}">{title}<small>{purpose}</small></a></li>'
            )
        path_groups.append(
            f'<p class="path-group-label">{html.escape(label)} · {html.escape(description)}</p><ol class="path-foundations path-group-{grid_class or "advanced"}" start="{CATALOG_ENTRIES.index(names[0]) + 1}">{"".join(path_items)}</ol>'
        )
        collection_groups.append(
            f'<div class="collection-label"><span>{group_number:02d} / {html.escape(label)}</span><p>{html.escape(description)}</p></div><div class="course-grid {grid_class}">{"".join(cards[name] for name in names)}</div>'
        )
    css = (ROOT / "tools/catalog.css").read_text(encoding="utf-8")
    lab_count = sum(len(item.get("labs", [])) for item in metadata.values())
    return f"""<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="八门免费的 Nebius GPU 性能工程课程、一套高级多卡通信实验集与一份共享实验指南：系统掌握 Slurm、PyTorch、GPU 架构、大语言模型与自定义 CUDA 算子。">
<title>GPU 性能工程系列课程 | Nebius（中文版）</title><link rel="icon" href="data:,">
<style>{css}</style></head>
<body><a class="skip-link" href="#main">跳过导航，直达课程列表</a>
<div class="site-header"><a class="wordmark" {link_attributes("../index.html")} aria-label="Nebius 平台服务首页">nebius<span>courses</span></a>
<nav aria-label="主导航"><a href="#catalog">探索课程</a><a href="#learning-path">学习路径</a><a {link_attributes("https://github.com/buggg-hfc/nebius-ps-services")}>GitHub <span aria-hidden="true">↗</span></a></nav></div>
<main id="main"><header class="hero">
<div class="hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span> 洞悉底层系统，读懂性能结果。</p>
<h1>GPU 性能<br><span>工程系列课程</span></h1>
<p class="hero-description">从 Slurm 与 Soperator 起步，随后在进入《GPU 基础》前阅读《GPU 性能工具参考》与《PyTorch GPU 性能工程基础》。在动手运行实操实验之前，借助《实验指南》同步源码、一条命令完成软件准备并核对就绪摘要。完成《GPU 性能优化》后，即可按需深入大语言模型训练、推理或自定义 CUDA 算子专题，最后在 16 张 H100 GPU 上完成高级多卡通信实验。</p>
<div class="hero-actions"><a class="button primary" {link_attributes("soperator/index.html")}>从 Soperator 开始 <span aria-hidden="true">↗</span></a><a class="button secondary" {link_attributes("lab-guide.html")}>环境准备与实验指南 <span aria-hidden="true">→</span></a></div>
<p class="platform-note">GPU 性能工程 · Linux · Slurm</p></div>
<aside class="learning-map" id="learning-path" aria-labelledby="path-title">
<div class="map-heading"><p class="eyebrow">推荐学习路径</p><span class="map-count">共 {len(CATALOG_ENTRIES)} 项资源</span></div>
<h2 id="path-title">打牢基础，<br>再选方向。</h2>
{"".join(path_groups)}
<p class="path-note">Soperator 介绍了贯穿全套课程的 Slurm 核心概念。接着阅读《GPU 性能工具参考》熟悉命令与 Profiler 解读，再通过《PyTorch GPU 性能工程基础》掌握张量操作与 GPU 执行机制，随后直接进入《GPU 基础》及实操实验。三个专题方向相互独立，完成基础与优化课程后即可任选其一。《GPU 基础》第 12 课会在已就绪且通过验收的 16 卡 H100 集群上进入<a href="#advanced-gpu-communication">高级通信实验</a>（先做实验 02，通过后再做实验 08）。完整高级路线衔接基础、优化及对应训练或推理课程（或同等水平），从实验 01 起步。</p></aside>
</header>
<div class="catalog-facts" aria-label="课程目录概览"><p><strong>{len(COURSES) - 1}</strong> 门课程</p><p><strong>1</strong> 套高级实验集</p><p><strong>1</strong> 份共享实验指南</p><p class="fact-note">{lab_count} 个实操实验。<br>全部免费阅读。</p></div>
<section id="catalog" class="catalog-section" aria-labelledby="catalog-title"><div class="section-heading"><div><p class="eyebrow">全部课程资源</p><h2 id="catalog-title">建立底层认知，<br>付诸工程实践。</h2></div><p>从基础模块循序渐进，再围绕你的实际工作负载深入对应专题。</p></div>
{"".join(collection_groups)}</section>
<section class="approach" aria-labelledby="approach-title"><div><p class="eyebrow">从原理解析到实验证据</p><h2 id="approach-title">学原理 · 做实验 · 析证据</h2><p>五门核心 GPU 实操课程将原理解析与动手实验紧密结合；《Soperator》通过纯文本与命令示例拆解集群调度；《GPU 性能工具参考》在动手实验前先带你读懂性能剖析器与关键指标（无需实验）；《PyTorch GPU 性能工程基础》借助图示与注释代码培养张量计算直觉；高级通信实验集则通过完整实操实验磨砺多卡与跨机通信技能。</p></div>
<ol><li><span>01</span><div><h3>理解底层机制</h3><p>从核心定义、心智模型与架构图示切入。</p></div></li><li><span>02</span><div><h3>亲手完成实验</h3><p>核对前置条件、研读实验代码并运行提供的实操实验。</p></div></li><li><span>03</span><div><h3>解读测量证据</h3><p>校验结果正确性、解读实测数据并决定下一步排查方向。</p></div></li></ol></section>
<p class="environment-note">全部课程均可在浏览器中直接阅读。《Soperator》、《GPU 性能工具参考》与《PyTorch GPU 性能工程基础》无需 GPU 集群即可学习。其余实操课程的实验请在文档说明的 Linux 与 Slurm 环境中，配合指定硬件、依赖与就绪检查运行。</p>
{license_footer()}</main></body></html>"""


def render_course(course_name: str) -> str:
    course = ROOT / course_name
    if course_metadata(course).get("profile") in ("text-only", "reference-only", "lessons-only"):
        return render_text_course(course, course_metadata(course))
    if course_name == "advanced-gpu-communication":
        return render_lab_course(course, course_metadata(course))
    canonical_title, preamble, lessons = parse_course(course / "COURSE.md")
    for lesson in lessons:
        if not valid_lesson_fields(list(lesson)[1:]) or any(
            not value.strip() for value in lesson.values()
        ):
            raise ValueError(
                "every lesson needs Objective, How it works, Practice, Mental model and optional References in order"
            )
    metadata = course_metadata(course)
    advanced = set(metadata["advanced_lessons"])
    if any(n > len(lessons) for n in advanced):
        raise ValueError("advanced route refers to a missing lesson")
    lesson_sequence = [
        (n, item) for n, item in enumerate(lessons, 1) if n not in advanced
    ] + [(n, lessons[n - 1]) for n in metadata["advanced_lessons"]]
    title = metadata["title"]
    if canonical_title != title:
        raise ValueError("course title must match canonical metadata")
    visuals = parse_visuals(course / "reference/visual-plan.md")
    detailed = detailed_visuals(course, len(lessons))
    if any(visual.lesson > len(lessons) for visual in visuals):
        raise ValueError("overview diagram placement points to a missing lesson")
    authored_labs = lab_guides(course, metadata, len(lessons))
    external_labs = external_lab_guides(metadata, len(lessons))
    guides = COMMON_GUIDES + SUPPORTING_GUIDES.get(course_name, ())
    references = list(
        dict.fromkeys(
            parse_references(course / "RESOURCES.md")
            + parse_references(course / "NEXT-STEPS.md")
            + [item for guide in guides for item in parse_references(course / guide)]
            + [
                item
                for guide in authored_labs
                for item in parse_references(guide["guide_path"])
            ]
        )
    )
    reference_links = {
        url: f"#reference-{index}" for index, (_label, url) in enumerate(references, 1)
    }
    reference_links.update({path: "#" + guide_id(path) for path in guides})
    reference_links["NEXT-STEPS.md"] = "#next-steps"
    for number, lesson in enumerate(lessons, 1):
        source_anchor = "#" + markdown_heading_id(f"{number}. {lesson['title']}")
        target = "#" + slug(lesson["title"])
        reference_links[source_anchor] = target
        reference_links["../COURSE.md" + source_anchor] = target
    primer_html = ""
    reference_links.update(shared_guide_links())
    reference_links.update(
        {
            guide["guide_path"].relative_to(course).as_posix(): "#lab-"
            + slug(guide["source"].stem)
            for guide in authored_labs
        }
    )

    reference_links.update({item["reference"]: item["href"] for item in external_labs})

    def lesson_links(rows):
        return "".join(
            f'<li value="{number}"><a href="#{slug(item["title"])}">{html.escape(item["title"])}</a></li>'
            for number, item in rows
        )

    lesson_toc = lesson_links(
        [(n, item) for n, item in lesson_sequence if n not in advanced]
    )
    if advanced:
        lesson_toc += (
            '<li><a href="#advanced-fabric-track">进阶专题：16 卡 H100 互联集群</a><ul>'
            + lesson_links([(n, item) for n, item in lesson_sequence if n in advanced])
            + "</ul></li>"
        )
    advanced_labs = {
        guide["source"].stem
        for guide in authored_labs
        if all(n in advanced for n in guide["lessons"])
    }
    route_positions = {
        number: position for position, number in enumerate(metadata["advanced_lessons"])
    }
    authored_labs.sort(
        key=lambda guide: (
            guide["source"].stem in advanced_labs,
            min(route_positions.get(n, -1) for n in guide["lessons"])
            if guide["source"].stem in advanced_labs
            else -1,
        )
    )
    lab_toc = ""
    for route in (False, True):
        entries = [
            guide
            for guide in authored_labs
            if (guide["source"].stem in advanced_labs) == route
        ]
        if entries:
            lab_toc += "".join(
                f'<li><a href="#lab-{slug(guide["source"].stem)}">{html.escape(guide["title"])}</a></li>'
                for guide in entries
            )
    guides_toc = supporting_guides_toc(guides)
    inline_figures: dict[int, dict[str, list[dict]]] = {}
    lab_figures: dict[str, dict[str, list[dict]]] = {}
    labs_by_stem = {guide["source"].stem: guide for guide in authored_labs}

    def place(
        home: str, lesson: int, after: str, path: str, title: str, markup: str
    ) -> None:
        if home == "lesson":
            if after not in lessons[lesson - 1]:
                raise ValueError("diagram placement points to a missing lesson field")
            destination = inline_figures.setdefault(lesson, {})
        else:
            stem = home.removeprefix("lab:")
            if stem not in labs_by_stem or lesson not in labs_by_stem[stem]["lessons"]:
                raise ValueError("diagram lab home must include its primary lesson")
            destination = lab_figures.setdefault(stem, {})
            if not path.startswith("#"):
                path = "../diagrams/" + Path(path).name
        destination.setdefault(after, []).append(
            dict(path=path, title=title, markup=markup)
        )

    for index, visual in enumerate(visuals, 1):
        place(
            visual.home,
            visual.lesson,
            visual.after,
            f"#diagram-{index}-{slug(visual.title)}",
            visual.title,
            diagram(visual, index),
        )
    for entry in detailed:
        place(
            entry["home"],
            entry["lessons"][0],
            entry["after"],
            entry["path"],
            entry["title"],
            detailed_diagram_markup(entry),
        )
    for number in range(1, len(lessons) + 1):
        if not inline_figures.get(number, {}).get("How it works"):
            raise ValueError(
                f"Lesson {number} needs a core diagram inside How it works"
            )
    advanced_heading = '<section id="advanced-fabric-track" class="route-heading"><h2>多卡与跨机高性能通信进阶</h2><p>请准备一套独立的双节点集群，每节点配备 8 张 H100 GPU（共 16 卡），并确认节点内具备 NVLink/NVSwitch、节点间具备 InfiniBand 互联。基础实验使用的两台单卡工作节点通过 TCP/IP 通信，其通信耗时不能代表高速互联调优场景。部分机制验证实验会在该进阶集群上刻意使用 2 个 Rank 运行。</p></section>'
    lesson_html = "\n".join(
        (
            advanced_heading
            if advanced and index == metadata["advanced_lessons"][0]
            else ""
        )
        + lesson_markup(
            item,
            index,
            reference_links,
            [
                (entry["title"], entry["id"])
                for entry in detailed
                if index
                in (
                    entry["lessons"]
                    if entry["home"] != "lesson"
                    else entry["lessons"][1:]
                )
            ]
            + [
                (visual.title, f"diagram-{visual_index}-{slug(visual.title)}")
                for visual_index, visual in enumerate(visuals, 1)
                if visual.home != "lesson" and visual.lesson == index
            ],
            inline_figures.get(index),
            [
                guide
                for guide in authored_labs + external_labs
                if index in guide["lessons"]
            ],
            source=f"{course.name}/COURSE.md",
        )
        for index, item in lesson_sequence
    )
    labs_html = "\n".join(
        lab_markup(
            course,
            guide,
            lessons,
            reference_links,
            lab_figures.get(guide["source"].stem),
        )
        for guide in authored_labs
    )
    extensions_html = (
        '<div class="optional-study"><h3>可选延伸学习</h3><ul>'
        + "".join(f"<li>{html.escape(topic)}</li>" for topic in metadata["extensions"])
        + "</ul></div>"
        if metadata["extensions"]
        else ""
    )
    guides_html = "\n".join(
        guide_markup(course, path, reference_links, guides + ("NEXT-STEPS.md",))
        for path in guides
        if path != "GLOSSARY.md"
    )
    glossary_html = course_glossary_markup(course)
    next_steps_html = next_steps_markup(course, reference_links)
    refs_html = "\n".join(
        f'<li id="reference-{index}"><a {link_attributes(url)}>{html.escape(label)}</a></li>'
        for index, (label, url) in enumerate(references, 1)
    )
    css = (ROOT / "tools/course.css").read_text(encoding="utf-8")
    return f"""{page_head(title, css)}
<body><a class="skip-link" href="#main">跳过导航，直达课程</a>
<header><h1>{html.escape(title)}</h1><p class="guided-hours">预计引导学习时长：{metadata["estimated_guided_hours"]} 小时</p></header>
<div class="course-layout"><aside>
<nav id="course-contents" aria-label="课程目录">{course_switcher(course_name, catalog_metadata())}<details open><summary>目录</summary>
<ul class="section-links"><li><a href="#course-overview">课程概览</a></li><li><a href="#course-contract">如何使用本课程</a></li></ul>
<h2>课程列表</h2><ol>{lesson_toc}</ol>
<h2>实践与参考</h2><ul class="section-links"><li><a href="#labs">实操实验</a><details><summary>浏览实验列表</summary><ul>{lab_toc}</ul></details></li>
<li><a href="#supporting-guides">课程指南</a><ul>{guides_toc}</ul></li><li><a href="#next-steps">后续学习方向</a></li><li><a href="#guide-glossary">术语表</a></li><li><a href="#official-references">官方参考资料</a></li></ul>
</details></nav></aside><main id="main">
<section id="course-overview"><h2>课程概览</h2>{block(preamble, reference_links, source=f"{course.name}/COURSE.md", context="Course overview")}</section>
<section id="course-contract"><h2>如何使用本课程</h2><div class="course-contract"><div><h3>学习原理（Learn）</h3><p>先阅读学习目标与原理解析，再借助心智模型复盘核心机制。在点开动手实践链接之前，先尝试用自己的话讲清楚这项技术是什么、为何有用以及如何工作。</p></div><div><h3>动手实践（Practice）</h3><p>按照<a {link_attributes("../lab-guide.html#lab-preparation")}>实验准备（Lab Preparation）</a>中的说明，用一条命令准备好可用的实验软件环境，并在提交实验前检查就绪摘要。每个实操实验都会说明目标与概念，给出运行命令与对比维度。解读性能前请务必先核对结果正确性。</p></div><div><h3>复盘证据（Review）</h3><p>结合正确性校验、多次重复测量结果与性能剖析器观测数据进行综合分析。遇到需要再确认的术语或组件关系时，可随时查阅术语表与详细图示。</p><p>建议使用基准测试记录表记录当前环境已验证的结论，以及尚待进一步测试的问题。</p></div></div>{extensions_html}</section>
{primer_html}
{lesson_html}
<section id="labs"><h2>实操实验</h2>{course_downloads(course)}{labs_html}</section>
<section id="supporting-guides"><h2>课程指南</h2>{guides_html}</section>
{next_steps_html}
{glossary_html}
<section id="official-references"><h2>官方参考资料</h2><ol>{refs_html}</ol></section>
{license_footer()}
</main></div></body></html>"""
