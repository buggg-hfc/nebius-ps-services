# Lab 32: 学习单个权重并区分训练与推理

本入门练习不依赖 Transformer、模型下载或在线服务，让参数学习过程直观可见。标量模型通过「权重 × 输入」计算预测值。常规执行默认运行在 CPU 上；传入 `--device cuda` 可启用可选的 GPU 路径，外部诊断剖析同样会捕获该路径。

## Run

```bash
# 常规执行
sbatch slurm/32_learning_basics.sbatch --device cpu --workload small

# 可选性能剖析
sbatch slurm/32_learning_basics.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/32_learning_basics/jobs/<JOB_ID>/result.json
```

训练通过前向传播、损失计算、反向传播和优化器更新步骤来改变模型参数。
