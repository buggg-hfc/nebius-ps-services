# Lab 27: 追踪分页缓存的分配、增长与回收生命周期

分页 KV 存储为每个请求维护一张逻辑块表，将逻辑位置映射至物理缓存页。本实验通过确定性 Python 模型完整实现该所有权生命周期，涵盖增长失败回滚与物理页回收复用。

## Diagram

![分页 KV 块在释放前与复用后的映射变化](../diagrams/paged-kv-blocks-before-release-and-after-reuse.svg)

## Run

```bash
# 常规执行
sbatch slurm/27_paged_kv.sbatch --workload small --block-tokens 16 --total-blocks 4

# 可选性能剖析
sbatch slurm/27_paged_kv.sbatch --workload small --block-tokens 16 --total-blocks 4 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/27_paged_kv/jobs/<JOB_ID>/result.json
```

正确的分页管理既需要精准的容量计算，也必须严格满足所有权生命周期不变量。
