# 官方参考资料

## 模型输入与架构

1. 关于文本到 Token ID 之间的处理步骤，请参阅 [Hugging Face 分词器教程](https://huggingface.co/learn/llm-course/chapter2/4)。
2. 关于角色标记与生成提示格式，请参阅 [Hugging Face 对话模板文档](https://huggingface.co/docs/transformers/chat_templating)。
3. 关于因果可见性、残差路径与注意力头，请参阅 [Transformer 原始论文](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)与 [Hugging Face Transformer 架构详解](https://huggingface.co/learn/llm-course/chapter1/4)。
4. 关于旋转位置编码（RoPE）、局部注意力、共享键值头与专家路由的实例，可阅读 [Llama](https://huggingface.co/docs/transformers/model_doc/llama)、[Mistral](https://huggingface.co/docs/transformers/model_doc/mistral) 与 [Mixtral](https://huggingface.co/docs/transformers/model_doc/mixtral) 的模型文档。
5. 关于词表构建算法的完整推导，请参阅 [Hugging Face 字节对编码（BPE）教程](https://huggingface.co/learn/llm-course/chapter6/5)。
6. 关于门控机制与归一化的示例，请参阅 [PyTorch SiLU 文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.SiLU.html)、[门控前馈层论文（GLU Variants）](https://arxiv.org/abs/2002.05202)与 [PyTorch RMSNorm 文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.RMSNorm.html)。

## 数据、权重更新与分布式训练

1. 关于重复文档处理，请参阅 [NVIDIA NeMo Curator 去重文档](https://docs.nvidia.com/nemo/curator/latest/curate-text/process-data/deduplication/index.html)；关于样本边界与填充处理，请参阅 [NVIDIA Megatron Bridge 打包序列文档](https://docs.nvidia.com/nemo/megatron-bridge/latest/training/packed-sequences.html)。
2. 追踪下一 Token 目标与权重更新过程，请参阅 [Hugging Face 因果语言建模指南](https://huggingface.co/docs/transformers/tasks/language_modeling)与 [PyTorch 优化基础教程](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)。
3. 对比 [PyTorch 激活检查点文档](https://docs.pytorch.org/docs/stable/checkpoint.html)与 [PyTorch 训练检查点保存与加载教程](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)。
4. 关于输入流水线停顿与调整更新步长，请参阅 [PyTorch 数据加载文档](https://docs.pytorch.org/docs/stable/data.html)、[梯度裁剪文档](https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.clip_grad_norm_.html)与 [Hugging Face 学习率调度器文档](https://huggingface.co/docs/transformers/main_classes/optimizer_schedules)。
5. 关于并行切分维度的选择，请参阅 [NVIDIA Megatron Core 并行指南](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html)、[PyTorch 完全分片数据并行（FSDP）教程](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html)与 [NVIDIA 集合通信库（NCCL）](https://developer.nvidia.com/nccl)。

## 任务适配与评估

1. 对比 [Hugging Face 监督微调（SFTTrainer）文档](https://huggingface.co/docs/trl/sft_trainer)与 [低秩适配（LoRA）开发指南](https://huggingface.co/docs/peft/developer_guides/lora)。
2. 对比基于偏好对的训练与奖励驱动更新，请参阅 [Hugging Face DPO 文档](https://huggingface.co/docs/trl/dpo_trainer)与 [PPO 文档](https://huggingface.co/docs/trl/main/en/ppo_trainer)。
3. 关于教师概率分布与学生训练目标，请参阅 [PyTorch 知识蒸馏教程](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html)。
4. 关于分词方式与上下文长度对语言模型评分的影响，请参阅 [Hugging Face 困惑度（Perplexity）文档](https://huggingface.co/docs/transformers/perplexity)。
5. 对比各项基准究竟在测什么，请参阅 [MMLU](https://arxiv.org/abs/2009.03300)、[HumanEval](https://github.com/openai/human-eval)、[SWE-bench](https://www.swebench.com/) 与 [MTEB](https://github.com/embeddings-benchmark/mteb)。

## 提示词处理、注意力机制与 Token 选择

1. 追踪缓存如何在连续模型调用中流转，请参阅 [Hugging Face 缓存机制说明](https://huggingface.co/docs/transformers/cache_explanation)与 [NVIDIA 大模型推理优化技术解析](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/)。
2. 对比 [FlashAttention](https://huggingface.co/docs/text-generation-inference/conceptual/flash_attention)、[PagedAttention（分页注意力）](https://huggingface.co/docs/text-generation-inference/conceptual/paged_attention)、[vLLM 前缀缓存块复用设计](https://docs.vllm.ai/en/stable/design/v1/prefix_caching.html)以及 [Transformers KV Cache 存储选项](https://huggingface.co/docs/transformers/kv_cache)。
3. 关于 Token 选择策略与输出约束，请参阅 [Hugging Face 生成策略文档](https://huggingface.co/docs/transformers/generation_strategies)、[生成参数参考](https://huggingface.co/docs/transformers/main_classes/text_generation)与 [vLLM 结构化输出文档](https://docs.vllm.ai/en/latest/features/structured_outputs/)。
4. 关于草稿 Token 提议与目标模型验证，请对比 [vLLM 投机解码文档](https://docs.vllm.ai/en/stable/features/spec_decode/)、[Medusa](https://github.com/FasterDecoding/Medusa)、[EAGLE 论文](https://arxiv.org/abs/2401.15077)与 [Lookahead Decoding（前瞻解码）](https://www.lmsys.org/blog/2023-11-21-lookahead-decoding)。
5. 对比 [ALiBi](https://arxiv.org/abs/2108.12409) 中的距离偏置、[Longformer](https://arxiv.org/abs/2004.05150) 与 [Reformer](https://arxiv.org/abs/2001.04451) 中的稀疏访问、[DeepSeek-V2](https://arxiv.org/abs/2405.04434) 中的紧凑 KV 状态（MLA），以及 [Mamba](https://arxiv.org/abs/2312.00752) 中的循环状态机制。
6. 关于在变化邻域中选择性重算缓存片段，请参阅 [CacheBlend](https://arxiv.org/abs/2405.16444)；关于工具调用请求与应用程序职责，请参阅 [Hugging Face 工具调用文档](https://huggingface.co/docs/transformers/en/chat_extras)。
7. 深入了解草稿模型如何筛选分支与复用多层特征，请参阅 [EAGLE-2](https://arxiv.org/abs/2406.16858) 与 [EAGLE-3](https://arxiv.org/abs/2503.01840)。

## 硬件与量化

1. 关于存储容量、数据搬运带宽与算术算力的区分，请参阅 [NVIDIA GPU 性能基础指南](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html)与 [NVIDIA GPU 分区（MIG）用户指南](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/introduction.html)。
2. 关于量化编码、缩放因子、校准与量化粒度，请参阅 [Hugging Face 量化概念指南](https://huggingface.co/docs/transformers/quantization/concept_guide)。
3. 对比 [AWQ](https://huggingface.co/docs/transformers/quantization/awq)、[GPTQ](https://huggingface.co/docs/transformers/quantization/gptq) 与 [SmoothQuant](https://github.com/mit-han-lab/smoothquant)；关于训练期模拟舍入，请参阅 [PyTorch 量化感知训练（QAT）指南](https://pytorch.org/blog/quantization-aware-training/)。
4. 关于动态范围与精度的取舍，请阅读 [FP8 格式提案论文](https://arxiv.org/abs/2209.05433)与 [NVIDIA NVFP4/MXFP4 技术博客](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)。
5. 关于适配器训练中的冻结量化权重，请参阅 [Hugging Face NF4 与 QLoRA 文档](https://huggingface.co/docs/transformers/quantization/bitsandbytes)。
6. 关于 GPU 任务分配与硬件限制，请参阅 [CUDA 编程模型指南](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html)与 [Nsight Compute 性能剖析指南](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html)。
7. 对比 [L40S](https://www.nvidia.com/en-us/data-center/l40s/)、[H100](https://www.nvidia.com/en-us/data-center/h100/)、[H200](https://www.nvidia.com/en-us/data-center/h200/)、[GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) 与 [Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/) 的显存、形态与互联规格，并注意将已交付产品规格与 [NVIDIA 架构路线图](https://investor.nvidia.com/files/doc_events/2025/Oct/28/gtc-dc-2025.pdf)区分开来。
8. 关于不同加速器的专用执行路径，请对比 [Google Cloud TPU](https://cloud.google.com/tpu/docs/intro-to-tpu)、[AWS Inferentia](https://aws.amazon.com/machine-learning/inferentia/) 与 [NVIDIA NVLink 互联架构](https://www.nvidia.com/en-us/data-center/nvlink/)。
9. 对比带离群值保护的舍入方法 [LLM.int8()](https://arxiv.org/abs/2208.07339)、权重剪枝方法 [SparseGPT](https://arxiv.org/abs/2301.00774)、[三元权重训练（BitNet b1.58）](https://arxiv.org/abs/2402.17764)，以及 [vLLM 量化 KV Cache 文档](https://docs.vllm.ai/en/stable/features/quantization/quantized_kvcache/)。

## 执行、调度与服务运维

1. 对比 [Safetensors](https://huggingface.co/docs/safetensors/index)、[GGUF](https://huggingface.co/docs/transformers/en/gguf) 与 [ONNX](https://onnx.ai/onnx/intro/concepts.html) 各自保存的信息内容。
2. 关于高度优化的底层实现，请参阅 [NVIDIA cuBLAS](https://developer.nvidia.com/cublas)、[cuDNN](https://developer.nvidia.com/cudnn) 与 [TensorRT 算子融合及图捕获最佳实践](https://docs.nvidia.com/deeplearning/tensorrt/latest/performance/best-practices.html)。
3. 关于推理引擎与调度策略，请参阅 [SGLang 文档](https://docs.sglang.ai/)、[vLLM 分块 Prefill 优化配置](https://docs.vllm.ai/en/stable/configuration/optimization/)与 [NVIDIA Dynamo 分离式推理指南](https://docs.nvidia.com/dynamo/v1.2.1/user-guides/disaggregated-serving)。
4. 关于计时边界、容量信号与缩容至零，请参阅 [NVIDIA 推理基准指标文档](https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html)、[Dynamo 容量规划器概览](https://docs.nvidia.com/dynamo/v1.5.0/knowledge-base/modular-components/planner/overview)与 [Knative 缩容至零文档](https://knative.dev/docs/serving/autoscaling/scale-to-zero/)。
5. 关于传输协议语义与部署版本管理，请参阅 [MDN 服务器推送事件（SSE）指南](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)、[WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)、[gRPC 流式通信核心概念](https://grpc.io/docs/what-is-grpc/core-concepts/)与 [Kubernetes Deployment 概念文档](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)。
6. 追踪请求如何从 [Triton 进入 TensorRT-LLM 后端](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/tensorrtllm_backend/README.html)，并对比 [TensorRT-LLM 后端迁移指南](https://nvidia.github.io/TensorRT-LLM/latest/legacy/tensorrt-backend-removal.html)、[TensorRT 优化配置档案（Optimization Profiles）](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/capabilities.html)以及[序列化引擎兼容性说明](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/advanced.html)。
7. 对比 [PyTorch 编译教程（torch.compile）](https://docs.pytorch.org/tutorials/intermediate/torch_compile_tutorial.html)、[ONNX Runtime 执行提供程序](https://onnxruntime.ai/docs/execution-providers/TensorRT-ExecutionProvider.html)、[CUTLASS 与 CuTe](https://github.com/NVIDIA/cutlass)、[FlashInfer](https://docs.flashinfer.ai/)、[DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) 以及 [TensorRT-LLM 生成注意力内核](https://nvidia.github.io/TensorRT-LLM/advanced/gpt-attention.html)。
8. 了解设备支持与部署位置如何影响端侧运行时，请参阅 [llama.cpp](https://github.com/ggml-org/llama.cpp)、[WebLLM](https://webllm.mlc.ai/) 与 [Core ML](https://developer.apple.com/documentation/coreml)。
9. 关于工作负载回放与性能剖析，请对比 [NVIDIA AIPerf](https://developer.nvidia.com/blog/benchmarking-llm-inference-at-scale-with-aiperf)、[PyTorch Profiler 指南](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)与 [Nsight Systems 用户指南](https://docs.nvidia.com/nsight-systems/UserGuide/index.html)。
10. 追踪工作节点之间的协同与缓存搬运，请参阅 [Dynamo 文档](https://docs.nvidia.com/dynamo/latest/)与 [NIXL 缓存传输组件文档](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/nixl)；关于面向提示词计算阶段的专用硬件设计，请参阅 [NVIDIA Rubin CPX 发布公告](https://nvidianews.nvidia.com/news/nvidia-unveils-rubin-cpx-a-new-class-of-gpu-designed-for-massive-context-inference)。
11. 关于服务打包与交付，请对比 [Dockerfile 与容器镜像概念](https://docs.docker.com/build/concepts/dockerfile/)、[NVIDIA Container Toolkit 宿主机要求](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)与 [NVIDIA NIM 模型服务容器介绍](https://docs.nvidia.com/nim/large-language-models/latest/introduction.html)。
12. 对比 [Kueue 作业准入队列](https://kueue.sigs.k8s.io/docs/concepts/local_queue/)、[异步预测生命周期](https://replicate.com/docs/topics/predictions/create-a-prediction)与 [Webhook 回调文档](https://replicate.com/docs/topics/webhooks/)；关于影子流量测试与容灾恢复，请参阅 [Istio 流量镜像](https://istio.io/latest/docs/tasks/traffic-management/mirroring/)与 [AWS 云上跨区域灾备策略](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)。

## 多模态系统与检索

1. 关于视觉特征提取与视频帧采样，请参阅 [Hugging Face LLaVA 文档](https://huggingface.co/docs/transformers/en/model_doc/llava)与 [视频到文本模型任务指南](https://huggingface.co/docs/transformers/tasks/video_text_to_text)。
2. 关于段落向量表示的相似度比较，请参阅 [Sentence Transformers 语义相似度指南](https://www.sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)。
3. 对比 [Whisper 语音识别](https://huggingface.co/docs/transformers/en/model_doc/whisper)、[NVIDIA 说话人分离文档](https://docs.nvidia.com/nemo/labs-voice-agent/about/core-concepts/speech-pipeline/speaker-diarization)与 [SpeechT5 语音合成](https://huggingface.co/docs/transformers/en/model_doc/speecht5)。
4. 关于图像与视频去噪生成，请参阅 [Hugging Face 扩散流水线编写指南](https://huggingface.co/docs/diffusers/en/using-diffusers/write_own_pipeline)与 [HunyuanVideo 流水线文档](https://huggingface.co/docs/diffusers/api/pipelines/hunyuan_video)。
5. 对比 [CLIP 图文对齐表示](https://github.com/openai/CLIP)、[BLIP-2 视觉查询连接器](https://huggingface.co/docs/transformers/en/model_doc/blip-2)、[可提示图像分割（Segment Anything）](https://github.com/facebookresearch/segment-anything)与 [SpecVLM 视觉投机草稿](https://arxiv.org/abs/2509.11815)。
6. 关于检索工程中的权衡，请参阅 [查询与文档双侧编码](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)、[套娃嵌套嵌入维度（Matryoshka）](https://www.sbert.net/examples/sentence_transformer/training/matryoshka/README.html)与 [Text Embeddings Inference（TEI）](https://github.com/huggingface/text-embeddings-inference)。
7. 关于语音处理流水线，请对比 [批处理转录与语音活动检测（faster-whisper）](https://github.com/SYSTRAN/faster-whisper)、[SNAC 神经音频编解码器](https://github.com/hubertsiuzdak/snac)与 [Moshi 端到端语音对话建模](https://arxiv.org/abs/2410.00037)。
8. 关于图像条件控制与多阶段精炼，请对比 [ControlNet](https://arxiv.org/abs/2302.05543)、[SDXL](https://huggingface.co/docs/diffusers/using-diffusers/sdxl) 与 [Diffusers 引导回调机制](https://huggingface.co/docs/diffusers/using-diffusers/callback)。
9. 区分 [潜在一致性模型（LCM）](https://arxiv.org/abs/2310.04378)、[对抗扩散蒸馏（ADD）](https://arxiv.org/abs/2311.17042)与 [TeaCache](https://arxiv.org/abs/2411.19108)；关于视频扩散中的时空注意力与并行，请参阅 [时空注意力（W.A.L.T）](https://walt-video-diffusion.github.io/)、[SageAttention](https://arxiv.org/abs/2410.02367) 与 [Diffusers 上下文并行 API](https://huggingface.co/docs/diffusers/v0.36.0/api/parallel)。
