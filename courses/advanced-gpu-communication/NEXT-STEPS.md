# Where to Go Next

以下可选延伸方向在已完成实验的基础上进一步拓展视野，不增加任何结业要求。

- **先扩展工作负载规模，再扩大性能结论范围**

  在小规模运行确认数值完全正确之后，换用更大参数量的 Transformer 与更具代表性的真实序列长度重复受控对比实验，审视瓶颈究竟落在计算、显存带宽还是通信阶段。长时间训练还需要实测收敛曲线作为证据；短暂的合成数据轨迹无法证明最终模型质量。

  [Megatron Bridge 训练官方文档](https://docs.nvidia.com/nemo/megatron-bridge/latest/)

- **深入探索 GPU 设备端发起的通信**

  在夯实主机端发起通信的基线认知后，进一步调研 NVSHMEM 与设备端发起通信（Device-initiated Communication）。重点追问：哪些同步与通信推进职责转移到了 GPU 内部？内存定序保证发生了哪些变化？在信任通信重叠前应如何严格校验数据一致性？以上均为可选拓展研究，并非预装要求。

  [NVIDIA NVSHMEM 官方文档](https://docs.nvidia.com/nvshmem/api/)

- **拓展专家并行在线推理服务研究**

  基于已完成的专家路由实验，深入拆解分派通信量、Token 负载不均以及汇总通信成本。生产级混合专家（MoE）推理后端需要独立的模型、传输协议与正确性验证。切勿把稠密模型的推理结论直接套用到动态路由模型上，也不要想当然地认为依赖 Blackwell 硬件的新特性可以直接在 H100 上运行。

  [NVIDIA Dynamo 官方文档](https://docs.nvidia.com/dynamo/)
