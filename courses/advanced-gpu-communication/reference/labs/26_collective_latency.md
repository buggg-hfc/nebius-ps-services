# Lab 26: 分离集合通信延迟与有效载荷吞吐

All-Reduce 汇总所有参与 Rank 的数值并将最终结果返回给每一方。对于仅有 4 字节的极小载荷，核函数启动、传输协议握手与同步开销占据绝对主导地位。

## Run

```bash
# 常规执行
sbatch slurm/26_collective_latency.sbatch --workload small --algorithm auto

# 可选性能剖析
sbatch slurm/26_collective_latency.sbatch --workload small --algorithm auto --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_collective_latency/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
