# Lab 09: 追踪真实模型的 Prefill 与续写解码

首个生成 Token 通常直接来自 Prefill 阶段末尾位置产出的 Logits，后续 Token 则需要续写前向传播来消费前一步选中的 Token。下方生成两个 Token 的示例会执行一次 Prefill 和一次续写解码。

## Run

```bash
# 常规执行
sbatch slurm/09_hf_prefill_decode.sbatch --workload small --new-tokens 2

# 可选性能剖析
sbatch slurm/09_hf_prefill_decode.sbatch --workload small --new-tokens 2 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_hf_prefill_decode/jobs/<JOB_ID>/result.json
```

请在固定输出 Token 预算下对比 Prefill 与续写解码耗时；这些模型内计时结果不代表客户端边界观测指标。
