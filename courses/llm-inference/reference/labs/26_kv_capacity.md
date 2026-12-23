# Lab 26: 计算 MHA、GQA 与 MQA 的理想 KV 存储容量

KV Cache 容量取决于实际存储的 Key/Value 头数，而不仅仅是 Query 头数。本实验分别计算多头注意力（MHA）、分组查询注意力（GQA）与多查询注意力（MQA）的理想存储开销，并校验小型张量分配的字节算术关系。

## Run

```bash
# 常规执行
sbatch slurm/26_kv_capacity.sbatch --workload small --sequence 4096 --concurrency 8

# 可选性能剖析
sbatch slurm/26_kv_capacity.sbatch --workload small --sequence 4096 --concurrency 8 --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/26_kv_capacity/jobs/<JOB_ID>/result.json
```

容量算术推演属于规划工具，不能替代真实显存容纳能力的实测结果。
