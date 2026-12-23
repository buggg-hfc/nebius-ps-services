# Lab 33: 验证投机解码引擎对比实验中的贪心等价性

真实引擎中的投机解码必须先证明其完整保留了目标模型的预期输出，随后其吞吐量对比结果才能被采信。本可选实验向单个引擎变体发送固定的贪心解码工作负载，并私密记录响应摘要以供等价性核验。

## Run

```bash
# 常规执行
sbatch slurm/33_speculative_engine_client.sbatch --workload small

# 可选性能剖析
sbatch slurm/33_speculative_engine_client.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/33_speculative_engine_client/jobs/<JOB_ID>/result.json
```

投机解码的加速效果是有条件的，高度取决于工作负载形态、接受率与额外开销。
