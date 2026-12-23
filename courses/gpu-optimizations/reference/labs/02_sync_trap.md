# Lab 02: 消除不必要的每步主机同步

将 CUDA 标量读取到 Python 中可能会迫使主机等待 GPU 执行完成。在反复迭代的循环中，这类等待会阻碍主机高效地持续提交后续任务。

## Run

```bash
# 常规执行
sbatch slurm/02_sync_trap.sbatch --workload small

# 可选性能剖析
sbatch slurm/02_sync_trap.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_sync_trap/jobs/<JOB_ID>/result.json
```

将观测读取合并为批量汇总可以在不改变数学工作负载的前提下提升执行效率，但也会改变获取观测值的时机。
