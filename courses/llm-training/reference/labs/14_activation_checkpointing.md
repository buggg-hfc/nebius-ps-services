# Lab 14: 对比隔层与全层激活检查点

激活检查点通过在反向传播期间重计算选定的前向操作（而非保留全部中间结果）来节省显存。本实验在三条工作量匹配的微型 Transformer 路径之间进行对比，并校验损失以及所有可训练参数的梯度。

## Run

```bash
# 常规执行
sbatch slurm/14_activation_checkpointing.sbatch --workload small

# 可选性能剖析
sbatch slurm/14_activation_checkpointing.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_activation_checkpointing/jobs/<JOB_ID>/result.json
```

该等价前向/反向传播对比不包含优化器计算与优化器状态，因此未检验优化器参数更新的等价性。
