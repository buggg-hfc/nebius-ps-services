# Lab 09: 构建因果可控的编译优化综合实验

本综合实验将一项有潜力的优化转化为严格受控的对比试验。你将在保持张量形状、输入数据、显存驻留状态与数学计算量完全一致的前提下，评估同一 BF16 矩阵乘法加激活流水线在即时执行（Eager）与编译执行（Compiled）模式下的表现。

## Run

```bash
# 常规执行
sbatch slurm/09_capstone.sbatch --workload small

# 可选性能剖析
sbatch slurm/09_capstone.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_capstone/jobs/<JOB_ID>/result.json
```

一份严谨的因果实验报告应当同时涵盖受控工作量、正确性校验、多次重复观测以及底层机制解释。
