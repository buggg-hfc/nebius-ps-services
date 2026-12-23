# Lab 01: 对比 CPU 计时器与 CUDA Event

本实验通过三种方式测量同一个 GPU 操作，以揭示基准测试中的常见误区：仅计时主机端异步提交任务的耗时。你将对比未同步主机计时、同步主机计时与 CUDA Event 计时之间的差异。

## Run

```bash
# 常规执行
sbatch slurm/01_timing_basics.sbatch --workload small

# 可选性能剖析
sbatch slurm/01_timing_basics.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_timing_basics/jobs/<JOB_ID>/result.json
```

CUDA Event 时间区间可能包含空闲间隔；请仔细核对命名后的主机计时边界与 Event 计时边界。
