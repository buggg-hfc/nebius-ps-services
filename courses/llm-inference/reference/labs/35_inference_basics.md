# Lab 35: 追踪固定参数的自回归推理过程

本练习展示在模型参数保持不变的前提下，连续逐步预测如何生成完整的 Token 序列。实验采用显式的四 Token 词表与固定的下一词打分表，使每一步选择都可手工验算。常规执行默认运行在 CPU 上；传入 `--device cuda` 可启用可选 GPU 路径，外部性能剖析诊断也会采集该路径。

## Run

```bash
# 常规执行
sbatch slurm/35_inference_basics.sbatch --device cpu --workload small

# 可选性能剖析
sbatch slurm/35_inference_basics.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/35_inference_basics/jobs/<JOB_ID>/result.json
```

推理过程在读取固定已学习参数的同时，动态推进请求自身的状态演进。
