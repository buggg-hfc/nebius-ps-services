# Lab 23: 追踪投机解码的接受、拒绝与恢复路径

投机解码通过成本更低的草稿模型一次提出多个候选 Token，并交由目标模型并行校验。本实验使用小型合成贪心目标模型，使候选接受与拒绝恢复机制清晰可见。

## Run

```bash
# 常规执行
sbatch slurm/23_speculative_decoding.sbatch --workload small --draft-length 4 --max-new-tokens 32

# 可选性能剖析
sbatch slurm/23_speculative_decoding.sbatch --workload small --draft-length 4 --max-new-tokens 32 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/23_speculative_decoding/jobs/<JOB_ID>/result.json
```

接受率只是机制指标，并不直接等同于端到端加速保证。
