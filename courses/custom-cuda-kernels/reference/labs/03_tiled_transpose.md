# Lab 03: 实现合并访存转置并消除共享内存 Bank 冲突

直接实现矩阵转置天然会导致读取或写入之一变成跨步访存。本实验横向对比朴素转置、无填充共享内存分块转置与带填充共享内存分块转置三种 CUDA 实现。

## Run

```bash
# 常规执行
sbatch slurm/03_tiled_transpose.sbatch --workload small

# 可选性能剖析
sbatch slurm/03_tiled_transpose.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_tiled_transpose/jobs/<JOB_ID>/result.json
```

分块（Tiling）统筹了全局合并访存与片上局部重排，而填充（Padding）则用于改写共享内存的 Bank 映射。
