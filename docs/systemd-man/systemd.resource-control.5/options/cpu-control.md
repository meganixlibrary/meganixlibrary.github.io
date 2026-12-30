---
title: "systemd.resource-control(5): Options: CPU Control"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#CPU%20Control"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5/options.md"
---

# systemd.resource-control(5): Options: CPU Control

## `CPUWeight=weight`, `StartupCPUWeight=weight`

These settings control the `cpu` controller in the unified hierarchy.

These options accept an integer value or the special string "idle":

- If set to an integer value, assign the specified CPU time weight to the processes executed, if the unified control group hierarchy is used on the system. These options control the `cpu.weight` control group attribute. The allowed range is 1 to 10000. Defaults to unset, but the kernel default is 100. For details about this control group attribute, see [Control Groups v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) and [CFS Scheduler](https://docs.kernel.org/scheduler/sched-design-CFS.html). The available CPU time is split up among all units within one slice relative to their CPU time weight. A higher weight means more CPU time, a lower weight means less.

- If set to the special string "idle", mark the cgroup for "idle scheduling", which means that it will get CPU resources only when there are no processes not marked in this way to execute in this cgroup or its siblings. This setting corresponds to the `cpu.idle` cgroup attribute.

  Note that this value only has an effect on cgroup-v2, for cgroup-v1 it is equivalent to the minimum weight.

While `StartupCPUWeight=` applies to the startup and shutdown phases of the system, `CPUWeight=` applies to normal runtime of the system, and if the former is not set also to the startup and shutdown phases. Using `StartupCPUWeight=` allows prioritizing specific services at boot-up and shutdown differently than during normal runtime.

In addition to the resource allocation performed by the `cpu` controller, the kernel may automatically divide resources based on session-id grouping, see "The autogroup feature" in [sched(7)](https://man7.org/linux/man-pages/man7/sched.7.html). The effect of this feature is similar to the `cpu` controller with no explicit configuration, so users should be careful to not mistake one for the other.

Added in version 232.

## `CPUQuota=`

This setting controls the `cpu` controller in the unified hierarchy.

Assign the specified CPU time quota to the processes executed. Takes a percentage value, suffixed with "%". The percentage specifies how much CPU time the unit shall get at maximum, relative to the total CPU time available on one CPU. Use values > 100% for allotting CPU time on more than one CPU. This controls the `cpu.max` attribute on the unified control group hierarchy and `cpu.cfs_quota_us` on legacy. For details about these control group attributes, see [Control Groups v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) and [CFS Bandwidth Control](https://docs.kernel.org/scheduler/sched-bwc.html). Setting `CPUQuota=` to an empty value unsets the quota.

Example: `CPUQuota=20%` ensures that the executed processes will never get more than 20% CPU time on one CPU.

Added in version 213.

## `CPUQuotaPeriodSec=`

This setting controls the `cpu` controller in the unified hierarchy.

Assign the duration over which the CPU time quota specified by `CPUQuota=` is measured. Takes a time duration value in seconds, with an optional suffix such as "ms" for milliseconds (or "s" for seconds.) The default setting is 100ms. The period is clamped to the range supported by the kernel, which is [1ms, 1000ms]. Additionally, the period is adjusted up so that the quota interval is also at least 1ms. Setting `CPUQuotaPeriodSec=` to an empty value resets it to the default.

This controls the second field of `cpu.max` attribute on the unified control group hierarchy and `cpu.cfs_period_us` on legacy. For details about these control group attributes, see [Control Groups v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) and [CFS Scheduler](https://docs.kernel.org/scheduler/sched-design-CFS.html).

Example: `CPUQuotaPeriodSec=10ms` to request that the CPU quota is measured in periods of 10ms.

Added in version 242.

## `AllowedCPUs=`, `StartupAllowedCPUs=`

This setting controls the `cpuset` controller in the unified hierarchy.

Restrict processes to be executed on specific CPUs. Takes a list of CPU indices or ranges separated by either whitespace or commas. CPU ranges are specified by the lower and upper CPU indices separated by a dash.

Setting `AllowedCPUs=` or `StartupAllowedCPUs=` does not guarantee that all of the CPUs will be used by the processes as it may be limited by parent units. The effective configuration is reported as `EffectiveCPUs=`.

While `StartupAllowedCPUs=` applies to the startup and shutdown phases of the system, `AllowedCPUs=` applies to normal runtime of the system, and if the former is not set also to the startup and shutdown phases. Using `StartupAllowedCPUs=` allows prioritizing specific services at boot-up and shutdown differently than during normal runtime.

This setting is supported only with the unified control group hierarchy.

Added in version 244.
