# Lab 05: 建立优化平台基准契约

只有当底层执行平台状态明确且运转正常时，性能优化对比才具有可解释性。本实验验证后续分布式优化练习所使用的双节点 H100 高级互联网络，包括 Rank 排布与已知结果的集合通信校验。

## Run

```bash
# 常规执行
sbatch slurm/05_transport_readiness.sbatch --workload small

# 可选性能剖析
sbatch slurm/05_transport_readiness.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_transport_readiness/jobs/<JOB_ID>/result.json
```

预检机制将平台硬件就绪问题与上层应用性能表现清晰隔离。
