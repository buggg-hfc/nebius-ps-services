# 官方参考资料

1. [NVIDIA 详解大语言模型推理、Prefill 与 Decode 优化技术](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)
2. [SGLang 作者博客：RadixAttention 与前缀树 KV 复用](https://www.lmsys.org/blog/2024-01-17-sglang/)
3. [TensorRT-LLM 投机解码方法家族与支持边界](https://nvidia.github.io/TensorRT-LLM/features/speculative-decoding.html)
4. [NVIDIA Model Optimizer：Medusa 预测头与 EAGLE 特征草稿](https://nvidia.github.io/Model-Optimizer/guides/5_speculative_decoding.html)
5. [NVIDIA AIPerf 与 GenAI-Perf 功能特性对比矩阵](https://docs.nvidia.com/aiperf/getting-started/gen-ai-perf-vs-ai-perf-cli-feature-comparison-matrix)

6. [PyTorch 缩放点积注意力（SDPA）官方文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html)
7. [PyTorch 向量范数接口（用于汇总张量误差计算）](https://docs.pytorch.org/docs/2.14/generated/torch.linalg.vector_norm.html)
8. [PyTorch 分布式张量集合通信：Broadcast、All-Gather 与 All-Reduce](https://docs.pytorch.org/docs/2.14/distributed.html)
9. [Hugging Face Transformers 生成策略文档](https://huggingface.co/docs/transformers/main/en/generation_strategies)
10. [vLLM v0.28.0 官方文档](https://docs.vllm.ai/en/v0.28.0/)
11. [vLLM 0.28 服务启动命令行参数参考](https://docs.vllm.ai/en/v0.28.0/cli/serve/)
12. [vLLM 0.28 投机解码配置参考](https://docs.vllm.ai/en/v0.28.0/api/vllm/config/speculative/)
13. [TensorRT-LLM 官方文档](https://nvidia.github.io/TensorRT-LLM/latest/index.html)
14. [NVIDIA TensorRT-LLM Triton 后端仓库](https://github.com/triton-inference-server/tensorrtllm_backend)
15. [TensorRT-LLM 性能调优指南](https://nvidia.github.io/TensorRT-LLM/performance/performance-tuning-guide/index.html)
16. [TensorRT-LLM 量化与 NVIDIA Model Optimizer 集成文档](https://nvidia.github.io/TensorRT-LLM/latest/features/quantization.html)
17. [TensorRT-LLM MHA、MQA、GQA 与 XQA 注意力文档](https://nvidia.github.io/TensorRT-LLM/features/attention.html)
18. [Triton Inference Server TensorRT-LLM 后端用户指南](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tensorrtllm_backend/README.html)
19. [NVIDIA AIPerf 概览文档](https://docs.nvidia.com/nim/benchmarking/llm/latest/overview.html)
20. [NVIDIA AIPerf 指标说明](https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html)
21. [AIPerf Token、分块与响应完成指标定义参考](https://docs.nvidia.com/aiperf/reference/ai-perf-metrics-reference)
22. [NVIDIA AIPerf 命令行参数参考](https://docs.nvidia.com/aiperf/reference/command-line-options)
23. [vLLM 并行配置参考](https://docs.vllm.ai/en/v0.28.0/api/vllm/config/parallel/)
24. [NVIDIA Dynamo 分离式推理服务文档](https://docs.nvidia.com/dynamo/components/router/disaggregated-serving)
25. [NVIDIA 详解 Prefill、首 Token 生成与后续 Decode 机制](https://developer.nvidia.com/blog/?p=95274)
26. [NVIDIA Dynamo KV 感知路由架构文档](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/system-architecture/kv-aware-routing)
27. [NVIDIA Dynamo RDMA 概览与平台前置支持要求](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/rdma-setup/overview)
28. [Slurm sbatch 官方手册](https://slurm.schedmd.com/sbatch.html)

## 数据传输与缓存保留机制

1. [GPUDirect Storage 架构设计及控制面/数据面路径指南](https://docs.nvidia.com/gpudirect-storage/design-guide/index.html)
2. [GPUDirect Storage 直接路径与兼容回退路径说明](https://docs.nvidia.com/gpudirect-storage/o-direct-guide/)
3. [Dynamo KV Cache 分层卸载概览](https://docs.nvidia.com/dynamo/latest/kubernetes/kv-cache-offloading/overview)
4. [精确投机采样与拒绝恢复算法（原始论文）](https://arxiv.org/abs/2211.17192)
5. [FlashAttention：分块注意力与在线 Softmax 归一化（原始论文）](https://arxiv.org/abs/2205.14135)
6. [TensorRT-LLM 上下文/生成阶段与飞行中批处理技术解析](https://nvidia.github.io/TensorRT-LLM/advanced/gpt-attention.html)
7. [NVIDIA Model Optimizer 量化与导出指南](https://nvidia.github.io/Model-Optimizer/guides/1_quantization.html)
8. [CUDA Graphs：显式图构建与流捕获编程指南](https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html)
9. [vLLM 请求抢占与恢复优化配置文档](https://docs.vllm.ai/en/latest/configuration/optimization/)
10. [Transformers 自定义模型加载与远程代码安全注意事项](https://huggingface.co/docs/transformers/models#custom-models)

## 进阶多卡互联集群实验参考

1. [Nebius GPU 平台与机型规格预设](https://docs.nebius.com/compute/virtual-machines/types) — 核对所选 8 卡 H100 规格与受支持的 GPU 集群拓扑。
2. [NVIDIA nvbandwidth（经审查源码版本）](https://github.com/NVIDIA/nvbandwidth/tree/82fc4e8c6afa0babb8687793678f615b3b8d793e) — 单机定向卡间点对点带宽测量与验证。
3. [RDMA perftest（经审查源码版本）](https://github.com/linux-rdma/perftest/tree/b513a77278c8061ca6c4dcd1a95d08801c6e7623) — 经核验的主机内存与 CUDA 显存缓冲区及队列深度实验工具。
4. [GPUDirect RDMA 官方文档](https://docs.nvidia.com/cuda/gpudirect-rdma/) — 显存注册机制与平台前置条件说明。
5. [PyTorch Profiler 官方实践教程](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html) — 分阶段调度 CPU/CUDA 追踪、张量形状与显存剖析。
6. [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html) — 分布式多进程采集与 NCCL 集合通信时间线分析。
