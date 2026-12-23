# Lab 03: 验证分布式训练资源分配

分布式训练的正确性取决于每个进程都独占预期的 GPU 设备并加入同一个通信组。在进入 DDP、FSDP2 或多维并行训练实验之前，本实验在两台八卡 H100 工作节点上各启用 1 个参与 Rank 进行核验。

## Run

```bash
# 常规执行
sbatch slurm/03_training_readiness.sbatch --workload small

# 可选性能剖析
sbatch slurm/03_training_readiness.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_training_readiness/jobs/<JOB_ID>/result.json
```

平台就绪是必要前提，但本身并不验证具体训练算法的正确性。
