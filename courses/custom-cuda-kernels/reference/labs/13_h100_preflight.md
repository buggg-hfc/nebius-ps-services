# Lab 13: 构建并识别 H100 CUDA 执行目标

自定义核函数的运行依赖编译器、目标架构、运行时库与物理设备四者完全一致。本实验在开展任何性能优化实验之前，先确立所需的 H100/SM90 执行目标。

## Run

```bash
# 常规执行
sbatch slurm/13_h100_preflight.sbatch --workload small

# 可选性能剖析
sbatch slurm/13_h100_preflight.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_h100_preflight/jobs/<JOB_ID>/result.json
```

可复现的核函数工程实践，始于明确的工具链版本与执行目标校验。
