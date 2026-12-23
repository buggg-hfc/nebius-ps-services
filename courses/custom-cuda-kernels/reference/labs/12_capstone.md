# Lab 12: 编制核函数验收评估报告

只有当自定义核函数的正确性、访存安全性、性能机制以及端到端应用影响全部厘清时，它才具备上线条件。本综合实战提供相同输入下的“双核函数仿射加 tanh 基线”与“融合候选实现”。

## Run

下方的常规命令执行单次核函数对比。如需执行三次顺序对冲的全新进程试验，请将常规提交命令中的 `--variant-order baseline-first` 替换为 `--experiment trials`。本实验提供的程序不包含也不计入应用层集成的耗时。

```bash
# 常规执行
sbatch slurm/12_capstone.sbatch --workload small --variant-order baseline-first

# 可选性能剖析
sbatch slurm/12_capstone.sbatch --workload small --variant-order baseline-first --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_capstone/jobs/<JOB_ID>/result.json
```

交付内容应涵盖参考契约、构建版本标识、正确性与 Sanitizer 结果、全部试验计时数据、性能成因分析以及尚未覆盖的集成边界。
