# Lab 25: 在不跨越边界的前提下打包变长样本

填充位（Padding）占据了不产生有效训练目标的位置，而序列打包（Sequence Packing）可将多条短样本放入同一固定容量的行中。本实验构造一个打包方案以及可确保样本边界隔离的因果注意力掩码。

## Run

```bash
# 常规执行
sbatch slurm/25_sequence_packing.sbatch --workload small --capacity 256

# 可选性能剖析
sbatch slurm/25_sequence_packing.sbatch --workload small --capacity 256 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/25_sequence_packing/jobs/<JOB_ID>/result.json
```

序列打包改变了数据布局，必须配合显式的语义边界保护机制。
