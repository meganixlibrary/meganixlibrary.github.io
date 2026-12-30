---
title: "Control Group v2: Controllers: Cpuset"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#cpuset"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: Cpuset

The "cpuset" controller provides a mechanism for constraining the CPU and memory node placement of tasks to only the resources specified in the cpuset interface files in a task's current cgroup. This is especially valuable on large NUMA systems where placing jobs on properly sized subsets of the systems with careful processor and memory placement to reduce cross-node memory access and contention can improve overall system performance.

The "cpuset" controller is hierarchical. That means the controller cannot use CPUs or memory nodes not allowed in its parent.

## Cpuset Interface Files

> - **cpuset.cpus**
>
>   A read-write multiple values file which exists on non-root cpuset-enabled cgroups.
>
>   It lists the requested CPUs to be used by tasks within this cgroup. The actual list of CPUs to be granted, however, is subjected to constraints imposed by its parent and can differ from the requested CPUs.
>
>   The CPU numbers are comma-separated numbers or ranges. For example:
>
>   ```
>   # cat cpuset.cpus
>   0-4,6,8-10
>   ```
>
>   An empty value indicates that the cgroup is using the same setting as the nearest cgroup ancestor with a non-empty "cpuset.cpus" or all the available CPUs if none is found.
>
>   The value of "cpuset.cpus" stays constant until the next update and won't be affected by any CPU hotplug events.
>
> - **cpuset.cpus.effective**
>
>   A read-only multiple values file which exists on all cpuset-enabled cgroups.
>
>   It lists the onlined CPUs that are actually granted to this cgroup by its parent. These CPUs are allowed to be used by tasks within the current cgroup.
>
>   If "cpuset.cpus" is empty, the "cpuset.cpus.effective" file shows all the CPUs from the parent cgroup that can be available to be used by this cgroup. Otherwise, it should be a subset of "cpuset.cpus" unless none of the CPUs listed in "cpuset.cpus" can be granted. In this case, it will be treated just like an empty "cpuset.cpus".
>
>   Its value will be affected by CPU hotplug events.
>
> - **cpuset.mems**
>
>   A read-write multiple values file which exists on non-root cpuset-enabled cgroups.
>
>   It lists the requested memory nodes to be used by tasks within this cgroup. The actual list of memory nodes granted, however, is subjected to constraints imposed by its parent and can differ from the requested memory nodes.
>
>   The memory node numbers are comma-separated numbers or ranges. For example:
>
>   ```
>   # cat cpuset.mems
>   0-1,3
>   ```
>
>   An empty value indicates that the cgroup is using the same setting as the nearest cgroup ancestor with a non-empty "cpuset.mems" or all the available memory nodes if none is found.
>
>   The value of "cpuset.mems" stays constant until the next update and won't be affected by any memory nodes hotplug events.
>
>   Setting a non-empty value to "cpuset.mems" causes memory of tasks within the cgroup to be migrated to the designated nodes if they are currently using memory outside of the designated nodes.
>
>   There is a cost for this memory migration. The migration may not be complete and some memory pages may be left behind. So it is recommended that "cpuset.mems" should be set properly before spawning new tasks into the cpuset. Even if there is a need to change "cpuset.mems" with active tasks, it shouldn't be done frequently.
>
> - **cpuset.mems.effective**
>
>   A read-only multiple values file which exists on all cpuset-enabled cgroups.
>
>   It lists the onlined memory nodes that are actually granted to this cgroup by its parent. These memory nodes are allowed to be used by tasks within the current cgroup.
>
>   If "cpuset.mems" is empty, it shows all the memory nodes from the parent cgroup that will be available to be used by this cgroup. Otherwise, it should be a subset of "cpuset.mems" unless none of the memory nodes listed in "cpuset.mems" can be granted. In this case, it will be treated just like an empty "cpuset.mems".
>
>   Its value will be affected by memory nodes hotplug events.
>
> - **cpuset.cpus.exclusive**
>
>   A read-write multiple values file which exists on non-root cpuset-enabled cgroups.
>
>   It lists all the exclusive CPUs that are allowed to be used to create a new cpuset partition. Its value is not used unless the cgroup becomes a valid partition root. See the "cpuset.cpus.partition" section below for a description of what a cpuset partition is.
>
>   When the cgroup becomes a partition root, the actual exclusive CPUs that are allocated to that partition are listed in "cpuset.cpus.exclusive.effective" which may be different from "cpuset.cpus.exclusive". If "cpuset.cpus.exclusive" has previously been set, "cpuset.cpus.exclusive.effective" is always a subset of it.
>
>   Users can manually set it to a value that is different from "cpuset.cpus". One constraint in setting it is that the list of CPUs must be exclusive with respect to "cpuset.cpus.exclusive" of its sibling. If "cpuset.cpus.exclusive" of a sibling cgroup isn't set, its "cpuset.cpus" value, if set, cannot be a subset of it to leave at least one CPU available when the exclusive CPUs are taken away.
>
>   For a parent cgroup, any one of its exclusive CPUs can only be distributed to at most one of its child cgroups. Having an exclusive CPU appearing in two or more of its child cgroups is not allowed (the exclusivity rule). A value that violates the exclusivity rule will be rejected with a write error.
>
>   The root cgroup is a partition root and all its available CPUs are in its exclusive CPU set.
>
> - **cpuset.cpus.exclusive.effective**
>
>   A read-only multiple values file which exists on all non-root cpuset-enabled cgroups.
>
>   This file shows the effective set of exclusive CPUs that can be used to create a partition root. The content of this file will always be a subset of its parent's "cpuset.cpus.exclusive.effective" if its parent is not the root cgroup. It will also be a subset of "cpuset.cpus.exclusive" if it is set. If "cpuset.cpus.exclusive" is not set, it is treated to have an implicit value of "cpuset.cpus" in the formation of local partition.
>
> - **cpuset.cpus.isolated**
>
>   A read-only and root cgroup only multiple values file.
>
>   This file shows the set of all isolated CPUs used in existing isolated partitions. It will be empty if no isolated partition is created.
>
> - **cpuset.cpus.partition**
>
>   A read-write single value file which exists on non-root cpuset-enabled cgroups. This flag is owned by the parent cgroup and is not delegatable.
>
>   It accepts only the following input values when written to.
>
>   > |            |                                       |
>   > |------------|---------------------------------------|
>   > | "member"   | Non-root member of a partition        |
>   > | "root"     | Partition root                        |
>   > | "isolated" | Partition root without load balancing |
>
>   A cpuset partition is a collection of cpuset-enabled cgroups with a partition root at the top of the hierarchy and its descendants except those that are separate partition roots themselves and their descendants. A partition has exclusive access to the set of exclusive CPUs allocated to it. Other cgroups outside of that partition cannot use any CPUs in that set.
>
>   There are two types of partitions - local and remote. A local partition is one whose parent cgroup is also a valid partition root. A remote partition is one whose parent cgroup is not a valid partition root itself. Writing to "cpuset.cpus.exclusive" is optional for the creation of a local partition as its "cpuset.cpus.exclusive" file will assume an implicit value that is the same as "cpuset.cpus" if it is not set. Writing the proper "cpuset.cpus.exclusive" values down the cgroup hierarchy before the target partition root is mandatory for the creation of a remote partition.
>
>   Currently, a remote partition cannot be created under a local partition. All the ancestors of a remote partition root except the root cgroup cannot be a partition root.
>
>   The root cgroup is always a partition root and its state cannot be changed. All other non-root cgroups start out as "member".
>
>   When set to "root", the current cgroup is the root of a new partition or scheduling domain. The set of exclusive CPUs is determined by the value of its "cpuset.cpus.exclusive.effective".
>
>   When set to "isolated", the CPUs in that partition will be in an isolated state without any load balancing from the scheduler and excluded from the unbound workqueues. Tasks placed in such a partition with multiple CPUs should be carefully distributed and bound to each of the individual CPUs for optimal performance.
>
>   A partition root ("root" or "isolated") can be in one of the two possible states - valid or invalid. An invalid partition root is in a degraded state where some state information may be retained, but behaves more like a "member".
>
>   All possible state transitions among "member", "root" and "isolated" are allowed.
>
>   On read, the "cpuset.cpus.partition" file can show the following values.
>
>   > |                                 |                                       |
>   > |---------------------------------|---------------------------------------|
>   > | "member"                        | Non-root member of a partition        |
>   > | "root"                          | Partition root                        |
>   > | "isolated"                      | Partition root without load balancing |
>   > | "root invalid (\<reason>)"     | Invalid partition root                |
>   > | "isolated invalid (\<reason>)" | Invalid isolated partition root       |
>
>   In the case of an invalid partition root, a descriptive string on why the partition is invalid is included within parentheses.
>
>   For a local partition root to be valid, the following conditions must be met.
>
>   1)  The parent cgroup is a valid partition root.
>   2)  The "cpuset.cpus.exclusive.effective" file cannot be empty, though it may contain offline CPUs.
>   3)  The "cpuset.cpus.effective" cannot be empty unless there is no task associated with this partition.
>
>   For a remote partition root to be valid, all the above conditions except the first one must be met.
>
>   External events like hotplug or changes to "cpuset.cpus" or "cpuset.cpus.exclusive" can cause a valid partition root to become invalid and vice versa. Note that a task cannot be moved to a cgroup with empty "cpuset.cpus.effective".
>
>   A valid non-root parent partition may distribute out all its CPUs to its child local partitions when there is no task associated with it.
>
>   Care must be taken to change a valid partition root to "member" as all its child local partitions, if present, will become invalid causing disruption to tasks running in those child partitions. These inactivated partitions could be recovered if their parent is switched back to a partition root with a proper value in "cpuset.cpus" or "cpuset.cpus.exclusive".
>
>   Poll and inotify events are triggered whenever the state of "cpuset.cpus.partition" changes. That includes changes caused by write to "cpuset.cpus.partition", cpu hotplug or other changes that modify the validity status of the partition. This will allow user space agents to monitor unexpected changes to "cpuset.cpus.partition" without the need to do continuous polling.
>
>   A user can pre-configure certain CPUs to an isolated state with load balancing disabled at boot time with the "isolcpus" kernel boot command line option. If those CPUs are to be put into a partition, they have to be used in an isolated partition.
