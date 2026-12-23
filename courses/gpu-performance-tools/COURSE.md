# GPU 性能工具参考

《GPU 性能工具参考》介绍各门 GPU 实操课程所使用的原生命令与性能证据。通过本课程，你将学会读懂 Slurm 作业脚本、合理选择性能剖析器，并准确解读时间线、核函数硬件计数器、算子汇总表以及仪表盘指标。

建议在读完《Soperator》后学习本课程，随后继续阅读 [《PyTorch GPU 性能工程基础》](../pytorch-gpu-performance-engineering/index.html)，再进入《GPU 基础》或动手运行实操实验。只需具备基础 Linux 知识并能读懂简短的 Python 示例即可学习，无需先修《GPU 基础》。在后续实操课程中，你可以随时回到这里查阅命令与参数标志的含义。

本参考课程不包含实操实验或练习题，阅读时也无需运行中的集群。具体实验命令请查阅对应的实操课程，环境搭建与准备请参阅 [实验指南（Lab Guide）](../lab-guide.html#lab-preparation)。文中的图示使用模拟数值来阐释概念，并非真实采集的实测记录。

## 1. 选择性能证据与读懂原生 Slurm 作业

### Objective

区分负载规模、性能剖析与基准性能测量，并理解原生 Slurm 作业的执行流程。

### How it works

性能剖析器（profiler）会在工作负载运行期间记录应用程序活动。代码插桩（instrumentation）与核函数重放（kernel replay）都会改变实际执行耗时。因此，务必先建立正确、未开启剖析的性能基线；随后通过单独的剖析采集来定位具体问题；做出改动后，再重复原始的未开启剖析基准测试以评判优化效果。

![以实测为依据的性能优化闭环](reference/diagrams/tools-measurement-loop.svg)

`--workload small|large` 用于选择问题规模。每个实验都有一个独立的 `.sbatch` 文件，由 `--profiler` 参数决定实际执行哪种阶段。原生的 Slurm 与 NVIDIA 命令在脚本中完全透明可见。

| `--profiler` 选项 | 实际执行行为 |
| --- | --- |
| 省略或 `none` | 仅运行常规实验。 |
| `nsys` | 仅运行受支持的 Nsight Systems 诊断采集。 |
| `ncu` | 仅运行受支持的 Nsight Compute 诊断采集。 |
| `all` | 在各自独立的新进程中依次运行受支持的 Nsight Systems 与 Nsight Compute 采集；不执行常规实验。 |

使用 `all` 时，当前实验不支持的剖析工具会被记录为跳过（skipped）并注明原因；若两者均不适用，则直接记录跳过结果而不运行工作负载。如果显式请求了不受支持的工具，作业会直接失败。任何执行错误、超时、权限不足、报告缺失或清理失败都会中止后续阶段。启动下一次采集前，运行中的推理服务器必须完全停止。

专门教授性能剖析的实验在常规运行时会保留其内置的 PyTorch 采集器，而在外部剖析采集时将其关闭；因此这类实验的常规计时本身仍包含插桩开销。可选的 CUDA 与双节点采集会明确记录其实际生效范围；分布式梯度重叠实验的 Nsight Compute 采集则使用独立的单进程本地反向传播伴随程序（local backward companion）。显式传入的 `--device cpu` 或拓扑参数绝不会被静默篡改以迁就诊断运行。

```bash
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler nsys
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler ncu
```

`sbatch` 用于提交作业脚本并申请资源分配，文件顶部的 `#SBATCH` 指令声明所需资源；`srun` 则在该资源分配内启动作业步（job step）。一条 `srun python labs/example.py ...` 为每个任务启动一个 Python 程序实例，而不是把周围文档中提到的所有 Python 文件都运行一遍。多条独立的 `srun` 命令会创建各自独立的作业步；当实验需要多个程序协同工作时，请按顺序执行或显式并发启动多个作业步。

| Slurm 或 Shell 选项 | 在本系列课程中的含义 |
| --- | --- |
| `--nodes`、`--ntasks`、`--ntasks-per-node` | 分配节点与任务进程数；分布式作业会显式声明其进程布局。 |
| `--gpus-per-node` | 为作业在每个节点上分配指定数量的 GPU。 |
| `--gpus-per-task` | 为每个启动的任务绑定指定数量的 GPU；仅指定分区名称并不会自动分配 GPU。 |
| `--cpus-per-task`、`--mem`、`--time` | 作业或作业步的 CPU、主机内存与挂钟时间上限。 |
| `--kill-on-bad-exit=1` | 任意一个任务失败退出时，立即终止同属该步的其他同伴任务。 |
| `--no-requeue` | 禁止调度器自动重排重启同一作业；重试必须提交并获取新的作业 ID。 |
| `--output`、`--error` | 调度器的标准输出/标准错误日志路径。`%j` 展开为作业 ID，`%J` 包含作业步编号，`%t` 标识任务编号；父目录必须在提交前已存在。 |
| `--parsable` | 以易于脚本解析的格式返回作业 ID，便于批量实验编排。 |
| `--` | 在支持该约定的命令中标记选项参数结束，其含义并非“运行另一个脚本”——其后的所有内容均作为该命令的位置参数处理。 |
| `"$@"` | 将当前脚本收到的剩余参数原样按独立带引号参数向后透传。 |

作业级资源申请与作业步级资源申请的作用域各不相同。批处理脚本头部预留实验可能用到的最大资源分配；而显式的 `srun --nodes=1 --ntasks=1 --cpus-per-task=8 --gpus-per-task=1` 则将较小作业步约束到它实际需要的资源。纯 CPU 作业步使用 `--gres=none`。多步作业必须严格区分这两种作用域。`#SBATCH` 指令行不会展开 Shell 变量；提交作业时请先进入对应课程根目录，以确保相对源码路径与输出路径正确解析。

查阅 `results/LAB/jobs/JOB_ID/result.json` 可获取作业汇总信息。原始产出按阶段隔离存放在 `results/LAB/jobs/JOB_ID/stages/STAGE/{results,profiles,logs,artifacts}` 目录下，调度器日志则位于 `results/LAB/logs/JOB_ID.out` 与 `.err`。共享准备脚本会预先创建父目录，每个作业随后独占创建自己的私有目录；系统绝不会通过“查找最新文件”这类模糊规则去挑选已有结果。

诊断命令均通过 `timeout --signal=TERM --kill-after=15s 900s` 包装：运行满 900 秒后发送 TERM 信号，若 15 秒后仍未退出则发送 KILL 信号，从而约束进程整体生命周期。剖析器自身的采集时长参数只控制数据录制窗口，并不限制整个应用程序的存活时间。启动器同样会对每个阶段设置时间预算，并预留清理收尾时间及 60 秒用于更新最终 JSON；如果调度器作业时长上限不足以覆盖所选阶段序列，启动器会直接拒绝执行。

### Mental model

常规作业用来测量性能结果，诊断作业用来解释性能成因；每一次作业都独立拥有自己完整的证据目录。

## 2. Nsight Systems 与 NVTX 标注区间

### Objective

读懂时间线视图，理解命名标注区间、采集边界以及各项 Nsight Systems 命令行参数的含义。

### How it works

**Nsight Systems** 用于录制系统级时间线：涵盖 CPU 活动、CUDA API 调用、主机与设备间内存拷贝、GPU 核函数执行以及通信操作。每一行代表一类活动，沿时间轴的横向位置反映事件发生的先后顺序。CUDA 是 CPU 向 GPU 提交计算任务的软件接口；核函数（kernel）是在 GPU 上执行的函数；NVTX 则负责提供应用层语义标签，下文将详细介绍。

设想这样一条请求：先在 CPU 上准备输入数据，将其拷贝到 GPU，执行一个核函数，再将结果拷回 CPU。在此示例中，CPU 准备数据耗时 0 至 2 毫秒（ms），输入拷贝占用 2–3 ms，核函数执行占用 3–6 ms，输出拷贝占用 6–7 ms。核函数本身耗时 3 ms，而整条请求耗时 7 ms。假设其他开销不变，即使将核函数加速一倍，该请求的端到端耗时也只会降到 5.5 ms，绝不会减半。

![追踪 CPU 任务、数据拷贝与 GPU 核函数](reference/diagrams/tools-systems-timeline.svg)

沿着毫秒刻度从左到右阅读时间线。上方行展示 CPU 活动，下方行展示 GPU 核函数与数据拷贝（`In` 表示输入拷贝，`Out` 表示输出拷贝）。每个色块的水平跨度对应其持续时间。斜向箭头连接短暂的主机端提交动作（Launch）与其对应的 GPU 核函数——箭头仅表示提交关联关系，而非持续时长。CPU 可以在输入拷贝尚未结束时提前提交核函数，但图中的核函数必须等待输入拷贝完成后才能真正开始执行。主机端 Launch 只是一次短暂的提交调用，并不等同于 GPU 端的完整执行时间。在 Nsight Systems 中，选中目标请求区间，展开 CUDA API 与 GPU 行，并沿着 Launch 的关联线追踪到对应的核函数。一段很长的 CPU 占用区间可能正在执行计算、提交任务或被动等待，必须检查具体调用栈后再下结论。GPU 活动的并行重叠可以证明并发执行，但这种重叠是否真正带来收益，取决于任务间依赖关系及端到端耗时结果。本示例中的 GPU 操作是刻意串行排布的：数据拷贝与核函数之间没有任何重叠。

Nsight Systems 诊断作业中的原生命令通常形如下方所示，具体的目标程序、报告路径和资源配置会因实验而异：

```bash
nsys profile --trace=cuda,nvtx,osrt \
  --cuda-trace-scope=process-tree --sample=none --cpuctxsw=none \
  --discard-environment=true --force-overwrite=false \
  --duration=300 --kill=none --wait=all \
  --output "$REPORT_PREFIX" python labs/example.py --workload small
```

| Nsight Systems 参数 | 含义与选定行为 |
| --- | --- |
| `profile` | 启动目标应用程序并采集性能剖析报告。 |
| `--trace=cuda,nvtx,osrt` | 采集 CUDA 活动、应用层 NVTX 标注以及操作系统运行时调用。部分通信实验还会额外开启 `nccl` 或 `ucx` 以追踪对应通信库。 |
| `--cuda-trace-scope=process-tree` | 追踪由目标命令派生的整个进程树中的 CUDA 活动。 |
| `--sample=none` | 关闭 CPU 指令指针周期性采样；CUDA 与 NVTX 追踪保持开启。 |
| `--cpuctxsw=none` | 关闭 CPU 上下文切换追踪，以减少无关数据与剖析开销。 |
| `--discard-environment=true` | 不将环境变量写入报告文件；该选项不会清空应用程序运行时的环境。 |
| `--force-overwrite=false` | 拒绝覆盖已存在的同名报告文件。 |
| `--duration=300` | 将追踪录制窗口限制为 300 秒。如果关键计算发生在 300 秒之后，报告将不完整。 |
| `--kill=none` | 录制窗口结束时不强行终止应用程序。 |
| `--wait=all` | 等待目标应用及其全部子进程（包括被重新托管的子进程）退出。 |
| `--wait=primary` | 仅用于受控的长生命周期服务端实验：等待主启动进程结束，由协调器负责服务进程清理。 |
| `--output` | 报告文件前缀，Nsight Systems 会自动追加 `.nsys-rep`。`%p` 展开为进程 ID，`%q{NAME}` 展开为指定环境变量，用于隔离不同作业、作业步和工作进程。 |
| `--trace-fork-before-exec=true` | 捕获服务端进程树在 `fork` 之后、`exec` 之前的活动。 |
| `--cuda-graph-trace=node` | 追踪 CUDA Graph 中的单个节点；会增加细节信息，同时引入额外开销。 |
| `--capture-range=cudaProfilerApi` | 当应用程序调用 CUDA Profiler API 时再开始录制。 |
| `--capture-range-end=stop` | 当 API 控制的采集区间结束时停止录制。 |
| `--flush-on-cudaprofilerstop=false` | 服务端专用控制：推迟数据刷盘至受控关闭阶段，避免每次 stop 调用都触发刷盘。 |

`env -u DEBUGINFOD_URLS` 会为当前命令临时移除远程调试符号服务器配置，避免剖析期间因等待外部符号下载而卡顿。原生推理服务端实验会使用经过确认的 `POST /start_profile` 与 `/stop_profile` 请求来控制采集。vLLM 的 `--profiler-config.profiler cuda` 用于启用 CUDA Profiler API 控制——它是应用程序自身的参数，而非 Nsight 参数。作业会在服务正常关闭后检查原生报告是否存在且非空。

在 Nsight Systems 中打开 `.nsys-rep` 文件，将 NVTX、CUDA API、核函数、内存拷贝和通信各行对照分析。`nsys stats REPORT.nsys-rep` 可以打印原生汇总统计表，但仅看统计表无法判断主机工作与 GPU 执行在时间轴上究竟是如何重叠的。

**测量区间（measurement region）**是应用程序中被选定用于重点观察的执行阶段。NVIDIA 的 NVTX 区间为这类阶段提供了清晰的命名，但仅仅命名一个区间并不会自动启动计时器，也不会自动限制所有剖析器的采集范围。Nsight Systems 可以直接展示这些区间，Nsight Compute 则可据此筛选在该区间内提交的核函数。请将 `course_measure` 放在预热（warmup）之后，并单独使用感知 GPU 完成边界的计时方式测量耗时。

**NVTX（NVIDIA Tools Extension Library）** 是 NVIDIA 提供的标注 API，允许通过函数调用为应用活动打上自定义名称。**标记（marker）**用于标注单一时刻，例如“输入就绪”；**区间（range）**用于标注从开始到结束的一段时间跨度，例如“提交前向传播”。嵌套区间可以清晰展示细粒度操作如何归属于更大的执行步骤。Nsight Systems 会将这些标注与 CUDA 活动并排显示，Nsight Compute 也可依据指定区间名筛选其中启动的核函数。NVTX 本身只向剖析工具提供语义上下文，并不采集 GPU 硬件计数器。

下面这段简短示例展示了课程实验中所用的 PyTorch NVTX 接口。运行它需要支持 CUDA 的 PyTorch 运行时和 GPU；它仅用于演示诊断标注语法，并非性能基准测试或新增实验命令。示例假定输入张量在标注计算开始前已驻留在 GPU 显存中。

```python
import torch
from torch.cuda import nvtx

x = torch.randn(1024, 1024, device="cuda")
torch.cuda.synchronize()  # 在本示例开始前确保输入张量创建完成。
nvtx.mark("input_ready")

with nvtx.range("step"):
    with nvtx.range("square"):
        y = x * x
    nvtx.mark("square_submitted")
    with nvtx.range("reduce"):
        total = y.sum()
    with nvtx.range("wait_for_result"):
        torch.cuda.synchronize()

nvtx.mark("result_ready")
```

`with` 上下文块负责成对打开和关闭区间，即便 Python 抛出异常也能正常闭合。`nvtx.mark(...)` 则仅记录一个瞬时点位，不打开区间。`square` 与 `reduce` 区间包裹的是向 GPU 提交任务的 CPU 调用，它们完全可能在对应核函数尚未执行完时就提前结束。正是 `wait_for_result` 中显式调用的 `torch.cuda.synchronize()` 让 CPU 停下来等待——NVTX 本身不会触发任何同步。因此，在成功运行的轨迹中，最终的 `result_ready` 标记一定出现在 GPU 执行完成之后。注意，标量 `total` 此时仍然留在 GPU 显存里：等待完成并不会自动将其拷贝回 CPU。

![将 NVTX 标记和区间关联到 GPU 完成边界](reference/diagrams/tools-nvtx-ranges.svg)

从左到右阅读这张示意图。菱形代表瞬时标记，矩形代表时间区间；它们的宽度仅示意相对先后顺序，而非真实耗时。上方行显示 CPU 侧的 `step` 区间及其内部嵌套的子区间，下方行显示提交到 GPU 上执行的核函数。蓝色虚线箭头将 CPU 提交动作关联到 GPU 核函数执行，琥珀色虚线箭头则表示 GPU 执行完成后触发显式等待返回。可以看到，`square_submitted` 标记出现在 `Square` 核函数完成之前，而 `result_ready` 则出现在等待返回且 `step` 区间结束之后。

这些标注名称在实际排查中对应四项实用能力：

- **定位关键事件：** 在 Nsight Systems 中搜索 `input_ready` 或 `result_ready` 即可迅速找到请求边界。标记没有持续时间，它不是计时器。
- **组织工作层级：** 展开 `step` 即可查看其内部嵌套的 `square`、`reduce` 与 `wait_for_result` 区间，从而把高层业务逻辑与底层提交代码精准对应起来。
- **解释同步等待：** 将 `square_submitted` 与其关联的 GPU 核函数及 `wait_for_result` 对比。如果提交区间极短而等待区间极长，就直观说明了为什么 Python 函数返回快并不代表 GPU 计算完成快。
- **聚焦剖析范围：** 在 Nsight Compute 采集中使用 `square` 作为 NVTX 筛选区间，即可只采集其中启动的乘法核函数，排除 `reduce` 阶段的启动。对于此类 push/pop 区间，Compute 的筛选参数为 `--nvtx --nvtx-include 'square/'`（末尾的斜杠表示 push/pop 区间）。当某个区间会启动多个核函数时，再配合实验指定的核函数名正则与启动次数参数进一步精确限定。筛选器只过滤剖析采集范围，不会改变计算本身。

一个 NVTX 区间在 CPU 侧的持续时间，并不自动等于其对应 GPU 核函数的执行时间；测量设备端耗时必须依靠关联的 GPU 活动或 CUDA Event。课程提供的标准采集路径还会自动标注 `course_warmup`、`course_measure` 以及完整的 `lab_workload` 阶段；《GPU 基础》Lab 01 还在包含数据传输的诊断运行中额外标注了 `h2d_inputs`、`gpu_expression` 与 `d2h_output`。这些共享课程标注仅在剖析采集路径中启用，从而避免标注包装层影响干净的验收基准计时。

### Mental model

NVTX 赋予性能轨迹以应用层语义，Nsight Systems 呈现时间轴与因果关联；但标注本身绝不会同步 CUDA 执行。

## 3. Nsight Compute 核函数分析

### Objective

选取具有代表性的目标测量核函数，并理解核函数重放机制、计数器分段以及各项 Nsight Compute 命令行参数。

### How it works

**Nsight Compute** 针对选定的 GPU 核函数采集底层硬件计数器。计数器刻画硬件实际完成的工作量，例如搬运的字节数或执行的指令数。为了收集多组无法在单次执行中同时采样的硬件计数器，工具通常需要多次重放（replay）同一个核函数，因此其采集属于带有额外开销的诊断实验。

假设 Nsight Systems 已经定位出某个向量加法核函数是主要的 GPU 耗时来源。此时打开它的 Nsight Compute 报告，重点查看三个核心分段：**Speed Of Light**（相对于设备理论峰值吞吐的达成比例）、**Memory Workload Analysis**（显存流量与缓存命中行为）以及 **Occupancy**（SM 上常驻线程束的比例）。**线程束（warp）**是一组同步调度的 GPU 线程，**占用率（occupancy）**是 SM 上处于活跃状态的常驻线程束占硬件支持上限的比例，而 **SM（Streaming Multiprocessor，流多处理器）**正是负责调度这些线程束的核心硬件单元。

![将核函数报告作为性能假设的证据](reference/diagrams/tools-compute-report.svg)

从左侧的硬件计数器读到右侧的排查方向。这份模拟报告显示显存吞吐达到峰值的 80%、计算吞吐为峰值的 20%、实测占用率为 50%。这是三个彼此独立的比例指标，它们之和不等于 100%。中间的箭头表示计数器数据用来启发假设，而不是直接等同于瓶颈定论。前两项数值提示我们应优先排查显存访问流量，而非盲目增加算术并行度；在正式断言其受限于显存带宽之前，还必须核对实际读写字节数、访存模式以及问题规模。单凭占用率本身也无法决定性能：提高占用率未必能减少显存流量。请只调整一个相关的控制变量，然后重新运行未开启剖析的基准测试来验证你的预测。如果因权限不足导致计数器缺失，这代表证据不可得，绝不代表计数器值为零。请始终使用实验支持的单核函数采集路径，切勿把完整的分布式集合通信或在线推理服务当作普通核函数去重放。

| Nsight Compute 参数 | 含义与选定行为 |
| --- | --- |
| `--target-processes all` | 将目标负载派生的受支持子进程纳入采集范围。 |
| `--nvtx` | 启用基于 NVTX 的过滤机制。 |
| `--nvtx-include course_measure/` | 仅筛选在该 push/pop 区间内启动的核函数；末尾斜杠表示 push/pop 区间。 |
| `--kernel-name-base demangled` | 按可读的解码（demangled）后 C++ 核函数名称进行匹配。 |
| `--rename-kernels off` | 保留原始记录的核函数名称，不应用重命名规则。 |
| `--kernel-name "regex:PATTERN"` | 精确匹配此前在 Nsight Systems 中定位的目标核函数。提交 Compute 作业前可通过 `COURSE_PROFILE_KERNEL` 环境变量指定该正则模式。 |
| `--launch-count 1` | 仅采集 1 次匹配的核函数启动，大幅降低重放耗时。预热阶段应放在目标区间之外。 |
| `--set basic` | 从基础指标集合起步。 |
| `--section SpeedOfLight` | 加入相对硬件峰值的吞吐率分析分段。 |
| `--section MemoryWorkloadAnalysis` | 加入显存流量与各级缓存分析分段。 |
| `--section Occupancy` | 加入线程束常驻率及限制资源分析分段。 |
| `--clock-control none` | 不要求 Compute 锁定 GPU 频率，如实记录实际运行状态。 |
| 省略 `--force-overwrite` | 拒绝覆盖已有报告文件（默认安全行为）。 |
| `--export` | 使用包含作业、作业步和进程的唯一前缀导出 `.ncu-rep` 报告。 |
| `--config-file off` | 分布式实验的本地伴随程序忽略用户配置文件，以保证筛选行为可复现。 |
| `--nvtx-push-pop-scope process` | 在进程作用域内解析伴随程序的 push/pop NVTX 区间。 |
| `--replay-mode kernel` | 采用核函数级重放模式收集所需的各组硬件计数器。 |
| `--kill no` | 采集完选定的启动次数后不强行终止应用程序。 |
| `--import` | 直接读取已有的报告文件，无需重新运行工作负载。 |

需要特别注意：Nsight Compute 的 `--force-overwrite` 是一个不带值的开关标志。如果你误写成了 `--force-overwrite false`，工具会把 `false` 当作要启动的目标应用程序！想要保护已有报告不被覆盖，直接省略该开关即可。

可以在 Nsight Compute 图形界面中打开 `.ncu-rep`，也可以在命令行运行 `ncu --import REPORT.ncu-rep`。采集多组计数器可能需要多轮重放，并改变缓存与设备状态。因此，报告中的核函数耗时以及重放期间的应用挂钟时间都不能替代未开启剖析的基准测试。本系列课程不会对分布式集合通信或在线推理服务直接执行核函数重放；受支持的分布式剖析示例采用独立的单进程伴随程序。

### Mental model

硬件计数器用来检验关于核函数瓶颈的假设；这项假设是否真的带来性能收益，必须在独立的未开启剖析运行中加以验证。

## 4. PyTorch 算子级性能剖析

### Objective

将框架层算子与设备端执行关联起来，同时确保不把剖析器自身开销混入性能计时结论。

### How it works

**张量（tensor）**是带有形状（shape）的数值数据容器，例如向量或矩阵；**算子（operator）**则是施加在张量上的计算操作，例如加法或矩阵乘法。

**PyTorch Profiler** 将框架层算子与 CPU 活动及 CUDA 设备端工作串联起来。当你的排查起点位于张量与算子层级时——例如想知道究竟是哪个操作触发了计算、哪些张量形状主导了开销、哪些算子占据了大部分设备执行时间——就应该优先使用它。相比之下，Nsight Systems 提供更宏观的进程时间线，Nsight Compute 则提供选定核函数的底层硬件计数器。

对于一个 CUDA 操作，沿着 CPU 端的算子调用向下即可追踪到它提交的 GPU 计算工作。单个框架算子可能会启动多个底层核函数。同一份采集结果既可以按重复事件聚合成统计汇总表，也可以以保留时间先后顺序的时间线形式浏览。

![将算子关联到 GPU 工作及两种剖析视图](reference/diagrams/tools-operator-profile.svg)

```python
with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CPU,
                torch.profiler.ProfilerActivity.CUDA],
    record_shapes=True,
) as profiler:
    for _ in range(measured_steps):
        output = model(inputs)
        profiler.step()
print(profiler.key_averages().table(sort_by="self_cuda_time_total", row_limit=10))
```

上方仅为演示片段：实际使用时应在进入上下文管理器之前先创建输入张量并完成预热。《GPU 基础》Lab 08 提供了完整可运行的程序。

| PyTorch 配置或方法 | 含义 |
| --- | --- |
| `activities` | 选择需要采集的 CPU 算子事件与 CUDA 设备活动；采集 CUDA 活动需要受支持的 CUDA 运行时。 |
| `record_shapes=True` | 记录输入张量形状以辅助算子分析；会增加额外开销，并可能影响张量生命周期。 |
| `step()` | 推进剖析器的逻辑迭代步，配合已配置的采集调度（schedule）生效。 |
| `key_averages()` | 将重复出现的同类算子事件聚合统计；注意，聚合后会丢失时间线中可见的先后顺序。 |
| `table(sort_by=..., row_limit=10)` | 对汇总表排序并展示前 10 行；以 `self_` 开头的自身耗时列会剔除嵌套子操作的耗时。 |
| `export_chrome_trace(PATH)` | 导出可供兼容时间线查看器打开的轨迹文件；请指定归属当前作业的新路径。 |

《GPU 基础》Lab 08 的常规作业本身就是一次 PyTorch 诊断剖析。其外部 Nsight Systems/Compute 作业会传入 `--external-only` 来关闭内置的 PyTorch Profiler，防止两个剖析器互相竞争干扰。这三种运行产出的全部都是诊断证据。做严格的性能对比时，务必使用独立的常规计时实验——聚合后的算子耗时表不能当作端到端延迟指标。

### Mental model

算子汇总表揭示框架层面的开销分布，时间线保留事件先后与重叠关系；但两者都带有剖析开销，不能替代基准计时。

## 5. Grafana 与 VictoriaMetrics

### Objective

理清指标从采集入库到查询展示的完整链路，并学会将基准测试数值与采样遥测数据结合解读。

### How it works

**Grafana** 通过查询后端数据源，将返回的数据编排成数值卡、表格或时间序列折线图等面板。在本系列课程中，已完成的基准测试汇总结果与周期性采样的 GPU/节点遥测数据经由两条不同路径进入指标库。实验生成的原始结果 JSON 文件始终是权威记录，Grafana 则用于直观对比选定结果并观察其前后的硬件运行环境。

打开仪表盘后，先选定对应课程与实验仪表盘、持久化工作区（workspace）、负载规模、GPU 标识以及实验时间窗口。务必将 `small` 与 `large` 两种负载分开对比。在下方的模拟示例中，基线（baseline）与候选（candidate）均通过了正确性检查且使用等价输入，中位耗时分别为 8 ms 与 6 ms。候选版本耗时降低了 25%，即 `(8 - 6) / 8`。这一差异是否稳定可信，取决于多次重复的未开启剖析运行及其波动范围。

![区分选定的基准测试结果与采样遥测数据](reference/diagrams/tools-grafana-panels.svg)

左侧面板展示显式选定的一组已完成对比结果，两者均已通过正确性检查。右侧折线图展示随时间采样的 GPU 利用率，较早采样点在左，较晚采样点在右；图中的圆点代表周期采样观测值，而非单个核函数的时间戳。将两种视图并排呈现有助于把实验结果与设备状态放在一起对照，但并不能直接证明因果关系。短暂的核函数完全可能落在两次采样间隔之间，因此一段空白或低利用率波形既不能替代基准计时器，也不能替代 Nsight Systems 时间线。汇总面板锁定展示当前选定的对比组，不受顶部时间选择器影响：调整时间范围只会改变右侧遥测图的时间窗口，不会替换基线和候选槽位中的结果；只有当新的一组通过校验的对比结果被显式发布时，这两个槽位才会更新。在共享 GPU 上观察到的并发活动仅构成相关性，必须核实归属后才能判定由哪个工作负载引起。

这套监控部署中，指标采集链路与面板查询链路职责分明。NVIDIA 数据中心 GPU 管理器（DCGM）和节点导出器（node exporter）对外暴露采样的 GPU/节点遥测指标；课程发布工具校验选定的结果 JSON 后，通过 Pushgateway 暴露基准指标（gauge）。VMAgent 负责主动抓取上述两类端点，并将样本写入 VictoriaMetrics 存储。Grafana 再通过其数据源查询库中样本，渲染到各个面板上。

![先将指标采集入库，再查询渲染到面板](reference/diagrams/tools-metrics-paths.svg)

在采集链路中，蓝色箭头代表样本数据的流向，两次抓取均由 VMAgent 主动发起；在查询链路中，绿色箭头区分发出的查询请求与返回的数据。上下两个 VictoriaMetrics 方框指向同一套底层存储系统。Grafana 本身既不直接抓取 GPU，也不负责采集实验结果。

已有的 Grafana 数据源采用 Prometheus 类型，并指向 VictoriaMetrics 的 Prometheus 兼容 API。仪表盘定义中的逻辑名称 `course-soperator-metrics` 会在导入阶段映射至实际发现的数据源。其后端 URL 与访问凭据保存在部署项目的受保护配置中。共享的《实验指南》负责服务发现与环境搭建；本课不涉及安装或修改底层基础设施。

在 Grafana Explore 界面中，选择该数据源、指定准确的工作区与负载，即可查询已发布的实验结果：

```promql
course_lab_resident_duration_seconds{
  course="gpu-fundamentals", lab="01_cpu_gpu_crossover",
  workspace="YOUR_WORKSPACE", profile="small", slot="baseline"
} @ now()
```

指标标签中的 `profile` 沿用已有的存储负载字段名，对应命令行中的 `--workload` 参数——结果数据结构与指标标签名均保持不变。`slot` 用于筛选显式发布的 `baseline` 或 `candidate` 槽位，而并非按时间挑出最近结束的任意作业。当某个实验包含多种张量尺寸时，还需检查 `case` 标签。所有耗时指标（gauge）统一以秒为单位存储，即便原始 JSON 中记录的是毫秒。

如需查看采样的 GPU 利用率，请在课程仪表盘中使用已发现的 GPU 标签名以及准确的工作节点/GPU 编号：

```promql
DCGM_FI_DEV_GPU_UTIL{Hostname="YOUR_WORKER",gpu="0"}
```

该指标以百分比表示。查询时请选择实验对应的 UTC 起止时间区间，确认抓取采样周期，并核实该时段究竟是哪个工作负载在使用这张 GPU。样本缺失意味着状态未知，绝不等于利用率为零。仅仅能连通数据源，并不证明正确的导出器、目标作业、标签或预期发布代次已经成功入库。

### Mental model

导出器与发布器产出观测指标，VMAgent 负责抓取转发，VictoriaMetrics 负责持久存储，Grafana 负责按需查询与展示。
