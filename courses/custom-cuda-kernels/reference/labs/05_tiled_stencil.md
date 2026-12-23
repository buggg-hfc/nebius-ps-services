# Lab 05: 利用共享内存光环区复用邻域数据

模板计算（Stencil）需要依据邻近输入值计算每个输出，因此相邻线程之间可以复用大量相同的输入元素。本实验借助共享内存分块与两侧光环区（Halo）实现一维三点模板计算。

## Run

```bash
# 常规执行
sbatch slurm/05_tiled_stencil.sbatch --workload small

# 可选性能剖析
sbatch slurm/05_tiled_stencil.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/05_tiled_stencil/jobs/<JOB_ID>/result.json
```

共享内存分块使邻域数据复用变得显式可控，但同时也会引入同步与光环区加载开销。
