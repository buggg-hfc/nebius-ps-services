# Lab 07: 验证 GRPO 从生成到更新的闭环

目标函数公式只是奖励引导训练的一环：完整系统还必须生成候选补全、进行奖励打分、计算损失、反向传播梯度并更新参数。本实验使用版本锁定的小模型与 LoRA 适配器演练该完整闭环。

## Run

```bash
# 常规执行
sbatch slurm/07_grpo_trainer.sbatch --workload small --steps 3

# 可选性能剖析
sbatch slurm/07_grpo_trainer.sbatch --workload small --steps 3 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/07_grpo_trainer/jobs/<JOB_ID>/result.json
```

小型系统级验证应具备受控的奖励信号以及可观测的状态转移。
