# Lab 20: 在实时引擎中验证可复用提示词前缀

重复出现的提示词前缀可以复用此前已计算的 KV 状态，但仅凭可见文本重复并不足以证明发生了缓存命中。本实验在本地推理引擎上对比重复前缀与唯一前缀两组请求队列的表现。

## Run

```bash
# 常规执行
sbatch slurm/20_prefix_cache_client.sbatch --workload small

# 可选性能剖析
sbatch slurm/20_prefix_cache_client.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_prefix_cache_client/jobs/<JOB_ID>/result.json
```

关于缓存收益的论断必须同时具备复用标识、工作负载控制与引擎侧命中指标三方面证据。
