# Lab 22: 在固定全局批大小下调优微批次切分

数据并行在多卡之间复制模型并将训练样本切分处理。在本实验中，你将先测得基线表现、核查实测证据，再在保持全局有效训练工作量固定不变的前提下调整单一微批次（Microbatch）控制变量。

## Run

```bash
# 常规执行
sbatch slurm/22_fabric_training.sbatch --workload small --microbatch 1

# 可选性能剖析
sbatch slurm/22_fabric_training.sbatch --workload small --microbatch 1 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/22_fabric_training/jobs/<JOB_ID>/result.json
```

请针对所选微批次大小核查单步耗时与数值正确性，并仅在有效训练总工作量严格等价的运行之间进行对比。
