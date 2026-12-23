# Lab 20: 排空有界 D2H 输出流水线

GPU 可能已经完成了结果产出，但拷贝操作或 CPU 消费者仍持有该份数据的所有权。本实验用于补全这段常常被忽略的完整排空（Drain）路径。

## Run

```bash
# 常规执行
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2 --workers 2 --sink-ms 2 --workload small

# 可选性能剖析
sbatch slurm/20_d2h_pipeline.sbatch --mode serial --slots 2 --workers 2 --sink-ms 2 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/20_d2h_pipeline/jobs/<JOB_ID>/result.json
```

只有当所有必需的输出数据都被消费完毕时，被测操作才算真正结束。
