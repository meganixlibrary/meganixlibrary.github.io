---
title: "systemd-nspawn(1): Options: Resource Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Resource%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Resource Options

## `--rlimit=`

Sets the specified POSIX resource limit for the container payload. Expects an assignment of the form `LIMIT=SOFT:HARD` or `LIMIT=VALUE`, where *`LIMIT`* should refer to a resource limit type, such as `RLIMIT_NOFILE` or `RLIMIT_NICE`. The *`SOFT`* and *`HARD`* fields should refer to the numeric soft and hard resource limit values. If the second form is used, *`VALUE`* may specify a value that is used both as soft and hard limit. In place of a numeric value the special string `infinity` may be used to turn off resource limiting for the specific type of resource. This command line option may be used multiple times to control limits on multiple limit types. If used multiple times for the same limit type, the last use wins. For details about resource limits see [setrlimit(2)](https://man7.org/linux/man-pages/man2/setrlimit.2.html). By default resource limits for the container's init process (PID 1) are set to the same values the Linux kernel originally passed to the host init system. Note that some resource limits are enforced on resources counted per user, in particular `RLIMIT_NPROC`. This means that unless user namespacing is deployed (i.e. `--private-users=` is used, see above), any limits set will be applied to the resource usage of the same user on all local containers as well as the host. This means particular care needs to be taken with these limits as they might be triggered by possibly less trusted code. Example: `--rlimit=RLIMIT_NOFILE=8192:16384`.

Added in version 239.

## `--oom-score-adjust=`

Changes the OOM ("Out Of Memory") score adjustment value for the container payload. This controls `/proc/self/oom_score_adj` which influences the preference with which this container is terminated when memory becomes scarce. For details see [proc(5)](https://man7.org/linux/man-pages/man5/proc.5.html). Takes an integer in the range -1000…1000.

Added in version 239.

## `--cpu-affinity=`

Controls the CPU affinity of the container payload. Takes a comma separated list of CPU numbers or number ranges (the latter's start and end value separated by dashes). See [sched_setaffinity(2)](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html) for details.

Added in version 239.

## `--personality=`

Control the architecture ("personality") reported by [uname(2)](https://man7.org/linux/man-pages/man2/uname.2.html) in the container. Currently, only `x86` and `x86-64` are supported. This is useful when running a 32-bit container on a 64-bit host. If this setting is not used, the personality reported in the container is the same as the one reported on the host.

Added in version 209.
