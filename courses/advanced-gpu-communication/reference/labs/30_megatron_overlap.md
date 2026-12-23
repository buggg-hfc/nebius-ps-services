# Lab 30: 实现 Megatron 梯度通信重叠

Megatron Bridge 将模型配置衔接至 Megatron 分布式训练栈；梯度通信可以在后续层的反向传播计算仍在推进时提前启动。

## Run

```bash
# 常规执行
sbatch slurm/30_megatron_overlap.sbatch --workload small --overlap off --reference "$TRAINING_REFERENCE"

# 可选性能剖析
sbatch slurm/30_megatron_overlap.sbatch --workload small --overlap off --reference "$TRAINING_REFERENCE" --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_megatron_overlap/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
