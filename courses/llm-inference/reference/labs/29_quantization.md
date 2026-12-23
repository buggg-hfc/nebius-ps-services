# Lab 29: 剖析量化权重与 KV Cache 的存储机制

量化在缩减存储负载的同时，也会引入缩放因子元数据、转换开销与数值误差。本实验实现对称 INT8 权重与 KV 表示，并将其反量化重建结果与 BF16 参考值进行对比。

## Run

```bash
# 常规执行
sbatch slurm/29_quantization.sbatch --workload small

# 可选性能剖析
sbatch slurm/29_quantization.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/29_quantization/jobs/<JOB_ID>/result.json
```

请严格区分数值表示、算子支持、显存分配、端到端延迟与输出质量五类不同维度的结论。
