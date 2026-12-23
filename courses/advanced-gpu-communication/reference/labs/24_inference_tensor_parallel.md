# Lab 24: 对比推理阶段的张量切分通信模式

张量并行可以把单个模型层的权重切分到多张 GPU 上，但各卡算出的局部输出必须经由正确通信汇总拼装。本实验在两个 H100 Rank 上演示列并行与行并行线性层推理，并将两者与完整权重参考结果逐一比对。

## Run

```bash
# 常规执行
sbatch slurm/24_inference_tensor_parallel.sbatch --workload small

# 可选性能剖析
sbatch slurm/24_inference_tensor_parallel.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_inference_tensor_parallel/jobs/<JOB_ID>/result.json
```

这些张量并行机制拆解实验测得的耗时并不代表线上真实推理服务的首字延迟（TTFT）。
