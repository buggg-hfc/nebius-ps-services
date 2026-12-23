# Lab 33: 测试感知 KV Cache 的推理请求路由

KV Cache 留存了已处理历史 Token 的注意力计算状态。当多条请求共享公共前缀时，感知缓存的路由器可以将新请求优先发往已持有对应缓存块的工作节点。

## Run

```bash
# 常规执行
sbatch slurm/33_dynamo_routing.sbatch --workload small --router round-robin

# 可选性能剖析
sbatch slurm/33_dynamo_routing.sbatch --workload small --router round-robin --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/33_dynamo_routing/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
