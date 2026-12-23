# 官方参考资料

## Slurm 概念与执行

1. [SchedMD: Slurm 概览（Overview）](https://slurm.schedmd.com/overview.html)
2. [SchedMD: 快速入门用户指南（Quick start user guide）](https://slurm.schedmd.com/quickstart.html)
3. [SchedMD: sbatch 手册](https://slurm.schedmd.com/sbatch.html)
4. [SchedMD: salloc 手册](https://slurm.schedmd.com/salloc.html)
5. [SchedMD: srun 手册](https://slurm.schedmd.com/srun.html)
6. [SchedMD: CPU 管理（CPU management）](https://slurm.schedmd.com/cpu_management.html)
7. [SchedMD: GPU 与通用资源调度（GRES）](https://slurm.schedmd.com/gres.html)
8. [SchedMD: slurmstepd 手册](https://slurm.schedmd.com/slurmstepd.html)

## Slurm 状态查询与生命周期

1. [SchedMD: sinfo 手册](https://slurm.schedmd.com/sinfo.html)
2. [SchedMD: squeue 手册](https://slurm.schedmd.com/squeue.html)
3. [SchedMD: scontrol 手册](https://slurm.schedmd.com/scontrol.html)
4. [SchedMD: sstat 手册](https://slurm.schedmd.com/sstat.html)
5. [SchedMD: sacct 手册](https://slurm.schedmd.com/sacct.html)
6. [SchedMD: scancel 手册](https://slurm.schedmd.com/scancel.html)
7. [SchedMD: 作业状态码（Job state codes）](https://slurm.schedmd.com/job_state_codes.html)
8. [SchedMD: 作业等待原因码（Job reason codes）](https://slurm.schedmd.com/job_reason_codes.html)
9. [SchedMD: 作业退出码（Job exit codes）](https://slurm.schedmd.com/job_exit_code.html)
10. [SchedMD: 作业数组（Job arrays）](https://slurm.schedmd.com/job_array.html)

## Soperator 与分布式启动

1. [Kubernetes: 容器资源请求、限制与节点可分配容量](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
2. [Nebius Solutions Library: Soperator 系统资源预留策略](https://github.com/nebius/nebius-solutions-library/blob/400d53abbcc7daa5553216aab1f0973ac40cb406/soperator/modules/available_resources/reserve.tf)
3. [Nebius: Soperator 官方代码仓库](https://github.com/nebius/soperator)
4. [Nebius: Soperator 4.1.8 架构文档](https://github.com/nebius/soperator/blob/4.1.8/docs/architecture.md)
5. [Nebius: SlurmCluster 与 SlurmNodes 类型定义（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/api/v1/slurmcluster_types.go)
6. [Nebius: Worker NodeSet 类型定义（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/api/v1alpha1/nodeset_types.go)
7. [Nebius: Slurm 服务 Helm Chart 配置（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/helm/slurm-cluster/values.yaml)
8. [Nebius: Worker NodeSet Helm Chart 配置（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/helm/nodesets/values.yaml)
9. [Nebius: Controller jail 挂载实现（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/internal/render/controller/container.go)
10. [Nebius: Controller 共享用户与 Slurm 配置入口脚本（4.1.8）](https://github.com/nebius/soperator/blob/4.1.8/images/controller/slurmctld_entrypoint.sh)
11. [PyTorch: torchrun 文档与源码实现](https://github.com/pytorch/pytorch/blob/main/torch/distributed/run.py)
