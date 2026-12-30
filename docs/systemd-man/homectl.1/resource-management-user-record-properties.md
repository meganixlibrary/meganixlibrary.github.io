---
title: "homectl(1): Resource Management User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Resource%20Management%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Resource Management User Record Properties

## `--disk-size=BYTES`

Either takes a size in bytes as argument (possibly using the usual K, M, G, … suffixes for 1024 base values), a percentage value, or the special strings `min` or `max`, and configures the disk space to assign to the user. If a percentage value is specified (i.e. the argument suffixed with `%`) it is taken relative to the available disk space of the backing file system. If specified as `min` assigns the minimal disk space permitted by the constraints of the backing file system and other limits, when specified as `max` assigns the maximum disk space available. If the LUKS2 backend is used this configures the size of the loopback file and file system contained therein. For the other storage backends configures disk quota using the filesystem's native quota logic, if available. If not specified, defaults to 85% of the available disk space for the LUKS2 backend and to no quota for the others.

Added in version 245.

## `--nice=NICE`

Takes the numeric scheduling priority ("nice level") to apply to the processes of the user at login time. Takes a numeric value in the range -20 (highest priority) to 19 (lowest priority).

Added in version 245.

## `--rlimit=LIMIT=VALUE[:VALUE]`

Allows configuration of resource limits for processes of this user, see [getrlimit(2)](https://man7.org/linux/man-pages/man2/getrlimit.2.html) for details. Takes a resource limit name (e.g. `LIMIT_NOFILE`) followed by an equal sign, followed by a numeric limit. Optionally, separated by colon a second numeric limit may be specified. If two are specified this refers to the soft and hard limits, respectively. If only one limit is specified the setting sets both limits in one.

Added in version 245.

## `--tasks-max=TASKS`

Takes a non-zero unsigned integer as argument. Configures the maximum number of tasks (i.e. threads, where each process is at least one thread) the user may have at any given time. This limit applies to all tasks forked off the user's sessions, even if they change user identity via [su(1)](https://man7.org/linux/man-pages/man1/su.1.html) or a similar tool. Use `--rlimit=LIMIT_NPROC=` to place a limit on the tasks actually running under the UID of the user, thus excluding any child processes that might have changed user identity. This controls the `TasksMax=` setting of the per-user systemd slice unit `user-$UID.slice`. See [systemd.resource-control(5)](../systemd.resource-control.5.md) for further details.

Added in version 245.

## `--memory-high=BYTES`, `--memory-max=BYTES`

Set a limit on the memory a user may take up on a system at any given time in bytes (the usual K, M, G, … suffixes are supported, to the base of 1024). This includes all memory used by the user itself and all processes they forked off that changed user credentials. This controls the `MemoryHigh=` and `MemoryMax=` settings of the per-user systemd slice unit `user-$UID.slice`. See [systemd.resource-control(5)](../systemd.resource-control.5.md) for further details.

Added in version 245.

## `--cpu-weight=WEIGHT`, `--io-weight=WEIGHT`

Set CPU and IO scheduling weights of the processes of the user, including those of processes forked off by the user that changed user credentials. Takes a numeric value in the range 1…10000. This controls the `CPUWeight=` and `IOWeight=` settings of the per-user systemd slice unit `user-$UID.slice`. See [systemd.resource-control(5)](../systemd.resource-control.5.md) for further details.

Added in version 245.
