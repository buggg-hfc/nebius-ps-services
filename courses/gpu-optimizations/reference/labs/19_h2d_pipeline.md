# Lab 19: 基于有界输入环形队列重叠 H2D 拷贝与计算

非阻塞（Nonblocking）拷贝能够提前释放 CPU，但 GPU 仍可能按顺序串行执行拷贝与计算算子。本实验将这两种效应拆开进行独立验证。

## Run

```bash
# 常规执行
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2 --workload small

# 可选性能剖析
sbatch slurm/19_h2d_pipeline.sbatch --mode serial --slots 2 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/19_h2d_pipeline/jobs/<JOB_ID>/result.json
```

主机端异步提交、生产者预取以及设备端重叠执行是三种彼此独立的机制。
