# Lab 11: 将残差加和与按行 RMSNorm 融合实现

残差加和紧接 RMSNorm 是 Transformer 架构中常见的数据路径，在将结果写回显存之前存在显著的片上数据复用空间。本实验实现一个紧凑的 FP32 融合按行核函数，并与 CPU 参考实现逐项比对验证。

## Run

```bash
# 常规执行
sbatch slurm/11_residual_rmsnorm.sbatch --workload small

# 可选性能剖析
sbatch slurm/11_residual_rmsnorm.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_residual_rmsnorm/jobs/<JOB_ID>/result.json
```

向任意行宽泛化时，需要结合每线程跨步列循环、尾部掩码、部分和归约以及 FP32 累加。
