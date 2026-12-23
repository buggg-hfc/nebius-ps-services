# Soperator：运行在 Kubernetes 上的 Nebius Slurm 集群

Slurm 负责调度集群作业；Soperator 负责在 Kubernetes 上维护 Slurm。通过这六节课程，你将学会如何申请资源、选择批处理或交互式执行，并从提交作业开始，一路追踪到查看日志与作业完成。

你需要具备基本的 Linux Shell 知识，并对 CPU 和 GPU 有基本了解；Slurm 和 Kubernetes 将从第一性原理出发进行介绍。你可以按顺序阅读，也可以用每课的学习目标来检查自己的掌握程度。本课程为你后续学习 GPU 课程中的 Slurm 实验做好准备。

文中的示例与练习题均不需要集群访问权限或环境搭建。若以后需要实际运行示例，请使用已获授权集群的登录节点（login node），并遵守该集群的分区（partition）、账户（account）和资源限制。

## 1. Slurm 将资源请求转化为运行中的工作

### Objective

解释 Slurm 调度的对象是什么，并区分作业从提交到执行路径中的登录节点（login）、控制节点（controller）和工作节点（worker）各自的角色。

### How it works

Slurm 是由 SchedMD 开发并维护的开源工作负载管理器。它为应用程序分配集群资源、启动并监督它们的运行，并在资源繁忙时对请求进行排队。**作业（job）**是指在一定的资源分配和时间限制下执行某项工作的请求。排队机制让多个用户可以共享同一个集群，而无需手动挑选空闲机器。

三种角色承担着不同的职责：

| 角色 | 职责 |
| --- | --- |
| 登录节点（Login node） | 提供用于准备文件、提交请求和查看结果的 Shell 环境。不应在此运行长时间训练任务。 |
| 控制节点（Controller） | 运行 `slurmctld` 服务，负责追踪资源与作业状态并做出调度决策。它不执行训练工作负载本身。 |
| 工作节点 / 计算节点（Worker / Compute node） | 运行 `slurmd` 守护进程，接收分配下来的工作。其拉起的 `slurmstepd` 进程负责监督作业步（job step）及其输入/输出。应用程序的 CPU 和 GPU 计算都在这里执行。 |

**分区（partition）**是一组带有特定调度规则（如最大运行时长或允许访问的用户）的工作节点集合，并拥有独立名称。不同分区之间可以存在节点重叠。**分配（allocation）**是指授予某个特定作业的资源；分区本身并不是为你个人独占的预留资源。

举个例子：假设集群中有两个工作节点，每个节点提供 1 张 GPU。一个“单节点 1 张 GPU”的请求可以调度到任意一个符合条件的工作节点上；但一个“单节点 2 张 GPU”的请求则无法满足——即便整个集群加起来一共有 2 张 GPU 也不行。放置要求（placement requirement）与总资源数量同等重要。

你的客户端命令与 Slurm 通信，控制节点选择符合条件的资源，随后工作节点执行被分配的进程。控制节点只负责协调调度，所有应用数据和日志字节并不会经由控制节点中转。

### Practice

某个已提交的作业正处于等待状态，而提交该作业的用户仍然可以在登录节点上敲命令。是哪个组件决定该作业何时开始运行？它的应用程序最终又会在哪里运行？

答案：`slurmctld` 决定何时可以授予资源分配。应用程序将运行在被分配的工作节点（workers）上，而不是运行在登录 Shell 或控制节点进程中。

### Mental model

登录节点是你的工作台，控制节点负责分配资源，工作节点执行应用程序。资源请求必须满足具体节点上的有效放置约束，而不能只看全集群的资源总和。

## 2. Soperator 在 Kubernetes 内部维护 Slurm

### Objective

解释 Soperator 的服务角色与工作节点集（NodeSet）如何与 Kubernetes 资源对应，并避免将 Kubernetes 的 Pod 调度与 Slurm 的作业调度混为一谈。

### How it works

Soperator 是 Nebius 开源的、面向 Slurm 的 Kubernetes Operator。**Operator（操作器）**是一种控制器，它持续对比声明式配置与实际运行中的资源，并自动调谐（reconcile）两者之间的差异。Kubernetes 负责将容器放置到已制备的机器上并管理其生命周期；Nebius 基础设施则提供底层的计算资源。

Kubernetes **节点（node）**是运行容器的宿主机。**Pod** 将需要一起运行在同一节点上的容器组织在一起。在 Soperator 中，一个 Slurm 工作节点由一个 worker Pod 来表示，它并不等同于底层的 Kubernetes 节点。一个 Slurm 作业通常直接运行在已有的 worker Pod 环境中，而不会为每次提交的作业单独新建一个 Kubernetes Pod。

下文的组件名称遵循本课程环境所用的 Soperator 4.1.8 版本。**自定义资源（custom resource）**用特定产品的对象类型扩展 Kubernetes API。`SlurmCluster` 声明了一个 Slurm 集群；它的 `spec.slurmNodes` 配置（在源码中由 `SlurmNodes` 类型表示）描述了各类服务角色：

| SlurmNodes 角色 | 提供的功能 |
| --- | --- |
| `controller` | `slurmctld` 服务及其调度配置和状态。 |
| `login` | 面向用户的安全外壳（SSH）访问入口和 Slurm 客户端工具。 |
| `accounting` | 启用后，`slurmdbd` 将作业和资源历史记录写入数据库。该数据库可以是外部数据库，也可以通过 MariaDB 集成进行托管。 |
| `rest` | 启用后，`slurmrestd` 通过 HTTP 暴露 Slurm 的 REST API 供软件客户端调用。常规 Shell 命令不需要此接口。 |
| `exporter` | 启用后，暴露 Slurm 指标以供监控系统采集。它独立于调度器和记账数据库。 |

另一个独立的 **NodeSet** 自定义资源用于描述一组 worker Pod，包括它们的数量、放置策略和容器资源配额。Soperator 通过 Kubernetes StatefulSet 来管理这些工作节点，从而为每个 Pod 维持稳定的身份标识。每个 worker 运行 `slurmd`，并将其配置好的容量注册给 Slurm。NodeSet 用于按基础设施分组 worker；Slurm 分区（partition）用于按调度策略分组 worker——即便两者的节点成员完全一致，它们的职责也截然不同。

宿主机的物理容量、worker 容器的资源预算以及某个作业的 Slurm 分配量是三个互不相同的量级。Kubernetes 需要为系统服务和其他容器留出空间，因此 worker 的容器预算通常会预留出一部分 CPU 和主机内存。容器的 CPU limit 可能会对作业产生节流（throttle），而内存 limit 可能导致容器因内存不足（OOM）被终止。管理员在排查资源不匹配问题时，必须同时检查 Slurm 对外通告的容量以及 worker 容器实际生效的限制。

各类配套组件让这套环境真正可用。共享存储提供了 **jail**——一个同时挂载到登录节点、控制节点和工作节点 Pod 中的公共 Linux 文件系统。用户在登录会话和运行在工作节点上的作业中看到的都是这套环境；控制节点也会从中访问共享的用户信息和 Slurm 配置。jail 有助于保持程序和依赖库在全集群一致；而诸如 `/tmp` 以及设备/进程挂载点等特殊路径仍保持节点本地化。一个 `populate-jail` 任务负责初始化该文件系统。持久化存储同时保存依赖配置的状态信息。**MUNGE** 负责在受信任的 Slurm 组件之间对消息进行身份验证；它不能替代 SSH 访问控制或用户的调度权限。

健康检查（health check）有助于发现异常工作节点；异常节点可能会被标记为 drained（排空），从而让新作业避开它们。可选的 Slurm exporter 和 NVIDIA 数据中心 GPU 管理器（DCGM）遥测提供的是不同维度的视角：前者反映调度器状态，后者反映 GPU 硬件指标。Pod 自动恢复本身并不能恢复训练进程丢失的状态；应用程序仍然需要检查点（checkpoint）和恰当的重启策略。

因此，这里存在两层调度决策：首先由 Kubernetes 将 worker Pod 放置到宿主机上，然后由 Slurm 在符合条件的 worker 内部为应用程序分配资源。仅仅看到 Pod 处于 Running 状态，并不能证明它对应的 Slurm worker 可供新作业调度。

### Practice

某个 worker Pod 正在运行，但 Slurm 将对应的工作节点标记为 drained。用户是否应该期待新的 GPU 作业能被调度到该节点启动？

答案：不应该。Kubernetes 的可用性与 Slurm 的可调度资格是两种不同的状态。Slurm 会将处于 drained 状态的工作节点排除在新分配之外；必须由运维人员或管理员排查导致排空的原因。

### Mental model

Soperator 在 Kubernetes 之上维护 Slurm 环境：SlurmNodes 配置集群服务，NodeSet 定义工作节点，而 Slurm 负责在最终符合条件的可用资源上调度作业。

## 3. 先描述工作负载，再申请资源

### Objective

区分作业（job）、作业步（step）和任务（task），并能准确计算一个小型 GPU 作业所申请的资源，不将主机内存（host memory）与 GPU 显存（GPU memory）混淆。

### How it works

**作业步（job step）**是在一个作业分配内部启动的一次执行，通常通过 `srun` 触发。**任务（task）**是 Slurm 为该作业步启动的一个进程。单个任务内部可以再创建线程或子进程，但这不会自动增大它获得的资源分配量。例如，一个作业可以先运行一个数据准备步，再运行一个训练步，全程复用同一份已分配的资源。

在选择参数标志之前，先把进程布局写清楚：

| 选项 | 含义 |
| --- | --- |
| `--nodes=2` | 申请 2 个节点。 |
| `--ntasks=2` | 总共申请 2 个 Slurm 任务。 |
| `--ntasks-per-node=1` | 在每个选定节点上申请 1 个任务。同时指定两个任务选项时，总数必须保持一致。 |
| `--cpus-per-task=4` | 为每个任务申请 4 个已配置的 Slurm CPU 资源。 |
| `--gpus-per-node=1` | 在每个节点上申请 1 张 GPU。 |
| `--mem=16G` | 每个节点申请 16 GiB 的主机内存，而不是 GPU 显存。 |
| `--time=00:10:00` | 将作业时间上限设为 10 分钟。 |
| `--partition=NAME` | 选择一个有权限使用的分区。 |
| `--account=NAME` | 将作业计费归属到已授权的 Slurm 账户。 |

在“2 节点、每节点 1 任务、每任务 4 CPU、每节点 1 GPU”的配置下，这次请求总共预留了 2 个任务、8 个 CPU 和 2 张 GPU。配合 `--mem=16G`，每个节点都必须提供所请求的 16 GiB 主机内存。这些数值仅用于说明，并非普适的 CPU 与 GPU 配比建议。根据站点配置的不同，一个 Slurm CPU 可能代表一个物理核，也可能代表一个硬件线程。

当作业需要更多可用的工作节点资源时，应调大 `--cpus-per-task` 或 `--mem`。这些参数申请的是更大的 Slurm 分配额，并不会扩大 worker 容器的 Kubernetes 资源上限或底层物理机容量。如果 worker 预算本身配得太小，必须先由管理员修正该配置，大型作业才能使用宿主机剩余的容量。

不同 GPU 申请选项的作用域各不相同：`--gpus-per-task=1` 将 GPU 数量与任务绑定；`--gpus-per-node=1` 将其与节点绑定；较旧的通用资源写法 `--gres=gpu:1` 同样按节点申请 GPU。请采用集群站点支持的写法，不要把等价的参数叠加混用。Slurm 的 `--gpus*` 系列选项需要站点启用相应的资源选择配置。GPU 的可见性与绑定取决于分配到的资源以及站点的隔离设置；切勿手动改写 `CUDA_VISIBLE_DEVICES` 企图访问未分配给你的 GPU。

管理员会为你授予登录身份以及 Slurm 账户和分区的访问权限。Linux 用户组（group）控制文件系统权限，Slurm 账户（account）控制调度与记账关联——两者不可互换。请将代码、输入数据和所需软件环境存放在工作节点可访问的位置。Slurm 只会传递批处理脚本本身，而不会自动搬运脚本里引用的所有文件。Soperator 的共享 jail 有助于保证跨节点访问一致，但登录节点本地的临时文件依然不适合存放工作节点所需的输入数据。

### Practice

一个单节点作业申请了 2 个任务、每个任务 3 个 CPU 以及每个任务 1 张 GPU。它一共需要多少个 CPU 和多少张 GPU？调大 `--mem` 会增大 GPU 显存吗？

答案：该节点上共需要 6 个 Slurm CPU 和 2 张 GPU。调大 `--mem` 申请的是更多主机内存（RAM），无法扩大 GPU 的物理显存。

### Mental model

先明确进程布局，再为其预留 CPU、GPU、主机内存和运行时长。资源数量与节点放置要求必须吻合，并且仅仅多申请资源并不会让应用程序自动实现并行化。

## 4. 选择批处理或交互式执行

### Objective

在 `sbatch`、`salloc` 和 `srun` 之间做出正确选择，并能说明命令在哪里执行以及输出被写入何处。

### How it works

`sbatch` 用于提交一个脚本，一旦 Slurm 受理便立刻返回一个作业 ID。受理并不等于完成，作业可能会在队列中等待。随后 Slurm 会在某个被分配的工作节点上运行一份该批处理脚本的副本，而脚本内部的 `srun` 会创建一个作业步并启动其对应的任务。

看下面这个保存为 `job.sbatch`、放在共享项目目录中的小型示例。它申请 1 张 GPU 并打印设备信息（并非性能测试）。示例中假设集群已配置默认授权的分区和账户；如果你所在站点没有合适的默认值，请补充其提供的 `--partition` 和 `--account` 参数。

```bash
#!/bin/bash
#SBATCH --job-name=device-check
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --gpus-per-node=1
#SBATCH --mem=4G
#SBATCH --time=00:05:00
#SBATCH --output=%x-%j.out
#SBATCH --error=%x-%j.err
set -euo pipefail
srun bash -euc 'hostname; nvidia-smi --query-gpu=name,memory.total --format=csv'
```

将该脚本以 `job.sbatch` 保存到一个已存在、私有且工作节点可访问的工作目录中。Slurm 会在作业主体启动之前就在该目录创建日志文件：

```bash
sbatch job.sbatch
```

其中 `%x` 会展开为作业名，`%j` 会展开为作业 ID。假设分配到的示例作业 ID 为 `12345`，标准输出文件就是 `device-check-12345.out`，标准错误文件就是 `device-check-12345.err`。批处理作业的工作目录默认是提交命令时所在的目录；也可以使用 `--chdir` 指定另一个工作节点可访问的目录。如果不显式指定输出路径，Slurm 通常会在工作目录写出 `slurm-JOBID.out`——这就是为什么从家目录提交作业后经常留下一堆散落日志文件的原因。`#SBATCH` 行是 Slurm 指令：Shell 变量（如 `$HOME`）不会在这些指令行中被展开。请务必把所有 `#SBATCH` 指令写在可执行 Shell 语句之前。

对于交互式会话，**资源分配（allocation）**和**实际执行（execution）**是两个分离的步骤。`salloc` 等待资源就绪，并为该分配启动一条命令或一个 Shell。它的默认 Shell 通常仍然停留在提交命令的宿主机（登录节点）上——拿到 GPU 预留并不会自动把这个 Shell 迁移到工作节点。你必须使用 `srun` 来拉起工作节点侧的 Shell：

```bash
salloc --nodes=1 --ntasks=1 --cpus-per-task=2 \
  --gpus-per-node=1 --mem=4G --time=00:10:00
srun --ntasks=1 --pty bash
hostname
nvidia-smi
exit  # 退出工作节点 Shell。
exit  # 退出 salloc Shell 并释放资源分配。
```

请按顺序交互执行以上命令，等待分配就绪后再启动作业步。`--pty` 为工作节点 Shell 提供一个伪终端。单独运行一条 `srun` 命令也可以在一次操作中同时请求分配并执行命令（资源忙时会等待）；如果已经处在现有的分配环境中，`srun` 则通常直接在该分配内启动一个作业步。交互式输出直接返回到终端，批处理输出则写入配置好的日志文件。直接断开 SSH 连接不能替代显式退出并释放交互式资源分配。

### Practice

一位用户成功运行了 `salloc`，随后在返回的登录节点提示符下直接输入了 `python train.py`。这样做有什么问题？怎样才能改变程序的执行位置？

答案：直接输入的普通命令仍会在登录节点的 Shell 上运行。应使用 `srun python train.py` 将应用程序作为工作节点侧的作业步启动（前提是程序和运行环境在工作节点上可用）。仅仅拿到 `salloc` 分配并不会把普通命令自动挪到工作节点去执行。

### Mental model

`sbatch` 负责调度批处理脚本，`salloc` 负责为交互式会话预留资源，`srun` 负责真正拉起任务。提交前先确保日志目录存在，并且始终区分“请求已被受理”与“工作已经完成”。

## 5. 分开统计 Slurm 任务数与 PyTorch 工作进程数

### Objective

读懂一个双节点 PyTorch 分布式启动脚本，并准确计算出它创建了多少个 Slurm 启动器任务（launcher task）和多少个 GPU 训练进程。

### How it works

分布式应用程序需要协同多个进程。**rank** 标识该进程在应用进程组中的编号；**world size** 是整个进程组的进程总数。Slurm 和应用程序自带的启动器可能会分别创建不同层级的进程，因此它们的数量不一定相等。

PyTorch 的 `torchrun` 负责拉起训练工作进程，并为它们注入分布式环境变量。一种常见的布局是：每个节点只启动 1 个 Slurm 任务，每个任务运行 1 个 `torchrun` 启动器，由它为本机每张 GPU 拉起 1 个子工作进程。

对于“2 个节点、每节点分配 8 张 GPU”的场景，这种布局对应 2 个 Slurm 任务和 16 个训练进程（2 个启动器乘以每节点 8 个子进程）。该场景需要 GPU 课程中描述的“2 × 8 GPU”高级环境，而不是“2 × 1 GPU”的基础集群。本示例旨在说明启动机制，不涉及网络性能调优或完整训练程序。

请将以下代码视为一个批处理脚本的主体，其 `#SBATCH` 指令请求了 `--nodes=2`、`--ntasks=2`、`--ntasks-per-node=1` 和 `--gpus-per-node=8`，以及相匹配的每启动器 CPU、主机内存和时长。应用程序 `train.py` 本身必须已实现分布式训练并正确绑定本地 GPU（本文字课程不提供该程序）。

```bash
mapfile -t hosts < <(scontrol show hostnames "$SLURM_JOB_NODELIST")
export MASTER_ADDR="${hosts[0]}"
export MASTER_PORT=29500  # 选择一个可用且站点允许的端口。
srun --ntasks=2 --ntasks-per-node=1 bash -euc '
  torchrun --nnodes=2 --nproc-per-node=8 \
    --node-rank="$SLURM_PROCID" \
    --master-addr="$MASTER_ADDR" --master-port="$MASTER_PORT" \
    train.py
'
```

两个启动器都连接到同一个首个分配节点地址和端口，以建立分布式进程组。该地址必须在工作节点之间互相可达，端口不能与其他作业冲突，且它不是供公网访问的监听端口。外层的单引号让每个被拉起的远端 Shell 各自展开属于自己的 `SLURM_PROCID`，从而分别获得节点编号 0 和 1。`scontrol show hostnames` 负责将 Slurm 压缩格式的节点列表展开为逐行的独立主机名。

| 环境变量 | 在该布局中的含义 |
| --- | --- |
| `SLURM_JOB_ID` | 当前资源分配的作业 ID。 |
| `SLURM_JOB_NODELIST` | 被分配的 Slurm 节点名称列表。 |
| `SLURM_NTASKS` | Slurm 启动器任务总数（此处为 2，而不是 16 个训练 rank）。 |
| `SLURM_PROCID` | 每个 Slurm 任务的全局索引，此处被用作启动器的 `--node-rank`。 |
| `RANK`、`LOCAL_RANK`、`WORLD_SIZE` | 由 `torchrun` 为每个子进程注入：分别为全局进程编号、本机 GPU/进程编号以及 16 进程组的总规模。 |

当应用程序支持直接由 Slurm 初始化时，也可以采用“每张 GPU 对应 1 个 Slurm 任务”的直启布局。但千万不要把 16 个 Slurm 任务与每个任务 8 个 `torchrun` 子进程混在一起用：那样会拉起 128 个训练进程，把原本预期的 16 张 GPU 严重超额订阅（oversubscribe）。`torchrun` 不会自动把所有 Slurm 环境变量翻译成正确的分布式配置。

### Practice

一个新集群有 4 个节点，每个节点有 4 张 GPU。如果采用“每节点 1 个启动器、每张 GPU 1 个子进程”的布局，Slurm 任务数和训练的 world size 分别是多少？

答案：4 个 Slurm 任务和 16 个训练进程（world size 为 16）。你需要申请 4 节点分配、在每个节点上启动 1 个任务，并给每个启动器配置 4 个子进程。尽管训练总进程数依然是 16，但节点放置方式和跨节点通信模式都发生了变化。

### Mental model

务必分开计数启动器进程和训练工作进程。Slurm 负责提供资源分配与启动器落点，`torchrun` 负责为应用程序拉起并编排子工作进程的 rank。

## 6. 从排队到完成全程追踪作业

### Objective

针对排队中（pending）、运行中（running）和已结束（completed）的作业选用正确的查询命令，并在判断任务成败前，将调度器记录与应用程序自身输出结合起来核验。

### How it works

先明确你要回答的问题。`sinfo` 描述分区和节点状态；`squeue` 描述当前队列中的作业。查询时请加上用户过滤和精简输出格式，不要反复拉取全集群的完整状态。

```bash
sinfo -o '%P %a %l %D %t %G'
squeue --me -o '%.18i %.12j %.10T %.10M %.6D %R'
```

`sinfo` 的各列依次显示：分区名、可用性、时间上限、节点数、节点状态以及通用资源（如 GPU）。分区名旁带星号（`*`）表示默认分区。`squeue` 示例中的各列依次为：作业 ID、作业名、状态、已运行时长、节点数以及等待原因（或已分配节点列表）。注意，这些都是调度器事实，而不是 GPU 利用率监控数据。

处于排队中（pending）的作业尚未开始运行：原因列显示 `Resources` 表示申请的资源当前不可用；`Priority` 表示前方有更高优先级的作业；`Dependency` 表示另一个前置依赖条件尚未满足。在急着修改资源请求数量之前，请先核对申请参数和等待原因。遇到 drained 或 down 状态的工作节点时，属于管理员排查范畴，学习者不应尝试强行将其恢复上线。

将下方命令中的 `job_id` 替换为你提交作业时返回的真实 ID（`12345` 为示例编号）。`scontrol show job` 可以展示详细信息，包括申请的资源、工作目录、输出日志路径、当前状态和原因：

```bash
job_id=12345
scontrol show job "$job_id"
squeue --steps --jobs="$job_id"
```

对于正在运行的作业步，如果站点启用了相应的记账插件，可以用 `sstat` 查看采样到的进程内存和 CPU 统计信息。加上 `--allsteps` 可以包含该作业的所有运行中作业步，避免默认只静默选取其中一个：

```bash
sstat --jobs="$job_id" --allsteps \
  --format=JobID,AveCPU,MaxRSS
```

**RSS**（Resident Set Size，常驻内存集大小）衡量的是进程占用的主机内存。`MaxRSS` 既不是 GPU 总显存，也不是所有 rank 的内存总和。数值缺失可能意味着站点未开启采集、作业步已经结束，或者短任务被采样周期漏掉了——它并不代表零资源消耗。请沿着 `scontrol` 报告的输出路径查看日志；以上文的批处理示例为例，一旦日志文件生成即可查看：

```bash
tail -n 40 "device-check-${job_id}.out"
tail -n 40 "device-check-${job_id}.err"
```

作业离开 `squeue` 后，如果集群启用了持久化记账，可以使用 `sacct` 查询历史记录。它会同时列出作业分配记录以及其中的各个作业步（包括批处理脚本本身和带编号的 `srun` 步）：

```bash
sacct --jobs="$job_id" \
  --format=JobID,JobName,State,ExitCode,Elapsed,AllocCPUS,MaxRSS
```

`COMPLETED` 表示 Slurm 观测到正常退出；而 `FAILED`、`TIMEOUT`、`OUT_OF_MEMORY` 和 `CANCELLED` 则各自对应不同的异常原因。`ExitCode` 由冒号分隔的退出码和终止信号组成，`0:0` 表示两者均未报错。务必同时检查每个作业步的记录和批处理主行：如果脚本忽略了某条失败命令的返回码，批处理主行依然可能显示 `COMPLETED`。即便退出码完全干净，也不能证明模型训练正确、产出有效或性能达标——必须独立核查应用程序自身的完成标志与正确性证据。如果集群未启用记账，请务必妥善保留日志和应用产出文件；记账历史为空绝不代表成功。

如需停止自己的某个作业，先用 `scontrol` 核对确认其 ID 与身份，再精确取消该作业：

```bash
scancel "$job_id"
```

取消作业会直接终止运行中的工作，它不是诊断读取操作；当你只想停掉单个作业时，避免误用按用户全量取消。同样，向一个正忙的资源分配里再发一条 `srun` 会消耗资源且可能阻塞排队，它不是被动监控手段。请优先使用队列查询、记账查询和日志文件，并避免编写高频死循环轮询脚本给控制节点带来不必要负载。

### Practice

一个作业从 `squeue` 中消失了。它的批处理主行显示 `COMPLETED`，但其中一个 `srun` 步显示 `FAILED`，并且预期结果文件缺失。这项工作算成功了吗？请指出接下来最应该检查的两件事。

答案：尚未证实成功。接下来应先检查该失败作业步的退出码以及对应的应用程序错误日志；随后修正批处理脚本的错误传播机制再重新提交。控制器的完成记录永远不能替代应用程序自身的正确性证据。

### Mental model

用 `sinfo` 看集群容量，用 `squeue` 和 `scontrol` 看当前状态，用 `sstat` 看可用的实时步统计，用 `sacct` 加日志回溯历史。永远把证据精确对应到具体的作业 ID，并独立验证应用程序本身的正确性。
