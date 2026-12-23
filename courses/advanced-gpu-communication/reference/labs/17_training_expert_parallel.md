# Lab 17: 追踪专家路由、梯度与分组计算

混合专家（MoE）训练将输入 Token 动态分派到选中的专家子网络进行计算，再将前向输出与反向梯度准确归还给原始归属节点。本实验实现了一个具备显式路由与参考校验的受控双 Rank 专家并行示例。

## Run

```bash
# 常规执行
sbatch slurm/17_training_expert_parallel.sbatch --workload small

# 可选性能剖析
sbatch slurm/17_training_expert_parallel.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/17_training_expert_parallel/jobs/<JOB_ID>/result.json
```

专家并行（EP）的整体表现由路由分布、负载均衡度、All-to-All 通信以及本地专家计算核函数共同决定。
