# GPU 基础

[阅读课程](index.html) · 预计引导学习时长：**21 小时**。

系统建立关于 GPU 执行架构、显存层次、数值精度与多卡通信的心智模型。建议先阅读[《GPU 性能工具参考》](../gpu-performance-tools/index.html)与[《PyTorch GPU 性能工程基础》](../pytorch-gpu-performance-engineering/index.html)；只需具备基础的 Python 与 Linux 知识即可开始学习。

## 学习路线

请按课程顺序依次学习：CPU/GPU 协同与计时、软件栈与执行架构、存储与占用率，随后是访存模式、数值精度、Roofline 模型以及只读健康监控。实验编号仅用于标识文件，并不代表执行顺序。

- 学完第 3 课后，能够讲清从 CPU 到设备的执行路径，并构造可信的计时方案。
- 学完第 7 课后，能够准确区分张量内存布局、Warp 激活通道与线程块常驻容量。
- 学完第 10 课后，能够在对比实测数据前先推导出 Roofline 性能上界。

## 运行首个实验前

每个本地单机实验均需使用一张完整且未启用 MIG 的 H100 GPU；通过验收的进阶集群同样可以分配此类单卡作业。请先按共享[实验指南](../lab-guide.html#lab-preparation)完成准备，核对[版本与环境说明](VERSIONS.md)，然后在本课程根目录下提交实验。务必先成功完成 Lab 10，再提交 Lab 01：

```bash
sbatch slurm/10_compatibility_stack.sbatch --workload small
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
```

如需对 Lab 01 进行深度性能诊断，可追加 `--profiler all` 参数依次运行 Nsight Systems 与 Nsight Compute。请在对应作业的 `result.json` 中核对两个剖析阶段的状态与报告路径；开启剖析后的耗时仅作诊断参考，不能替代常规基准测试数据。

学习完第 12 课后，请先完成[进阶实验 Lab 02](../advanced-gpu-communication/reference/labs/02_collective_readiness.md)，核对其设备放置与正确性结果，再运行[进阶实验 Lab 08](../advanced-gpu-communication/reference/labs/08_distributed_collectives.md)。该实践环节需要已完成共享环境准备，并运行在进阶课程验收通过的 16 卡 H100 高速互联集群上；两台通过 TCP 互联的单卡工作节点无法验证该高速路径。完成这两项实验并不要求先修《GPU 性能优化》、大语言模型训练/推理专题，也无需先完成进阶实验 Lab 01 与 Lab 03–07。完成后返回本课程即可收官《GPU 基础》。

## 结课标准

通过全部本地实验及其正确性校验；能够综合计时数据、硬件架构与健康监控证据合理解释实测结果，并严格区分“直接观测事实”、“合理推论”与“尚未验证的假设”。

完成主线学习后，可参阅[后续学习方向](NEXT-STEPS.md)进行拓展阅读。

## 参考指南

- [版本与环境说明](VERSIONS.md)：运行时版本标识与验收边界。
- [就绪核验清单](reference/cluster-smoke-test.md)：在解读性能数据前必须完成的检查。
- [实验机制与证据解读](reference/lab-mechanisms.md)：机制拆解范例与适用范围。
- [基准测试记录表](reference/benchmark-record.md)：在等价工作量下规范对比结果。
- [证据安全与隐私规范](reference/evidence-security.md)：私密留存原始产物，仅对外共享脱敏摘要。
- [术语表](GLOSSARY.md)：贯穿全课程的核心专业术语释义。
