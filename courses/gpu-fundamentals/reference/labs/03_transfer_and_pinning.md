# Lab 03: 测量可分页与页锁定主机内存传输性能

页锁定内存（Pinned Memory）有助于 GPU 直接传输数据，但仅仅分配页锁定缓冲区并发起非阻塞拷贝，并不会自动实现传输与计算的重叠。本实验使用包含等待每次拷贝完成的 CPU 计时器，测量四种主机到设备（H2D）拷贝组合的性能表现。

## Run

```bash
# 正常运行
sbatch slurm/03_transfer_and_pinning.sbatch --workload small

# 可选性能剖析
sbatch slurm/03_transfer_and_pinning.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_transfer_and_pinning/jobs/<JOB_ID>/result.json
```

页锁定内存只是实现异步与重叠的前提机制，而非重叠执行的保证。
