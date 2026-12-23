# 集群冒烟测试操作手册

**硬件范围：**本地 GPU 检查使用单张关闭 MIG 的完整物理 H100。通过验证的高级集群同样可提供单卡分配。分布式任务请遵循高级课程独立的高速互联验证流程。

本手册是目标环境验证检查清单，而非课时学习顺序。请按[课程正文](../index.html)的路线推进，并在运行每项实验前先通过其对应的安全与前置准备门禁。分布式与可选检查项用于验证相应路径，并非早期单卡课时的前置要求。

在按照[实验指南](../../lab-guide.html#lab-preparation)完成可用实验软件准备之后，从本课程根目录运行以下命令。请仔细检查安装完成摘要中是否包含影响所选实验的失败项或硬件跳过提示。Slurm 启动器会自动恢复已保存的运行时；其适用范围详见 [VERSIONS.md](../VERSIONS.md)。准备阶段会在 Slurm 打开输出文件前先行创建私有日志目录。对于下述本地只读依赖校验，请选择常规实验运行时：

```bash
source tools/course_env.sh 01_tiny_transformer_train --lab
"$COURSE_PYTHON" -m pip check
python3 tools/validate_course.py
```

原始日志、检查点、性能追踪与 `result.json` 均须私有留存。如需对外共享，请遵循[证据安全规范](evidence-security.md)编制独立审查的脱敏汇总报告。

## 因果训练目标与单卡正确性

```bash
sbatch slurm/32_learning_basics.sbatch --device cuda
sbatch slurm/13_loss_masking.sbatch --workload small
sbatch slurm/01_tiny_transformer_train.sbatch --workload small
sbatch slurm/02_gradient_accumulation.sbatch --workload small
sbatch slurm/14_activation_checkpointing.sbatch --workload small
sbatch slurm/21_mixed_precision_training.sbatch --workload small
```

Lab 32 可先在本地通过 `--device cpu` 研习，要求学到的权重接近 2、留出样本预测接近 6 且推理期间参数保持不变。但 CPU 运行结果不能替代此处的显式 CUDA 运行验证，且不具备计时或语言质量解读意义。

如发现无效掩码、非有限梯度、任意可训练参数缺失梯度或参数更新对比失败，请立即中止排查。Lab 01 报告非零且有限的梯度范数、首个受追踪参数的更新变化量、基线已分配显存以及计时阶段增量峰值显存。Lab 21 在相同初始状态与显式精度容忍度下对比损失、梯度和参数更新。

Lab 01 会检查每一个可训练参数是否存在梯度，但仅测量其首个受追踪参数的更新变化量，因此并非全参数更新等价性测试。

Lab 14 对比无激活检查点、隔层检查点与全层检查点三种路径。损失值以及包括词嵌入与位置嵌入权重在内的全部可训练参数梯度，必须在 BF16 `rtol=0.01`、`atol=0.01` 容忍度下保持一致。由于其输入为整数 Token ID，不存在连续输入梯度可供对比。请独立核验损失与每一个可训练参数的梯度；仅一项吻合不能证明另一项同样正确。

## 参数适配与奖励引导目标

```bash
sbatch slurm/05_lora_sft.sbatch --workload small
sbatch slurm/06_grpo_objective.sbatch --workload small
sbatch slurm/07_grpo_trainer.sbatch --workload small
```

涉及外部模型的练习必须使用版本锁定且经批准的模型产物。请核查可训练状态范围、标签/回复边界、奖励方差与有限参数更新。微型规模运行仅用于验证目标函数与实现机制，无法确立留出集模型质量或生产级训练效率。

## 数值精度、断点恢复与数据效率

```bash
sbatch slurm/24_checkpoint_resume.sbatch --workload small
sbatch slurm/25_sequence_packing.sbatch --workload small
sbatch slurm/26_input_pipeline.sbatch --workload small
sbatch slurm/27_fused_graph_trace.sbatch --workload small
```

断点恢复必须在声明的确定性契约下精确复现下一批次与下一步参数更新。Lab 25 验证序列打包容量规划与注意力边界隔离机制，但未在打包样本上执行真实模型损失计算；在宣称保留有效 Token 损失或打包训练吞吐之前，必须补充相应的模型与标签参考检验。更快的输入数据加载器必须完整保留样本集与顺序；CUDA Graph 与算子融合实验必须保留未开启剖析器的真实计时，并如实记录捕获与编译开销。

只有在经批准的环境中单独完成了兼容版本 Transformer Engine 及其配方的验证后，才运行有条件的 FP8 门禁实验：

```bash
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small
```

记录实际解析出的版本号与配方。在计时前后采集经预热的延迟缩放（Delayed Scaling）样本，要求每一次前向输出与反向梯度的相对 L2 误差均处于声明阈值以内（实验默认输出阈值为 0.2、梯度阈值为 0.3；若因特定配方调整阈值，须显式记录）。这些 FP8 阈值与 Lab 14 使用的 BF16 `allclose` 容忍度不同。若缺少对应依赖，则该扩展项保持待验证状态。

## 性能剖析与因果综合实践

```bash
sbatch slurm/30_training_profiler.sbatch --workload small
sbatch slurm/31_training_capstone.sbatch --experiment trials --workload small
```

保留全部三次全新进程综合实践记录，并确认启动器已按交替顺序运行基线与候选变体。将性能剖析与正式验收计时严格分离；如实报告每个实验的实际时间与显存字段，以及至少一项被证伪的假设。Lab 30 是性能剖析练习；Lab 31 测量单卡线性层更新、逻辑行/Token 吞吐及峰值显存，其可选利用率指标仅采用矩阵乘法 FLOP 分子，而非完整大模型 MFU。通信开销测量归属独立的分布式实验。尚未完成的环境准备或 H100 验证门禁绝不得标记为通过。

## 分布式实践

请前往[高级实验](../../advanced-gpu-communication/index.html)，在经验证的「双工作节点 × 16 卡 H100」高速互联集群上执行进程放置、网络传输、集合通信与应用级验证。请严格遵守各实验的验收标准；两台单卡 TCP 工作节点无法代表高速互联性能。这些分布式检查并非上述本地单卡实验的前置门禁。
