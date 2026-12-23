# Lab 04: 使用 CUDA Graph 重放固定形状工作负载

CUDA Graph 是一份可复用的设备操作及其依赖关系执行计划。捕获（Capture）会将兼容的设备任务记录到该计划中；重放（Replay）会重新执行这份计划，而非直接返回缓存的输出数值。

## Run

```bash
# 常规执行
sbatch slurm/04_cuda_graphs.sbatch --workload small

# 可选性能剖析
sbatch slurm/04_cuda_graphs.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_cuda_graphs/jobs/<JOB_ID>/result.json
```

请先确认固定形状的正确性校验通过，再对比即时执行（Eager）与 CUDA Graph 重放的耗时。
