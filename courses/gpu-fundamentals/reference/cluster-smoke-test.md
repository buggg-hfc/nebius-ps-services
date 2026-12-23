# 集群冒烟测试运行手册

**硬件范围：** 本地 GPU 检查使用一张完整、未启用 MIG 的 H100。通过验收的进阶集群也可提供单卡分配。分布式通信检查则归属进阶课程的独立互联验收流程。

请在 `gpu-fundamentals` 课程根目录下、配合 [VERSIONS.md](../VERSIONS.md) 所述的预配运行时执行（启动脚本会自动恢复该环境）。请私密保管所有 Slurm 输出日志与 JSON 结果，切勿覆盖历史运行记录；对外共享时仅可分享遵循 [evidence-security.md](evidence-security.md) 规范脱敏后的摘要。

请先完成共享[实验指南](../../lab-guide.html#lab-preparation)中的软件环境准备，仔细查看其完成摘要，并在提交作业前按实验指南说明处理所有失败项或硬件跳过项。请将运行时证据妥善保存在私有结果目录中。

本手册是一份完整的平台验收核查清单，并非课程教学顺序。请按[主课程](../index.html)的章节顺序学习。在运行首个本地实验前务必先跑通 Lab 10；后续关卡再逐一核验新引入的机制。

## 检查本地运行时

```bash
sbatch slurm/10_compatibility_stack.sbatch --workload small
```

确认作业成功退出，且记录的设备型号与软件运行时符合预期后，再继续后续步骤。

## 逐项隔离验证单卡基础实验

按如下顺序依次提交：

```bash
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
sbatch slurm/02_tensor_core_precision.sbatch --workload small
sbatch slurm/03_transfer_and_pinning.sbatch --workload small
sbatch slurm/04_layout_and_coalescing.sbatch --workload small
sbatch slurm/05_roofline_microbench.sbatch --workload small
sbatch slurm/07_async_streams.sbatch --workload small
sbatch slurm/08_operator_to_kernels.sbatch --workload small
sbatch slurm/09_triton_launch_geometry.sbatch --workload small
```

对于每一项作业，务必先写下预期判断、确认通过实验内置的正确性检查，并对比多次测量的分布统计而非单次样本。针对 Lab 04，需完整保留逻辑布局与步长、原始算子耗时分布、基于逻辑输入/输出字节估算的带宽、重排拷贝开销以及计算出的复用盈亏平衡点；若实验结果表明重排后的算子并未更快，这同样是有效证据，且必须如实报告“不存在有限盈亏平衡点”。

## 冒烟通过后再扩大规模

使用受支持的 `small` 或 `large` 配置重复运行选定实验，每次仅改变一个变量。只要修改了数据类型、张量形状、Rank 数量、功耗状态、进程放置或软件版本，就必须开启一组新的对比序列。

## 兼容性、调度行为与只读健康监控

```bash
sbatch slurm/11_scheduler_tail.sbatch --workload small
sbatch slurm/12_read_only_health.sbatch --workload small
```

请分别记录 Wheel、CUDA 运行时、驱动与 Toolkit 各自的角色。通道工作量模型保持总有效工作量不变，而网格尾部探针保持每个程序实例的工作量不变、仅改变总程序实例数——记录结果时请务必连同声明的 SM 数量一并保留这一区分。只读健康检查绝不能改动频率、共享模式或错误状态；缺失的运维字段代表“证据不可用”（而非数值为零）。请结合同一时间窗的计时数据综合审视健康信号，切勿将一次变慢草率归因于某个孤立计数器。

## 分布式实践检查

请前往[《高级多卡通信实验》](../../advanced-gpu-communication/index.html)，在其验收通过的双节点、16 卡 H100 高速互联集群上完成设备放置、传输层、集合通信与应用级验证。请遵循各实验自身的验收标准；两台通过 TCP 互联的单卡节点不能代表高速互联性能。这些分布式检查不作为上述本地单卡实验的前置关卡。
