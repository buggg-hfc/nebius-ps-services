# Lab 09: 扫描每个 Triton 程序的逻辑工作量

启动几何配置（Launch Geometry）决定了问题如何在各个 GPU 程序实例之间切分，以及最后一个不完整程序实例中还剩余多少尾部工作。本 Python/Triton 实验在保持每个程序固定为 4 个 Warp 的前提下，扫描每个程序负责的逻辑元素数量。

## Run

```bash
# 正常运行
sbatch slurm/09_triton_launch_geometry.sbatch --workload small

# 可选性能剖析
sbatch slurm/09_triton_launch_geometry.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_triton_launch_geometry/jobs/<JOB_ID>/result.json
```

调优启动几何配置时，必须始终保证索引映射与有效计算量完全不变。
