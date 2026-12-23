# 官方参考资料

1. [PyTorch 入门教程：优化模型参数](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)
2. [PyTorch 入门教程：自动微分（Autograd）](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)
3. [Transformer Engine NVFP4 与随机舍入：Blackwell 对比参考（非 H100 实验）](https://nvidia.github.io/TransformerEngine/features/low_precision_training/nvfp4/nvfp4.html)

4. [PyTorch 交叉熵损失、Logits 与忽略标签](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html)
5. [PyTorch 自动混合精度（AMP）](https://docs.pytorch.org/docs/stable/amp.html)
6. [PyTorch 分布式训练概览](https://docs.pytorch.org/tutorials/beginner/dist_overview.html)
7. [PyTorch DistributedDataParallel 梯度语义](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html)
8. [Hugging Face 无填充（Padding-free）训练与样本边界](https://huggingface.co/docs/transformers/main/padding_free)
9. [PyTorch FSDP2 教程](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)
10. [PyTorch 激活检查点（Activation Checkpointing）](https://docs.pytorch.org/docs/stable/checkpoint.html)
11. [NVIDIA Transformer Engine 官方文档](https://docs.nvidia.com/deeplearning/transformer-engine/)
12. [Transformer Engine PyTorch API 参考](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/api/pytorch.html)
13. [Transformer Engine 低精度训练简介](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/features/low_precision_training/introduction/introduction.html)
14. [Transformer Engine FP8 配方参考](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/api/common.html)
15. [Megatron Core 并行策略指南](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html)
16. [Megatron Core 分布式优化器](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/dist_optimizer.html)
17. [Megatron Core 混合专家（MoE）指南](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/moe.html)
18. [NVIDIA CUTLASS 分组 GEMM 调度机制](https://docs.nvidia.com/cutlass/latest/media/docs/cpp/grouped_scheduler.html)
19. [Hugging Face PEFT LoRA 概念指南](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora)
20. [Hugging Face TRL GRPO Trainer 文档](https://huggingface.co/docs/trl/main/en/grpo_trainer)
21. [Slurm sbatch 手册](https://slurm.schedmd.com/sbatch.html)

## 通信传输与激活重计算机制

1. [DDP 通信钩子与 PowerSGD 状态管理](https://docs.pytorch.org/docs/2.14/ddp_comm_hooks.html)
2. [DDP 梯度桶尺寸与通信钩子契约](https://docs.pytorch.org/docs/2.14/generated/torch.nn.parallel.DistributedDataParallel.html)
3. [NVIDIA Megatron 激活重计算：全层与选择性粒度](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/activation-recomputation.html)
4. [CUDA Graphs：显式构建与流捕获](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)

## 高级 GPU 高速互联实验

1. [Nebius GPU 平台与实例预设](https://docs.nebius.com/compute/virtual-machines/types) — 匹配所选的 8 卡 H100 实例预设与受支持的 GPU 集群。
2. [NVIDIA nvbandwidth（经审查源码版本）](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单节点定向 GPU 点对点带宽测试与校验。
3. [RDMA perftest（经审查源码版本）](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 经验证的主机内存/CUDA 显存缓冲区与队列深度实验。
4. [GPUDirect RDMA 官方文档](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 显存注册机制与平台前提条件。
5. [PyTorch Profiler 实践配方](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 定时采集 CPU/CUDA 追踪、张量形状与显存信息。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式多进程捕获与 NCCL 通信时间线分析。
