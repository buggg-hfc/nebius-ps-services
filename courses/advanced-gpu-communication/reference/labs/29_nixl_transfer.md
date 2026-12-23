# Lab 29: 测量 NIXL GPU 数据传输进度

NVIDIA Inference Xfer Library（NIXL）依托底层传输后端在不同内存区域之间高效搬运数据；独立的进度线程（Progress Thread）可脱离调用线程自主推进传输任务。

## Run

```bash
# 常规执行
sbatch slurm/29_nixl_transfer.sbatch --workload small --progress-thread off

# 可选性能剖析
sbatch slurm/29_nixl_transfer.sbatch --workload small --progress-thread off --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/29_nixl_transfer/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
