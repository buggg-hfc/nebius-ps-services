# Lab 18: 使用长度分桶减少 Prefill 填充开销

当批次中某条提示词远长于其他提示词时，将其统一填充为单个矩形批次会造成大量无效计算浪费。本实验针对同一组提示词，对比单次整批填充与按长度划分为两个桶执行 Prefill 的差异。

## Run

```bash
# 常规执行
sbatch slurm/18_padding_bucketing.sbatch --workload small

# 可选性能剖析
sbatch slurm/18_padding_bucketing.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/18_padding_bucketing/jobs/<JOB_ID>/result.json
```

只有当长度分桶既保持计算语义等价、又在选定的测量边界上带来净性能收益时，这项优化才真正成立。
