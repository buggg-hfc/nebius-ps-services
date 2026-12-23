# Lab 12: 对比单卡与双节点 DDP 扩展效率

增加 GPU 在提升总算力的同时，也引入了额外的跨卡与跨机通信开销。本实验在严格保持全局批大小（Global Batch Size）不变的前提下，分别在单张 GPU 和双节点 DistributedDataParallel（DDP）上运行受控训练步长。常规执行仅使用单张 GPU；`--experiment two-node` 与 Nsight Systems 剖析则运行在双节点上。

## Run

```bash
# 常规执行
sbatch slurm/12_distributed_scaling.sbatch --workload small --global-batch 64

# 可选性能剖析
sbatch slurm/12_distributed_scaling.sbatch --workload small --global-batch 64 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_distributed_scaling/jobs/<JOB_ID>/result.json
```

扩展效率属于端到端系统属性，必须建立在明确且固定的工作负载契约之上。
