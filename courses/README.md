# GPU 性能工程系列课程

**[在线探索全部课程](https://nebius.github.io/nebius-ps-services/courses/index.html)**

本网站汇总了八门核心课程、一套高级实验集以及一份共享实验指南（Lab Guide），提供推荐阅读顺序以及各项资源的直达链接。其中，《Soperator》采用纯文本讲解与配套练习题，《GPU 性能工具参考》是无练习题的工具参考手册，《PyTorch GPU 性能工程基础》通过可视化图示与注释示例展开教学（不含实验与练习），而《高级通信实验》则通过完整的实操实验指南展开教学。

建议从 [Soperator](soperator/index.html) 起步，参考 [实验指南](lab-guide.html) 完成实操前准备，随后在进入 [GPU 基础](gpu-fundamentals/index.html) 与 [GPU 性能优化](gpu-optimizations/index.html) 之前，先阅读 [GPU 性能工具参考](gpu-performance-tools/index.html) 和 [PyTorch GPU 性能工程基础](pytorch-gpu-performance-engineering/index.html)。工具参考课程会介绍实操实验中使用的命令与性能剖析证据；预计 3 小时的 PyTorch 阅读课程则通过精简的带注释示例培养张量阅读与优化推理能力——这两门阅读课程均不需要集群环境。打牢基础后，你可以按需深入 [大语言模型训练](llm-training/index.html)、[大语言模型推理](llm-inference/index.html) 或 [自定义 CUDA 算子](custom-cuda-kernels/index.html)；这三个专题方向彼此独立。[高级通信实验](advanced-gpu-communication/index.html) 则专注于多卡、跨节点的分布式通信实验。

[浏览课程总目录](index.html)

每门实操课程均提供完整的实验源码、运行命令，以及一份打包好的 Grafana 仪表盘与 Small/Large 参考结果 ZIP 归档。ZIP 归档用于结果对比；使用 `sync-labs.sh` 可将可运行的源码同步至集群。本指南负责所有课程共享的环境搭建、作业提交与工具访问说明；各个具体实验的机理与结果解读则由对应实验指南负责。

## How to set up the lab

[在线阅读本指南](https://nebius.github.io/nebius-ps-services/courses/lab-guide.html)。

浏览器版本由本 README 生成，包含完全相同的操作说明。文中**工作站（Workstation）**指你的本地电脑；**登录节点（Login node）**指通过 SSH 登录后的集群节点。Slurm 会按需分配 GPU 工作节点（worker）来执行计算负载。下文命令默认使用 Bash，并假设登录节点上的默认同步目标路径为 `$HOME/courses`；如果你选择了其他同步目标目录，请相应调整路径。

对于全新环境，请按顺序执行环境搭建步骤。如果集群与相关工具均已安装完成，可直接[同步课程源码](#同步课程源码)、[准备所有可用实验](#lab-preparation)，然后[运行实验](#how-to-run-the-labs)。常规同步会在实验准备之前自动配置 Grafana 结果发布所需的连接信息。

### 准备工作站

在工作站上安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)、Git、kubectl、SSH 和 rsync，并为你的项目安装和配置 [Nebius CLI](https://docs.nebius.com/cli/install)。登录账户需要具备 SSH 密钥访问权限，并且所用的存储目录需与工作节点在相同路径下共享挂载。

克隆源码仓库，并在独立的 Python 3.12 工具环境中安装 `cxcli`。采用可编辑（editable）安装方式以直接使用当前检出目录中的源码。`update-shell` 会将 `uv` 的命令目录写入后续新建的 Shell 环境；紧接着的 `PATH` 导出语句使其在当前 Shell 中立即生效。

```bash
git clone https://github.com/nebius/nebius-ps-services.git
cd nebius-ps-services
uv tool install --python 3.12 --editable ./services/nebius-cxcli
uv tool update-shell
export PATH="$(uv tool dir --bin):$PATH"
nebius-cxcli --version
cd courses
export COURSES_ROOT="$PWD"
```

### 创建或选择 Soperator 集群

Soperator 在 Kubernetes 之上运行 Slurm。五门常规 GPU 实操课程每次作业分配均使用 1 张完整的 H100 GPU，且需关闭多实例 GPU（Multi-Instance GPU，MIG）切分。请准备两个单卡 H100 工作节点，或在高级集群上复用单卡资源分配。高级通信实验则需要两个八卡 H100 SXM 工作节点，具备节点内 NVLink/NVSwitch 以及可用的 InfiniBand 互联；仅靠 TCP/IP 无法满足高级通信实验的要求。在创建资源前请先核对配额与硬件可用性。

运行创建向导后，记录向导打印的配置文件路径及准确的目标名称（target name）。请保留本地监控（local monitoring）与持久化 `/data` 存储，用于存放性能剖析报告。`render` 用于生成部署产物，`deploy` 用于应用配置。如果已有通过验收的现成集群，直接复用其已接受的配置文件即可。

```bash
nebius-cxcli soperator create ./deployments
export CLUSTER_CONFIG='<config.yaml 的绝对路径>'
export CLUSTER_TARGET='<已配置的准确 Soperator target 名称>'
nebius-cxcli render "$CLUSTER_CONFIG"
nebius-cxcli deploy "$CLUSTER_CONFIG"
```

将 Kubernetes 凭据保存到一份私有的 kubeconfig 文件中，使用本次部署对应的集群 ID 并显式切换至其上下文（context）。常规同步会将这份 kubeconfig 与 context 一并保存，用于监控配置和登录节点自动发现；之后更改全局默认上下文不会影响该绑定。参考 [Nebius 集群连接文档](https://docs.nebius.com/kubernetes/connect)。

```bash
export KUBECONFIG='<当前集群 kubeconfig 的绝对路径>'
nebius mk8s cluster get-credentials --id '<cluster ID>' --external --kubeconfig "$KUBECONFIG"
export CLUSTER_CONTEXT='<当前集群对应的 context 名称>'
kubectl config use-context "$CLUSTER_CONTEXT"
kubectl config current-context
```

### 安装性能剖析工具与 Grafana

**工作站操作：** 在修改监控配置或导入仪表盘之前，先安装配套的 Nsight 工具与私有报告查看器（viewer）。安装性能剖析组件要求当前部署状态已通过验收，且与配置文件及渲染产物保持一致。

```bash
nebius-cxcli soperator profiling install "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" --interactive
```

首次安装时的凭据输入会使用隐藏回显（masked）提示。有效的既有凭据会被自动复用；当重新运行必须强制要求复用已有凭据时，请传入 `--no-interactive`。安装程序会打印连接指引；后续再次访问时，请使用下文的 [show 查询命令](#browsing-grafana-and-nsight-profilers)。

在安装 Grafana 之前，请先检查项目中是否有待提交的变更：该命令会保存监控配置、重新生成部署产物，并执行**整个项目的完整部署**。它会安装 Grafana 与 Pushgateway，并配置原生的 VMAgent 实验结果抓取。指标存储请保持为 **local**（选择 **both** 同样支持课程指标回读，但仅远程存储 remote-only 不满足要求）。如果已有通过验收的现成安装，直接复用即可。

```bash
nebius-cxcli grafana install --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" --pushgateway
```

### 导入课程仪表盘

请按照 [浏览 Grafana 的操作指引](#browsing-grafana-and-nsight-profilers) 建立连接。在 Grafana 界面中点击 **Dashboards → New → New folder** 创建 `course-gpu-fundamentals` 文件夹，或直接选择已有的对应文件夹。从浏览器地址栏的 `/dashboards/f/<uid>/...` 中复制文件夹 UID——注意，文件夹名称并不是它的 UID。

```bash
export COURSE='gpu-fundamentals'
export COURSE_GRAFANA_FOLDER_UID='<从地址栏观察到的文件夹 UID>'
cd "$COURSES_ROOT/$COURSE"
nebius-cxcli grafana import ./reference/grafana --recursive \
  --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET" \
  --folder-uid "$COURSE_GRAFANA_FOLDER_UID"
```

在导入向导中，为 `course-soperator-metrics` 选择已安装的本地指标数据源。导入操作会在部署项目中保存仪表盘声明并立即完成安装。如果后续同步更新了仪表盘定义，需要有意覆盖更新时请加上 `--overwrite` 重新执行导入。导入完成后可打开仪表盘检查内容。其他课程可按同样方式分别创建独立的 `course-<course-name>` 文件夹并导入。发布实测数据属于后续步骤；此时面板为空并不妨碍先执行首次 GPU 检查。

### 同步课程源码

**工作站操作：** 完成平台搭建和仪表盘导入后，运行两条 [cxcli show 命令](#browsing-grafana-and-nsight-profilers)，并按照其打印的访问说明操作。请在本地笔记本上保持所有端口转发（port-forward）终端处于运行状态——`show` 命令本身并不会自动启动端口转发。

```bash
cd "$COURSES_ROOT"
./sync-labs.sh
```

常规同步会在隔离的 `uv` 环境中准备好版本锁定的工作站依赖，检查已安装的监控服务，保存私有连接配置，并将其连同课程源码一起传输到集群。它会在登录节点上确保 Python 3.12 及 `venv` 支持就绪，随后自动打开 SSH 会话。源码与配置校验全部通过后才会打开交互式 Shell；若环境搭建不完整或报告投递工具集缺失，同步脚本会在接触目标主机前直接拒绝执行。远端已有的实验结果与运行时历史记录会被安全保留。

首次运行时，脚本会从当前搭建终端读取 `CLUSTER_CONFIG`、`CLUSTER_TARGET`、`KUBECONFIG` 与 `CLUSTER_CONTEXT`，如有缺失项则交互提示输入。私有配置文件会记住已校验的输入项、SSH 选项以及自动生成的工作区标识符（workspace identifier），因此后续在新打开的终端中再次同步时无需重新导出这些环境变量。如需重新核对或修改输入项，请使用 `--configure`。监控检测和登录节点发现共用同一套显式指定的 kubeconfig/context。

如需切换到其他账户或指定显式登录地址，请使用 `./sync-labs.sh 'user@<login address>'`。`--identity`、`--port` 和 `--dest` 参数会同时作用于源码和配置文件传输，详情可运行 `./sync-labs.sh --help` 查看。`--dry-run` 用于预览同步内容，`--sync-only` 仅传输源码——两者均不会安装依赖、修改监控配置或打开 SSH 会话。`--local-only` 允许在尚未配置结果发布的目标主机上执行常规同步（不开启自动发布），但会拒绝已配置发布的目标主机；如果只想为单个作业关闭自动发布，请改用 `COURSE_AUTO_PUBLISH=0`。

**登录节点操作：** 请继续按 [Lab Preparation（实验准备）](#lab-preparation) 中的说明，用一条命令准备好所有可用实验，并在提交任何实验前阅读其完成摘要。只要发布功能所需的依赖已就绪，准备脚本就会自动初始化已配置的发布通道，即便其他不相关组件失败也不会受阻。整个过程无需额外执行监控初始化命令、手动 `export`、`source` 或 `scp`。重复运行准备脚本会完整保留已安装软件、发布身份标识、序号计数、发布日志（journal）以及历史结果。

准备脚本运行成功意味着软件依赖与发布配置均已就绪；硬件可用性与在线监控验收仍需单独验证。未配置监控的准备流程会将结果保存在本地。若后续通过常规同步补传了监控配置，只需使用相同的准备范围重新运行一次准备命令即可。监控配置必须包含由常规同步写入的带版本号的监控身份标记；未带标记的配置会被直接拒绝且不会被静默改写。配置无效或集群/后端绑定发生变更时，脚本会报错退出且不会重置历史记录。如果传输确认（acknowledgment）中途中断，同步脚本会校验目标端摘要（digest）；在结果未获确认前会阻止打开登录会话，直到再次同步确认投递完成。

## Lab Preparation

**实验运行时（lab runtime）**包含运行某个实验所需的 Python 环境、依赖库、工具以及模型文件。请务必在提交作业之前于**登录节点**完成软件准备；计算作业仅负责恢复已保存的运行时环境，绝不会在作业运行期间临时安装依赖。

### 运行准备脚本前的要求

请在受支持的 **Ubuntu 24.04 x86_64 登录节点**上使用已同步的课程源码，确保系统具备 Python 3.12，并且源码所在存储与工作节点挂载在同一路径下。常规运行 `sync-labs.sh` 会自动准备 Python 并打开 SSH，而 `--sync-only` 两者均不执行。下载依赖与编译构建需要网络访问权限以及充足的共享存储空间，以存放软件包、模型权重、编译产物和解压后的容器镜像；容器镜像构建的临时暂存（scratch）文件同样使用共享的课程文件系统。如果缺少操作系统级软件包，需要具备 root 权限或免密 sudo；否则请联系集群管理员协助安装。

默认准备范围包含 Apptainer 以及用于可选容器练习的缓存镜像。在具备特权的 root Soperator jail 中运行需要已有的 mount-namespace 与 chroot 能力；在受限 jail 环境中则需要管理员提供受支持的会话。准备脚本本身不会授予额外特权，也不会替换集群的 GPU 驱动、系统 CUDA、Slurm、Nsight 或 Grafana。工作节点的设备隔离性、嵌套容器支持以及性能剖析器访问权限，仍需通过对应实验的就绪检查加以确认。

### 准备所有可用实验

完成源码同步并进入登录节点 SSH 会话后，运行：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py"
```

该命令会根据自身所在位置自动发现整个课程目录，即使当前终端位于某门子课程目录内也同样适用。如果你只有某门实操课程的独立副本，可在该课程根目录下运行 `python3.12 tools/lab-setup.py` 以准备该课程的可用实验及依赖。纯阅读课程不包含可执行实验，会被自动跳过。

运行期间，ASCII 旋转指示器会实时显示当前阶段/组件、已完成组件计数、已耗时以及日志文件路径；输出被重定向时则会改为定期打印文本进度。下载、编译与镜像构建可能需要较长时间，准备脚本不提供预估剩余时间。详细日志保存在私有的 `.runtime/setup-logs/` 目录中。

准备脚本会在 Slurm 需要用到结果、日志和作业目录之前，预先以私有权限创建它们。重复运行会保留已有文件，将归属安全的结果目录权限收紧为 `0700`，并拒绝符号链接、非当前用户归属或对其他用户开放写权限的目录。

### 准备内容一览

默认准备范围涵盖可用课程中声明的全部实验变体、性能剖析路径与辅助启动器。公共依赖与版本锁定的模型快照会在各运行时之间复用，存在版本冲突的软件包则保留各自独立的虚拟环境。准备脚本还会在相应环境内自动构建原生扩展（native extensions），无需手动激活环境或配置编译器。

| 软件组件 | 用途 |
| --- | --- |
| 常规 Python/PyTorch 环境与结果发布工具 | 支撑 GPU 基础、性能优化、训练、推理以及常规高级实验 |
| 托管的原生 CUDA 工具包、构建工具与版本锁定的 CUTLASS 源码 | 编译 CUDA C++ 练习代码，无需执行 GPU 检查，也不替换系统 CUDA |
| 互联工具、NCCL 测试套件、NIXL、Megatron Bridge 与 Dynamo | 支撑对应的高级通信、分布式训练与推理服务实验 |
| 各自独立且锁定版本的原生 vLLM 与 AIPerf 环境 | 推理引擎、客户端以及性能压测工具 |
| 隔离的 Transformer Engine / PyTorch 与原生编译依赖 | 支撑大语言模型训练 Lab 22 的 FP8 与高精度对比实验 |
| Apptainer 以及不可变的 CUDA、TensorRT-LLM 与 Dynamo 容器镜像 | 支撑可选的容器化学习活动 |

小模型练习共用版本锁定的 Qwen2.5-0.5B 模型快照；投机解码服务额外引入 1.5B 模型；相关的 Dynamo 实验共用 Qwen3-8B。这些名称中的数值分别对应约 5 亿、15 亿和 80 亿参数规模。模型产物审计（model artifact audit）在执行时仅拉取元数据，不下载权重文件。

容器练习对学习者而言属于可选项，但默认准备流程仍会包含其所需软件。准备脚本会在无 GPU 的登录节点上构建容器镜像，计算作业随后按记录的不可变镜像标识运行。常规执行、服务启动、预热、数值一致性校验以及性能剖析采集均属于实验作业本身的工作。

### 不含容器镜像的准备方式

如果希望暂时延后容器镜像的下载与构建，可以运行：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --exclude containers
```

该命令会准备所有原生软件，并跳过需要容器镜像的运行时（包含其仅用于容器的专属依赖）。添加 `--plan` 可预先查看准备计划。完成摘要会将这些运行时标记为 **excluded（已排除）**；在实际开展容器练习之前，仍需补做相应准备。共享的原生依赖不会被排除，本地已存在的容器镜像与运行时记录也会完整保留。后续只需重新运行默认准备命令，即可补齐之前跳过的部分；此前已通过完整性校验的组件与镜像会被直接复用，不会重复下载或重建。

### 解读准备完成摘要

课程准备摘要会将各个运行时归类为 **installed（已安装）**、**reused（已复用）**、**hardware-skipped（因硬件跳过）**、**excluded（已排除）**、**failed（失败）** 和 **dependency-blocked（因依赖阻塞）** 六种状态。汇总报告写入 `.runtime/setup.json`，而各个组件与运行时的回执（receipt）则是运行时激活时的权威依据。标记为 `reused` 的运行时已经通过针对当前输入定义的完整性检查。

准备脚本会在不实际分配工作节点的前提下检查 Slurm 配置的集群容量。不受支持的实验子集会被明确标记为 `hardware-skipped`，而无法识别的硬件则会保持未验证状态。多节点高级实验仍然要求前文所述的两个八卡 H100 工作节点；较小规模的集群会自动跳过这些运行时。

准备过程会优先完成原生组件，随后在隔离的工作进程中准备容器镜像及其下游依赖。普通组件的失败只会阻塞依赖它的下游项，互不依赖的组件会继续执行；容器命名空间（namespace）相关错误不会破坏已完成的原生组件成果。但若出现不安全的软件包安装计划、损坏的包管理器状态、无效的共享状态或源码校验失败，整个准备流程将立即中止。

发生安装或配置错误时，命令会返回非零退出码。此时已成功准备好的实验依然可以正常使用：请先查看汇总报告及其中指明的日志文件，再决定要运行哪些实验。即使某个无关组件失败，只要自动发布所需的依赖已准备妥当，已配置的自动发布仍会完成初始化，且发布身份标识与历史记录不受影响。若集群未配置私有监控参数，实验结果会留在本地；之后在本地笔记本上执行常规同步即可补传这些配置。

**“准备完成”仅代表软件环境已就绪，并不代表 GPU、模型、高速互联或性能剖析器已经通过验证。** 接下来请按顺序执行[验证基础 GPU 执行](#验证基础-gpu-执行)，再按所选实验的指南执行原生提交与就绪检查步骤。

### 安全重跑与定向修复

同一时间请只运行一个准备命令。所有组件共享同一套 `.runtime` 安装目录、缓存与准备锁（setup lock）。在重新同步源码、修改代码或安装意外中断后，直接重新运行同一准备命令即可。已成功构建且校验有效的环境代次（generation）、模型与镜像会被自动复用；若输入无变化，重复运行仅做完整性核验，不会重新安装包、重复下载、重新编译或重建镜像，同时完整保留历史结果、日志、发布序号及日志流水。

如需在不写入磁盘、不做平台检查的前提下预览完整准备计划，运行：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --plan
```

输出计划为 JSON 格式，仅用于预览，不代表环境已就绪。如需对单个目标进行定向修复，请使用 `--lab` 或 `--launcher`，并带上课程前缀以避免重名歧义。实验 ID 不带源码后缀，启动器名称包含 `.sbatch` 后缀：

```bash
python3.12 "$HOME/courses/tools/lab-setup.py" --lab custom-cuda-kernels/01_vector_add --plan
python3.12 "$HOME/courses/tools/lab-setup.py" --lab custom-cuda-kernels/01_vector_add
python3.12 "$HOME/courses/tools/lab-setup.py" --lab gpu-fundamentals/01_cpu_gpu_crossover --profiler all
python3.12 "$HOME/courses/tools/lab-setup.py" --launcher llm-inference/30_engine_profile.sbatch --experiment trtllm
```

定向准备命令默认对应常规执行模式及默认实验配置。需要指定变体时，请根据目标实验搭配使用 `--experiment`、`--profiler`、`--device`，以及用于 sanitizer 实验的 `--sanitizer`；这些参数必须与 `--lab` 或 `--launcher` 配合使用。`--profiler all` 仅准备性能剖析诊断运行时，不会实际执行采集。当某次作业报告软件缺失或过期时，日志会直接打印准确的修复命令；请先在登录节点上执行该修复命令，再提交新的作业。修改自定义 CUDA 核函数源码后，重新运行对应的定向准备即可完成编译；正确性、设备兼容性及 sanitizer 检查则仍在作业内部执行。

`--exclude containers` 同样适用于定向准备。如果选定的目标仅支持容器运行时，准备脚本会在做出任何修改前直接报告参数冲突；移除该排除参数即可准备该目标。

遇到失败时，请查阅 `.runtime/setup-logs/` 中的详细日志。软件包依赖冲突或软件源问题需要集群管理员修复，准备脚本不会静默降级系统库。手动取消准备任务时，脚本会停止调度新任务，并等待正在进行的系统包事务安全结束后再释放锁。收尾阶段会核对已提交的回执，确保中途终止的重跑不会破坏此前已准备好且未改动的软件；待清理完成后即可重新运行。分享错误日志片段前，请务必删除其中的凭据和私有网络地址。

## How to run the labs

### 验证基础 GPU 执行

**登录节点操作：** 先查看集群分区并显式申请 1 张 GPU。分区名旁带星号表示默认分区；如果你所在站点要求显式指定分区，请在 `srun` 或 `sbatch` 中加上 `--partition=<name>`。

```bash
sinfo --format='%P %a %D %G'
srun --nodes=1 --ntasks=1 --gres=gpu:1 nvidia-smi
```

软件准备完成后，通过常规启动器提交兼容性检查实验：

```bash
cd "$HOME/courses/gpu-fundamentals"
sbatch slurm/10_compatibility_stack.sbatch --workload small
```

拿到返回的作业 ID 后，按照下文的[选择课程并提交作业](#选择课程并提交作业)中的检查步骤，以 `10_compatibility_stack` 作为实验 ID 查看结果。该实验会记录 PyTorch、驱动、CUDA 构建/编译器版本以及支持的 GPU 架构列表，并验证一次极小的 GPU 张量运算。正确性检查通过仅表明该运行时具备最基本的 GPU 执行能力，尚不足以证明性能剖析器、容器或高速互联已通过验收。

`nvidia-smi` 显示的是 GPU 驱动所支持的最高 CUDA 版本；`nvcc --version`（若已安装）显示的是编译器工具包版本；PyTorch 则自带其编译时链接的 CUDA 版本。三者只需满足兼容性要求，不必版本号完全一致。预编译的 PyTorch wheel 包本身不依赖本地编译器。切勿使用通用 CUDA 工具包安装程序覆盖 Soperator 自带的 CUDA/驱动栈；详见 [NVIDIA CUDA 兼容性指南](https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html) 与 [Soperator 使用限制说明](https://github.com/nebius/soperator/blob/main/docs/limitations.md)。

### 选择课程并提交作业

**登录节点操作：** 切换到对应课程目录开展实验。请按照各门课程推荐的学习路线推进——实验编号仅用于标识文件，不一定等同于先后依赖顺序。

```bash
export COURSE='gpu-fundamentals'
cd "$HOME/courses/$COURSE"
```

每个实验指南都包含完整的源码以及常规运行/性能剖析两类提交命令。启动器会自动恢复已准备好的运行时；其 `#SBATCH` 指令用于设置日志路径并申请该实验支持的最大资源规格。每个 `srun` 作业步只使用自身声明的资源，因此部分已分配的 GPU 在某些步骤中可能处于空闲状态。日志目录已由准备脚本预先创建完毕。

```bash
# 常规实验：使用未开启性能剖析的实测数据
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small
# 独立的诊断运行：依次执行受支持的 Nsight Systems 与 Nsight Compute 采集
sbatch slurm/01_cpu_gpu_crossover.sbatch --workload small --profiler all
```

`--workload small|large` 用于选择实验的预设负载规模。`--profiler all` 执行的是受支持的诊断采集阶段，**而非正式的基准测试**；不适用的剖析器会被记录为跳过（skipped）。如需单独采集某一种报告，可使用 `--profiler nsys` 或 `--profiler ncu`。请务必先检查常规运行结果再展开深入剖析，做出优化改动后则应再次运行未开启剖析的常规作业以客观评估收益。

每次提交都会返回一个独立的作业 ID。提交成功不代表执行完成：请使用 `squeue` 观察排队与运行进度，并用 `sacct` 核对作业与各作业步的最终状态及退出码。待所选作业结束后，查看其结果摘要：

```bash
JOB_ID='<sbatch 返回的作业 ID>'
sacct -j "$JOB_ID" --format=JobID,State,ExitCode
cat "results/01_cpu_gpu_crossover/jobs/$JOB_ID/result.json"
```

查看其他实验的作业时，请将路径中的实验 ID 替换为对应名称。`result.json` 记录了请求与实际运行范围、各阶段状态、正确性结论、测量数据、报告路径以及独立的结果发布状态。判定实验通过必须同时满足调度器成功完成**且**实验自身的各项检查全部通过；结果缺失或不完整均不能视作通过。

若作业失败，请先检查 `results/LAB/logs/JOB_ID.out` 与 `.err`，再排查受影响阶段目录 `results/LAB/jobs/JOB_ID/stages/STAGE/` 下的文件。请保留失败现场的证据文件，修复问题后重新提交新作业。原始测量 JSON 与原生剖析报告均保存在各自的阶段目录中；汇总结果文件及剖析阶段计时不能作为基准指标发布的输入源。

以下可选参数仅在对应实验文档明确支持时使用：

| 可选参数 | 用途 |
| --- | --- |
| `--experiment trials` | 在三个综合 Capstone 实验中运行多次独立试验 |
| `--experiment two-node` | 双节点分布式扩展实验变体 |
| `--experiment aiperf` | 流式客户端推理压测实验 |
| `--experiment trtllm` | 推理引擎剖析的容器化实验变体 |
| `--experiment sanitizer --sanitizer memcheck` | CUDA 内存/竞态检查；可选 `racecheck`、`initcheck`、`synccheck`；不可与 Nsight 同时使用 |
| `--device cpu` 或 `--device cuda` | 在支持切换设备的学习/推理基础实验中指定运行设备 |

当实验程序自身的参数名与启动器参数冲突时，请将程序参数放在 `--` 之后，并确保显式指定的设备或拓扑参数与采集模式匹配。高速互联实验可能还要求提供经过验证的 `SERVER_HCA`/`CLIENT_HCA` 网卡接口，或 `TRAINING_REFERENCE`/`CONTEXT_REFERENCE` 检查点路径。请严格遵循对应实验指南的说明：参考检查点必须来自匹配的 `--reference-only` 运行及其打印的 `final-weights.pt`，不可随意替换为其他模型权重。

### 保留历史实验结果

每次新提交的作业都会写入独立的 `results/LAB/jobs/JOB_ID/` 与 `results/LAB/logs/` 路径，不会覆盖早期的结果、报告或已发布的归档包。如需整理归档历史文件，可在课程目录下运行可选的历史整理命令，它会生成经过校验的副本而不移动任何原始文件：

```bash
python3.12 tools/lab-setup.py organize-history --course-root "$PWD"
```

副本将存放在 `results/history/` 下。该命令会报告无法归属的孤立文件，并在检测到冲突时拒绝覆写。历史副本绝不能充当全新实验运行的证明。

### 发布实验结果

如果在准备实验之前已通过[同步课程源码](#同步课程源码)完成了监控配置，常规 `sbatch` 作业会在运行结束后自动发布符合条件的实验结果。`publish_results.py` 会校验原始记录并将声明的指标推送至 Pushgateway，随后 VMAgent 将其抓取入本地 VictoriaMetrics 供 Grafana 查询。实验性能由未开启剖析的基准计时器测得，周期性采样的 GPU/节点遥测指标则提供辅助上下文。

![课程测量结果与 GPU 遥测数据流入 Grafana 的数据流向](docs/grafana.png)

图中箭头表示数据流向：VMAgent 主动发起抓取（scrape），Grafana 主动发起查询（query）。

作业的 `result.json` 会将发布状态与实验执行状态分开记录。监控缺失或发布失败不会使一次合法的基准测试失效。若写入已获确认但回读校验尚未完成，相关指标可能稍后才会出现在面板中。在提交作业的环境中设置 `COURSE_AUTO_PUBLISH=0` 可关闭自动发布。同一准备根目录下的所有课程共享同一个安装身份标识与发布排序状态。

如需进行独立的监控验收，维护人员可使用现成的 `verify_monitoring.py` 工具检查在线服务、实验结果抓取及工作节点遥测。同步操作负责配置发布通道；而实际成功的实验作业配合精确的指标回读，才能证明结果已在面板中可见。

**登录节点操作（为已登记的作业重试发布）：** 切换到对应课程目录，恢复该实验的运行时环境，并传入准确的原始作业 ID。

```bash
cd "$HOME/courses/gpu-fundamentals"
source tools/course_env.sh 01_cpu_gpu_crossover --lab
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab 01_cpu_gpu_crossover --job JOB_ID
```

重试发布严格保持运行顺序，不会用旧作业覆盖更新的成功结果。请妥善保留原始记录和私有发布流水（publication journal）。在发布初始化之前完成的旧作业无法被重放为新的最新结果。

如需有意选定一组基线（baseline）与候选（candidate）结果进行对比发布，请提供同一实验下的两份合法、原始、未开启剖析的测量 JSON 文件。首次发布的代次（generation）为 `0`，之后请传入经核查确认的当前选定代次：

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab 01_cpu_gpu_crossover \
  --baseline '<原始 baseline JSON 路径>' --candidate '<原始 candidate JSON 路径>' \
  --expected-generation '<核查后的当前代次>'
```

无效对比、正确性失败或来自未经验证运行时的结果都会被拒绝。正确性证据必须至少包含一项通过的检查且不能有任何失败项——仅凭数值诊断信息不足以证明正确。如果某次写入投递状态不确定，系统会自动暂停发布（作业本身仍会正常将结果保存在本地）。此时切勿删除状态文件或盲目反复重试。运维人员必须先停止所有未结束的发布进程，并通过监控负责人确认队列中的请求已排空或清除，随后再使用报错提示的 key 与代次恢复发布：

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py \
  --resume-publication KEY --expected-generation N --attest-quiescent
```

`--attest-quiescent` 标志用于记录运维人员对“发布通道已静默排空”的显式确认——单靠指标回读无法证明通道已经静默。恢复流程会重新校验本地保存的最新合法候选结果；若再次发生投递状态不确定的写入，发布将继续保持暂停。

### 采集与验收性能剖析

在认定性能剖析功能可用之前，必须在实际执行运行时中对两个工作节点完成验收。Nsight Systems（`nsys`）用于追踪应用层时间线活动，Nsight Compute（`ncu`）用于采集核函数级硬件计数器；仅检查工具版本号只能说明命令存在。`readiness.py` 会运行一个极小的金丝雀（canary）负载，分别执行 Systems 与 Compute 采集，校验预期的核函数、NVTX 区间及硬件计数器是否齐全，并输出 JSON 与报告路径。

```bash
cd "$HOME/courses/gpu-fundamentals"
source tools/course_env.sh 10_compatibility_stack --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload torch
```

请确认每个任务只能看到 1 张完整 GPU。如果八卡工作节点在单卡分配中向 `nvidia-smi` 暴露了其他 GPU 设备，请由集群负责人核查并验收设备隔离配置——单靠 `CUDA_VISIBLE_DEVICES` 环境变量不足以构成强隔离边界。对你打算进行性能剖析的每套运行时环境，都应重复此项验收检查。完成共享准备后，激活原生 CUDA Lab 01 的运行时并运行 CUDA 金丝雀测试（它会使用托管工具包编译一个极小核函数）：

```bash
cd "$HOME/courses/custom-cuda-kernels"
source tools/course_env.sh 01_vector_add --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload cuda
```

对于原生 vLLM，请激活已准备的推理服务运行时，使金丝雀测试使用该引擎对应的 PyTorch 与依赖库：

```bash
cd "$HOME/courses/llm-inference"
source tools/course_env.sh 30_engine_profile --lab
source /etc/profile.d/99-nsight.sh
srun --nodes=2 --ntasks=2 --ntasks-per-node=1 --gpus-per-task=1 \
  "$COURSE_PYTHON" tools/readiness.py --workload torch
```

以上检查仅能验证目标运行时可正常完成极小负载的剖析采集，并不代表完整大模型服务或所有核函数均已验证通过。请在切换运行时之前保存每对工作节点的检查结果路径，并在对应课程目录中成对发布。可选的容器化变体需要在所属实验中单独验证其运行时与采集能力——原生环境通过验收并不等同于容器环境也通过验收。

```bash
"$COURSE_PUBLISH_PYTHON" tools/publish_results.py --lab environment_readiness \
  --baseline "${WORKER_ONE_RESULT:?第一个工作节点的 JSON 路径}" \
  --candidate "${WORKER_TWO_RESULT:?第二个工作节点的 JSON 路径}" \
  --expected-generation "${COMPARISON_GENERATION:?首次为 0，之后为核查后的当前代次}"
```

打开 Grafana 中的 **Environment readiness** 仪表盘并确认其发布代次匹配。核对两个工作节点的金丝雀结果是否均包含预期的核函数、NVTX 区间及 Compute 计数器。独立的就绪检查报告会保留在打印出的私有路径下；自动投递至浏览器查看器仅适用于通过 `sbatch` 启动器运行的实验作业。请在每个需要的运行时中提交一次全新的性能剖析实验作业，以验收浏览器端报告查看链路。

关于剖析器选型、原生参数标志、NVTX 区间及报告解读方法，请参阅 [GPU 性能工具参考](gpu-performance-tools/index.html)。工具缺失、权限被拒、超时或原生报告缺失/为空均会导致当前剖析阶段失败并中止后续阶段。此时应保留失败作业的现场证据，通过对应的准备脚本或管理员渠道修复运行时或权限，再重新提交新作业。切勿仅凭“报告文件非空”就断言它已经准确捕获了实验中被测量的计算区间。

### 在实验中检查专用运行时

用单一准备命令完成 [Lab Preparation（实验准备）](#lab-preparation) 并核对完成摘要后，请进入对应实验指南，在分配到的实际硬件上验证专用运行时工作正常：

- [推理服务环境](llm-inference/README.md#推理服务运行时准备)：原生 vLLM/AIPerf 与版本锁定的模型；TensorRT-LLM 属于可选的容器化变体。
- [CUDA Lab 13](custom-cuda-kernels/reference/labs/13_h100_preflight.md)：托管原生工具包、已编译的 SM90/SM90a 二进制文件、CUTLASS 以及设备检查。
- [大语言模型训练 Lab 22](llm-training/reference/labs/22_transformer_engine_fp8.md)：隔离的 Transformer Engine 环境与 FP8 数值检查。
- [高级通信运行时准备](advanced-gpu-communication/README.md#运行时环境准备)：高速互联、集合通信以及厂商运行时的验收检查。

### 可选：使用智能体辅助运行实验

在工作站的 `courses/` 目录下，安装项目作用域的技能包（skill）：

```bash
npx --yes skills add ./skills/run-labs -a codex --yes
```

该可选命令依赖 Node.js/npm。第一个 `--yes` 用于跳过 npm 的确认提示，最后一个 `--yes` 用于跳过技能安装向导。请勿添加 `--global`；如使用 Claude Code，请将参数改为 `-a claude-code`。在完整验收通过的环境中，运行 `$run-labs run --course gpu-fundamentals` 即可自动执行两种预设负载并收集经校验的实验证据。[run-labs 技能文档](skills/run-labs/SKILL.md) 负责校验已准备的运行时，并定义异常恢复、断点续跑以及各实验专属执行配方；批量执行选择与恢复细节请以该工作流文档为准。

## Browsing Grafana and Nsight Profilers

### 从工作站建立连接

在首次搭建时，使用前文选定的配置文件与目标名称运行以下命令；之后在新终端中重新访问时，复用相同的配置参数即可。这两条命令会检查已安装的服务并打印连接指引：

```bash
nebius-cxcli grafana show --config "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET"
nebius-cxcli soperator profiling show "$CLUSTER_CONFIG" --target "$CLUSTER_TARGET"
```

1. 将打印出的每条 `kubectl port-forward` 命令分别复制到各自独立的工作站终端中并保持运行：Grafana 占一个终端，每个 Nsight 查看器各占一个终端。务必保留每个 Nsight 查看器命令中指定的显式集群参数、回环地址以及 HTTP 与 TURN 两条端口映射。
2. 在另一个终端中执行打印出的密码获取命令。Grafana 使用独立凭据；两个 Nsight 查看器共用同一份剖析访问密码。请妥善保管显示的密码，切勿外泄。
3. 在浏览器中打开 `cxcli` 打印的访问 URL，使用打印的 Grafana 用户名以及安装剖析工具时选定的 Nsight 用户名（默认为 `admin`）登录。

`show` 命令仅用于输出访问指引，本身不会启动端口转发，也不会直接明文打印密码。执行它们需要具备集群访问权限及对应凭据 Secret 的读取权限。如果某项服务不可用，请先排查报告的安装问题再继续。当端口转发进程退出时，重新运行 `show` 并再次启动打印出的命令即可——底层 Pod 终止后转发连接也会随之断开。详见 [kubectl port-forward 官方参考](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/)。

### 浏览 Grafana 仪表盘

在 Grafana 中打开 **Dashboards → course-<course-name>**，然后选择对应实验仪表盘或 **Environment readiness**。如果找不到相关仪表盘，请先[导入课程仪表盘](#导入课程仪表盘)。在顶部筛选栏中选择你的工作区（workspace）、课程安装实例（course installation）、负载规模（workload）及实验配置。

- **Latest results（最新结果）**：展示每个受支持配置下最新一次成功且干净的常规运行；多次独立试验会单独列出。
- **Diagnostics and run status（诊断与运行状态）**：展示各阶段执行结果及声明的诊断指标。
- **Selected comparison（选定对比）**：展示你显式指定的基线与候选对比组合；请同时核对两者的正确性检查槽位和发布代次。

查看面板数据时，请核对来源作业 ID 与完成时间戳，并将遥测时间窗精确调整至该实验的执行区间。GPU 工作节点与本地 GPU 索引需配对选择。配置后缀分别表示节点数（`n`）、任务数（`t`）、每任务 GPU 数（`g`）、每任务 CPU 数（`c`）以及（适用时的）每节点工作进程数（`w`）。请牢记：采样遥测仅提供运行上下文，真正决定性能结论的是未开启剖析的实测数据。

### 浏览 Nsight Compute 与 Nsight Systems

**登录节点操作：** 提交对应实验的性能剖析命令。每个成功的剖析阶段都会自动将完整的原生报告投递至已安装的查看器目录，并在作业日志中打印 `Nsight report: /mnt/reports/...`。整个流程无需手动复制文件或额外导出环境变量。实验运行器会自动从 `cxcli` 的安装元数据中发现配置好的目标目录——`/data/nsight-reports` 仅是默认的生成端根目录。

性能剖析阶段会自动激活已安装的托管剖析器环境（在非登录态批处理 Shell 中同样生效）。学习者无需手动 `source` 配置文件或修改 `PATH`，已准备好的 Python 与原生工具链也会保持生效。

完整阶段通过校验后，报告副本才会对既有查看器用户开放可读权限。私有原始报告、测量数据与日志仍保留在对应作业的精确目录下，嵌套的工作节点与 rank 路径结构也完整保留。

作业的 `result.json` 会将 `viewer_delivery`（查看器投递状态）与采集状态及 Grafana `publication` 分开记录。投递失败会导致作业标记为失败，但已成功生成的原始采集报告仍会保留。如果 Systems 投递成功而之后的 Compute 阶段失败，已投递的 Systems 报告依然可用。一旦出现 `unconfirmed`（未确认）投递状态，运行器会中止后续采集并要求运维人员介入排查；切勿仅凭“采集成功”就假定报告已可在浏览器中打开。

若查看器前置检查（preflight）失败，运维人员必须重新运行现有的 `profiling install` 命令并解决其报告的存储或权限问题，然后再提交新的性能剖析作业。新建的安装根目录采用粘滞位（sticky）共享权限；既有的不安全目录则需要运维人员执行定向迁移。课程作业本身绝不会改动这些目录权限。常规未开启剖析的作业不依赖查看器安装。

使用前文获取的安装用户名和共享密码，分别登录打印出的两个 Nsight 浏览器 URL。在 Nsight Compute 中，打开 `/mnt/reports` 下日志打印的 `.ncu-rep` 文件路径，检查实验指定的目标核函数和硬件计数器。在 Nsight Systems 中，打开打印的 `.nsys-rep` 文件，展开进程树、CUDA 流（stream）和 NVTX 行，并将时间轴缩放至实际被测量的执行区间。请严格遵循对应实验的检视步骤——仅看到初始化阶段的活动记录，不足以证明报告已经捕获了目标实验负载。

© 2026 Nebius B.V. 基于 [Apache License 2.0](../LICENSE) 免费提供用于学习与教育。
