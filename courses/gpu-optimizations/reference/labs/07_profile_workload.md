# Lab 07: 为工作负载构建清晰可读的 Profiler 映射

一份有价值的性能剖析报告应当将应用代码区间与 GPU 活动关联起来，从而能够解释延迟成因，而不仅仅是收集一份庞大的报告。本实验围绕一个小型张量工作负载添加了带标注的 PyTorch 与 NVTX 区间；常规执行使用内置的 PyTorch 采集器，外部剖析抓取时则会将其禁用。

## Diagram

![借助 NVTX 实现从框架到算子的归因](../diagrams/framework-to-kernel-attribution-with-nvtx.svg)

![用于定位同步与启动优化的 Nsight Systems 证据](../diagrams/nsight-systems-evidence-for-synchronization-and-launch-fixes.svg)

## Run

```bash
# 常规执行
sbatch slurm/07_profile_workload.sbatch --workload small --export-trace

# 可选性能剖析
sbatch slurm/07_profile_workload.sbatch --workload small --export-trace --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_profile_workload/jobs/<JOB_ID>/result.json
```

边界清晰、作用域合理的标注区间是性能剖析报告具备可读性的前提。
