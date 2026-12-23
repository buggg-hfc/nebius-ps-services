# Lab 16: 自定义算子的库优先工程决策

在决定自行维护自定义 GPU 代码之前，应先确认官方支持的框架或数值库原语是否已经能高效表达目标计算。本实验将组合式矩阵表达式与官方维护的 PyTorch 原语进行对比。

## Diagram

![优化方案的保留与回退决策](../diagrams/optimization-keep-or-reject-decision.svg)

## Run

```bash
# 常规执行
sbatch slurm/16_library_first_decision.sbatch --workload small

# 可选性能剖析
sbatch slurm/16_library_first_decision.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_library_first_decision/jobs/<JOB_ID>/result.json
```

你的最终交付物应是一份有理有据的选型结论，明确在框架组合、数值库原语、编译优化与自定义算子之间做出何种抉择。
