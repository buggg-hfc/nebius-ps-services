# Lab 07: 关联线程块大小、活跃状态与占用率上限

更多的驻留 Warp 有助于隐藏访存与指令延迟，但核函数的寄存器消耗、局部存储以及线程块几何配置共同限制了驻留上限。本实验扫描不同的线程块大小，并分别增加每线程的活跃状态以观察资源权衡。

## Run

```bash
# 常规执行
sbatch slurm/07_resource_sweep.sbatch --workload small

# 可选性能剖析
sbatch slurm/07_resource_sweep.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_resource_sweep/jobs/<JOB_ID>/result.json
```

应针对实际瓶颈调优资源配置，而不要盲目追求最高占用率百分比。
