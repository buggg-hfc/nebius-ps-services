# Lab 01: 启动并校验边界安全的向量核函数

向量加法足够简洁，能够直观展现 CUDA 程序的核心骨架而不被复杂算法掩盖。本实验完成设备缓冲区分配、输入数据传输、一维核函数启动，并将每一个输出元素与 CPU 参考结果逐一比对校验。

## Run

```bash
# 常规执行
sbatch slurm/01_vector_add.sbatch --workload small

# 可选性能剖析
sbatch slurm/01_vector_add.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/01_vector_add/jobs/<JOB_ID>/result.json
```

正确的索引映射、资源所有权管理与结果校验是一切性能调优的前提。
