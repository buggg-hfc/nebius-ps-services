# Lab 11: 测量并发补全请求性能

推理服务系统的性能涵盖请求处理、调度与完整响应交付，而不仅仅是 GPU 算子执行耗时。本实验向本地 OpenAI 兼容服务端点发送受控并发请求，并测量整个客户端压测轮次的端到端表现。

## Run

```bash
# 常规执行
sbatch slurm/11_serving_client.sbatch --workload small

# 可选性能剖析
sbatch slurm/11_serving_client.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_serving_client/jobs/<JOB_ID>/result.json
```

客户端性能测量必须明确声明请求到达模式、并发负载与输出语义。
