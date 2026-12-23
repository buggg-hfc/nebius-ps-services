# Lab 01: 追踪完整的微型 Transformer 训练步

单个训练步将 Token ID 变换为预测结果、评估预测误差、反向传播梯度并更新参数。本实验将该完整闭环缩小到可在单张 H100 GPU 上逐项检查的规模。

## Run

```bash
# 常规执行
sbatch slurm/01_tiny_transformer_train.sbatch --workload small

# 可选性能剖析
sbatch slurm/01_tiny_transformer_train.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_tiny_transformer_train/jobs/<JOB_ID>/result.json
```

训练验收需要可观测的学习信号与状态变化，而不仅仅是循环执行结束。
