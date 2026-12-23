# Lab 18: 切分线性层并验证其反向传播

张量并行（TP）直接在单个模型层内部切分矩阵运算，而不是把不同样本分发给完整模型副本。本实验将一个线性层切分到两个 H100 Rank 上，并将其前向输出、反向梯度与参数更新结果同未切分复制参考逐一比对校验。

## Run

```bash
# 常规执行
sbatch slurm/18_training_tensor_parallel.sbatch --workload small

# 可选性能剖析
sbatch slurm/18_training_tensor_parallel.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/18_training_tensor_parallel/jobs/<JOB_ID>/result.json
```

张量并行改变了模型层内部的张量所有权归属与跨卡通信依赖边界。
