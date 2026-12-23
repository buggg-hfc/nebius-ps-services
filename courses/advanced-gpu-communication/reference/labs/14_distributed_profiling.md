# Lab 14: 跨 Rank 关联 PyTorch 与 Nsight Systems 时间线

独立计算只有在下游消费方尚未依赖归约结果的那段窗口期内，才能与异步 All-Reduce 重叠执行。在本实验中，你将先测得关闭重叠的基线、核查跨 Rank 时间线证据，再在保持有效工作量固定不变的前提下切换单一重叠开关。

## Run

```bash
# 常规执行
sbatch slurm/14_distributed_profiling.sbatch --workload small --overlap off

# 可选性能剖析
sbatch slurm/14_distributed_profiling.sbatch --workload small --overlap off --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_distributed_profiling/jobs/<JOB_ID>/result.json
```

请借助时间线追踪定位通信相对于计算的真实起止时刻；带诊断插桩的运行耗时不可当作干净的基准测试证据。
