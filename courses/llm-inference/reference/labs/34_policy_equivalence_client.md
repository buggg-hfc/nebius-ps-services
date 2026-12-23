# Lab 34: 在调整推理服务策略时保持输出等价

调度策略或缓存策略的改动绝不能在表面改善延迟的同时，悄然改变预期的贪心解码输出。本实验针对单个服务策略变体采集贪心响应摘要，用以构建输出等价性校验门槛。

## Run

```bash
# 常规执行
sbatch slurm/34_policy_equivalence_client.sbatch --workload small

# 可选性能剖析
sbatch slurm/34_policy_equivalence_client.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/34_policy_equivalence_client/jobs/<JOB_ID>/result.json
```

服务策略优化除耗时测量外，还必须设置明确的语义等价性校验关卡。
