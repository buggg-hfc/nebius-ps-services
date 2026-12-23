# Where to Go Next

以下可选延伸阅读方向结合了近期技术演进与经典进阶概念，它们既不是新增必修课，也不构成实验要求。本课程本身依然立足于 H100 平台。在独立环境中尝试之前，请务必查阅所附链接中的软件版本与硬件前置条件：官方文档介绍某项特性，并不代表该特性已在本课程环境中通过验收。建议先从架构对比入手，再结合你实际面对的系统挑选后续主题。

任选一个方向，试着用本课程建立的分析框架去审视一个新案例，并在对比中始终坚守其声明的适用范围与验收边界。

- **Blackwell 架构与可迁移的性能推理**

  Blackwell 是更新一代的 NVIDIA GPU 架构，沿用了 CUDA 执行模型，但在硬件资源上限、显存容量与受支持算子指令方面有所演进。将其调优指南与 Hopper 对照阅读，能帮助你辨别哪些原则（例如数据局部性与延迟隐藏）具有跨代生命力，而哪些调优决策仅针对特定芯片。
  **思考与探究**：当把一份 H100 占用率或 Roofline 推导迁移到某款具体 Blackwell GPU 时，哪些假设必须替换？
  **适用范围**：新一代硬件架构对比，而非 H100 功能升级；不同计算能力的 Blackwell 型号其物理资源配置也并不完全一致。
  [阅读 NVIDIA Blackwell 调优指南](https://docs.nvidia.com/cuda/blackwell-tuning-guide/)。

- **Vera Rubin 与机柜级规模计算**

  NVIDIA 的 Vera Rubin 平台将 CPU、GPU 与高速互连整合为更大尺度的计算系统：其 NVLink 6 互联架构在纵向扩展（Scale-Up）域内连接多卡，网络技术则负责机柜间的横向扩展（Scale-Out）。这能将你在本课程中学到的拓扑词汇，从单卡视角延伸至机柜级系统架构。
  **思考与探究**：哪些通信流量可以留在纵向扩展域内部消化，哪些必须跨越外部网络边界？
  **适用范围**：厂商前沿平台演进方向；具体硬件规格、部署可用性与物理拓扑需单独核验。两台独立的 H100 节点无法复现该平台行为。
  [了解 NVIDIA Vera Rubin 平台](https://www.nvidia.com/en-us/data-center/technologies/rubin/)。

- **统一内存（Unified Memory）、HMM 与硬件一致性**

  统一内存为 CPU 与 GPU 提供了共享的单一内存编程视图。异构内存管理（HMM，Heterogeneous Memory Management）是 Linux 内核提供的协同机制，让受支持的 GPU 能够直接访问进程分配的普通系统内存。而在 Grace Hopper 等系统上，硬件一致性（Hardware Coherence）可通过硬件协议在平台内存规则下维持 CPU 与 GPU 共享数据视图的一致性。页（Page）是虚拟内存系统管理的固定大小区域；页迁移（Page Migration）会将页面的物理承载位置在不同内存间搬移，而远程访问（Remote Access）则在不搬移数据的前提下直接跨互连读取——这两种机制的代价截然不同。统一的地址空间绝不意味着所有访问都一样快：数据放置位置与互连带宽依然起决定性作用。
  **思考与探究**：在性能剖析中，如何区分本地 GPU 显存访问、跨互连远程访问与按需页迁移？
  **适用范围**：平台支持持续演进的经典概念。HMM 依赖匹配的操作系统与驱动配置；一台普通 H100 主机并不等同于 Grace Hopper 系统。
  [深入学习 CUDA 统一内存](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/unified-memory.html)。

- **CUDA Python 1.0 与显式运行时控制**

  CUDA Python 将底层 CUDA 能力直接暴露给 Python 生态。其 1.0 版本进一步完善了位于张量框架之下的低层通路，使应用程序可以通过 `cuda.core` 等组件显式管理设备、流、显存与 CUDA Graph。理解这一层有助于看清 PyTorch 在幕后为你默默承担了哪些管理职责。
  **思考与探究**：当两个 Python 库共享同一块设备内存分配时，谁拥有这块内存及其生命周期管理权？
  **适用范围**：近期软件生态演进方向，发布于 NVIDIA 2026 年 5 月 26 日的 CUDA 13.3 公告。具体软件依赖包、Toolkit 与驱动要求仍需逐项核查；本课程无需为此变更任何既有依赖。
  [阅读 CUDA Python 发布概览](https://developer.nvidia.com/blog/nvidia-cuda-13-3-enhances-gpu-development-with-tile-programming-in-c-compiler-autotuning-and-python-updates)。

- **GPU 机密计算与远程证明（Attestation）**

  机密计算（Confidential Computing）旨在保护数据在“使用与计算过程中”的机密性，而不仅仅覆盖静态存储或网络传输阶段。远程证明（Attestation）则在工作负载信任设备之前，核验关于设备身份与安全状态的密码学证据。这为本课程建立的运维健康模型增加了一道安全边界：一台“硬件健康”的 GPU 与一个“可信执行环境”是两项截然不同的安全声明。
  **思考与探究**：通过 GPU 远程证明能够确证哪些事实？哪些应用层或宿主机层面的安全风险依然处于该证明边界之外？
  **适用范围**：工具链持续演进的进阶安全主题。Hopper 架构已提供受支持的机密计算配置，但依赖经完整验收的机密计算平台；请勿为了本次阅读练习而修改集群安全模式。
  [研读 NVIDIA GPU 远程证明文档](https://docs.nvidia.com/attestation/attestation-client-tools-sdk/latest/gpu_and_switch_attestation.html)。
