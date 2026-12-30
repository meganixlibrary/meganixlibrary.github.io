---
title: "systemctl(1): Commands: System Commands"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemctl.html#System%20Commands"
license: "LGPL-2.1-or-later"
summary: "Control the systemd system and service manager"
part_of: "systemctl.1/commands.md"
---

# systemctl(1): Commands: System Commands

## `is-system-running`

Checks whether the system is operational. This returns success (exit code 0) when the system is fully up and running, specifically not in startup, shutdown or maintenance mode, and with no failed services. Failure is returned otherwise (exit code non-zero). In addition, the current state is printed in a short string to standard output, see the table below. Use `--quiet` to suppress this output.

Use `--wait` to wait until the boot process is completed before printing the current state and returning the appropriate error status. If `--wait` is in use, states `initializing` or `starting` will not be reported, instead the command will block until a later state (such as `running` or `degraded`) is reached.

**Table 4. `is-system-running` output**

| Name | Description | Exit Code |
| --- | --- | --- |
| `initializing` | Early bootup, before `basic.target` is reached or the `maintenance` state entered. | > 0 |
| `starting` | Late bootup, before the job queue becomes idle for the first time, or one of the rescue targets are reached. | > 0 |
| `running` | The system is fully operational. | 0 |
| `degraded` | The system is operational but one or more units failed. | > 0 |
| `maintenance` | The rescue or emergency target is active. | > 0 |
| `stopping` | The manager is shutting down. | > 0 |
| `offline` | The manager is not running. Specifically, this is the operational state if an incompatible program is running as system manager (PID 1). | > 0 |
| `unknown` | The operational state could not be determined, due to lack of resources or another error cause. | > 0 |

Added in version 215.

## `default`

Enter default mode. This is equivalent to `systemctl isolate default.target`. This operation is blocking by default, use `--no-block` to request asynchronous behavior.

## `rescue`

Enter rescue mode. This is equivalent to `systemctl isolate rescue.target`. This operation is blocking by default, use `--no-block` to request asynchronous behavior.

## `emergency`

Enter emergency mode. This is equivalent to `systemctl isolate emergency.target`. This operation is blocking by default, use `--no-block` to request asynchronous behavior.

## `halt`

Shut down and halt the system. This is mostly equivalent to `systemctl start halt.target --job-mode=replace-irreversibly --no-block`, but also prints a wall message to all users. This command is asynchronous; it will return after the halt operation is enqueued, without waiting for it to complete. Note that this operation will simply halt the OS kernel after shutting down, leaving the hardware powered on. Use `systemctl poweroff` for powering off the system (see below).

If combined with `--force`, shutdown of all running services is skipped, however all processes are killed and all file systems are unmounted or mounted read-only, immediately followed by the system halt. If `--force` is specified twice, the operation is immediately executed without terminating any processes or unmounting any file systems. This may result in data loss. Note that when `--force` is specified twice the halt operation is executed by `systemctl` itself, and the system manager is not contacted. This means the command should succeed even when the system manager has crashed.

If combined with `--when=`, shutdown will be scheduled after the given timestamp. And `--when=cancel` will cancel the shutdown.

## `poweroff`

Shut down and power-off the system. This is mostly equivalent to `systemctl start poweroff.target --job-mode=replace-irreversibly --no-block`, but also prints a wall message to all users. This command is asynchronous; it will return after the power-off operation is enqueued, without waiting for it to complete.

This command honors `--force` and `--when=` in a similar way as `halt`.

## `reboot`

Shut down and reboot the system.

This command is mostly equivalent to `systemctl start reboot.target --job-mode=replace-irreversibly --no-block`, but also prints a wall message to all users. This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.

If the switch `--reboot-argument=` is given, it will be passed as the optional argument to the [reboot(2)](https://man7.org/linux/man-pages/man2/reboot.2.html) system call.

Options `--boot-loader-entry=`, `--boot-loader-menu=`, and `--firmware-setup` can be used to select what to do *after* the reboot. See the descriptions of those options for details.

This command honors `--force` and `--when=` in a similar way as `halt`.

If a new kernel has been loaded via `kexec --load`, a `kexec` will be performed instead of a reboot, unless `SYSTEMCTL_SKIP_AUTO_KEXEC=1` has been set. If a new root file system has been set up on `/run/nextroot/`, a `soft-reboot` will be performed instead of a reboot, unless `SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1` has been set.

Added in version 246.

## `kexec`

Shut down and reboot the system via `kexec`. This command will load a kexec kernel if one was not loaded yet or fail. A kernel may be loaded earlier by a separate step, this is particularly useful if a custom initrd or additional kernel command line options are desired. The `--force` can be used to continue without a kexec kernel, i.e. to perform a normal reboot. The final reboot step is equivalent to `systemctl start kexec.target --job-mode=replace-irreversibly --no-block`.

To load a kernel, an enumeration is performed following the [UAPI.1 Boot Loader Specification](https://uapi-group.org/specifications/specs/boot_loader_specification), and the default boot entry is loaded. For this step to succeed, the system must be using UEFI and the boot loader entries must be configured appropriately. `bootctl list` may be used to list boot entries, see [bootctl(1)](../../bootctl.1.md).

This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.

This command honors `--force` and `--when=` similarly to `halt`.

If a new kernel has been loaded via `kexec --load`, a `kexec` will be performed when `reboot` is invoked, unless `SYSTEMCTL_SKIP_AUTO_KEXEC=1` has been set.

## `soft-reboot`

Shut down and reboot userspace. This is equivalent to `systemctl start soft-reboot.target --job-mode=replace-irreversibly --no-block`. This command is asynchronous; it will return after the reboot operation is enqueued, without waiting for it to complete.

This command honors `--force` and `--when=` in a similar way as `halt`.

This operation only reboots userspace, leaving the kernel running. See [systemd-soft-reboot.service(8)](../../systemd-soft-reboot.service.8.md) for details.

If a new root file system has been set up on `/run/nextroot/`, a `soft-reboot` will be performed when `reboot` is invoked, unless `SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1` has been set.

Added in version 254.

## `exit [EXIT_CODE]`

Ask the service manager to quit. This is only supported for user service managers (i.e. in conjunction with the `--user` option) or in containers and is equivalent to `poweroff` otherwise. This command is asynchronous; it will return after the exit operation is enqueued, without waiting for it to complete.

The service manager will exit with the specified exit code, if *`EXIT_CODE`* is passed.

Added in version 227.

## `switch-root [ROOT [INIT]]`

Switches to a different root directory and executes a new system manager process below it. This is intended for use in the initrd, and will transition from the initrd's system manager process (a.k.a. "init" process, PID 1) to the main system manager process which is loaded from the actual host root files system. This call takes two arguments: the directory that is to become the new root directory, and the path to the new system manager binary below it to execute as PID 1. If both are omitted or the former is an empty string it defaults to `/sysroot/`. If the latter is omitted or is an empty string, a systemd binary will automatically be searched for and used as service manager. If the system manager path is omitted, equal to the empty string or identical to the path to the systemd binary, the state of the initrd's system manager process is passed to the main system manager, which allows later introspection of the state of the services involved in the initrd boot phase.

Added in version 209.

## `sleep`

Put the system to sleep, through `suspend`, `hibernate`, `hybrid-sleep`, or `suspend-then-hibernate`. The sleep operation to use is automatically selected by [systemd-logind.service(8)](../../systemd-logind.service.8.md). By default, `suspend-then-hibernate` is used, and falls back to `suspend` and then `hibernate` if not supported. Refer to `SleepOperation=` setting in [logind.conf(5)](../../logind.conf.5.md) for more details. This command is asynchronous, and will return after the sleep operation is successfully enqueued. It will not wait for the sleep/resume cycle to complete.

Added in version 256.

## `suspend`

Suspend the system. This will trigger activation of the special target unit `suspend.target`. This command is asynchronous, and will return after the suspend operation is successfully enqueued. It will not wait for the suspend/resume cycle to complete.

If `--force` is specified, and `systemd-logind` returned error for the operation, the error will be ignored and the operation will be tried again directly through starting the target unit.

## `hibernate`

Hibernate the system. This will trigger activation of the special target unit `hibernate.target`. This command is asynchronous, and will return after the hibernation operation is successfully enqueued. It will not wait for the hibernate/thaw cycle to complete.

This command honors `--force` in the same way as `suspend`.

## `hybrid-sleep`

Hibernate and suspend the system. This will trigger activation of the special target unit `hybrid-sleep.target`. This command is asynchronous, and will return after the hybrid sleep operation is successfully enqueued. It will not wait for the sleep/wake-up cycle to complete.

This command honors `--force` in the same way as `suspend`.

Added in version 196.

## `suspend-then-hibernate`

Suspend the system and hibernate it when the battery is low, or when the delay specified in `systemd-sleep.conf` elapsed. This will trigger activation of the special target unit `suspend-then-hibernate.target`. This command is asynchronous, and will return after the hybrid sleep operation is successfully enqueued. It will not wait for the sleep/wake-up or hibernate/thaw cycle to complete.

This command honors `--force` in the same way as `suspend`.

Added in version 240.
