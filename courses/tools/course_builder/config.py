"""Course registry and presentation constants."""

from __future__ import annotations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


COURSES = (
    "soperator",
    "gpu-performance-tools",
    "pytorch-gpu-performance-engineering",
    "gpu-fundamentals",
    "gpu-optimizations",
    "llm-training",
    "llm-inference",
    "custom-cuda-kernels",
    "advanced-gpu-communication",
)

# Reading resources include the shared guide, which is not a course package.
CATALOG_GROUPS = (
    (
        "入门起步",
        "先认识集群与调度，再完成实验环境准备",
        "foundations",
        ("soperator", "lab-guide"),
    ),
    (
        "GPU 基础进阶",
        "建议按顺序依次学习",
        "foundations",
        ("gpu-performance-tools", "pytorch-gpu-performance-engineering", "gpu-fundamentals", "gpu-optimizations"),
    ),
    (
        "专题方向",
        "按你的目标方向自由选择",
        "specializations",
        ("llm-training", "llm-inference", "custom-cuda-kernels"),
    ),
    (
        "高级通信实验",
        "双节点 × 八卡 H100 + InfiniBand 互联",
        "",
        ("advanced-gpu-communication",),
    ),
)
CATALOG_ENTRIES = tuple(name for _, _, _, names in CATALOG_GROUPS for name in names)
GUIDE_TITLE = "实验指南（Lab Guide）"


def catalog_destination(name: str) -> str:
    if name not in CATALOG_ENTRIES:
        raise ValueError(f"unknown catalog resource: {name}")
    return "lab-guide.html" if name == "lab-guide" else f"{name}/index.html"


TEXT_TITLE = "Soperator：运行在 Kubernetes 上的 Nebius Slurm 集群"


TEXT_FIELDS = (
    "Objective",
    "How it works",
    "Practice",
    "Mental model",
)


LICENSE_PATH = ROOT.parent / "LICENSE"


CATALOG_COPY = {
    "pytorch-gpu-performance-engineering": (
        "读懂张量计算背后的执行过程",
        "一门配合图示与精简注释示例的 PyTorch 基础阅读课：在进入实操课程前，系统建立形状、算子、显存与 GPU 执行的心智模型。",
        ("追踪张量形状、数据类型与所在设备", "区分零拷贝视图、显存拷贝与归约操作", "识别主机-设备传输与异步完成边界"),
        ("PyTorch", "图示示例", "纯阅读课 · 无需实验集群"),
    ),
    "gpu-performance-tools": (
        "读懂性能剖析证据",
        "面向原生 Slurm 作业、NVIDIA Nsight、PyTorch Profiler 与 Grafana 指标监控的精炼工具参考手册。",
        ("读懂 Profiler 命令与关键参数标志", "区分时间线、硬件计数器与算子汇总视图", "追踪指标从采集到 Grafana 查询的完整链路"),
        ("Nsight", "PyTorch", "工具参考 · 无实验"),
    ),
    "lab-guide": (
        "一次准备，运行全套实验",
        "搭建共享实验环境、提交并运行各门课程的实操实验，并在 Grafana 与 NVIDIA Nsight 中检视测量结果与剖析报告。",
        (
            "准备集群环境与各课程运行时依赖",
            "提交实验作业并精准定位输出产物",
            "浏览 Grafana 仪表盘与 Nsight 报告",
        ),
        ("共享准备", "实验运行", "结果分析"),
    ),
    "advanced-gpu-communication": (
        "追踪多卡与跨机之间的每一个字节",
        "面向 16 张 H100 GPU 的高阶实操实验集：诊断互联通信、调优分布式训练吞吐，并剖析分布式推理服务延迟。",
        (
            "实测 NVLink 与 InfiniBand 通信路径",
            "实现分布式训练的计算与通信重叠",
            "调优 Dynamo 路由策略与 KV Cache 传输",
        ),
        ("16 张 H100", "InfiniBand", "纯实验集"),
    ),
    "soperator": (
        "理解驱动作业运行的集群架构",
        "精炼的 Slurm 与 Soperator 纯文字入门课：从提交资源申请出发，贯通调度机制、作业执行与日志排障全流程。",
        (
            "厘清 Slurm 与 Kubernetes 各自的职责边界",
            "掌握批处理与交互式作业提交命令",
            "准确解读资源申请、队列状态与日志输出",
        ),
        ("Slurm", "Kubernetes", "纯阅读课 · 无实验"),
    ),
    "gpu-fundamentals": (
        "深入理解 GPU 硬件机器模型",
        "在动手优化之前先建立扎实的 GPU 执行心智模型，将上层代码行为与底层硬件微架构精准对应起来。",
        (
            "阐明线程、线程束（Warp）与硬件调度机制",
            "系统推理显存层级、合并访存与数值精度",
            "解读多卡拓扑结构与硬件健康度遥测证据",
        ),
        ("执行模型", "显存层级", "数值精度"),
    ),
    "gpu-optimizations": (
        "将性能测量转化为精准优化决策",
        "掌握可复现的 PyTorch 性能调优方法论：建立基线、定位真瓶颈、每次只做单一改动并再次实测验证。",
        (
            "掌握 GPU 异步执行的正确计时方法",
            "依据 Profiler 证据精准定位核心瓶颈",
            "在等价计算量下客观评估每次优化的收益",
        ),
        ("PyTorch", "性能剖析", "数据搬运"),
    ),
    "llm-training": (
        "理解大语言模型的训练系统全景",
        "将模型的学习目标与支撑大规模训练的底层系统紧密相连，深入探索数值正确性、显存管理、低精度与分布式并行执行。",
        (
            "在工程优化中严格保持目标学习语义等价",
            "系统管理训练显存开销与低精度数值稳定性",
            "剖析分布式通信瓶颈与故障检查点恢复",
        ),
        ("梯度计算", "分布式训练", "容错恢复"),
    ),
    "llm-inference": (
        "追踪一条请求从提示词到生成 Token 的全过程",
        "深入理解大语言模型的自回归生成机制，系统权衡服务容量、首字/字间延迟、吞吐量与输出质量。",
        (
            "讲透 Prefill、Decode 与 KV Cache 的核心机制",
            "准确测量推理延迟（TTFT/TPOT）与吞吐指标",
            "评估动态批处理与在线推理服务调度行为",
        ),
        ("推理服务", "KV Cache", "延迟与吞吐"),
    ),
    "custom-cuda-kernels": (
        "以硬件为编程模型手写 CUDA 算子",
        "学会判断何时值得编写自定义算子，并围绕清晰的正确性与性能基线完成 CUDA C++ 核函数的构建、验证与剖析。",
        (
            "将数学计算精准映射到 GPU 线程与片上存储",
            "从零构建并严格校验 CUDA C++ 自定义核函数",
            "与成熟算子库基线进行客观的性能对比",
        ),
        ("CUDA C++", "核函数设计", "正确性校验"),
    ),
}


COMMON_GUIDES = (
    "README.md",
    "VERSIONS.md",
    "reference/cluster-smoke-test.md",
    "reference/lab-mechanisms.md",
    "reference/benchmark-record.md",
    "reference/evidence-security.md",
    "GLOSSARY.md",
)


SUPPORTING_GUIDES = {"gpu-optimizations": ("reference/tooling-setup.md",)}


GUIDE_LABELS = {
    "README.md": "快速开始",
    "VERSIONS.md": "版本与运行环境",
    "reference/cluster-smoke-test.md": "集群就绪检查",
    "reference/lab-mechanisms.md": "实验机制与结果证据",
    "reference/benchmark-record.md": "基准测试记录表",
    "reference/evidence-security.md": "实验证据与隐私安全",
    "reference/tooling-setup.md": "诊断工具参考",
}


FIELD_CLASSES = {
    "Objective": "lesson-outcome",
    "How it works": "how-it-works",
    "Practice": "practice-links",
    "Mental model": "mental-model",
    "References": "lesson-references",
}


FIELD_DISPLAY_LABELS = {
    "Objective": "学习目标",
    "How it works": "工作原理",
    "Practice": "动手实践",
    "Mental model": "心智模型",
    "References": "参考资料",
}


LESSON_FIELDS = tuple(FIELD_CLASSES)[:-1]


LAB_SECTIONS = (
    "Diagram",
    "Run",
    "Check your results",
)


SHARED_GUIDE_SECTIONS = (
    "How to set up the lab",
    "Lab Preparation",
    "How to run the labs",
    "Browsing Grafana and Nsight Profilers",
)


SHARED_GUIDE_DISPLAY_LABELS = {
    "How to set up the lab": "如何搭建实验环境",
    "Lab Preparation": "实验准备（Lab Preparation）",
    "How to run the labs": "如何运行实验",
    "Browsing Grafana and Nsight Profilers": "使用 Grafana 与 Nsight Profiler 查看结果",
}
