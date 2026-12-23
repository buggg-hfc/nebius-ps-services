# Lab 08: 将 PyTorch 算子映射到 GPU 内核活动

一行看似简单的张量代码往往会触发多个框架算子以及大量 GPU 内核。本实验对一个由线性投影、归一化与激活函数构成的小型算子链进行性能剖析，帮助你将高层代码意图与底层执行开销建立联系。常规运行会启用内置 PyTorch 采集器；启用外部剖析器采集时则会自动关闭它。

## Run

```bash
# 正常运行
sbatch slurm/08_operator_to_kernels.sbatch --workload small

# 可选性能剖析
sbatch slurm/08_operator_to_kernels.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/08_operator_to_kernels/jobs/<JOB_ID>/result.json
```

算子名称只是排查的起点地图，并不等同于与底层内核的一一对应关系。
