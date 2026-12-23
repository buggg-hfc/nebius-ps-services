# Lab 06: 保持输出顺序重排不等长工作负载

当相邻通道（Lane）执行不同规模的工作量时，先完成的通道会处于闲置状态并等待其他通道继续执行。本实验对比长短任务交错排布与分组重排方案，同时严格保留每个输入项原本对应的计算语义与输出位置。

## Run

```bash
# 常规执行
sbatch slurm/06_divergence_tail.sbatch --workload small

# 可选性能剖析
sbatch slurm/06_divergence_tail.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_divergence_tail/jobs/<JOB_ID>/result.json
```

只有在重排所带来的收益能够覆盖打包与回写等全部额外成本时，分组重排才值得采纳。
