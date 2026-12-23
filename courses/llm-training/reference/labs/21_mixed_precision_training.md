# Lab 21: 在完整训练更新中验证精度变化

数值精度的变化影响的不仅是前向传播的 Logits，梯度与优化器更新同样会受到影响。本实验从完全相同的初始状态与输入数据出发，对比微型 Transformer 在 FP32、BF16 以及带梯度缩放的 FP16 下的训练步表现。

## Diagram

![单次优化器步中的训练显存账本](../diagrams/training-memory-ledger-across-one-optimizer-step.svg)

## Run

```bash
# 常规执行
sbatch slurm/21_mixed_precision_training.sbatch --workload small

# 可选性能剖析
sbatch slurm/21_mixed_precision_training.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/21_mixed_precision_training/jobs/<JOB_ID>/result.json
```

精度选择需要明确的数值误差、状态更新与性能三方面证据支撑。
