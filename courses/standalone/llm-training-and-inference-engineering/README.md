# 大语言模型训练与推理工程

[打开电子教材](index.html)。整门课程封装在单个 HTML 文件中，可完全离线阅读。你将从一条简短提示词出发，沿着完整链路追踪模型训练的全过程，再剖析模型收到一次用户请求后底层发生的每一个步骤：在相同 Token 上对比训练、Prefill 与 Decode 三种计算形态；将单张工作节点的显存精确划分为权重、运行工作区与缓存空间；最后借助包含 100 条请求的长度热力图，检验一项真实的推理服务工程决策。

学习本课程仅要求你使用过提示词与模型对话，无需编程基础、专用硬件或任何云端账号。每节课均配有带推导过程的示例以及可展开核对的随堂思考题。

## 内容编写与构建

可直接编辑本目录下的[课程正文](COURSE.md)、术语表（`GLOSSARY.md`）、参考资料（`RESOURCES.md`）与配图（`reference/diagrams/`）。新增、移动或重命名课程章节时，请同步更新[教学大纲](SYLLABUS.md)中的对应标题，以及[课程元数据](reference/course.json)中的标题和所属专题位置。请按配图在“工作原理”正文中的出现顺序，将其逐一注册到 `reference/course.json`。交付版本的各项检查记录位于[发布评审记录](PUBLICATION-REVIEW.md)，项目规范与设计说明见[需求文档](docs/requirements.md)与[设计文档](docs/design.md)。

构建脚本会自动校验 `SYLLABUS.md` 与目录结构的一致性。请在每节的 **How it works**（工作原理）中将每张配图单独置于一个 Markdown 段落，且图注和文件路径必须与注册信息完全一致；代码块中的图片语法会按字面原样渲染。只要出现遗漏或错位的配图，构建会在覆盖既有电子教材之前主动中止。

在安装 Python 3.10 及以上版本与 `requirements-build.txt` 所列依赖后，于本目录执行 `./build-courses.sh` 即可重新生成并校验 `index.html`。若只想在无写入前提下检查构建产物是否最新，可运行 `python3 -B tools/build_course_html.py --check`。执行 `python3 -B -m unittest discover -s tests -p test_build.py` 会在临时副本上验证全部编写期检查规则；浏览器端渲染检查详见发布评审记录。普通读者只需打开生成的 `index.html` 文件即可阅读全书。
