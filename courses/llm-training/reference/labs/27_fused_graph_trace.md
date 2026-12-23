# Lab 27: 区分编译表达式与捕获的训练步

编译（Compilation）与 CUDA Graph 分别优化执行链路的不同环节，不应混为一谈。本实验将编译后的表达式验证与固定形状下捕获的完整训练更新区分开来分别检验。

## Run

```bash
# 常规执行
sbatch slurm/27_fused_graph_trace.sbatch --workload small

# 可选性能剖析
sbatch slurm/27_fused_graph_trace.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_fused_graph_trace/jobs/<JOB_ID>/result.json
```

务必保持底层机制、正确性边界与测量口径三者严格对齐。
