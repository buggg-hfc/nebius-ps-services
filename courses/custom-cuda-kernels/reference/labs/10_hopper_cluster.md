# Lab 10: 验证可选的线程块集群启动路径

Hopper 线程块集群（Thread-Block Cluster）在彼此独立的线程块之上引入了一层新的执行分组。本可选实验验证所声明的集群启动配置能够正常执行并产出预期的线程块编号。共享环境准备步骤已独立构建其 SM90a 编译产物，而本 GPU 作业用于在实机上验证该可选执行路径。

## Run

```bash
# 常规执行
sbatch slurm/10_hopper_cluster.sbatch --workload small

# 可选性能剖析
sbatch slurm/10_hopper_cluster.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_hopper_cluster/jobs/<JOB_ID>/result.json
```

高级硬件特性必须具备独立界定范围的启用门槛与正确性验证证据。
