# 高级集群就绪检查

请先在专用的双节点八卡 H100 集群上完成[实验准备（Lab Preparation）](../../lab-guide.html#lab-preparation)，并核查完成摘要中是否存在影响所选实验的失败项或硬件跳过告警。平台验证是一道硬性门槛，而非性能优化步骤。请逐一检视每个作业的退出状态与完整结果产物——仅仅成功提交作业并不代表通过门槛。

如果是为了完成《GPU 基础架构与执行原理》第 12 课的专项作业，请先读完该课正文，运行 Lab 02 并确认其 Rank 排布与正确性校验全部通过后，再运行 Lab 08。该专项作业不要求修完《GPU 性能优化工程》、专题方向课程、Lab 01 或 Lab 03–07。这两个实验均预留 16 张 GPU，并在每台工作节点上启用 1 个参与 Rank，其配套启动脚本会独立执行互联检查。

如需走完完整的高级实验路线，请按以下顺序启动就绪验证：

```bash
sbatch slurm/01_fabric_topology.sbatch --workload small
sbatch slurm/02_collective_readiness.sbatch --workload small
sbatch slurm/03_training_readiness.sbatch --workload small
sbatch slurm/04_inference_readiness.sbatch --workload small
sbatch slurm/05_transport_readiness.sbatch --workload small
```

两条入口均要求关闭 MIG 的完整 H100 设备、畅通的机内 NVLink/NVSwitch 互联、激活的跨机 InfiniBand 网络以及通过文档规定的全部正确性校验。其中 Lab 01 要求 16 个互不相同的 Rank，其余机制预检实验要求分布在两台不同工作节点上的 2 个参与 Rank。请同时请集群管理员独立核实 NVSwitch/Fabric Manager 健康状态及驱动注册就绪情况。NCCL 初始化成功本身并不证明所有预期传输路径或全部后续工作负载都已受支持。

在运行厂商框架实验之前，必须先记录精确的运行时与二进制版本标识，并先通过其 `small` 档位验证。此外，至少需要实际打开并核查一份有效的 Nsight Systems 报告、一份孤立核函数的 Nsight Compute 报告以及就绪检查对应的 Grafana 仪表盘。请将厂商运行环境、硬件计数器权限、实时传输状态与模型运行状态分别追踪；任何未通过的门槛都必须继续保持“待验证”状态。
