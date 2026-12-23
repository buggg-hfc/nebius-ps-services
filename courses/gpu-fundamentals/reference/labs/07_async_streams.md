# Lab 07: 区分主机提交时间与设备完成时间

GPU 工作通常以异步方式入队，因此 Python 调用很快返回并不代表 GPU 运算耗时很短。本实验针对矩阵计算任务，对比主机提交耗时、单流串行设备执行耗时以及独立多流执行耗时。

## Run

```bash
# 正常运行
sbatch slurm/07_async_streams.sbatch --workload small

# 可选性能剖析
sbatch slurm/07_async_streams.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_async_streams/jobs/<JOB_ID>/result.json
```

CUDA Stream（流）用于表达彼此独立的工作关系，但本身并不会凭空变出额外的硬件算力。
