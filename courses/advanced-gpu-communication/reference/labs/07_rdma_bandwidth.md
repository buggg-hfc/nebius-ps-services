# Lab 07: 验证基于 InfiniBand 的主机与显存带宽

RDMA 允许网卡直接访问已注册的内存区域，无需 CPU 逐字节介入搬运有效载荷。在本实验中，你将先测得基线、核查证据，再在保持有效传输量固定不变的前提下切换单一存储路径控制变量。

## Run

```bash
# 常规执行
sbatch slurm/07_rdma_bandwidth.sbatch --workload small --memory host --server-device "${SERVER_HCA:?qualified mlx5 device}" --client-device "${CLIENT_HCA:?qualified mlx5 device}"

# 可选性能剖析
sbatch slurm/07_rdma_bandwidth.sbatch --workload small --memory host --server-device "${SERVER_HCA:?qualified mlx5 device}" --client-device "${CLIENT_HCA:?qualified mlx5 device}" --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_rdma_bandwidth/jobs/<JOB_ID>/result.json
```

请针对选定的内存路径与网卡对解读经校验的 `perftest` 吞吐结果；CUDA 时间线追踪并不能直接度量 RDMA 物理链路带宽。
