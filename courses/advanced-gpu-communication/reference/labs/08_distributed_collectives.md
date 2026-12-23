# Lab 08: 实测双节点 NCCL All-Reduce 性能

分布式作业的推进速度不可能快于其必需数据交换的速度上限。本实验跨两台工作节点对已知张量执行 All-Reduce 归约，并测量消息尺寸如何影响完成耗时。如果你是从《GPU 基础架构与执行原理》第 12 课跳转而来，请先读完该课正文，并在已准备且经验证的十六卡 H100 互联网络上完成 Lab 02 的排布与正确性校验后再运行本实验；《GPU 性能优化工程》、专题方向课程、Lab 01 与 Lab 03–07 均非前置要求。启动脚本会预留十六卡网络并启用 2 个参与 Rank；完成本实验后，请返回《GPU 基础架构与执行原理》继续完成第 12 课。

## Run

```bash
# 常规执行
sbatch slurm/08_distributed_collectives.sbatch --workload small --payload-mib 4

# 可选性能剖析
sbatch slurm/08_distributed_collectives.sbatch --workload small --payload-mib 4 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_distributed_collectives/jobs/<JOB_ID>/result.json
```

只有在明确给出物理拓扑、消息尺寸与所计时操作边界的前提下，集合通信速率才具备实际解读意义。
