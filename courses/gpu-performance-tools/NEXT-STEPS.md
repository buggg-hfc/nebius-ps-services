# Where to Go Next

- **夯实张量计算与 GPU 基础**

  继续阅读 [《PyTorch GPU 性能工程基础》](../pytorch-gpu-performance-engineering/index.html) 以通过图示建立清晰的张量运算直觉，随后按顺序学习《GPU 基础》和《GPU 性能优化》。可使用课程切换器按此路线推进，并在实操过程中随时回查本工具参考手册。

- **在实操中运用参考知识**

  进入《GPU 基础》或后续实操课程后，先研读实验的原生批处理脚本、记录负载配置，再对照解读对应的 Nsight Systems、Nsight Compute 或 PyTorch Profiler 视图。请通过 [实验准备（Lab Preparation）](../lab-guide.html#lab-preparation) 中的单一准备命令完成软件初始化并检查完成摘要，采集证据时严格遵循指南中相互独立的性能剖析与结果发布核验步骤。

- **深入研究采集细节**

  官方参考文档详细介绍了更多追踪域、重放模式及数据源查询语法。请仅在某项参数能直接回答当前排查问题时再启用它，并务必记录其引入的剖析开销。
