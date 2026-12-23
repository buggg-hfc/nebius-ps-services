# Lab 13: 决定哪些 Token 参与训练损失计算

提示词文本和填充位（Padding）虽然出现在训练批次中，但未必都是预期的训练预测目标。本实验构造两条简短的因果序列，并显式屏蔽选定的标签位置。

## Run

```bash
# 常规执行
sbatch slurm/13_loss_masking.sbatch --workload small

# 可选性能剖析
sbatch slurm/13_loss_masking.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_loss_masking/jobs/<JOB_ID>/result.json
```

监督边界本身就是训练目标不可分割的一部分。
