# Lab 08: 实现全局到共享内存的双缓冲异步拷贝

异步拷贝可以在计算当前分块的同时提前准备下一个分块，但前提是具备正确的缓冲编排以及足够多的独立计算量。本实验对比串行分块变换与基于 Cooperative Groups 的双缓冲异步拷贝流水线。

## Run

```bash
# 常规执行
sbatch slurm/08_async_pipeline.sbatch --workload small

# 可选性能剖析
sbatch slurm/08_async_pipeline.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_async_pipeline/jobs/<JOB_ID>/result.json
```

流水线化必须建立在明确的生产者/消费者同步契约之上。
