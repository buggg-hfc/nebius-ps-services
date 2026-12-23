# 集群冒烟测试操作手册

**硬件范围：** 本地 GPU 验证使用单张完整、关闭 MIG 的 H100 GPU。已通过合格性验证的进阶多机集群同样可以提供单卡资源分配。分布式实验请遵循进阶通信课程独立的互联集群验证流程。

本手册是一份目标环境合格性核查清单，而非课程学习顺序。请遵循[课程正文](../index.html)的学习路线，并在运行每项实验前完成其对应的安全与前置环境校验。分布式与可选检查仅用于验证对应扩展路径，不构成前期单卡课时的前置门槛。

在[实验指南](../../lab-guide.html#lab-preparation)完成可用实验软件准备后，于本课程根目录下执行相关操作，并核查环境准备完成摘要中是否存在影响所选实验的失败项或硬件跳过项。各作业启动器会自动恢复已保存的运行时环境；有关环境范围说明请参阅 [VERSIONS.md](../VERSIONS.md)。环境准备阶段会在 Slurm 打开输出文件前先行创建私有日志目录。针对以下只读本地依赖核查，请选择常规实验运行时：

```bash
source tools/course_env.sh 35_inference_basics --lab
"$COURSE_PYTHON" -m pip check
python3 tools/validate_course.py
```

原始模型数据、提示词、生成输出、Slurm 日志、服务端日志、监控指标与性能剖析报告均须保持私密。对外分享汇总结果前，请填写 [benchmark-record.md](benchmark-record.md) 并严格遵循 [evidence-security.md](evidence-security.md) 的脱敏要求。

## 资源分配与产物标识核验

```bash
sbatch slurm/16_model_artifact_audit.sbatch --workload small
```

要求分配到单张完整非 MIG 的 H100（计算能力 9.0），并确认不可变的模型/分词器修订标识、相互兼容的架构配置与权重文件，以及明确声明的远程代码执行策略。请严格区分产物解析、CPU 暂存、GPU 加载、预热与就绪五个阶段。服务达到就绪状态本身并不等同于验证了请求结果正确性。Lab 16 会校验本地 H100 环境，且即便模型产物已经缓存到本地，仍需在线访问 Hub 元数据。

## 生成与缓存语义验证

```bash
sbatch slurm/35_inference_basics.sbatch --device cuda
sbatch slurm/08_kv_cache.sbatch --workload small
sbatch slurm/09_hf_prefill_decode.sbatch --workload small
sbatch slurm/17_sampling_semantics.sbatch --workload small
sbatch slurm/18_padding_bucketing.sbatch --workload small
sbatch slurm/23_speculative_decoding.sbatch --workload small
sbatch slurm/24_sdpa_attention.sbatch --workload small
```

Lab 35 可先通过 `--device cpu` 在无需下载模型或启动引擎的情况下完成学习。需核验声明的 Token 序列、EOS/长度终止逻辑以及参数保持不变。该实验的固定打分表不包含注意力或 KV Cache，其 CPU 运行结果既不能验证 H100 路径，也不能代表在线推理服务性能。

需验证开启/关闭缓存的结果一致性以及固定的解码语义。Lab 09 校验请求的新增 Token 数量、注意力掩码、缓存位置索引与递增的缓存长度。合成投机解码实验必须与目标模型贪心序列完全一致，并完整触发部分拒绝、拒绝恢复与全部接受后的奖励 Token 路径。高接受率组必须体现出目标前向调用次数的减少，而低接受率对照组必须揭示提议开销如何抵消该收益；但这并不构成真实推理引擎加速证据。SDPA 对比实验必须固定掩码、张量形状、数据类型与数值正确性容差。

## 工作负载、容量与调度机制验证

```bash
sbatch slurm/25_workload_metrics.sbatch --workload small
sbatch slurm/26_kv_capacity.sbatch --workload small
sbatch slurm/27_paged_kv.sbatch --workload small
sbatch slurm/28_continuous_batching.sbatch --workload small
sbatch slurm/29_quantization.sbatch --workload small
```

请为后续实时压测明确定义 ISL/OSL、请求到达模式、并发度、TTFT/ITL 时间戳起止点及 AIPerf 聚合约定，以及输出 Token 统计口径。Lab 25 本身测量的是合成投影与循环算子计算量，其处理单位是批内行而非服务端请求，既不生成文本 Token，也不产出 TTFT/ITL 指标。进入实时引擎对比前，务必先确认 MHA/GQA/MQA 容量算术、分页分配/回收不变量以及调度器语义无误。Lab 29 必须通过所声明的张量误差门槛，并分别检视其逻辑字节计数与耗时观测。真实的常驻显存节省、服务延迟改善与模型输出质量均需通过合格的引擎实验加以验证；更小的权重体积本身无法直接证明服务更快。

Lab 36 是独立的本地策略校验实验，不依赖 GPU 或推理引擎：

```bash
"$COURSE_PYTHON" labs/36_kv_tiering.py --storage-gbps 2 --output-dir results/tiering-fast
"$COURSE_PYTHON" labs/36_kv_tiering.py --storage-gbps 0.2 --output-dir results/tiering-slow
```

保持请求到达序列与各层容量固定。结合完整指南中的重启与修订版本控制项，核验 TTL 过期、LRU 降级、命名空间隔离以及恢复与重计算之间的决策切换，并分别记录建模的前台开销与写入开销。无论是建模命中率还是假设带宽，都不能证明真实 KV 持久化、GPUDirect Storage 启用、TTFT 表现或实际存储性能。

## 单卡推理服务与流式响应

```bash
sbatch slurm/10_vllm_offline.sbatch --workload small
sbatch slurm/11_serving_client.sbatch
sbatch slurm/15_streaming_client.sbatch
sbatch slurm/20_prefix_cache_client.sbatch
```

请严格使用启动器文档指定的模型与不可变修订版本输入，并将冷启动阶段与稳态阶段分开测量。离线 vLLM 运行必须汇总全部实测请求、提示词与输出 Token 总数，以及完整测量窗口下的系统吞吐量。在线服务启动器会自动保存 Prometheus 指标快照与请求失败记录。执行前缀缓存 A/B 对比时，请确保对照组提示词 Token 数中位数比值位于实验声明的 0.8–1.2 区间内，并如实报告实际比值。应直接检视引擎侧缓存查询与命中计数，而不能仅凭可见文本重复就假定一定发生了复用。流式网络数据块也未必与模型生成的单个 Token 一一对应。

## 引擎合格性验证与因果优化报告

查看专用启动器参数选项、提交入门级 AIPerf 对比运行，并执行本地综合实验对比试验：

```bash
bash slurm/30_engine_profile.sbatch --experiment trtllm --help
sbatch slurm/15_streaming_client.sbatch --experiment aiperf --workload small
bash slurm/dynamo_disaggregated_preflight.sbatch --help
bash slurm/33_speculative_engine_client.sbatch --help
sbatch slurm/32_inference_capstone.sbatch --experiment trials --workload small
```

Lab 30 负责 TensorRT-LLM/Triton 引擎探测与剖析；Lab 15 的 `--experiment aiperf` 路径负责第 7 课引入的入门级 AIPerf 对比。上方提交命令会在本地回环地址拉起锁定默认模型、执行一次受控流式压测并自动关闭服务，运行前提是已准备好推理服务运行时（Lab 15 默认命令则运行课程自带的流式客户端）。独立的 Dynamo 预检脚本用于核查条件性合格门槛。真实引擎投机解码为可选实验，要求目标模型与草稿产物完全兼容。Dynamo 分离式推理仍属进阶实验，需先满足容量配比、跨机传输与路由前置条件。

请为注意力机制综合实验留存至少三次独立运行记录，确保张量形状、数值校验、耗时分布、显存观测及剖析器支撑的底层解释完整一致。对于单独开展合格性验证的实时服务压测活动，还需留存吞吐/延迟曲线、队列/KV/抢占指标、错误统计与质量检查结果，并保留被否决的假设以及正反交替的基线/候选试验顺序。若某项引擎或拓扑验证门槛尚未满足，应明确标注为待完成，切勿以仿真结果或 CPU 机制实验冒充真实线上服务证据。

## 分布式实操验证

跨机部署放置、互联传输、集合通信与应用级验证请前往[高级多卡通信实验集](../../advanced-gpu-communication/index.html)，在通过合格性验证的双节点 16 卡 H100 互联集群上开展，并严格遵循各实验对应的验收标准；两个单卡 TCP 节点无法用于验证高速互联性能。这些分布式核查项不作为上述本地单卡实验的前置门槛。
