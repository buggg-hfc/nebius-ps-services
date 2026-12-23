# Lab 02: 权衡微批次大小与峰值显存

当完整批次无法装入显存时，梯度累积可在单次参数更新之前将其工作量拆分为多个较小的微批次。本实验在固定形状的多层感知机（MLP）回归问题上对比全批次梯度与累积梯度。

## Run

```bash
# 常规执行
sbatch slurm/02_gradient_accumulation.sbatch --workload small

# 可选性能剖析
sbatch slurm/02_gradient_accumulation.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_gradient_accumulation/jobs/<JOB_ID>/result.json
```

只有在损失加权与参数更新边界均正确的前提下，梯度累积才能保持原有训练目标不变。
