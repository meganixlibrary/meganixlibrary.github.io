---
title: "systemd.resource-control(5): Options: Process Accounting and Control"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Process%20Accounting%20and%20Control"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5/options.md"
---

# systemd.resource-control(5): Options: Process Accounting and Control

## `TasksAccounting=`

This setting controls the `pids` controller in the unified hierarchy.

Turn on task accounting for this unit. Takes a boolean argument. If enabled, the kernel will keep track of the total number of tasks in the unit and its children. This number includes both kernel threads and userspace processes, with each thread counted individually. Note that turning on tasks accounting for one unit will also implicitly turn it on for all units contained in the same slice and for all its parent slices and the units contained therein. The system default for this setting may be controlled with `DefaultTasksAccounting=` in [systemd-system.conf(5)](../../systemd-system.conf.5.md).

Added in version 227.

## `TasksMax=N`

This setting controls the `pids` controller in the unified hierarchy.

Specify the maximum number of tasks that may be created in the unit. This ensures that the number of tasks accounted for the unit (see above) stays below a specific limit. This either takes an absolute number of tasks or a percentage value that is taken relative to the configured maximum number of tasks on the system. If assigned the special value `infinity`, no tasks limit is applied. This controls the `pids.max` control group attribute. For details about this control group attribute, see the [pids controller](https://docs.kernel.org/admin-guide/cgroup-v2.html#pid). The effective configuration is reported as `EffectiveTasksMax=`.

The system default for this setting may be controlled with `DefaultTasksMax=` in [systemd-system.conf(5)](../../systemd-system.conf.5.md).

Added in version 227.
