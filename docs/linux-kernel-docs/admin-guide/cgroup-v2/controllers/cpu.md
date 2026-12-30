---
title: "Control Group v2: Controllers: CPU"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#cpu"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: CPU

The "cpu" controllers regulates distribution of CPU cycles. This controller implements weight and absolute bandwidth limit models for normal scheduling policy and absolute bandwidth allocation model for realtime scheduling policy.

In all the above models, cycles distribution is defined only on a temporal base and it does not account for the frequency at which tasks are executed. The (optional) utilization clamping support allows to hint the schedutil cpufreq governor about the minimum desired frequency which should always be provided by a CPU, as well as the maximum desired frequency, which should not be exceeded by a CPU.

WARNING: cgroup2 cpu controller doesn't yet support the (bandwidth) control of realtime processes. For a kernel built with the CONFIG_RT_GROUP_SCHED option enabled for group scheduling of realtime processes, the cpu controller can only be enabled when all RT processes are in the root cgroup. Be aware that system management software may already have placed RT processes into non-root cgroups during the system boot process, and these processes may need to be moved to the root cgroup before the cpu controller can be enabled with a CONFIG_RT_GROUP_SCHED enabled kernel.

With CONFIG_RT_GROUP_SCHED disabled, this limitation does not apply and some of the interface files either affect realtime processes or account for them. See the following section for details. Only the cpu controller is affected by CONFIG_RT_GROUP_SCHED. Other controllers can be used for the resource control of realtime processes irrespective of CONFIG_RT_GROUP_SCHED.

## CPU Interface Files

The interaction of a process with the cpu controller depends on its scheduling policy and the underlying scheduler. From the point of view of the cpu controller, processes can be categorized as follows:

- Processes under the fair-class scheduler
- Processes under a BPF scheduler with the `cgroup_set_weight` callback
- Everything else: `SCHED_{FIFO,RR,DEADLINE}` and processes under a BPF scheduler without the `cgroup_set_weight` callback

For details on when a process is under the fair-class scheduler or a BPF scheduler, check out Documentation/scheduler/sched-ext.rst.

For each of the following interface files, the above categories will be referred to. All time durations are in microseconds.

> - **cpu.stat**
>
>   A read-only flat-keyed file. This file exists whether the controller is enabled or not.
>
>   It always reports the following three stats, which account for all the processes in the cgroup:
>
>   - usage_usec
>   - user_usec
>   - system_usec
>
>   and the following five when the controller is enabled, which account for only the processes under the fair-class scheduler:
>
>   - nr_periods
>   - nr_throttled
>   - throttled_usec
>   - nr_bursts
>   - burst_usec
>
> - **cpu.weight**
>
>   A read-write single value file which exists on non-root cgroups. The default is "100".
>
>   For non idle groups (cpu.idle = 0), the weight is in the range [1, 10000].
>
>   If the cgroup has been configured to be SCHED_IDLE (cpu.idle = 1), then the weight will show as a 0.
>
>   This file affects only processes under the fair-class scheduler and a BPF scheduler with the `cgroup_set_weight` callback depending on what the callback actually does.
>
> - **cpu.weight.nice**
>
>   A read-write single value file which exists on non-root cgroups. The default is "0".
>
>   The nice value is in the range [-20, 19].
>
>   This interface file is an alternative interface for "cpu.weight" and allows reading and setting weight using the same values used by nice(2). Because the range is smaller and granularity is coarser for the nice values, the read value is the closest approximation of the current weight.
>
>   This file affects only processes under the fair-class scheduler and a BPF scheduler with the `cgroup_set_weight` callback depending on what the callback actually does.
>
> - **cpu.max**
>
>   A read-write two value file which exists on non-root cgroups. The default is "max 100000".
>
>   The maximum bandwidth limit. It's in the following format:
>
>   ```
>   $MAX $PERIOD
>   ```
>
>   which indicates that the group may consume up to \$MAX in each \$PERIOD duration. "max" for \$MAX indicates no limit. If only one number is written, $MAX is updated.
>
>   This file affects only processes under the fair-class scheduler.
>
> - **cpu.max.burst**
>
>   A read-write single value file which exists on non-root cgroups. The default is "0".
>
>   The burst in the range [0, $MAX].
>
>   This file affects only processes under the fair-class scheduler.
>
> - **cpu.pressure**
>
>   A read-write nested-keyed file.
>
>   Shows pressure stall information for CPU. See Documentation/accounting/psi.rst for details.
>
>   This file accounts for all the processes in the cgroup.
>
> - **cpu.uclamp.min**
>
>   A read-write single value file which exists on non-root cgroups. The default is "0", i.e. no utilization boosting.
>
>   The requested minimum utilization (protection) as a percentage rational number, e.g. 12.34 for 12.34%.
>
>   This interface allows reading and setting minimum utilization clamp values similar to the sched_setattr(2). This minimum utilization value is used to clamp the task specific minimum utilization clamp, including those of realtime processes.
>
>   The requested minimum utilization (protection) is always capped by the current value for the maximum utilization (limit), i.e. cpu.uclamp.max.
>
>   This file affects all the processes in the cgroup.
>
> - **cpu.uclamp.max**
>
>   A read-write single value file which exists on non-root cgroups. The default is "max". i.e. no utilization capping
>
>   The requested maximum utilization (limit) as a percentage rational number, e.g. 98.76 for 98.76%.
>
>   This interface allows reading and setting maximum utilization clamp values similar to the sched_setattr(2). This maximum utilization value is used to clamp the task specific maximum utilization clamp, including those of realtime processes.
>
>   This file affects all the processes in the cgroup.
>
> - **cpu.idle**
>
>   A read-write single value file which exists on non-root cgroups. The default is 0.
>
>   This is the cgroup analog of the per-task SCHED_IDLE sched policy. Setting this value to a 1 will make the scheduling policy of the cgroup SCHED_IDLE. The threads inside the cgroup will retain their own relative priorities, but the cgroup itself will be treated as very low priority relative to its peers.
>
>   This file affects only processes under the fair-class scheduler.
