# Where to Go Next

- **将代码与 GPU 硬件衔接起来**

  继续学习 [《GPU 基础》](../gpu-fundamentals/index.html)，将张量运算与 GPU 执行模型、显存层级和数值精度紧密关联。现在你已经能够读懂其 PyTorch 示例中的形状、设备与算子行为；对应实验会明确说明硬件要求与执行校验，共享的软件准备流程请查阅《实验指南》。

- **读懂性能剖析证据**

  将 [《GPU 性能工具参考》](../gpu-performance-tools/index.html) 作为常备手册，随时查阅 Slurm 命令、PyTorch Profiler 与 NVIDIA Nsight 的用法。当后续实操实验要求提供算子、时间线或核函数证据时，可回来对照参考。

- **开展系统化性能调优实验**

  完成《GPU 基础》后，继续进入 [《GPU 性能优化》](../gpu-optimizations/index.html)，学习建立正确基线、每次验证单一改动并在等价工作量下评判收益。当你准备实际运行这些实验时，请按照 [实验指南（Lab Preparation）](../lab-guide.html#lab-preparation) 完成环境准备。
