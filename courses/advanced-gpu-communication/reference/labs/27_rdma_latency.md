# Lab 27: 测量显存 RDMA 读操作的完成延迟

远程直接内存访问（RDMA）允许网卡直接访问已注册的内存区域，无需让远端 CPU 逐条拷贝消息。本实验测量可靠连接（Reliable-Connected，RC）模式下 RDMA 读操作的完成延迟。

## Run

先从主机内存基线起步，再将 `--memory host` 替换为集群已验证支持的 `--memory cuda-dmabuf` 或 `--memory cuda-peermem` 显存路径。务必保持工作负载与载荷尺寸完全相同，以精准隔离内存路径差异。

```bash
# 常规执行
sbatch slurm/27_rdma_latency.sbatch --workload small --server-device "$SERVER_HCA" --client-device "$CLIENT_HCA" --memory host

# 可选性能剖析
sbatch slurm/27_rdma_latency.sbatch --workload small --server-device "$SERVER_HCA" --client-device "$CLIENT_HCA" --memory host --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_rdma_latency/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
