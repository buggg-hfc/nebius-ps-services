# 大语言模型推理

[阅读课程](index.html) · 预计引导学习时长：**52 小时**。

追踪一条推理请求从模型产物与分词开始，历经自回归生成、KV 缓存管理直至在线推理服务的完整链路。请先修完《GPU 基础》与《GPU 性能优化》，或具备同等基础。可查阅[《GPU 性能工具参考》](../gpu-performance-tools/index.html)学习性能剖析方法，并通过[《PyTorch GPU 性能工程基础》](../pytorch-gpu-performance-engineering/index.html)快速温习张量阅读与执行机制。

## 学习路线

先审计模型产物，再追踪生成过程与采样策略、估算 KV Cache 容量，随后明确定义工作负载形态。先掌握推理引擎就绪验证与客户端指标边界，再着手对比调度策略、量化方案或投机解码。

- 从 Lab 35 无需下载模型的 CPU 生成练习起步：在底层机制（mechanics）运行时中运行 `"$COURSE_PYTHON" labs/35_inference_basics.py --device cpu`。
- 完成第 5 课后，固定模型标识、采样契约、缓存容量估算与工作负载矩阵。
- 完成第 7 课后，严格区分客户端观测延迟与模型前向计算耗时；在开展策略对比前，先通过 Lab 15 的 `--experiment aiperf` 路径体验入门级 [AIPerf 性能剖析](reference/cluster-smoke-test.md)。
- 每次仅调整调度策略、注意力后端或数值精度中的一个变量。CPU 缓存模型与单算子机制实验不能直接证明线上推理服务的实际性能。

## 首个实验前的准备

完成[实验指南](../lab-guide.html#lab-preparation)并核对[版本与环境说明](VERSIONS.md)。请在一张完整的 H100 GPU 上使用经批准的运行时环境；已通过合格性验证的进阶多机集群同样可以提供单卡分配。

机制实验运行示例：完成第 2 课与 [Lab 16 产物审计](reference/labs/16_model_artifact_audit.md)后，在本课程目录下运行 [Lab 09](reference/labs/09_hf_prefill_decode.md)：

```bash
sbatch slurm/09_hf_prefill_decode.sbatch --workload small
```

即便模型产物已缓存到本地，Lab 16 仍需在线访问 Hub 元数据。请将该特例与其余离线运行实验区分开来。

## 推理服务运行时准备

机制实验（mechanics）依赖 `requirements-mechanics.txt`，轻量级客户端依赖 `requirements-serving.txt`。原生 vLLM 与 AIPerf 各自维护独立的已准备环境及厂商匹配依赖。实验指南中的单条准备命令会统一配置这些环境并拉取所声明的模型产物（包括 Lab 33 所需的更大规模目标模型）。Slurm 作业启动时会自动恢复已保存的运行时与私有缓存路径。

TensorRT-LLM/Triton 与 Dynamo 练习为可选内容，其依赖已包含在默认环境准备流程中。这些已准备产物仍需各自完成独立的就绪检查、响应正确性校验与 GPU 兼容验证；环境准备本身既不构建 GPU 推理引擎，也不等同于推理服务性能达标。

原生 Nsight Systems 推理服务采集任务需要等待服务进程优雅退出并导出报告。一旦 900 秒看门狗（watchdog）超时，即便服务在停止过程中写出了报告，作业仍会被判定失败。若采集停机失败，请同时检查服务端日志及其配套的 `.watchdog` 文件。

## 结课要求

请将机制实验证据与实时推理服务证据分开保存。使用 Lab 32 的对比试验（trials）模式，完成至少三次等价工作量且不开启性能剖析的独立运行，并综合输出质量、延迟与显存占用给出决策结论。真实推理引擎的性能必须独立验证。第 17 课对应的进阶实验 Lab 25 对比的是合成循环投影计算，而非完整大语言模型服务端或流水线并行拓扑。分布式推理服务归属于[高级多卡通信实验集](../advanced-gpu-communication/index.html)；可选的真实模型与 Dynamo 实验不作为核心结课门槛。

完成核心路线后，可阅读[后续学习方向](NEXT-STEPS.md)进行延伸探索。

## 参考指南

- [版本与环境说明](VERSIONS.md)：运行时版本标识与合格性验证边界。
- [就绪核查清单](reference/cluster-smoke-test.md)：解读实验结果前必须完成的检查项。
- [实验机制与证据解析](reference/lab-mechanisms.md)：分步推演、结果解读与适用范围。
- [基准测试记录表](reference/benchmark-record.md)：在等价工作量下开展规范对比。
- [证据安全与合规共享](reference/evidence-security.md)：私密留存原始产物，仅共享脱敏汇总。
- [术语表](GLOSSARY.md)：贯穿本课程的核心技术术语定义。
