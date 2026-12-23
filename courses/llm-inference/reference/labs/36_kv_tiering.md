# Lab 36: 建模 KV Cache 保留与恢复决策

只有当兼容的缓存状态能够留存至下一次请求到达、且将其恢复的成本低于重新计算时，可复用前缀才真正具备收益。本 CPU 实验对这类分层保留与恢复决策进行显式建模。

## Run

```bash
# 常规执行
sbatch slurm/36_kv_tiering.sbatch --host-prefixes 0 --storage-prefixes 0 --workload small

# 可选性能剖析
sbatch slurm/36_kv_tiering.sbatch --host-prefixes 0 --storage-prefixes 0 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/36_kv_tiering/jobs/<JOB_ID>/result.json
```

行之有效的缓存策略需要在有效复用收益、存储容量、数据搬运与写入开销之间取得平衡。
