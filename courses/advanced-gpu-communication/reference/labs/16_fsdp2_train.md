# Lab 16: 观测 FSDP2 分片训练状态

全分片数据并行（FSDP）通过将参数、梯度与优化器状态跨 Rank 切分来降低单卡常驻显存压力，但在执行前向与反向计算时仍需按需聚合还原完整参数。本实验在两台 H100 节点上将 FSDP2 应用于精简 Transformer 模型。

## Run

```bash
# 常规执行
sbatch slurm/16_fsdp2_train.sbatch --workload small

# 可选性能剖析
sbatch slurm/16_fsdp2_train.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_fsdp2_train/jobs/<JOB_ID>/result.json
```

应依据训练状态分布与端到端关键路径模型来理性决策分片策略。
