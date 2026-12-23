# Lab 11: 对比扁平式与分层式 All-Reduce

All-Reduce 将归约求和后的完整结果返回给每一个参与进程。在本实验中，你将先测量扁平式（Flat）基线、审视实测证据，再在保持有效数据量不变的前提下切换单一集合通信拓扑布局控制变量。

## Run

```bash
# 常规执行
sbatch slurm/11_collective_layout.sbatch --workload small --layout flat

# 可选性能剖析
sbatch slurm/11_collective_layout.sbatch --workload small --layout flat --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/11_collective_layout/jobs/<JOB_ID>/result.json
```

只有在分布式正确性校验全部通过之后，再解读结果中汇报的扁平式或分层式集合通信耗时。
