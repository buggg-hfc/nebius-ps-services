# Where to Go Next

以下可选延伸方向将前沿编程工具与成熟的高阶核函数设计范式结合在一起。它们既不替代 CUDA C++20 实操实验，也不改变已锁定的开发环境或增加课程结业要求。下文中涉及 Python 的工具仅作横向对比阅读；本课程所有实操核函数实现均坚持使用 C++。建议先从 Hopper 高阶设计起步，再横向比较不同抽象层级或新一代硬件架构。

任选其中一个方向，运用本课程建立的工程推理方法去分析一个全新案例，并在对比中严格遵守其声明的适用范围与验证边界。

- **Hopper 线程束特化持久化核函数**

  线程束特化（Warp Specialization）将不同的 Warp 分别专职分配给数据加载与矩阵计算等子任务；持久化（Persistent）设计则让驻留的线程块循环处理多个工作分块，而非完成一个分块便退出。两者结合将双缓冲进一步拓展为对生产者、消费者与工作分发的显式协同调度。
  **深入思考**：究竟是哪一个同步事件证明共享内存缓冲区已经可以安全复用？如果流水线中某一阶段成为瓶颈，整体表现会如何演变？
  **适用范围**：适用于 H100 的成熟 CUTLASS 高阶设计。具体核函数变体依赖特定硬件架构与工具链条件；Hopper 与 Blackwell 的实现并不会采用完全一致的调度方案。
  [研读 CUTLASS Hopper 线程束特化文档](https://docs.nvidia.com/cutlass/latest/media/docs/cpp/efficient_gemm.html#hopper-warp-specialization)。

- **CUDA Tile C++ 与编译器托管分块**

  CUDA Tile 围绕数据分块表达计算，并将大量向线程、数据搬运与异步执行的映射细节交给编译器管理。相比手动编排 SIMT 线程，它提供了一种全新的抽象层级，但并不保证任意代码都会自动变快。这一方向承接本课程可选的分块专题课，进一步探讨跨代可移植性与底层控制力之间的权衡。
  **深入思考**：哪些调优职责转移给了编译器？哪些形状、内存布局与数值精度决策依然必须由开发者亲自把关？
  **适用范围**：CUDA 13.3 引入的新近技术路线，NVIDIA 官方文档已覆盖 Hopper 支持。它属于独立验证的可选工具链路径，不构成对本课程 C++20 基线的强制变更。
  [探索 CUDA Tile 概览](https://developer.nvidia.com/cuda/tile)与[CUDA Tile C++ 编译指南](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/tile-compilation-in-cuda.html)。

- **CuTe DSL 与显式核函数抽象**

  CuTe DSL 是一种基于 Python 的领域特定语言（DSL），通过显式布局（Layout）、张量操作与架构感知原语来描述 GPU 核函数。它让你能够以另一种编写界面，深入研习与 CUTLASS C++ 一脉相承的底层映射决策；需要明确，它并非在 GPU 上直接跑普通即时执行（Eager）Python 代码。
  **深入思考**：与 CUDA Tile 相比，作者在内存布局、异步流水线与矩阵指令选择上保留了多大程度的显式控制权？
  **适用范围**：持续演进的 CUTLASS 生态工具。文档覆盖范围包括 Hopper 线程束组（Warpgroup）操作及独立的 Blackwell 原语，使用前请查阅对应版本的限制说明。此处仅作对比阅读，非 Python 实操实验。
  [阅读 CuTe DSL 概览文档](https://docs.nvidia.com/cutlass/latest/media/docs/pythonDSL/overview.html)。

- **CompileIQ 与编译器配置自动调优**

  CompileIQ 针对特定工作负载自动搜索最优的编译器配置组合。它不改写底层算法，而是系统探索寄存器分配、指令调度等编译器决策对生成机器码的实际影响。合理的基准优化目标必须坚决拒收错误结果，并防止选出只对单一特殊输入形状过拟合的配置。
  **深入思考**：搜索胜出的配置在未参与搜索的留出（Held-out）形状上是否依然正确且有效？其性能收益能否抵消搜索本身的时间成本？
  **适用范围**：随 CUDA 13.3 推出的前沿工具。由于其搜索编排基于 Python，此处仅作延伸阅读。任何评估都必须完整记录编译器版本、GPU 型号、数值校验与可复现计时，切勿预先假定必然提速。
  [阅读 NVIDIA CompileIQ 自动调优介绍](https://developer.nvidia.com/blog/extract-more-kernel-performance-with-nvidia-compileiq-auto-tuning/)。

- **Blackwell 张量内存（TMEM）与第五代矩阵指令**

  Blackwell SM100 架构引入了张量内存（Tensor Memory，TMEM）——一种专供其第五代矩阵乘累加指令（`tcgen05`）使用的片上存储空间。将累加器安放于 TMEM 之中，重塑了矩阵运算、寄存器压力与线程同步之间的关系。这是对《GPU 基础架构与执行原理》中跨代架构对比的指令级延伸。
  **深入思考**：当把一个 Hopper 矩阵核函数迁移到该设计时，哪些关于累加器生命周期与同步屏障的假设必须随之重写？
  **适用范围**：Blackwell 专属架构研究，无法在 H100/SM90 上运行。切勿假设所有 Blackwell 型号都支持全部 SM100 原语；务必选用文档明确记载的架构目标，并严格管理架构专属二进制产物的兼容性边界。
  [研读 tcgen05 编程模型文档](https://github.com/NVIDIA/cutlass/blob/main/media/docs/pythonDSL/mma_docs/tcgen05_programming.rst)。
