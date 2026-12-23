# Lab 05: 对比访存受限与计算受限工作负载

Roofline 性能推理的第一步，是在查看实测速度之前先统计运算量与数据搬运量。本实验提供两个形成鲜明对比的工作负载样本：逐元素向量表达式与矩阵乘法。

## Run

```bash
# 正常运行
sbatch slurm/05_roofline_microbench.sbatch --workload small

# 可选性能剖析
sbatch slurm/05_roofline_microbench.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_roofline_microbench/jobs/<JOB_ID>/result.json
```

这是一项围绕两类典型工作负载展开的 Roofline 分类练习。
