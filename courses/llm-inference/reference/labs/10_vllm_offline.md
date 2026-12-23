# Lab 10: 使用 vLLM 测量离线批处理生成

离线推理直接向推理引擎提交已知的提示词集合，而不暴露 HTTP 服务边界。本实验在已准备好的原生运行时中执行真实 vLLM 批量生成，并完整统计所有实测请求与输出 Token 数量。

## Run

```bash
# 常规执行
sbatch slurm/10_vllm_offline.sbatch --workload small

# 可选性能剖析
sbatch slurm/10_vllm_offline.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_vllm_offline/jobs/<JOB_ID>/result.json
```

离线吞吐量评估必须以完整的工作量统计与固定的生成语义为前提。
