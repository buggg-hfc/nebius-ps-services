# 集群冒烟测试手册

**硬件范围**：本地 GPU 检查均在单张完整的非 MIG H100 上执行；已验收的进阶多卡集群同样支持分配单卡作业。分布式相关实验请遵循进阶课程独立的互联网络验收流程。

本文档是一份目标环境验收清单，而非课程学习执行顺序。请按照[课程主页](../index.html)的学习路线逐步推进，并在运行每个练习前完成对应的安全与准备检查。分布式与可选检查项仅用于验收对应路径，并非此前不涉及分布式的前置单卡课程门槛。

所有命令均须在 `gpu-optimizations` 课程根目录下运行。请将 JSON 结果、Slurm 日志、剖析器报告与环境元数据全部私密留存；对外分享时仅提供符合[证据安全与脱敏分享](evidence-security.md)规范的脱敏汇总。性能剖析运行的意义在于解释执行行为，其插桩耗时绝不可作为最终验收计时。

请先按[共享实验指南](../../lab-guide.html#lab-preparation)完成统一软件准备，并仔细审阅其完成摘要；若出现失败项或硬件跳过提示，请先按实验指南处置后再提交作业。软件准备步骤会自动创建私有结果/日志目录并记录已安装的运行时标识，后续启动脚本将自动还原该运行时环境。请将准备阶段生成的凭据随验收证据一并妥善保管。目录权限设置并不能替代集群自身的存储与访问控制策略。

## 计算节点诊断工具预检

```bash
sbatch slurm/tooling_preflight.sbatch
```

如实记录 PyTorch、CUDA、驱动、Nsight 与 DCGM 的版本号，或明确登记其缺失状态。推理服务压测客户端的验收归属于《LLM 推理》课程环境。在可对外分享的摘要中，切勿记录主机名、可执行文件路径、GPU UUID 或其他资产标识符。当某条命令或权限不可用时，仅中止依赖它的对应剖析练习，切勿用猜测替代缺失证据。

## 测量纪律验证

```bash
sbatch slurm/01_timing_basics.sbatch --workload small
sbatch slurm/02_sync_trap.sbatch --workload small
```

如果学习者尚无法准确说明被测计时边界，或无法定位每一次同步发生的位置，应在此暂停并巩固第 1–2 课内容。

## 性能剖析实战工坊

首先保留未插桩的基线与候选方案耗时分布：

```bash
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case memory --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case memory --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case compute --mode optimized
```

使用 Nsight Systems 对比同步与算子启动两类机制：

```bash
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case sync --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case sync --mode optimized
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case launch --mode baseline
sbatch slurm/14_profiler_bottlenecks.sbatch --profiler nsys --workload small --case launch --mode optimized
```

仅在锁定核心关注区间与具体目标算子之后，再启用 Nsight Compute：

```bash
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case memory --mode baseline
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case memory --mode optimized
NCU_SET=roofline NCU_SECTIONS=MemoryWorkloadAnalysis,SchedulerStats,WarpStateStats,Occupancy sbatch slurm/14_profiler_bottlenecks.sbatch --profiler ncu --workload small --case compute --mode optimized
```

提交 Nsight Compute 作业前，请务必在预检输出中确认每个请求的集合（Set）与小节（Section）名称真实存在——这些名称与指标组合会随工具版本变化。Nsight Systems 证据必须明确指认时间线空白间隙、阻塞 API、Kernel 间距、内存拷贝或重叠情况；Nsight Compute 证据必须具名目标 Kernel，并严格区分可自圆其说的算法理论估算值与报告实测算术强度、实测吞吐、访存流量、调度器状态、停顿原因及占用率。其中逐点（Pointwise）用例不存在通用的可移植算法 FLOP 计数。如果剖析器权限不可用，请如实登记具体阻塞原因，切勿在缺乏证据的情况下宣称相关结论。

## 本地优化机制验证

```bash
sbatch slurm/10_shape_precision.sbatch --workload small
sbatch slurm/03_compile_fusion.sbatch --workload small
sbatch slurm/04_cuda_graphs.sbatch --workload small
sbatch slurm/05_input_pipeline.sbatch --workload small
sbatch slurm/12_allocator_lifetime.sbatch --workload small
```

仅当正确性校验与预先声明的端到端指标同时达标时才保留改动。针对 Lab 05，须为每个变体保留批次就绪间隙、H2D Event 耗时、设备消费 Event 耗时以及端到端挂钟时间。这些单 Stream 组件耗时属于串行化证据，不能证明发生了重叠；要证实重叠必须借助性能剖析器。激活重计算（Activation Checkpointing）已移至《LLM 训练》Lab 14，在解读显存或耗时前必须确保相同初始状态下的损失与全部可训练参数梯度校验通过；注意力机制与 SDPA 实践则已移至《LLM 推理》Lab 24，这些专题练习均保留在各自对应课程的独立环境中。

请将完整数据传输流水线的验证与 Lab 05 的串行组件测试分开执行：

```bash
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2
sbatch slurm/19_h2d_pipeline.sbatch --mode pipeline --slots 2
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2
sbatch slurm/20_d2h_pipeline.sbatch --mode pipeline --slots 2
```

请按照完整的 Lab 20 指南补齐中间的 `workers`、`pooled` 与 `nonblocking` 模式；仅对比首尾两端无法拆解各项机制的独立作用。务必确保每个批次数据一致、每份输出恰好消费一次且最终排空完整结束。跨方案对比时保持工作负载、槽位数与消费端模拟延迟（sink delay）恒定。须通过单独的短时 Nsight 运行验证拷贝与计算重叠；仅靠 CPU 对照测试或更低的挂钟耗时本身并不能证明设备端并发执行。同时，将有界缓冲池容量与实测主机内存占用分开记录。此处的合成消费端并非存储吞吐测试实验。

## 规模验证与综合实验

```bash
sbatch slurm/09_capstone.sbatch --workload small
```

在单张 GPU 上运行综合实验。在决定接受任何改动前，必须保留正确性验证、等价工作量声明与多次独立的未剖析计时分布。

## 长尾效应与库优先升级决策

```bash
sbatch slurm/15_tail_load_balance.sbatch --workload small
sbatch slurm/16_library_first_decision.sbatch --workload small
```

严格区分 Warp 分化、线程块工作不均、Rank 偏斜与末尾部分波次。只有在系统评估过框架、编译器与官方数值库选项后，仍存在显著且经实测证实的残留热点时，才可提出自定义算子方案。对拟接受的候选方案须开展多轮独立重复试验，并明确标出尚未具备的剖析器或 H100 实机证据。

## 分布式实操验证

请前往[《高级通信实验》](../../advanced-gpu-communication/index.html)，在经其单独验收的双节点十六卡 H100 互联网络上完成进程放置、传输路径、集合通信与应用扩展验收，并严格遵循对应实验的验收标准——两台单卡 TCP 工作节点绝不能用来证明高速互联网络性能。上述分布式检查项不构成前面所有本地单卡实验的前置门槛。
