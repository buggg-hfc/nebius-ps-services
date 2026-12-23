# Lab 11: 区分 Warp 通道利用率与网格尾部效应

工作分配不均会在多个层级造成执行容量浪费。本实验有意将两个机制拆开验证：一方面用 Python 模型刻画 Warp 内部循环的通道利用率，另一方面在 H100 上实测网格（Grid）末尾不完整波次（Partial Wave）的调度尾部行为。

## Run

```bash
# 正常运行
sbatch slurm/11_scheduler_tail.sbatch --workload small

# 可选性能剖析
sbatch slurm/11_scheduler_tail.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_scheduler_tail/jobs/<JOB_ID>/result.json
```

在解读实测调度器尾部耗时时，请将模拟得到的完工总时长（Makespan）视为乐观下界参考。
