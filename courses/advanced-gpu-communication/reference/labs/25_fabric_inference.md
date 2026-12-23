# Lab 25: 对比请求副本与张量并行解码

请求副本（Request Replication）将不同推理请求分发给彼此独立的完整权重副本处理。在本实验中，你将先测量副本部署基线、审视实测证据，再在保持总有效计算量不变的前提下切换单一部署切分策略。

## Run

```bash
# 常规执行
sbatch slurm/25_fabric_inference.sbatch --workload small --placement replicated

# 可选性能剖析
sbatch slurm/25_fabric_inference.sbatch --workload small --placement replicated --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_fabric_inference/jobs/<JOB_ID>/result.json
```

请核查选定部署方案的延迟与正确性；在对比请求副本与张量切分方案时，务必保持推理请求工作负载完全一致。
