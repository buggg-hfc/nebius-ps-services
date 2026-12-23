# Lab 05: 定位 DataLoader 输入流水线中的等待瓶颈

GPU 利用率受限的原因有时并非设备计算本身，而是下一批次数据的准备与交付过慢。本实验在确定性合成样本上对比零个与四个 DataLoader 工作进程（Worker）的表现。

## Run

```bash
# 常规执行
sbatch slurm/05_input_pipeline.sbatch --workload small

# 可选性能剖析
sbatch slurm/05_input_pipeline.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_input_pipeline/jobs/<JOB_ID>/result.json
```

先核验所交付的批次数据完全正确，再对比该合成数据集下零个 Worker 与四个 Worker 的吞吐表现。
