# Lab 24: 在检查点恢复后复现下一步更新

仅保存模型权重并不能保证恢复后的训练沿着相同轨迹继续演进。优化器状态与随机数生成器（RNG）同样会直接影响下一个输入批次与参数更新结果。

## Run

```bash
# 常规执行
sbatch slurm/24_checkpoint_resume.sbatch --workload small

# 可选性能剖析
sbatch slurm/24_checkpoint_resume.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_checkpoint_resume/jobs/<JOB_ID>/result.json
```

检查点的正确性体现为精确复现状态转移，而不仅仅是成功保存了文件。
