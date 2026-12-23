# Lab 12: 以只读方式安全采集 GPU 健康与共享信号

性能变慢可能恰好伴随温度、功耗、硬件错误或资源共享等异常状态，值得进一步排查。本实验采集一份限定范围的只读状态快照，并明确界定不能从中直接推断出的结论。

## Run

```bash
# 正常运行
sbatch slurm/12_read_only_health.sbatch --workload small

# 可选性能剖析
sbatch slurm/12_read_only_health.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/12_read_only_health/jobs/<JOB_ID>/result.json
```

运维健康证据有助于界定一次测量是否有效，但其本身并不能单独确立因果关系。
