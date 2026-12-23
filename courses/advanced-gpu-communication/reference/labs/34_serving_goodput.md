# Lab 34: 在延迟目标约束下调优服务有效吞吐

有效吞吐（Goodput）衡量的是每秒成功完成且同时满足全部声明服务等级目标（SLO）的请求速率。推理服务完全可能以牺牲延迟上限为代价拉高原始吞吐量。

## Run

```bash
# 常规执行
sbatch slurm/34_serving_goodput.sbatch --workload small --concurrency 8

# 可选性能剖析
sbatch slurm/34_serving_goodput.sbatch --workload small --concurrency 8 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/34_serving_goodput/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
