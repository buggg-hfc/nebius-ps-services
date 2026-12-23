# Lab 14: 诊断同步、启动、显存与计算四类瓶颈

本实践工坊提供了四类性能瓶颈的受控样例，帮助你练习如何选取恰当的观测证据。你不应盲目打开性能剖析器猜测原因，而是选定一个具体用例，对比基线与候选方案，并解释造成性能变化的因果机制。

## Diagram

![在 Roofline 模型上解读算术强度与实测 TFLOP/s](../diagrams/reading-arithmetic-intensity-and-achieved-tflop-per-second-on-a-roofline.svg)

## Run

```bash
# 常规执行
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline

# 可选性能剖析
sbatch slurm/14_profiler_bottlenecks.sbatch --workload small --case sync --mode baseline --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/14_profiler_bottlenecks/jobs/<JOB_ID>/result.json
```

请为每个用例写下唯一一条假设、一项观测到的底层机制，以及一条边界清晰的结论。
