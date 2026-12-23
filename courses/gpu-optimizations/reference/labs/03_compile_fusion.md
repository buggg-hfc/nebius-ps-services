# Lab 03: 对比即时执行与编译后的逐点算子融合

连续多个逐点（Pointwise）操作会反复读写中间张量。通过编译对这些操作进行融合，可以合并计算工作，从而减少算子启动次数或显存访问流量。

## Run

```bash
# 常规执行
sbatch slurm/03_compile_fusion.sbatch --workload small

# 可选性能剖析
sbatch slurm/03_compile_fusion.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/03_compile_fusion/jobs/<JOB_ID>/result.json
```

算子融合可减少逻辑上的中间访存流量；但要确认实际的 HBM 物理流量变化，仍需借助性能剖析器进行验证。
