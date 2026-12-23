# Lab 15: 使用 DDP 训练参数复制模型

DistributedDataParallel（DDP）让每张 GPU 各自处理不同的数据分片，同时保持各完整模型副本的参数更新严格同步。本实验在两台 H100 节点上各启用 1 个 Rank，对精简语言模型执行 DDP 训练。

## Run

```bash
# 常规执行
sbatch slurm/15_ddp_train.sbatch --workload small

# 可选性能剖析
sbatch slurm/15_ddp_train.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_ddp_train/jobs/<JOB_ID>/result.json
```

DDP 负责协调多个模型副本的梯度同步，但并不会削减单个 Rank 上常驻模型状态的显存占用。
