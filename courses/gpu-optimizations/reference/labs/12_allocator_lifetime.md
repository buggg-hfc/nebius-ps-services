# Lab 12: 追踪活跃、缓存与已释放的 GPU 显存

删除一个张量并不意味着其预留显存会立刻归还给驱动程序，而清空缓存也无法释放仍在活跃引用中的张量。本实验通过一段简洁的显存分配生命周期，让这些状态差异变得清晰可观测。

## Diagram

![CUDA 分配器生命周期与显存碎片化](../diagrams/cuda-allocator-lifetime-and-fragmentation.svg)

## Run

```bash
# 常规执行
sbatch slurm/12_allocator_lifetime.sbatch --workload small

# 可选性能剖析
sbatch slurm/12_allocator_lifetime.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_allocator_lifetime/jobs/<JOB_ID>/result.json
```

在诊断显存问题之前，请先厘清张量所有权与分配器显存预留之间的区别。
