# Lab 02: 通过逐元素算子融合消除中间数组

两个简单的独立核函数，花在搬运中间数据上的时间往往远超实际算术计算。本实验在相同输入下对比拆分的逐元素阶段与融合后的 scale/bias/ReLU 计算路径。

## Run

```bash
# 常规执行
sbatch slurm/02_fused_elementwise.sbatch --workload small

# 可选性能剖析
sbatch slurm/02_fused_elementwise.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/02_fused_elementwise/jobs/<JOB_ID>/result.json
```

只有当融合确实消除了可观的开销，且不违反语义契约或资源约束时，融合才具备价值。
