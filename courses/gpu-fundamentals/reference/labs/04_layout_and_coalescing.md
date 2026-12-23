# Lab 04: 评估跨步访存与内存重排开销

张量形状本身并不能揭示相邻元素在显存中的物理排列方式。本实验在严格保持各对照组数学语义一致的前提下，对比连续内存张量、转置跨步视图，以及对该视图执行连续化重排拷贝后的性能与综合开销。

## Run

```bash
# 正常运行
sbatch slurm/04_layout_and_coalescing.sbatch --workload small

# 可选性能剖析
sbatch slurm/04_layout_and_coalescing.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_layout_and_coalescing/jobs/<JOB_ID>/result.json
```

优化时必须考量完整的数据路径，而不能只盯着“看似免费”的格式转换之后的那一步算子。
