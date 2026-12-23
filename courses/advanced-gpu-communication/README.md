# 高级实验集：多卡与跨机通信优化

[阅读课程正文](index.html) · **34 个实操实验** · 预计引导学习时长：**64 小时**（不含集群资源开通与作业排队时间）。

本实验集沿着通信全链路层层推进：从底层物理互联路径与集合通信原语，一直延伸到大规模分布式训练、模型推理与在线服务系统。如需走完完整实验路线，请先完成《GPU 基础架构与执行原理》与《GPU 性能优化工程》，再补齐对应的训练或推理基础课，或已具备提交 Slurm 作业、产出正确无剖析基线结果并解读 GPU 时间线的同等实战基础。性能剖析请配合[GPU 性能分析工具参考](../gpu-performance-tools/index.html)，张量基础复习可查阅[面向 GPU 性能工程的 PyTorch 基础](../pytorch-gpu-performance-engineering/index.html)。

## 开始首个实验之前

请使用两台八卡 H100 工作节点，确保机内 NVLink/NVSwitch 畅通且跨节点 InfiniBand 处于激活状态。基础课程使用的“双节点单卡 TCP 节点”无法验证本平台所需的物理互联。全部实验都会申请 16 张 GPU，但部分机制拆解实验仅启用其中 2 个参与 Rank。

请先完成共享[实验指南](../lab-guide.html#lab-preparation)中的软件准备，核对[版本与运行环境](VERSIONS.md)，再在已验证集群上按[集群就绪检查](reference/cluster-smoke-test.md)逐步推进。走完整路线时，从 Lab 01 的拓扑与 Rank 排布验证开始。如果是为了完成《GPU 基础架构与执行原理》第 12 课的专项作业，请先读完该课正文，运行[Lab 02](reference/labs/02_collective_readiness.md)并核查其排布与正确性结果，随后再运行[Lab 08](reference/labs/08_distributed_collectives.md)；《GPU 性能优化工程》、专题方向课程以及 Lab 01 和 Lab 03–07 均非该专项作业的前置要求，但两条入口依赖完全相同的已准备且经验证的互联网络。完成 Lab 08 后即可返回《GPU 基础架构与执行原理》继续后续学习。

## 运行时环境准备

实验指南中的单条准备命令会在彼此隔离的版本锁定环境中准备好所有可用通信运行时、剖析工具与模型依赖（Dynamo 实验使用更大尺寸模型）。提交实验作业前，请务必检查准备阶段输出的完成摘要，确认无失败项或硬件跳过告警。准备阶段仅记录候选软件状态，本身并不证明 GPU、互联网络或推理服务已实机兼容。

NIXL 与 Dynamo 实验会在第一台工作节点上拉起由当前作业私有的 `etcd` 进程。两台工作节点的主机名必须能够解析到彼此可达的 IPv4 地址。准备好的运行时会自动提供 `COURSE_ETCD` 与 `DYNAMO_UCX_PREFIX`；请直接使用该已记录的运行时，切勿混用其他环境中的库文件。开展性能对比前，请先使用 `small` 档位验证每个厂商框架实验。

## 学习路线

完整路线请按下方六个阶段依次推进；选择提交命令、Grafana 仪表盘与结果目录时，务必严格保持各实验编号一一对应。

### 第一阶段：验证 Rank 排布与互联网络

- [Lab 01: 验证 GPU 互联拓扑与 Rank 排布](reference/labs/01_fabric_topology.md)
- [Lab 02: 验证双节点 H100 平台就绪状态](reference/labs/02_collective_readiness.md)
- [Lab 03: 验证分布式训练资源分配](reference/labs/03_training_readiness.md)
- [Lab 04: 验证双节点推理机制实验平台](reference/labs/04_inference_readiness.md)
- [Lab 05: 建立优化平台基准契约](reference/labs/05_transport_readiness.md)
- [Lab 06: 对比拷贝引擎与 SM 点对点流量](reference/labs/06_nvlink_bandwidth.md)
- [Lab 07: 验证基于 InfiniBand 的主机与显存带宽](reference/labs/07_rdma_bandwidth.md)

### 第二阶段：剖析集合通信与跨 Rank 时间线

- [Lab 08: 实测双节点 NCCL All-Reduce 性能](reference/labs/08_distributed_collectives.md)
- [Lab 09: 测绘双节点 NCCL 消息尺寸曲线](reference/labs/09_nccl_transport_sweep.md)
- [Lab 10: 在 Slurm 上运行并解读 NVIDIA NCCL Tests](reference/labs/10_nccl_tests_report.md)
- [Lab 11: 对比扁平式与分层式 All-Reduce](reference/labs/11_collective_layout.md)
- [Lab 12: 对比单卡与双节点 DDP 扩展效率](reference/labs/12_distributed_scaling.md)
- [Lab 13: 验证通信与独立计算的重叠能力](reference/labs/13_collective_overlap.md)
- [Lab 14: 跨 Rank 关联 PyTorch 与 Nsight Systems 时间线](reference/labs/14_distributed_profiling.md)

### 第三阶段：分布式训练状态管理与通信调优

- [Lab 15: 使用 DDP 训练参数复制模型](reference/labs/15_ddp_train.md)
- [Lab 16: 观测 FSDP2 分片训练状态](reference/labs/16_fsdp2_train.md)
- [Lab 17: 追踪专家路由、梯度与分组计算](reference/labs/17_training_expert_parallel.md)
- [Lab 18: 切分线性层并验证其反向传播](reference/labs/18_training_tensor_parallel.md)
- [Lab 19: 梯度就绪时即时触发归约通信](reference/labs/19_gradient_overlap.md)
- [Lab 20: 追踪流水线与上下文切分在反向传播中的执行](reference/labs/20_parallelism_mechanics.md)
- [Lab 21: 调优真实 DDP 通信桶与通信钩子](reference/labs/21_ddp_buckets.md)
- [Lab 22: 在固定全局批大小下调优微批次切分](reference/labs/22_fabric_training.md)

### 第四阶段：推理并行机制剖析

- [Lab 23: 将推理 Token 路由至对应专家所在节点](reference/labs/23_inference_expert_parallel.md)
- [Lab 24: 对比推理阶段的张量切分通信模式](reference/labs/24_inference_tensor_parallel.md)
- [Lab 25: 对比请求副本与张量并行解码](reference/labs/25_fabric_inference.md)

### 第五阶段：隔离网络延迟与传输层控制

- [Lab 26: 分离集合通信延迟与有效载荷吞吐](reference/labs/26_collective_latency.md)
- [Lab 27: 测量显存 RDMA 读操作的完成延迟](reference/labs/27_rdma_latency.md)
- [Lab 28: 测试 NCCL 网络接口选择策略](reference/labs/28_nic_selection.md)
- [Lab 29: 测量 NIXL GPU 数据传输进度](reference/labs/29_nixl_transfer.md)

### 第六阶段：前沿 NVIDIA 分布式训练与推理服务实践

- [Lab 30: 实现 Megatron 梯度通信重叠](reference/labs/30_megatron_overlap.md)
- [Lab 31: 规划分层式上下文并行通信布局](reference/labs/31_context_parallel.md)
- [Lab 32: 对比聚合式与分离式 Dynamo 推理服务](reference/labs/32_dynamo_disaggregation.md)
- [Lab 33: 测试感知 KV Cache 的推理请求路由](reference/labs/33_dynamo_routing.md)
- [Lab 34: 在延迟目标约束下调优服务有效吞吐](reference/labs/34_serving_goodput.md)

## 完成标准

任选一项训练或推理工作负载：事先明确提出可证伪假设，只改变单一控制变量，按正反顺序重复执行无插桩的基线与候选对比，并结合正确性校验、波动区间与适用局限对结果给出完整解释——只要分析严谨，未达预期或负向结果同样可以通过评估。请私有留存配套结果产物、拓扑与软件版本标识、对应仪表盘截图以及关键 Rank 或服务端追踪文件。

在训练场景下，需清晰阐释有效吞吐（tokens/s）以及暴露在关键路径上的集合通信尾段；在推理场景下，需准确解释首字延迟（TTFT）、流式输出速率以及满足延迟服务目标（SLO）的请求占比。请注意：Lab 32–33 要求输出结果完全等价；而 Lab 34 固定的是发送请求序列与服务端确认的生成 Token 工作量，允许具体回复文本存在差异，且零有效吞吐（Zero Goodput）同样可能是合法结果——这两类校验契约不可混用。

进阶延伸阅读请参阅[后续学习方向](NEXT-STEPS.md)。

## 参考指南

- [版本与运行环境](VERSIONS.md)：候选运行时版本清单与验证边界。
- [集群就绪检查](reference/cluster-smoke-test.md)：Rank 排布、传输通道与厂商框架验证门槛。
- [实验机制与结果证据](reference/lab-mechanisms.md)：测量边界界定与证据解读方法。
- [基准测试记录表](reference/benchmark-record.md)：记录受控对比实验的标准化表格。
- [实验证据与隐私安全](reference/evidence-security.md)：私有采集留存与脱敏共享规范。
- [术语表](GLOSSARY.md)：贯穿全套实验的核心术语定义。
