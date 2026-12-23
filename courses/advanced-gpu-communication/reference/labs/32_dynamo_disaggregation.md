# Lab 32: 对比聚合式与分离式 Dynamo 推理服务

Prefill 阶段处理输入提示词并构建 KV Cache，Decode 阶段则反复读取该缓存逐个生成新 Token。NVIDIA Dynamo 支持将这两个阶段拆分部署到不同的工作节点，并通过 NIXL 跨机传输 KV Cache 数据。

## Diagram

![保持十六张 GPU 不变，调整推理阶段部署方式](../diagrams/dynamo-placement.svg)

## Run

```bash
# 常规执行
sbatch slurm/32_dynamo_disaggregation.sbatch --workload small --layout aggregated

# 可选性能剖析
sbatch slurm/32_dynamo_disaggregation.sbatch --workload small --layout aggregated --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_dynamo_disaggregation/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
