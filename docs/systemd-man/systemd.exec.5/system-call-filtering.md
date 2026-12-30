---
title: "systemd.exec(5): System Call Filtering"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#System%20Call%20Filtering"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): System Call Filtering

## `SystemCallFilter=`

Takes a space-separated list of system call names or system call groups. If this setting is used, system calls executed by the unit processes except for the listed ones will result in the system call being denied (allow-listing). If the first character of the list is `~`, the effect is inverted: only the listed system calls will be denied (deny-listing). This option may be specified more than once, in which case the filter masks are merged. If the empty string is assigned, the filter is reset, all prior assignments will have no effect.

Commands prefixed with `+` are not subject to filtering. The `execve()`, `exit()`, `exit_group()`, `getrlimit()`, `rt_sigreturn()`, `sigreturn()` system calls and the system calls for querying time and sleeping are implicitly allow-listed and do not need to be listed explicitly.

The default action when a system call is denied is to terminate the processes with a `SIGSYS` signal. This can changed using `SystemCallErrorNumber=`, see below. In addition, deny-listed system calls and system call groups may optionally be suffixed with a colon (`:`) and an argument in the same format as `SystemCallErrorNumber=`, to take this action when the matching system call is made. This takes precedence over the action specified in `SystemCallErrorNumber=`.

This feature makes use of the Secure Computing Mode 2 interfaces of the kernel ('seccomp filtering') and is useful for enforcing a minimal sandboxing environment.

Note that on systems supporting multiple ABIs (such as x86/x86-64) it is recommended to turn off alternative ABIs for services, so that they cannot be used to circumvent the restrictions of this option. Specifically, it is recommended to combine this option with `SystemCallArchitectures=native` or similar.

Note that strict system call filters may impact execution and error handling code paths of the service invocation. Specifically, access to the `execve()` system call is required for the execution of the service binary — if it is blocked service invocation will necessarily fail. Also, if execution of the service binary fails for some reason (for example: missing service executable), the error handling logic might require access to an additional set of system calls in order to process and log this failure correctly. It might be necessary to temporarily disable system call filters in order to allow debugging of such failures.

If you specify both types of this option (i.e. allow-listing and deny-listing), the first encountered will take precedence and will dictate the default action (termination or approval of a system call). Then the next occurrences of this option will add or delete the listed system calls from the set of the filtered system calls, depending of its type and the default action. (For example, if you have started with an allow list rule for `read()` and `write()`, and right after it add a deny list rule for `write()`, then `write()` will be removed from the set.)

As the number of possible system calls is large, predefined groups of system calls are provided. A group starts with `@` character, followed by name of the set.

**Table 5. Currently predefined system call sets**

| Set | Description |
| --- | --- |
| @aio | Asynchronous I/O ([io_setup(2)](https://man7.org/linux/man-pages/man2/io_setup.2.html), [io_submit(2)](https://man7.org/linux/man-pages/man2/io_submit.2.html), and related calls) |
| @basic-io | System calls for basic I/O: reading, writing, seeking, file descriptor duplication and closing ([read(2)](https://man7.org/linux/man-pages/man2/read.2.html), [write(2)](https://man7.org/linux/man-pages/man2/write.2.html), and related calls) |
| @chown | Changing file ownership ([chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), [fchownat(2)](https://man7.org/linux/man-pages/man2/fchownat.2.html), and related calls) |
| @clock | System calls for changing the system clock ([adjtimex(2)](https://man7.org/linux/man-pages/man2/adjtimex.2.html), [settimeofday(2)](https://man7.org/linux/man-pages/man2/settimeofday.2.html), and related calls) |
| @cpu-emulation | System calls for CPU emulation functionality ([vm86(2)](https://man7.org/linux/man-pages/man2/vm86.2.html) and related calls) |
| @debug | Debugging, performance monitoring and tracing functionality ([ptrace(2)](https://man7.org/linux/man-pages/man2/ptrace.2.html), [perf_event_open(2)](https://man7.org/linux/man-pages/man2/perf_event_open.2.html) and related calls) |
| @file-system | File system operations: opening, creating files and directories for read and write, renaming and removing them, reading file properties, or creating hard and symbolic links |
| @io-event | Event loop system calls ([poll(2)](https://man7.org/linux/man-pages/man2/poll.2.html), [select(2)](https://man7.org/linux/man-pages/man2/select.2.html), [epoll(7)](https://man7.org/linux/man-pages/man7/epoll.7.html), [eventfd(2)](https://man7.org/linux/man-pages/man2/eventfd.2.html) and related calls) |
| @ipc | Pipes, SysV IPC, POSIX Message Queues and other IPC ([mq_overview(7)](https://man7.org/linux/man-pages/man7/mq_overview.7.html), [svipc(7)](https://man7.org/linux/man-pages/man7/svipc.7.html)) |
| @keyring | Kernel keyring access ([keyctl(2)](https://man7.org/linux/man-pages/man2/keyctl.2.html) and related calls) |
| @memlock | Locking of memory in RAM ([mlock(2)](https://man7.org/linux/man-pages/man2/mlock.2.html), [mlockall(2)](https://man7.org/linux/man-pages/man2/mlockall.2.html) and related calls) |
| @module | Loading and unloading of kernel modules ([init_module(2)](https://man7.org/linux/man-pages/man2/init_module.2.html), [delete_module(2)](https://man7.org/linux/man-pages/man2/delete_module.2.html) and related calls) |
| @mount | Mounting and unmounting of file systems ([mount(2)](https://man7.org/linux/man-pages/man2/mount.2.html), [chroot(2)](https://man7.org/linux/man-pages/man2/chroot.2.html), and related calls) |
| @network-io | Socket I/O (including local AF_UNIX): [socket(7)](https://man7.org/linux/man-pages/man7/socket.7.html), [unix(7)](https://man7.org/linux/man-pages/man7/unix.7.html) |
| @obsolete | Unusual, obsolete or unimplemented ([create_module(2)](https://man7.org/linux/man-pages/man2/create_module.2.html), [gtty(2)](https://man7.org/linux/man-pages/man2/gtty.2.html), …) |
| @pkey | System calls that deal with memory protection keys ([pkeys(7)](https://man7.org/linux/man-pages/man7/pkeys.7.html)) |
| @privileged | All system calls which need super-user capabilities ([capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html)) |
| @process | Process control, execution, namespacing operations ([clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html), [kill(2)](https://man7.org/linux/man-pages/man2/kill.2.html), [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html), …) |
| @raw-io | Raw I/O port access ([ioperm(2)](https://man7.org/linux/man-pages/man2/ioperm.2.html), [iopl(2)](https://man7.org/linux/man-pages/man2/iopl.2.html), `pciconfig_read()`, …) |
| @reboot | System calls for rebooting and reboot preparation ([reboot(2)](https://man7.org/linux/man-pages/man2/reboot.2.html), `kexec()`, …) |
| @resources | System calls for changing resource limits, memory and scheduling parameters ([setrlimit(2)](https://man7.org/linux/man-pages/man2/setrlimit.2.html), [setpriority(2)](https://man7.org/linux/man-pages/man2/setpriority.2.html), …) |
| @sandbox | System calls for sandboxing programs ([seccomp(2)](https://man7.org/linux/man-pages/man2/seccomp.2.html), Landlock system calls, …) |
| @setuid | System calls for changing user ID and group ID credentials, ([setuid(2)](https://man7.org/linux/man-pages/man2/setuid.2.html), [setgid(2)](https://man7.org/linux/man-pages/man2/setgid.2.html), [setresuid(2)](https://man7.org/linux/man-pages/man2/setresuid.2.html), …) |
| @signal | System calls for manipulating and handling process signals ([signal(2)](https://man7.org/linux/man-pages/man2/signal.2.html), [sigprocmask(2)](https://man7.org/linux/man-pages/man2/sigprocmask.2.html), …) |
| @swap | System calls for enabling/disabling swap devices ([swapon(2)](https://man7.org/linux/man-pages/man2/swapon.2.html), [swapoff(2)](https://man7.org/linux/man-pages/man2/swapoff.2.html)) |
| @sync | Synchronizing files and memory to disk ([fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html), [msync(2)](https://man7.org/linux/man-pages/man2/msync.2.html), and related calls) |
| @system-service | A reasonable set of system calls used by common system services, excluding any special purpose calls. This is the recommended starting point for allow-listing system calls for system services, as it contains what is typically needed by system services, but excludes overly specific interfaces. For example, the following APIs are excluded: `@clock`, `@mount`, `@swap`, `@reboot`. |
| @timer | System calls for scheduling operations by time ([alarm(2)](https://man7.org/linux/man-pages/man2/alarm.2.html), [timer_create(2)](https://man7.org/linux/man-pages/man2/timer_create.2.html), …) |
| @known | All system calls defined by the kernel. This list is defined statically in systemd based on a kernel version that was available when this systemd version was released. It will become progressively more out-of-date as the kernel is updated. |

Note, that as new system calls are added to the kernel, additional system calls might be added to the groups above. Contents of the sets may also change between systemd versions. In addition, the list of system calls depends on the kernel version and architecture for which systemd was compiled. Use `systemd-analyze syscall-filter` to list the actual list of system calls in each filter.

Generally, allow-listing system calls (rather than deny-listing) is the safer mode of operation. It is recommended to enforce system call allow lists for all long-running system services. Specifically, the following lines are a relatively safe basic choice for the majority of system services:

```
[Service]
SystemCallFilter=@system-service
SystemCallErrorNumber=EPERM
```

Note that various kernel system calls are defined redundantly: there are multiple system calls for executing the same operation. For example, the `pidfd_send_signal()` system call may be used to execute operations similar to what can be done with the older `kill()` system call, hence blocking the latter without the former only provides weak protection. Since new system calls are added regularly to the kernel as development progresses, keeping system call deny lists comprehensive requires constant work. It is thus recommended to use allow-listing instead, which offers the benefit that new system calls are by default implicitly blocked until the allow list is updated.

Also note that a number of system calls are required to be accessible for the dynamic linker to work. The dynamic linker is required for running most regular programs (specifically: all dynamic ELF binaries, which is how most distributions build packaged programs). This means that blocking these system calls (which include `open()`, `openat()` or `mmap()`) will make most programs typically shipped with generic distributions unusable.

It is recommended to combine the file system namespacing related options with `SystemCallFilter=~@mount`, in order to prohibit the unit's processes to undo the mappings. Specifically these are the options `PrivateTmp=`, `PrivateDevices=`, `ProtectSystem=`, `ProtectHome=`, `ProtectKernelTunables=`, `ProtectControlGroups=`, `ProtectKernelLogs=`, `ProtectClock=`, `ReadOnlyPaths=`, `InaccessiblePaths=` and `ReadWritePaths=`.

Added in version 187.

## `SystemCallErrorNumber=`

Takes an `errno` error number (between 1 and 4095) or errno name such as `EPERM`, `EACCES` or `EUCLEAN`, to return when the system call filter configured with `SystemCallFilter=` is triggered, instead of terminating the process immediately. See [errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html) for a full list of error codes. When this setting is not used, or when the empty string or the special setting `kill` is assigned, the process will be terminated immediately when the filter is triggered.

Added in version 209.

## `SystemCallArchitectures=`

Takes a space-separated list of architecture identifiers to include in the system call filter. The known architecture identifiers are the same as for `ConditionArchitecture=` described in [systemd.unit(5)](../systemd.unit.5.md), as well as `x32`, `mips64-n32`, `mips64-le-n32`, and the special identifier `native`. The special identifier `native` implicitly maps to the native architecture of the system (or more precisely: to the architecture the system manager is compiled for). By default, this option is set to the empty list, i.e. no filtering is applied.

If this setting is used, processes of this unit will only be permitted to call native system calls, and system calls of the specified architectures. For the purposes of this option, the x32 architecture is treated as including x86-64 system calls. However, this setting still fulfills its purpose, as explained below, on x32.

System call filtering is not equally effective on all architectures. For example, on x86 filtering of network socket-related calls is not possible, due to ABI limitations — a limitation that x86-64 does not have, however. On systems supporting multiple ABIs at the same time — such as x86/x86-64 — it is hence recommended to limit the set of permitted system call architectures so that secondary ABIs may not be used to circumvent the restrictions applied to the native ABI of the system. In particular, setting `SystemCallArchitectures=native` is a good choice for disabling non-native ABIs.

System call architectures may also be restricted system-wide via the `SystemCallArchitectures=` option in the global configuration. See [systemd-system.conf(5)](../systemd-system.conf.5.md) for details.

Added in version 209.

## `SystemCallLog=`

Takes a space-separated list of system call names. If this setting is used, all system calls executed by the unit processes for the listed ones will be logged. If the first character of the list is `~`, the effect is inverted: all system calls except the listed system calls will be logged. This feature makes use of the Secure Computing Mode 2 interfaces of the kernel ('seccomp filtering') and is useful for auditing or setting up a minimal sandboxing environment. This option may be specified more than once, in which case the filter masks are merged. If the empty string is assigned, the filter is reset, all prior assignments will have no effect. This does not affect commands prefixed with `+`.

Added in version 247.
