# Lab 28: 测试 NCCL 网络接口选择策略

主机通道适配器（HCA）负责将工作节点接入 InfiniBand 互联网络，而 NCCL 会依据节点物理拓扑自动挑选可用网卡与通信路径。

## Run

```bash
# 常规执行
sbatch slurm/28_nic_selection.sbatch --workload small --server-hca "$SERVER_HCA" --client-hca "$CLIENT_HCA" --hca-policy all

# 可选性能剖析
sbatch slurm/28_nic_selection.sbatch --workload small --server-hca "$SERVER_HCA" --client-hca "$CLIENT_HCA" --hca-policy all --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/28_nic_selection/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
