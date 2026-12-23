# Lab 01: 验证 GPU 互联拓扑与 Rank 排布

一个 Rank 对应一个参与分布式计算的进程，其本地 Rank（Local Rank）决定它在当前节点上绑定的 GPU。本就绪检查验证各进程的 Rank 排布、可见 GPU 物理链路以及一次具有已知精确和的小规模 All-Reduce。

## Diagram

![两类互联通信域边界](../diagrams/fabric-boundaries.svg)

## Run

```bash
# 常规执行
sbatch slurm/01_fabric_topology.sbatch --workload small

# 可选性能剖析
sbatch slurm/01_fabric_topology.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_fabric_topology/jobs/<JOB_ID>/result.json
```

请结合输出结果，阐明 Rank 记录、可见 GPU 链路与已知精确和校验如何共同确立本次集群资源分配的就绪状态。
