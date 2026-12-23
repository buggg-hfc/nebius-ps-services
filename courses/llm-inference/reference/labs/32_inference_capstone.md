# Lab 32: 撰写因果注意力优化综合报告

本综合实验有意复用 Lab 24 的显式注意力与 SDPA 对比场景，并采用相同的 BF16 张量与数学掩码。Lab 24 用于建立后端调度与数值行为认知；而此处的新能力目标，是基于独立试验、正反顺序对照以及通过证据校验的汇总结果，做出经得起推敲的工程决策。

## Run

```bash
# 常规执行
sbatch slurm/32_inference_capstone.sbatch --workload small --variant-order baseline-first

# 可选性能剖析
sbatch slurm/32_inference_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_inference_capstone/jobs/<JOB_ID>/result.json
```

交付一份边界清晰、由底层机制与实测证据支撑的注意力优化报告。
