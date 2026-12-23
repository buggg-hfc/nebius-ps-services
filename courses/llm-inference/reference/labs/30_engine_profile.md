# Lab 30: 探测推理引擎的就绪状态与请求模式

即便托管同类模型，不同推理服务暴露的就绪探测接口与请求数据结构也会存在差异。本实验通过 OpenAI 兼容 API 或已声明的 TensorRT-LLM/Triton 模型仓库配置发送单条受控请求，以完成协议与就绪校验。

## Run

```bash
# 常规执行
sbatch slurm/30_engine_profile.sbatch Qwen/Qwen2.5-0.5B-Instruct 7ae557604adf67be50417f59c2c2f167def9a775 --workload small

# 可选性能剖析
sbatch slurm/30_engine_profile.sbatch Qwen/Qwen2.5-0.5B-Instruct 7ae557604adf67be50417f59c2c2f167def9a775 --workload small --profiler all
```

## Check your results

```bash
sacct -j <JOB_ID> --format=JobID,State,ExitCode
cat results/30_engine_profile/jobs/<JOB_ID>/result.json
```

开展性能基准测试前，务必先完成精确接口协议与模型产物的合格性校验。
