# Where to Go Next

这些可选延伸方向拓展了本训练课程的知识边界，但不会增加必做实验、不会更改 H100 教学环境，也不暗示生产级大规模验证。其中既包含前沿工具链，也涵盖实现仍在演进的经典课题。建议从模型互操作性或低精度数值配方起步；待你能清晰阐述本课程的检查点与并行切分机制后，再进一步研读分布式专题。

挑选一个方向，将本课程建立的工程推理方法应用到新场景中，并在对比分析时严格保留各自声明的适用范围与验证边界。

- **Megatron Bridge 与检查点互操作性**

  Megatron Bridge 通过检查点格式转换与训练配方，将 Hugging Face 模型表示与 Megatron Core 的分布式训练表示衔接起来。迁移模型远不止拷贝张量文件：模型配置、参数命名映射以及并行切分布局都必须保证底层数学计算完全等价。
  **探索思考**：需要设计哪些配置校验与数值验证，才能证明将模型转换为 Megatron 格式再转换回原格式后计算行为保持不变？
  **适用范围**：仍在快速演进的 NVIDIA 工具链；文档记录 0.5.0 版本发布于 2026 年 6 月 22 日。转换支持度与显存需求因模型而异，公开配方未必能在单张或两张 H100 上装下。
  [了解 Megatron Bridge 文档](https://docs.nvidia.com/nemo/megatron-bridge/latest/)。

- **分块缩放低精度训练**

  一套完整的低精度配方不仅包含数据类型，还规定了缩放策略、舍入方式以及前向与反向张量的数值表示。分块缩放（Block-scaled）格式为细粒度数值块分配独立缩放因子，由此引入了额外的元数据与内存布局决策。该专题将 FP8 课时的分析延伸至数值精度、张量转置与缓冲区存储之间的关系。
  **探索思考**：为何对分块缩放张量执行转置往往需要重新量化，哪些新增缓冲区必须计入训练显存预算？
  **适用范围**：建立在成熟 FP8 基础之上的新一代格式。常规 FP8 路径可运行于 H100；而文档所述的原生 MXFP8 与 NVFP4 训练路径面向 Blackwell 架构，切勿将其当作 H100 上可互换的配置。
  [研读 Transformer Engine 的 FP8 与 FP4 入门指南](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/examples/fp8_primer.html)。

- **训练容错韧性与恢复边界**

  训练韧性（Resiliency）融合了故障或卡死检测、可恢复状态持久化以及从有效边界重启三大环节。它将检查点正确性问题拓展至运维编排层面：由谁检测故障、如何协调存活工作节点，以及如何判定哪一份状态值得信赖？
  **探索思考**：如何在不反复丢弃有效训练进度的前提下，区分一个运行缓慢但仍健康的训练步与真正发生挂起的进程？
  **适用范围**：经典工程难题与演进中的容错工具。Megatron Bridge 文档记录了仅限 Slurm 的容错/抢占集成方案，以及实验性的重跑（Rerun）和进程内重启（In-process Restart）特性。这些特性均须独立验证，而非用于修改本课程由学员托管的调度配置。
  [阅读训练韧性指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/resiliency.html)。

- **DeepEP 与专用专家分发通信**

  DeepEP 为混合专家（MoE）模型提供专门的 Token 分发（Dispatch）与合并（Combine）通信实现。替换通用分发器会在保持专家数学计算概念不变的前提下，显著改变通信缓冲区布局、路由元数据与计算通信重叠特性。工程核心在于完整保留 Token 计数与训练语义的同时，以完整训练步为口径衡量收益。
  **探索思考**：替换专家分发器时，必须保持哪些前向输出、反向梯度与路由统计检验全部通过？
  **适用范围**：持续演进的开源实现。当前上游要求涵盖 Hopper 兼容硬件以及相应的 NVLink/RDMA 互联能力。切勿仅凭拥有 H100 或宽泛的集成页面描述便推定兼容，务必核实确切的分发器版本与物理拓扑。
  [查阅 DeepEP 环境要求](https://github.com/deepseek-ai/DeepEP)与[NVIDIA 专家并行集成指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/parallelisms.html#deepep-and-hybridep-optimizations)。

- **分层上下文并行**

  分层上下文并行（Hierarchical Context Parallelism）在 GPU 组内与组间分别采用不同的通信模式切分超长上下文。它把网络拓扑直接纳入执行计划：高带宽本地互联组与较慢的跨组链路无需沿用同一种数据交换策略。
  **探索思考**：在什么条件下，「组内 All-to-All 交换 + 组间环形（Ring）通信」会优于在全局范围内汇聚所有键/值张量？
  **适用范围**：高阶分布式专题且生态支持仍在演进。通信组大小、序列长度整除性、键值注意力头数量以及 Transformer Engine 版本共同约束合法配置。本课程的双 Rank 机制实验并不演示生产级分层扩展。
  [研读分层上下文并行文档](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/hierarchical-context-parallel.html)。

- **混合状态空间与注意力架构模型**

  状态空间序列层（State-space Layer）把先前输入压缩为沿序列步持续递推的隐藏状态，每一步新输入更新该状态并据此生成输出。Mamba 采用输入依赖的选择性规则动态决定状态保留哪些信息。混合模型将这类层与传统注意力层交替组合，其计算特征与状态生命周期与纯注意力 Transformer 截然不同。研究此类架构能够检验你在本课程实验中建立的激活显存、激活重计算与并行切分假设有哪些真正具备跨架构普适性。
  **探索思考**：将一层注意力替换为状态空间层后，前向保留的激活值与反向传播计算会发生哪些变化？
  **适用范围**：演进中的模型架构路线，而非等价计算优化。变更模型架构需要配套权重或从头训练，以及模型专用的核函数与并行切分支撑，不暗示可在单张 H100 上运行。
  [了解 NVIDIA Nemotron 3 Nano 混合架构指南](https://docs.nvidia.com/nemo/megatron-bridge/latest/models/nemotron/nemotron3-nano.html)。
