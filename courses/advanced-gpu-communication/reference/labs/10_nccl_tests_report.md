# Lab 10: 在 Slurm 上运行并解读 NVIDIA NCCL Tests

NVIDIA NCCL Tests 将底层集合通信性能从上层模型计算中彻底解耦出来。在本实验中，你将在两台 H100 节点上启动 All-Reduce 基准测试，核查 Rank 排布与组件版本记录，同时解读原地与非原地两种缓冲区模式的结果，并将基线与一项有据可依的候选配置进行对比。

## Run

```bash
# 常规执行
sbatch slurm/10_nccl_tests_report.sbatch default --workload small

# 可选性能剖析
sbatch slurm/10_nccl_tests_report.sbatch default --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_nccl_tests_report/jobs/<JOB_ID>/result.json
```

一份可信的基准测试报告必须同时具备完整软件标识、正确的 Rank 排布、经校验的零错误输出、明确的计量单位以及多次独立重复测量。
