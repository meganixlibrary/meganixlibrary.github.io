---
title: "Control Group v2: Interface Files"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#interface-files"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2.md"
---

# Control Group v2: Interface Files

## Format

All interface files should be in one of the following formats whenever possible:

```
New-line separated values
(when only one value can be written at once)

      VAL0\n
      VAL1\n
      ...

Space separated values
(when read-only or multiple values can be written at once)

      VAL0 VAL1 ...\n

Flat keyed

      KEY0 VAL0\n
      KEY1 VAL1\n
      ...

Nested keyed

      KEY0 SUB_KEY0=VAL00 SUB_KEY1=VAL01...
      KEY1 SUB_KEY0=VAL10 SUB_KEY1=VAL11...
      ...
```

For a writable file, the format for writing should generally match reading; however, controllers may allow omitting later fields or implement restricted shortcuts for most common use cases.

For both flat and nested keyed files, only the values for a single key can be written at a time. For nested keyed files, the sub key pairs may be specified in any order and not all pairs have to be specified.

## Conventions

- Settings for a single feature should be contained in a single file.

- The root cgroup should be exempt from resource control and thus shouldn't have resource control interface files.

- The default time unit is microseconds. If a different unit is ever used, an explicit unit suffix must be present.

- A parts-per quantity should use a percentage decimal with at least two digit fractional part - e.g. 13.40.

- If a controller implements weight based resource distribution, its interface file should be named "weight" and have the range [1, 10000] with 100 as the default. The values are chosen to allow enough and symmetric bias in both directions while keeping it intuitive (the default is 100%).

- If a controller implements an absolute resource guarantee and/or limit, the interface files should be named "min" and "max" respectively. If a controller implements best effort resource guarantee and/or limit, the interface files should be named "low" and "high" respectively.

  In the above four control files, the special token "max" should be used to represent upward infinity for both reading and writing.

- If a setting has a configurable default value and keyed specific overrides, the default entry should be keyed with "default" and appear as the first entry in the file.

  The default value can be updated by writing either "default \$VAL" or "$VAL".

  When writing to update a specific override, "default" can be used as the value to indicate removal of the override. Override entries with "default" as the value must not appear when read.

  For example, a setting which is keyed by major:minor device numbers with integer values may look like the following:

  ```
  # cat cgroup-example-interface-file
  default 150
  8:0 300
  ```

  The default value can be updated by:

  ```
  # echo 125 > cgroup-example-interface-file
  ```

  or:

  ```
  # echo "default 125" > cgroup-example-interface-file
  ```

  An override can be set by:

  ```
  # echo "8:16 170" > cgroup-example-interface-file
  ```

  and cleared by:

  ```
  # echo "8:0 default" > cgroup-example-interface-file
  # cat cgroup-example-interface-file
  default 125
  8:16 170
  ```

- For events which are not very high frequency, an interface file "events" should be created which lists event key value pairs. Whenever a notifiable event happens, file modified event should be generated on the file.

## Core Interface Files

All cgroup core files are prefixed with "cgroup."

> - **cgroup.type**
>
>   A read-write single value file which exists on non-root cgroups.
>
>   When read, it indicates the current type of the cgroup, which can be one of the following values.
>
>   - "domain" : A normal valid domain cgroup.
>   - "domain threaded" : A threaded domain cgroup which is serving as the root of a threaded subtree.
>   - "domain invalid" : A cgroup which is in an invalid state. It can't be populated or have controllers enabled. It may be allowed to become a threaded cgroup.
>   - "threaded" : A threaded cgroup which is a member of a threaded subtree.
>
>   A cgroup can be turned into a threaded cgroup by writing "threaded" to this file.
>
> - **cgroup.procs**
>
>   A read-write new-line separated values file which exists on all cgroups.
>
>   When read, it lists the PIDs of all processes which belong to the cgroup one-per-line. The PIDs are not ordered and the same PID may show up more than once if the process got moved to another cgroup and then back or the PID got recycled while reading.
>
>   A PID can be written to migrate the process associated with the PID to the cgroup. The writer should match all of the following conditions.
>
>   - It must have write access to the "cgroup.procs" file.
>   - It must have write access to the "cgroup.procs" file of the common ancestor of the source and destination cgroups.
>
>   When delegating a sub-hierarchy, write access to this file should be granted along with the containing directory.
>
>   In a threaded cgroup, reading this file fails with EOPNOTSUPP as all the processes belong to the thread root. Writing is supported and moves every thread of the process to the cgroup.
>
> - **cgroup.threads**
>
>   A read-write new-line separated values file which exists on all cgroups.
>
>   When read, it lists the TIDs of all threads which belong to the cgroup one-per-line. The TIDs are not ordered and the same TID may show up more than once if the thread got moved to another cgroup and then back or the TID got recycled while reading.
>
>   A TID can be written to migrate the thread associated with the TID to the cgroup. The writer should match all of the following conditions.
>
>   - It must have write access to the "cgroup.threads" file.
>   - The cgroup that the thread is currently in must be in the same resource domain as the destination cgroup.
>   - It must have write access to the "cgroup.procs" file of the common ancestor of the source and destination cgroups.
>
>   When delegating a sub-hierarchy, write access to this file should be granted along with the containing directory.
>
> - **cgroup.controllers**
>
>   A read-only space separated values file which exists on all cgroups.
>
>   It shows space separated list of all controllers available to the cgroup. The controllers are not ordered.
>
> - **cgroup.subtree_control**
>
>   A read-write space separated values file which exists on all cgroups. Starts out empty.
>
>   When read, it shows space separated list of the controllers which are enabled to control resource distribution from the cgroup to its children.
>
>   Space separated list of controllers prefixed with '+' or '-' can be written to enable or disable controllers. A controller name prefixed with '+' enables the controller and '-' disables. If a controller appears more than once on the list, the last one is effective. When multiple enable and disable operations are specified, either all succeed or all fail.
>
> - **cgroup.events**
>
>   A read-only flat-keyed file which exists on non-root cgroups. The following entries are defined. Unless specified otherwise, a value change in this file generates a file modified event.
>
>   > - **populated**
>   >
>   >   1 if the cgroup or its descendants contains any live processes; otherwise, 0.
>   >
>   > - **frozen**
>   >
>   >   1 if the cgroup is frozen; otherwise, 0.
>
> - **cgroup.max.descendants**
>
>   A read-write single value files. The default is "max".
>
>   Maximum allowed number of descent cgroups. If the actual number of descendants is equal or larger, an attempt to create a new cgroup in the hierarchy will fail.
>
> - **cgroup.max.depth**
>
>   A read-write single value files. The default is "max".
>
>   Maximum allowed descent depth below the current cgroup. If the actual descent depth is equal or larger, an attempt to create a new child cgroup will fail.
>
> - **cgroup.stat**
>
>   A read-only flat-keyed file with the following entries:
>
>   > - **nr_descendants**
>   >
>   >   Total number of visible descendant cgroups.
>   >
>   > - **nr_dying_descendants**
>   >
>   >   Total number of dying descendant cgroups. A cgroup becomes dying after being deleted by a user. The cgroup will remain in dying state for some time undefined time (which can depend on system load) before being completely destroyed.
>   >
>   >   A process can't enter a dying cgroup under any circumstances, a dying cgroup can't revive.
>   >
>   >   A dying cgroup can consume system resources not exceeding limits, which were active at the moment of cgroup deletion.
>   >
>   > - **nr_subsys\_\<cgroup_subsys>**
>   >
>   >   Total number of live cgroup subsystems (e.g memory cgroup) at and beneath the current cgroup.
>   >
>   > - **nr_dying_subsys\_\<cgroup_subsys>**
>   >
>   >   Total number of dying cgroup subsystems (e.g. memory cgroup) at and beneath the current cgroup.
>
> - **cgroup.stat.local**
>
>   A read-only flat-keyed file which exists in non-root cgroups. The following entry is defined:
>
>   > - **frozen_usec**
>   >
>   >   Cumulative time that this cgroup has spent between freezing and thawing, regardless of whether by self or ancestor groups. NB: (not) reaching "frozen" state is not accounted here.
>   >
>   >   Using the following ASCII representation of a cgroup's freezer state, :
>   >
>   >   ```
>   >   1    _____
>   >   frozen 0 __/     \__
>   >      ab    cd
>   >   ```
>   >
>   >   the duration being measured is the span between a and c.
>
> - **cgroup.freeze**
>
>   A read-write single value file which exists on non-root cgroups. Allowed values are "0" and "1". The default is "0".
>
>   Writing "1" to the file causes freezing of the cgroup and all descendant cgroups. This means that all belonging processes will be stopped and will not run until the cgroup will be explicitly unfrozen. Freezing of the cgroup may take some time; when this action is completed, the "frozen" value in the cgroup.events control file will be updated to "1" and the corresponding notification will be issued.
>
>   A cgroup can be frozen either by its own settings, or by settings of any ancestor cgroups. If any of ancestor cgroups is frozen, the cgroup will remain frozen.
>
>   Processes in the frozen cgroup can be killed by a fatal signal. They also can enter and leave a frozen cgroup: either by an explicit move by a user, or if freezing of the cgroup races with fork(). If a process is moved to a frozen cgroup, it stops. If a process is moved out of a frozen cgroup, it becomes running.
>
>   Frozen status of a cgroup doesn't affect any cgroup tree operations: it's possible to delete a frozen (and empty) cgroup, as well as create new sub-cgroups.
>
> - **cgroup.kill**
>
>   A write-only single value file which exists in non-root cgroups. The only allowed value is "1".
>
>   Writing "1" to the file causes the cgroup and all descendant cgroups to be killed. This means that all processes located in the affected cgroup tree will be killed via SIGKILL.
>
>   Killing a cgroup tree will deal with concurrent forks appropriately and is protected against migrations.
>
>   In a threaded cgroup, writing this file fails with EOPNOTSUPP as killing cgroups is a process directed operation, i.e. it affects the whole thread-group.
>
> - **cgroup.pressure**
>
>   A read-write single value file that allowed values are "0" and "1". The default is "1".
>
>   Writing "0" to the file will disable the cgroup PSI accounting. Writing "1" to the file will re-enable the cgroup PSI accounting.
>
>   This control attribute is not hierarchical, so disable or enable PSI accounting in a cgroup does not affect PSI accounting in descendants and doesn't need pass enablement via ancestors from root.
>
>   The reason this control attribute exists is that PSI accounts stalls for each cgroup separately and aggregates it at each level of the hierarchy. This may cause non-negligible overhead for some workloads when under deep level of the hierarchy, in which case this control attribute can be used to disable PSI accounting in the non-leaf cgroups.
>
> - **irq.pressure**
>
>   A read-write nested-keyed file.
>
>   Shows pressure stall information for IRQ/SOFTIRQ. See Documentation/accounting/psi.rst for details.
