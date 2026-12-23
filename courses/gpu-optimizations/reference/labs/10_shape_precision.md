# Lab 10: 测绘库实现在不同形状与数据类型下的行为

矩阵数值库会根据输入形状与精度选择底层算子实现，因此相近的维度也可能导致显著的性能差异。本实验遍历多种矩阵宽度与数据类型，并将每种配置的结果分别与其对应的参考值进行校验。

## Run

```bash
# 常规执行
sbatch slurm/10_shape_precision.sbatch --workload small

# 可选性能剖析
sbatch slurm/10_shape_precision.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_shape_precision/jobs/<JOB_ID>/result.json
```

请将每种形状与数据类型分别与各自的正确性参考值对比；不同维度对应的计算工作量并不相同。
