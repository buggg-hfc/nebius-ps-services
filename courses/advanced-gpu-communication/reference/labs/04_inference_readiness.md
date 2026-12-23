# Lab 04: 验证双节点推理机制实验平台

在评估模型切分或在线服务行为之前，分布式推理同样需要确保各工作节点已正确就位。本实验在不启动推理引擎的前提下，核验双节点 H100 资源分配以及一次已知结果的 NCCL 集合通信。

## Run

```bash
# 常规执行
sbatch slurm/04_inference_readiness.sbatch --workload small

# 可选性能剖析
sbatch slurm/04_inference_readiness.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_inference_readiness/jobs/<JOB_ID>/result.json
```

分布式就绪验证包含多层独立门槛，切不可合并跳过。
