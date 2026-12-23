# Lab 31: 规划分层式上下文并行通信布局

上下文并行（Context Parallelism）将超长 Token 序列沿序列维度切分到多个 Rank 上，同时保持对完整上下文的精确注意力计算；分层式上下文并行则在机内与跨节点两个层级分别选用不同的通信策略。

## Run

```bash
# 常规执行
sbatch slurm/31_context_parallel.sbatch --workload small --layout flat --reference "$CONTEXT_REFERENCE"

# 可选性能剖析
sbatch slurm/31_context_parallel.sbatch --workload small --layout flat --reference "$CONTEXT_REFERENCE" --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/31_context_parallel/jobs/<JOB_ID>/result.json
```

请结合结果清晰说明：究竟改变了哪项配置、哪条观测数据佐证了背后的机制，以及还有哪些尚未排除的备选解释。
