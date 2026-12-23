# Lab 22: 验证预热后的 Transformer Engine FP8 配方

FP8 执行依赖缩放因子与量化状态，而不仅仅是更改张量数据类型。本可选实验采用延迟缩放（Delayed Scaling）配方，对比 Transformer Engine 线性层在 BF16 与 FP8 下的前向/反向传播行为。

## Run

```bash
# 常规执行
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small

# 可选性能剖析
sbatch slurm/22_transformer_engine_fp8.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/22_transformer_engine_fp8/jobs/<JOB_ID>/result.json
```

任何关于 FP8 的结论都必须严格限定于具体的配方、工作负载及经过验证的运行环境。
