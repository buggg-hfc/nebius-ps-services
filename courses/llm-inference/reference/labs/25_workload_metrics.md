# Lab 25: 探究输入长度与循环算子计算负载

长输入与长输出序列会向推理工作负载的不同环节施压，但小型算子模型绝不能被误标为完整语言模型。循环更新会将前一步的隐藏状态（步骤之间保留的中间值）输入到下一次计算中。

## Run

```bash
# 常规执行
sbatch slurm/25_workload_metrics.sbatch --workload small --concurrency 1

# 可选性能剖析
sbatch slurm/25_workload_metrics.sbatch --workload small --concurrency 1 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_workload_metrics/jobs/<JOB_ID>/result.json
```

合成算子基准测试只有在严格界定其适用边界时才具备参考价值。
