# Lab 19: 梯度就绪时即时触发归约通信

反向传播会在不同时间点依次产出各层参数的梯度，从而创造出“一边归约较早算出的梯度、一边继续推进后续反向计算”的重叠机会。本实验在两台 H100 节点上对比串行归约与梯度就绪即发起的异步归约。Nsight Compute 采集孤立的本地反向伴随核函数，Nsight Systems 则采集跨节点分布式重叠时间线。

## Run

```bash
# 常规执行
sbatch slurm/19_gradient_overlap.sbatch --workload small

# 可选性能剖析
sbatch slurm/19_gradient_overlap.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/19_gradient_overlap/jobs/<JOB_ID>/result.json
```

真正有效的计算通信重叠受制于张量数据依赖与端到端关键路径。
