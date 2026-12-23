# Lab 13: 验证通信与独立计算的重叠能力

调用异步通信 API 并不会让通信耗时自动消失。本实验在两台 H100 节点上横向对比“计算与 All-Reduce 串行执行”和“允许两项互不依赖任务并行重叠的调度方案”。

## Diagram

![双节点串行与重叠执行对比](../diagrams/13_collective_overlap-serialized-versus-overlapped-two-node-work.svg)

## Run

```bash
# 常规执行
sbatch slurm/13_collective_overlap.sbatch --workload small

# 可选性能剖析
sbatch slurm/13_collective_overlap.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/13_collective_overlap/jobs/<JOB_ID>/result.json
```

要真正实现通信重叠，必须同时具备任务独立性、及时提交、充裕硬件资源以及如实覆盖汇合点的完整计时边界。
