# Lab 28: 对比完整 Prefill 与分块调度策略

长提示词处理可能会阻塞已经就绪、等待生成下一个 Token 的其他请求。本实验在固定请求到达序列下，建模不可抢占的完整 Prefill 与受限分块 Prefill 对准入机会的影响。

## Run

```bash
# 常规执行
sbatch slurm/28_continuous_batching.sbatch --workload small

# 可选性能剖析
sbatch slurm/28_continuous_batching.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/28_continuous_batching/jobs/<JOB_ID>/result.json
```

调度策略既决定系统的整体推进效率，也决定了哪些请求需要等待。
