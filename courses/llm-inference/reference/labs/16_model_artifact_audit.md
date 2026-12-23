# Lab 16: 审计模型、分词器、配置与许可证标识

仅凭一个模型名称不足以完整界定某项推理工作负载。权重文件、分词器、架构配置、生成默认参数以及远程代码加载策略都会直接影响最终运行行为。

## Diagram

![加载模型前逐项验证所有模型产物](../diagrams/verify-every-model-artifact-before-loading.svg)

## Run

```bash
# 常规执行
sbatch slurm/16_model_artifact_audit.sbatch --workload small

# 可选性能剖析
sbatch slurm/16_model_artifact_audit.sbatch --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/16_model_artifact_audit/jobs/<JOB_ID>/result.json
```

产物标识核验是严谨实验设计的核心环节，而非可有可无的行政手续。
