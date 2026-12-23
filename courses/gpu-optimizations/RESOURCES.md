# 官方参考资料

1. [CUDA 编程模型与 CPU/GPU 职责划分](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)

2. [PyTorch 性能调优指南](https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide.html)
3. [PyTorch 标量提取接口 Tensor.item](https://docs.pytorch.org/docs/2.14/generated/torch.Tensor.item.html)
4. [PyTorch Profiler 官方文档](https://docs.pytorch.org/docs/stable/profiler.html)
5. [torch.compile 官方文档](https://docs.pytorch.org/docs/stable/generated/torch.compile.html)
6. [PyTorch CUDA Graphs 使用说明](https://docs.pytorch.org/docs/stable/notes/cuda.html#cuda-graphs)
7. [NVIDIA CUDA Graphs：节点、依赖、捕获、实例化与更新](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)
8. [NVIDIA Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html)
9. [NVIDIA Nsight Compute 性能剖析指南](https://docs.nvidia.com/nsight-compute/ProfilingGuide/)
10. [CUDA C++ 最佳实践指南](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/)
11. [CUDA Runtime Event 计时 API](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__EVENT.html)
12. [NVIDIA DALI 用户指南](https://docs.nvidia.com/deeplearning/dali/user-guide/docs/)
13. [CUDA Runtime 内存池 API](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__MEMORY__POOLS.html)
14. [NCCL 官方文档](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/)
15. [Slurm sbatch 手册](https://slurm.schedmd.com/sbatch.html)
16. [NCCL 概览与支持的通信路径](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/overview.html)
17. [NVIDIA DGX H100 系统与网络拓扑指南](https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html)
18. [NVIDIA RDMA 架构、内存注册与工作队列编程手册](https://docs.nvidia.com/rdma-aware-networks-programming-user-manual-1-7.pdf)
19. [NVIDIA DGX SuperPOD H100 计算与管理网络架构](https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-h100/latest/network-fabrics.html)
20. [NCCL GPU 到 NIC 注册与拓扑故障排查](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html)
21. [NCCL 网络诊断与 RoCE GID 配置指南](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/networking_troubleshooting.html)
22. [NCCL 环境变量定义与注意事项](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/env.html)
23. [NCCL 性能分诊与调优指南](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/performance_and_tuning.html)
24. [NVIDIA NCCL Tests v2.20.0 构建与命令行参考](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/README.md)
25. [NCCL Tests 集合通信带宽换算公式](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/doc/PERFORMANCE.md)
26. [NCCL Tests v2.20.0 表格输出与环境导出实现源码](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/src/util.cu)
27. [NCCL Tests 计时与设备映射实现源码](https://github.com/NVIDIA/nccl-tests/blob/v2.20.0/src/common.cu)
28. [Slurm MPI 集成指南](https://slurm.schedmd.com/mpi_guide.html)

## 数据传输与内存保留机制

1. [CUDA 异步执行模型](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html)
2. [CUDA 锁页内存与传输重叠最佳实践](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html)
3. [PyTorch 锁页内存与非阻塞传输安全指南](https://docs.pytorch.org/tutorials/intermediate/pinmem_nonblock.html)
4. [基于 CPU 计时器与 CUDA Event 的计时规范](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/#timing)
5. [PyTorch 编译器图中断索引](https://docs.pytorch.org/docs/stable/compile/programming_model.graph_breaks_index.html)

## 进阶 GPU 互联网络实验

1. [Nebius GPU 平台与实例规格](https://docs.nebius.com/compute/virtual-machines/types) — 匹配所选八卡 H100 实例规格与受支持的 GPU 集群。
2. [NVIDIA nvbandwidth（已评审源码）](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单节点有向点对点流量测绘与数据校验。
3. [RDMA perftest（已评审源码）](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 经验证的主机/CUDA 缓冲区与队列深度实验。
4. [GPUDirect RDMA 官方文档](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 显存注册机制与平台前置条件。
5. [PyTorch Profiler 实践配方](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 按调度采集 CPU/CUDA 时间线、张量形状与显存变化。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式多进程采集与 NCCL 通信时间线分析。
