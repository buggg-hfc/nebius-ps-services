# Lab 30: 剖析微型训练步中的算子执行

训练步性能剖析有助于将前向传播、损失计算、反向传播与优化器工作关联到高耗时算子。本实验捕获一个有界规模的微型模型训练步，并输出精简的算子摘要。常规执行使用内置的 PyTorch Profiler 采集器；启用外部剖析器捕获时会自动将其禁用。

## Run

```bash
# 常规执行
sbatch slurm/30_training_profiler.sbatch --workload small

# 可选性能剖析
sbatch slurm/30_training_profiler.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_training_profiler/jobs/<JOB_ID>/result.json
```

性能剖析用于提出因果假设，其本身并不等同于加速证明。
