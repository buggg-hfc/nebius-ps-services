# Lab 06: 拆解组相对策略优化目标

GRPO 利用同一提示词下多个补全响应的奖励分数构造相对训练信号。本实验无需加载语言模型，直接在小型 GPU 张量上独立剖析该优化目标的计算过程。

## Run

```bash
# 常规执行
sbatch slurm/06_grpo_objective.sbatch --workload small

# 可选性能剖析
sbatch slurm/06_grpo_objective.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_grpo_objective/jobs/<JOB_ID>/result.json
```

该目标函数将组内相对奖励转化为受裁剪约束的策略更新信号。
