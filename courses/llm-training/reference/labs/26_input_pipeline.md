# Lab 26: 诊断缓慢的训练数据生产者

即使模型本身计算高效，训练加速器仍可能因下一批次未能及时就绪而被迫等待。本实验利用确定性的样本标识和可配置的生产者延迟，对比串行数据加载与多 Worker 预取（Prefetch）加载。

## Run

```bash
# 常规执行
sbatch slurm/26_input_pipeline.sbatch --workload small --workers 2 --prefetch 2

# 可选性能剖析
sbatch slurm/26_input_pipeline.sbatch --workload small --workers 2 --prefetch 2 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_input_pipeline/jobs/<JOB_ID>/result.json
```

输入流水线优化必须保持数据完整性与样本顺序语义不变。
