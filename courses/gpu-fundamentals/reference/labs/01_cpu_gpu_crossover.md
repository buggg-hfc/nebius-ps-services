# Lab 01: 找出向量计算的 CPU–GPU 性能拐点

GPU 虽然能极快地执行算术运算，但在完整应用对比中仍可能落败，因为数据传输与内核启动本身都需要时间。本实验在同一表达式 `x * y + x` 上，分别对比 CPU 执行、输入已常驻 GPU 显存的设备执行，以及包含输入输出传输在内的端到端 GPU 执行。

## Run

```bash
# 正常运行
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small

# 可选性能剖析
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_cpu_gpu_crossover/jobs/<JOB_ID>/result.json
```

计算放置决策不仅取决于算术吞吐速度，还同样取决于数据的驻留生命周期。
