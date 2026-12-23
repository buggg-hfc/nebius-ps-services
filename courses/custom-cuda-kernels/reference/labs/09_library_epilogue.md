# Lab 09: 对比算子库 GEMM 与融合后处理路径

矩阵乘法本身往往已由成熟算子库高度优化，但紧随其后的偏置加和与激活函数会引入额外访存与启动开销。本实验对比“cuBLAS 加独立偏置/ReLU 核函数”与版本锁定的 CUTLASS 融合后处理（Epilogue）路径。

## Run

```bash
# 常规执行
sbatch slurm/09_library_epilogue.sbatch --workload small

# 可选性能剖析
sbatch slurm/09_library_epilogue.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_library_epilogue/jobs/<JOB_ID>/result.json
```

在定制外围后处理逻辑时，应尽量保留成熟的 GEMM 核心实现。
