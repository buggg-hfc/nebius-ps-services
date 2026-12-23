# Lab 15: 区分任务负载不均与部分网格波次

即使大部分任务已经完成，一个耗时过长的末尾任务仍会拖慢整体结束时间；而部分网格波次（Partial Grid Wave）则会在最后阶段让部分 SM 算力处于闲置状态。本实验通过并发 GEMM 与 Triton 波次探测分别考察这两种效应。

## Run

```bash
# 常规执行
sbatch slurm/15_tail_load_balance.sbatch --workload small

# 可选性能剖析
sbatch slurm/15_tail_load_balance.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/15_tail_load_balance/jobs/<JOB_ID>/result.json
```

模型推算的完工总时长（Makespan）仅是乐观估计；这一诊断实验本身不能直接证明重新分组必然带来因果加速。
