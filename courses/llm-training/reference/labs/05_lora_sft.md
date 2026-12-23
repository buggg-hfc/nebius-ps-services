# Lab 05: 使用 LoRA 适配器微调小模型

LoRA 仅训练低秩适配器参数，同时保持大部分预训练权重冻结。本实验在版本锁定的公开小模型上执行简短的监督微调练习，并检验适配器确实接收到梯度且参数发生了实际变化。

## Run

```bash
# 常规执行
sbatch slurm/05_lora_sft.sbatch --workload small

# 可选性能剖析
sbatch slurm/05_lora_sft.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_lora_sft/jobs/<JOB_ID>/result.json
```

请对照检验留出集预测结果与适配器更新情况；本内存内练习仅屏蔽填充位（Padding），不会将检查点写入磁盘。
