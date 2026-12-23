# Lab 09: 测绘双节点 NCCL 消息尺寸曲线

同一处底层通信问题对极小同步消息与超大张量的影响方式可能大相径庭。本实验提供一套受控的尺寸扫描方法，让你在剖析完整训练步长之前先看清延迟主导区与带宽主导区的差异。

## Diagram

![如何解读示例 All-Reduce 测试结果](../diagrams/09_nccl_transport_sweep-all-reduce-result-units.svg)

## Run

```bash
# 常规执行
sbatch slurm/09_nccl_transport_sweep.sbatch --max-bytes 1048576 --workload small

# 可选性能剖析
sbatch slurm/09_nccl_transport_sweep.sbatch --max-bytes 1048576 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/09_nccl_transport_sweep/jobs/<JOB_ID>/result.json
```

至此，你已掌握一套可复用的网络对比实验范式：锁定工作负载、核实实际选用的传输路径、在创建通信域之前只变更单一控制项、校验输出正确性并对比耗时分布。
