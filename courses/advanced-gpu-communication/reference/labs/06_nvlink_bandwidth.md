# Lab 06: 对比拷贝引擎与 SM 点对点流量

NVLink 承载卡间点对点流量，而 NVSwitch 将单台工作节点内的八张 GPU 互连互通。在本实验中，你将先测量拷贝引擎基线、审视实测证据，再在保持有效数据搬运量不变的前提下切换单一传输引擎控制变量。

## Run

```bash
# 常规执行
sbatch slurm/06_nvlink_bandwidth.sbatch --workload small --engine ce

# 可选性能剖析
sbatch slurm/06_nvlink_bandwidth.sbatch --workload small --engine ce --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/06_nvlink_bandwidth/jobs/<JOB_ID>/result.json
```

请核查全部 56 条有向卡间点对点通路，并在本次单节点拷贝引擎（Copy Engine）或 SM 拷贝实验的边界内解读带宽结果。
