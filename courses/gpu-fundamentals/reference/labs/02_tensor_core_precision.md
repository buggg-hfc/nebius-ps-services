# Lab 02: 对比矩阵乘精度、误差与吞吐量

降低精度可以解锁更快的矩阵计算路径，但更快的矩阵乘法只有在数值误差处于可接受范围内时才具有实用价值。本实验在 H100 上对比四种具体的 PyTorch 矩阵乘法（matmul）精度模式。

## Run

```bash
# 正常运行
sbatch slurm/02_tensor_core_precision.sbatch --workload small

# 可选性能剖析
sbatch slurm/02_tensor_core_precision.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_tensor_core_precision/jobs/<JOB_ID>/result.json
```

请以 FP32 `highest` 策略结果作为参考基准，综合对比各精度模式的吞吐量与数值误差。
