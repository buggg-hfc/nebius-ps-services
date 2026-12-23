# Lab 17: 对比贪心解码与固定种子的随机生成

生成配置会同时改变输出内容与实际执行的计算量，因此任何性能对比都必须预先声明这些参数。本实验在版本固定的模型上对比贪心解码与固定随机种子的随机采样配置。

## Run

```bash
# 常规执行
sbatch slurm/17_sampling_semantics.sbatch --workload small --max-new-tokens 32

# 可选性能剖析
sbatch slurm/17_sampling_semantics.sbatch --workload small --max-new-tokens 32 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/17_sampling_semantics/jobs/<JOB_ID>/result.json
```

开展耗时对比前，务必先锁定采样策略与终止条件语义。
