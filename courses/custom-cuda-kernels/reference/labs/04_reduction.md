# Lab 04: 对比原子操作、分层归约与 CUB 归约

归约操作将大量输入合并为极少数输出，因此写竞争与聚合策略至关重要。本实验分别使用“每元素一次原子累加”、“Warp/线程块内分层聚合加每块一次原子累加”以及 CUB 维护的设备级归约来计算向量总和。

## Run

```bash
# 常规执行
sbatch slurm/04_reduction.sbatch --workload small

# 可选性能剖析
sbatch slurm/04_reduction.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/04_reduction/jobs/<JOB_ID>/result.json
```

在编写更多自定义归约代码之前，应先采用分层聚合策略，并与成熟的受维护基础原语进行横向对比。
