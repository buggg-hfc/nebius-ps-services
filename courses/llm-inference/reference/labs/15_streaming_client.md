# Lab 15: 观测首个内容到达与流式响应间隔

用户对流式生成的直观体验由等待首个内容到达的时间以及后续连续输出间隔共同决定。本实验从本地回环服务采集并记录这些客户端边界事件。

## Run

```bash
# 常规执行
sbatch slurm/15_streaming_client.sbatch --workload small

# 可选性能剖析
sbatch slurm/15_streaming_client.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_streaming_client/jobs/<JOB_ID>/result.json
```

请如实测量客户端实际观测到的事件，并对其指标含义予以准确命名。
