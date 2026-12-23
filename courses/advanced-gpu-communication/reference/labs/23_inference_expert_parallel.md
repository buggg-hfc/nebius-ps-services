# Lab 23: 将推理 Token 路由至对应专家所在节点

专家并行推理先将各 Token 分派到拥有对应专家权重的 Rank 上执行计算，随后再把输出按原始顺序归还。本实验在两台 H100 节点上实现这一完整往返路径，并汇报各专家之间的负载均衡情况。

## Run

```bash
# 常规执行
sbatch slurm/23_inference_expert_parallel.sbatch --workload small

# 可选性能剖析
sbatch slurm/23_inference_expert_parallel.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/23_inference_expert_parallel/jobs/<JOB_ID>/result.json
```

专家并行（EP）的推理性能取决于路由通信开销与各专家负载平衡度的综合作用。
