---
title: "systemd-nspawn(1): Options: Execution Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Execution%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Execution Options

## `-a`, `--as-pid2`

Invoke the shell or specified program as process ID (PID) 2 instead of PID 1 (init). By default, if neither this option nor `--boot` is used, the selected program is run as the process with PID 1, a mode only suitable for programs that are aware of the special semantics that the process with PID 1 has on UNIX. For example, it needs to reap all processes reparented to it, and should implement `sysvinit` compatible signal handling (specifically: it needs to reboot on SIGINT, reexecute on SIGTERM, reload configuration on SIGHUP, and so on). With `--as-pid2` a minimal stub init process is run as PID 1 and the selected program is executed as PID 2 (and hence does not need to implement any special semantics). The stub init process will reap processes as necessary and react appropriately to signals. It is recommended to use this mode to invoke arbitrary commands in containers, unless they have been modified to run correctly as PID 1. Or in other words: this switch should be used for pretty much all commands, except when the command refers to an init or shell implementation, as these are generally capable of running correctly as PID 1. This option may not be combined with `--boot`.

Added in version 229.

## `-b`, `--boot`

Automatically search for an init program and invoke it as PID 1, instead of a shell or a user supplied program. If this option is used, arguments specified on the command line are used as arguments for the init program. This option may not be combined with `--as-pid2`.

The following table explains the different modes of invocation and relationship to `--as-pid2` (see above):

**Table 1. Invocation Mode**

| Switch | Explanation |
| --- | --- |
| Neither `--as-pid2` nor `--boot` specified | The passed parameters are interpreted as the command line, which is executed as PID 1 in the container. |
| `--as-pid2` specified | The passed parameters are interpreted as the command line, which is executed as PID 2 in the container. A stub init process is run as PID 1. |
| `--boot` specified | An init program is automatically searched for and run as PID 1 in the container. The passed parameters are used as invocation parameters for this process. |

Note that `--boot` is the default mode of operation if the `systemd-nspawn@.service` template unit file is used.

When `--boot` is used, the passed parameters are processed the same way the kernel processes its command line before handing it to PID 1: any `KEY=VALUE` assignment whose `KEY` does not contain a `.` is exported as an environment variable for PID 1 (with `-` in the key replaced by `_`, as if specified via `--setenv=`), while all other parameters (including `systemd.*=` assignments) are passed as arguments to the init program.

## `--chdir=`

Change to the specified working directory before invoking the process in the container. Expects an absolute path in the container's file system namespace.

Added in version 229.

## `-E NAME[=VALUE]`, `--setenv=NAME[=VALUE]`

Specifies an environment variable to pass to the init process in the container. This may be used to override the default variables or to set additional variables. It may be used more than once to set multiple variables. When `=` and *`VALUE`* are omitted, the value of the variable with the same name in the program environment will be used.

Added in version 209.

## `-u`, `--uid=`

After transitioning into the container, change to the specified user defined in the container's user database. Like all other systemd-nspawn features, this is not a security feature and provides protection against accidental destructive operations only. This option was previously named `--user=`. The old name is still accepted but deprecated. The short option `-u` is compatible with both old and new versions of `systemd-nspawn`.

Note that if credentials are used in combination with a non-root `--uid=` (e.g.: `--set-credential=` or `--load-credential=`), then `--no-new-privileges=yes` must be used, and `--boot` or `--as-pid2` must not be used, as the credentials would otherwise be unreadable by the container due to missing privileges after switching to the specified user.

## `--kill-signal=`

Specify the process signal to send to the container's PID 1 when nspawn itself receives `SIGTERM`, in order to trigger an orderly shutdown of the container. Defaults to `SIGRTMIN+3` if `--boot` is used (on systemd-compatible init systems `SIGRTMIN+3` triggers an orderly shutdown). If `--boot` is not used and this option is not specified, the container's processes are terminated abruptly via `SIGKILL`. For a list of valid signals, see [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html).

Added in version 220.

## `--notify-ready=`

Configures support for notifications from the container's init process. `--notify-ready=` takes a boolean. If false `systemd-nspawn` notifies the calling service manager with a `READY=1` message when the init process is created. If true it waits for a `READY=1` message from the init process in the VM before sending its own to the service manager. For more details about notifications see [sd_notify(3)](../../sd_notify.3.md).

Defaults to false. (Note that this is unlike the option of the same name to [systemd-vmspawn(1)](../../systemd-vmspawn.1.md) that defaults to true.)

If `systemd-nspawn` itself is invoked with a `$NOTIFY_SOCKET` set in its environment (i.e. it is itself supervised by a service manager that uses the [sd_notify(3)](../../sd_notify.3.md) protocol), `FDSTORE=1` and `FDSTOREREMOVE=1` messages received from the container payload (along with any accompanying file descriptors and `FDNAME=` tag) are forwarded one level up to the enveloping service manager. This allows the file descriptor store of services running inside the container to be preserved across container restarts (and, transitively, across restarts, re-execs, soft-reboots and LUO-based kexecs of any outer service manager), provided `FileDescriptorStoreMax=`/`FileDescriptorStorePreserve=yes` are configured on the unit running `systemd-nspawn`. See the [File Descriptor Store](https://systemd.io/FILE_DESCRIPTOR_STORE) documentation for details.

Added in version 231.

## `--suppress-sync=`

Expects a boolean argument. If true, turns off any form of on-disk file system synchronization for the container payload. This means all system calls such as [sync(2)](https://man7.org/linux/man-pages/man2/sync.2.html), `fsync()`, `syncfs()`, … will execute no operation, and the `O_SYNC`/`O_DSYNC` flags to [open(2)](https://man7.org/linux/man-pages/man2/open.2.html) and related calls will be made unavailable. This is potentially dangerous, as assumed data integrity guarantees to the container payload are not actually enforced (i.e. data assumed to have been written to disk might be lost if the system is shut down abnormally). However, this can dramatically improve container runtime performance – as long as these guarantees are not required or desirable, for example because any data written by the container is of temporary, redundant nature, or just an intermediary artifact that will be further processed and finalized by a later step in a pipeline. Defaults to false.

Added in version 250.
