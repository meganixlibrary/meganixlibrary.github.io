---
title: "Control Group v2: Controllers: PID"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#pid"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: PID

The process number controller is used to allow a cgroup to stop any new tasks from being fork()'d or clone()'d after a specified limit is reached.

The number of tasks in a cgroup can be exhausted in ways which other controllers cannot prevent, thus warranting its own controller. For example, a fork bomb is likely to exhaust the number of tasks before hitting memory restrictions.

Note that PIDs used in this controller refer to TIDs, process IDs as used by the kernel.

## PID Interface Files

> - **pids.max**
>
>   A read-write single value file which exists on non-root cgroups. The default is "max".
>
>   Hard limit of number of processes.
>
> - **pids.current**
>
>   A read-only single value file which exists on non-root cgroups.
>
>   The number of processes currently in the cgroup and its descendants.
>
> - **pids.peak**
>
>   A read-only single value file which exists on non-root cgroups.
>
>   The maximum value that the number of processes in the cgroup and its descendants has ever reached.
>
> - **pids.events**
>
>   A read-only flat-keyed file which exists on non-root cgroups. Unless specified otherwise, a value change in this file generates a file modified event. The following entries are defined.
>
>   > - **max**
>   >
>   >   The number of times the cgroup's total number of processes hit the pids.max limit (see also pids_localevents).
>
> - **pids.events.local**
>
>   Similar to pids.events but the fields in the file are local to the cgroup i.e. not hierarchical. The file modified event generated on this file reflects only the local events.

Organisational operations are not blocked by cgroup policies, so it is possible to have pids.current > pids.max. This can be done by either setting the limit to be smaller than pids.current, or attaching enough processes to the cgroup such that pids.current is larger than pids.max. However, it is not possible to violate a cgroup PID policy through fork() or clone(). These will return -EAGAIN if the creation of a new process would cause a cgroup policy to be violated.
