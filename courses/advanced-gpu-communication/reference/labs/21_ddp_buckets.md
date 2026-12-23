# Lab 21: 调优真实 DDP 通信桶与通信钩子

梯度陆续就绪只是提供了重叠的可能；DDP 还必须把梯度打进通信桶（Bucket）并按合法顺序发起归约。本实验揭示这一底层机制，并将默认 FP32 归约与 FP16、BF16 以及 PowerSGD 通信钩子进行横向对比。

## Run

```bash
# 常规执行
sbatch slurm/21_ddp_buckets.sbatch --hook allreduce --bucket-cap-mb 1 --workload small

# 可选性能剖析
sbatch slurm/21_ddp_buckets.sbatch --hook allreduce --bucket-cap-mb 1 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/21_ddp_buckets/jobs/<JOB_ID>/result.json
```

请同时结合时间线依赖关系以及包含必需通信完成在内的完整训练步长耗时，来论证所选通信桶配置的优劣。
