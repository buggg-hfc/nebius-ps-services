# Lab 24: 对比显式物化注意力与 SDPA 后端调度

注意力计算既可以将庞大的分数矩阵显式物化到显存中，也可以使用避免保存完整矩阵的显存高效实现。本实验在类 Prefill 与类 Decode 张量形状下，对比显式参考实现与 PyTorch 缩放点积注意力（SDPA）的表现。

## Run

```bash
# 常规执行
sbatch slurm/24_sdpa_attention.sbatch --workload small

# 可选性能剖析
sbatch slurm/24_sdpa_attention.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/24_sdpa_attention/jobs/<JOB_ID>/result.json
```

注意力优化的效果高度依赖于所处推理阶段与具体张量形状。
