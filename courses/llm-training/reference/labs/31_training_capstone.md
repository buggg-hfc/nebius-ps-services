# Lab 31: 在完整训练更新中验证一项优化

本综合实践在保持预期参数更新不变的前提下，将基线线性层训练步与采用库级偏置融合路径的候选实现进行对比。你需要综合正确性检验、重复计时、峰值显存以及显式 FLOP 核算，得出边界清晰的决策结论。

## Run

```bash
# 常规执行
sbatch slurm/31_training_capstone.sbatch --workload small --variant-order baseline-first

# 可选性能剖析
sbatch slurm/31_training_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/31_training_capstone/jobs/<JOB_ID>/result.json
```

交付的报告应包含不变量说明、数值验收门禁、全部独立试验记录、底层机制解释、局限性说明以及至少一项被证伪的假设。
