# Lab 08: 对比缓存注意力与全量重计算

自回归生成在每一步都需要读取之前所有位置的键（Key）和值（Value）。KV Cache 会保留这些历史张量，使每个新步骤都能直接复用，而不必对整段前缀执行全量重计算。

## Run

```bash
# 常规执行
sbatch slurm/08_kv_cache.sbatch --workload small

# 可选性能剖析
sbatch slurm/08_kv_cache.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_kv_cache/jobs/<JOB_ID>/result.json
```

缓存机制以常驻显存状态和持续增长的显存读取为代价，换取免去重复投影与计算开销。
