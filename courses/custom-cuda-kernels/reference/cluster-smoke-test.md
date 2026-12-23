# H100 CUDA C++ 冒烟与就绪检查

**硬件范围**：全部可执行实验均使用单张完整、非 MIG 的 GPU。必修路径需在 H100 上完成验证；来自受支持 H200 替代设备的证据仅适用于该实测硬件。Lab 10 可选的 SM90a 线程块集群完全在单卡内部运行，并需要独立验证。

课程学习顺序请参阅[课程正文](../index.html)。本检查清单用于验证本地运行时与各项实验；可选扩展分支不影响前置必修课的推进。

请先按[实验指南](../../lab-guide.html#lab-preparation)完成共享软件环境准备。在提交作业前，务必审阅其完成摘要，并按实验指南处理任何失败项或硬件跳过提示。请将运行产物保存在各自的私有结果目录中。

1. 记录已准备好的受管 CUDA 13.3.0 工具包与各实验构建回执。
2. 核验预置的 CUTLASS 4.6.1 源码与原生 SM90 二进制产物。准备阶段仅编译代码，不会提交 GPU 作业或运行 CTest。
3. 提交 Lab 13，确认分配到单张计算能力为 9.0 的完整非 MIG H100。
4. 通过单节点启动脚本依次运行 Lab 01–09 与 Lab 11–12。
5. 对每个必修二进制程序运行对应的 `slurm/LAB.sbatch --experiment sanitizer --sanitizer memcheck` 作业；在涉及共享内存、未初始化显存或复杂同步的实验中，使用同一启动脚本加测 `racecheck`、`initcheck` 或 `synccheck`。
6. 先使用 Nsight Systems 定位系统级关键路径，再使用 Nsight Compute 针对单个选定核函数与指标集深入剖析。
7. 仅在 CUDA 13.3 的 SM90a 配置通过验证后再启用 Lab 10。
8. 对拟采纳的性能候选实现执行多次独立重复试验，对任何尚未实际运行的配置始终保持“待实机验证”状态。

## 构建与正确性检查命令

完成共享准备后，在本课程根目录下执行以下命令。默认环境准备已包含下方可选容器教学练习所需依赖；提交该作业将在独立的 `build/run-<build-job-id>` 目录中运行 CTest。常规原生实验作业直接使用准备阶段生成的构建产物。

```bash
python3 tools/validate_course.py
bash slurm/build_and_test.sbatch --help
sbatch slurm/build_and_test.sbatch
```

独立于上述可选容器练习，使用已准备好的运行时提交设备预检与各核心正确性实验：

```bash
sbatch slurm/13_h100_preflight.sbatch
sbatch slurm/01_vector_add.sbatch --workload small
sbatch slurm/02_fused_elementwise.sbatch --workload small
sbatch slurm/03_tiled_transpose.sbatch --workload small
sbatch slurm/04_reduction.sbatch --workload small
sbatch slurm/05_tiled_stencil.sbatch --workload small
sbatch slurm/06_divergence_tail.sbatch --workload small
sbatch slurm/07_resource_sweep.sbatch --workload small
sbatch slurm/08_async_pipeline.sbatch --workload small
sbatch slurm/09_library_epilogue.sbatch --workload small
sbatch slurm/11_residual_rmsnorm.sbatch --workload small
```

每个核函数在声明的所有张量形状与误差容差下（包括尾部不完整分块与边界用例）都必须与参考实现一致；核函数成功返回并不等同于计算结果正确。Lab 09 必须执行真实的算子库与融合后处理对比——缺少 CUTLASS 构建属于未通过的阻断条件，不可作为替代结果。

Lab 08 默认运行 4 个计算强度档位（每元素 0、8、32 与 128 次 FMA）。其冒烟测试输入包含 4,099 个元素，专门用于覆盖末尾不完整分块；CTest 也会显式检验零计算与最大计算档位。请同时核查每个档位上的独立 CPU 参考校验结果以及串行/流水线耗时分布。如需进行聚焦的 Sanitizer 或 Profiler 剖析，可追加 `--work-iterations 32`（或 `0` 以测试纯搬运零计算情形）。详见[异步流水线机制拆解](lab-mechanisms.md)。

## Sanitizer、Profiler 与综合实战验收命令

每次运行 Profiler 都应选用新的私有输出前缀。下方以单个示例核函数演示常见命令；请按需对所有必修二进制程序重复运行适用的 Sanitizer 检查器。

```bash
sbatch slurm/03_tiled_transpose.sbatch --experiment sanitizer --sanitizer memcheck --workload small
sbatch slurm/03_tiled_transpose.sbatch --experiment sanitizer --sanitizer racecheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer synccheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer memcheck --workload small
sbatch slurm/08_async_pipeline.sbatch --experiment sanitizer --sanitizer racecheck --workload small
sbatch slurm/03_tiled_transpose.sbatch --profiler nsys --workload small
sbatch slurm/03_tiled_transpose.sbatch --profiler ncu --workload small
sbatch slurm/12_capstone.sbatch --experiment trials --workload small
```

所有适用的 Sanitizer 检查必须实现零报错。若缺少剖析器或硬件计数器权限，则对应证据应如实标记为“未采集”。务必将无插桩计时分布与性能剖析运行严格分离，并为综合实战验收执行至少三次独立试验。可选的线程块集群/SM90a 练习需要独立的已验证构建与架构说明，不计入核心引导学习总学时。

## 可选线程块集群验证

[Lab 10: 验证可选的线程块集群启动路径](labs/10_hopper_cluster.md)用于验证环境准备阶段托管构建的 SM90a 目标。请将其运行证据与原生工具包标识与必修 SM90 实验套件分开留档。
