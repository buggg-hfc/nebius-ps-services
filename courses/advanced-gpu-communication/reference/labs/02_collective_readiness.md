# Lab 02: 验证双节点 H100 平台就绪状态

在解读任何 GPU 计时数据之前，必须先确认程序确实运行在你预期的目标平台上。本实验在两台八卡工作节点上各启用 1 个参与 Rank，依次验证进程排布、设备可见性与跨节点通信。如果你是从《GPU 基础架构与执行原理》第 12 课跳转而来，只需先读完该课并完成共享环境准备与互联验证即可——《GPU 性能优化工程》、专题方向课程、Lab 01 与 Lab 03–07 均非前置要求。配套启动脚本仍会对整套十六卡 H100 互联网络执行检查。请务必确认本实验的排布与正确性校验全部通过后，再继续运行 Lab 08。

## Run

```bash
# 常规执行
sbatch slurm/02_collective_readiness.sbatch --workload small

# 可选性能剖析
sbatch slurm/02_collective_readiness.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_collective_readiness/jobs/<JOB_ID>/result.json
```

至此，你已确立后续集合通信实验所依赖的明确执行拓扑。
