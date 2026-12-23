# 面向 GPU 优化的自定义 CUDA 核函数

[阅读课程正文](index.html) · 预计引导学习时长：**36 小时**。

系统掌握何时值得编写自定义核函数，并围绕成熟算子库参考完成构建与验证。请先完成《GPU 基础架构与执行原理》和《GPU 性能优化工程》。性能剖析参考[GPU 性能分析工具参考](../gpu-performance-tools/index.html)，如需快速复习张量运算心智模型可阅读[面向 GPU 性能工程的 PyTorch 基础](../pytorch-gpu-performance-engineering/index.html)。本课程中的实操代码均采用 CUDA C++20。

## 学习路线

从“算子库优先”决策、可复现 SM90 构建以及首个正确向量核函数起步；先掌握验证、显存访问、归约与资源上限，再将各类机制融会贯通到异步流水线与 RMSNorm 综合案例中。

- 完成第 4 课后，能够构造边缘用例、阐明 `memcheck` 的检查边界并提出聚焦的性能剖析问题；在后续共享内存实验中继续运用 `racecheck` 与 `synccheck`。
- 完成第 10 课后，能够清晰区分硬件资源受限与工作负载不均。
- 第 14 课完成必修的单卡核心路径；第 15–16 课为可选进阶内容。Lab 10 的 Hopper 线程块集群完全运行在单张 GPU 内部，多卡与跨机通信请前往[高级实验集](../advanced-gpu-communication/index.html)。

## 开始首个实验之前

请使用单张完整 H100 以及[实验指南](../lab-guide.html#lab-preparation)和[版本与运行环境](VERSIONS.md)中批准的 CUDA 运行时。共享环境准备步骤会在无需 GPU 的节点上预先编译 SM90 二进制产物以及 Lab 10 独立的 SM90a 目标；这些预编译产物尚未经过实机 GPU 验证。运行其他核函数实验前，请先在 GPU 作业分配中执行 [Lab 13](reference/labs/13_h100_preflight.md)：

```bash
sbatch slurm/13_h100_preflight.sbatch --workload small
```

若采用受支持的 H200 替代设备，其证据仅代表该实测硬件，不等同于 H100 性能表现。在整个综合实战验收试验中请保持 GPU 型号一致。CUTLASS 是 Lab 09 融合偏置/ReLU 对标路径的必需依赖；禁用 CUTLASS 不能作为验收证据。可选的容器构建与测试练习说明见共享实验指南。

## 完成标准

请完整留存独立参考校验、对应 Sanitizer 检查结果、聚焦 Profiler 证据以及多次无插桩重复试验数据。根据所排查的缺陷类型针对性选用 `memcheck`、`racecheck`、`initcheck` 或 `synccheck`；Sanitizer 运行耗时属于诊断开销，不可当作正常性能数据。分布式 CUDA/NCCL 内容不在本课程范围之内。

完成核心路线后，可阅读[后续学习方向](NEXT-STEPS.md)拓展前沿阅读。

## 参考指南

- [版本与运行环境](VERSIONS.md)：运行时组件版本标识与验证边界。
- [集群就绪检查](reference/cluster-smoke-test.md)：在解读实验结果前应完成的检查步骤。
- [实验机制与结果证据](reference/lab-mechanisms.md)：机制拆解与证据适用范围。
- [基准测试记录表](reference/benchmark-record.md)：用于记录等价工作负载下的对比实验。
- [实验证据与隐私安全](reference/evidence-security.md)：私有留存原始产物，仅对外分享脱敏汇总。
- [术语表](GLOSSARY.md)：贯穿全课的核心术语释义。
