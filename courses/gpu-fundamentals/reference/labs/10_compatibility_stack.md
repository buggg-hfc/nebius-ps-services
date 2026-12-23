# Lab 10: 识别支撑 GPU 执行的软件层级

驱动、CUDA 运行时、编译器工具包与 PyTorch 版本各自回答的是不同层面的问题。本实验分别记录这些软件层的版本信息，并在 H100 上启动一个小型框架算子以验证完整执行路径。

## Run

```bash
# 正常运行
sbatch slurm/10_compatibility_stack.sbatch --workload small

# 可选性能剖析
sbatch slurm/10_compatibility_stack.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/10_compatibility_stack/jobs/<JOB_ID>/result.json
```

兼容性是软件栈各层级之间的协同关系，而绝非单一版本号标签。
