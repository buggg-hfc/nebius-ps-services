# 大语言模型训练

[阅读课程正文](index.html) · 预计引导学习时长：**52 小时**。

将训练目标与正确的参数更新、显存占用及 GPU 性能系统串联起来。建议先学习《GPU 基础》与《GPU 性能优化》。可使用[GPU 性能分析工具](../gpu-performance-tools/index.html)掌握剖析器概念，使用[面向 GPU 性能工程的 PyTorch](../pytorch-gpu-performance-engineering/index.html)复习张量代码阅读。

## 学习路线

从学习单个权重、分词、解码器结构与单次正确更新起步，继而深入断点恢复、显存账本、数值精度、激活重计算与数据输入流水线，最后进入分布式训练、参数高效适配与综合实践。

- 完成第 4 课后，能够完整阐述从标签到参数更新的路径，并检验损失掩码与序列打包边界。
- 完成第 10 课后，能够在扩展多 Rank 之前先对单卡时间与显存进行归因分析。
- 完成第 13 课后，能够画出状态分布与通信关键路径。
- SFT/LoRA 与 GRPO 实践可在本地单卡运行；分布式训练实践归属[高级实验](../advanced-gpu-communication/index.html)并遵循其独立验证标准。

## 开始首个实验之前

请遵循[实验指南](../lab-guide.html#lab-preparation)与[版本与环境说明](VERSIONS.md)准备经批准的运行时环境。本地 GPU 实验使用单张完整 H100；通过验证的高级集群同样可提供单卡分配。

第 1 课请从无需下载模型的 CPU 练习 [Lab 32](reference/labs/32_learning_basics.md) 开始：在准备好的课程环境中执行 `"$COURSE_PYTHON" labs/32_learning_basics.py --device cpu`。学完第 1–4 课后，按照 [Lab 01](reference/labs/01_tiny_transformer_train.md) 运行首个 Transformer 训练步：

```bash
sbatch slurm/01_tiny_transformer_train.sbatch --workload small
```

Lab 22 是可选的 FP8 扩展实验。默认准备流程已包含其独立的 Transformer Engine 运行时，但仍须单独验证其匹配的 PyTorch/CUDA 环境与硬件路径；仅完成安装并不代表通过该门禁。

## 完成标准

使用 Lab 31 的 `trials` 试验流程完成至少三次独立且未开启性能剖析的运行。撰写因果优化报告之前，必须满足梯度有限、参数更新有效、工作量等价以及软硬件环境一致等要求。DDP 与 FSDP2 分布式实践请继续在通过验证的高速互联集群上完成高级实验 Lab 15–16。

完成核心路线后，可参考[后续学习方向](NEXT-STEPS.md)进行拓展阅读。

## 参考指南

- [版本与环境说明](VERSIONS.md)：运行时版本标识与验证边界。
- [环境就绪检查](reference/cluster-smoke-test.md)：解读实验结果前必须执行的检查项。
- [实验机制与证据解读](reference/lab-mechanisms.md)：分步推导解析与结论适用范围。
- [基准对比工作表](reference/benchmark-record.md)：对比等价工作负载的记录模板。
- [证据安全与隐私规范](reference/evidence-security.md)：私有留存原始产物，仅共享脱敏汇总。
- [术语表](GLOSSARY.md)：全课程统一使用的核心术语释义。
