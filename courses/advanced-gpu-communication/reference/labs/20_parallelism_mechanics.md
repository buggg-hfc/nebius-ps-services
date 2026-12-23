# Lab 20: 追踪流水线与上下文切分在反向传播中的执行

流水线并行（PP）按模型层段切分，而上下文并行（CP）沿序列位置切分。本实验在两个 Rank 上通过刻意保持紧凑的计算负载，直观呈现两种并行策略的张量所有权归属与反向梯度传递机制。

## Run

```bash
# 常规执行
sbatch slurm/20_parallelism_mechanics.sbatch --workload small

# 可选性能剖析
sbatch slurm/20_parallelism_mechanics.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_parallelism_mechanics/jobs/<JOB_ID>/result.json
```

一切并行策略的设计都始于清晰的状态切分与张量所有权界定。
