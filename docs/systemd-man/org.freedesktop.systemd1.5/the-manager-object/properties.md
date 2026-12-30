---
title: "org.freedesktop.systemd1(5): The Manager Object: Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Properties"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5/the-manager-object.md"
---

# org.freedesktop.systemd1(5): The Manager Object: Properties

Most properties simply reflect the respective options in `/etc/systemd/system.conf` and the kernel command line.

The others:

`Version` encodes the version string of the running systemd instance. Note that the version string is purely informational. It should not be parsed and one may not assume the version to be formatted in any particular way. We take the liberty to change the versioning scheme at any time and it is not part of the public API.

`Features` encodes the features that have been enabled and disabled for this build. Enabled options are prefixed with `+`, disabled options with `-`.

`Tainted` encodes taint flags as a colon-separated list. When systemd detects it is running on a system with a certain problem, it will set an appropriate taint flag. Taints may be used to lower the chance of bogus bug reports. The following taints are currently known:

## `unmerged-usr`

`/bin`, `/sbin` and `/lib*` are not symlinks to their counterparts under `/usr/`. For more information on this issue consult [The Case for the /usr Merge](https://systemd.io/THE_CASE_FOR_THE_USR_MERGE).

Added in version 252.

## `unmerged-bin`

`/usr/sbin` is not a symlink to `/usr/bin/`.

Added in version 256.

## `var-run-bad`

`/run/` does not exist or `/var/run` is not a symlink to `/run/`.

Added in version 252.

## `cgroupsv1`

The system is using the deprecated cgroup v1 hierarchy.

Added in version 252.

## `local-hwclock`

The local hardware clock (RTC) is configured to be in local time rather than UTC.

Added in version 252.

## `support-ended`

The system is running past the end of support declared by the vendor. See the description of `SUPPORT_END=` in [os-release(5)](../../os-release.5.md).

Added in version 252.

## `old-kernel`

The system is running a kernel version that is older than the minimum supported by this version of systemd.

Added in version 252.

## `overflowuid-not-65534`, `overflowgid-not-65534`

The kernel overflow UID or GID have a value other than 65534.

Added in version 252.

## `short-uid-range`, `short-gid-range`

The UID or GID range assigned to the running systemd instance covers less than 0…65534.

Added in version 252.

`FirmwareTimestamp`, `FirmwareTimestampMonotonic`, `LoaderTimestamp`, `LoaderTimestampMonotonic`, `KernelTimestamp`, `KernelTimestampMonotonic`, `InitRDTimestamp`, `InitRDTimestampMonotonic`, `UserspaceTimestamp`, `UserspaceTimestampMonotonic`, `FinishTimestamp`, `FinishTimestampMonotonic`, `ShutdownStartTimestamp` and `ShutdownStartTimestampMonotonic` encode `CLOCK_REALTIME` and `CLOCK_MONOTONIC` microsecond timestamps taken when the firmware first began execution, when the boot loader first began execution, when the kernel first began execution, when the initrd first began execution, when the main systemd instance began execution, when all queued startup jobs finished execution and finally, when a shutdown operation first began execution. These values are useful for determining boot-time performance. Note that as monotonic time begins with the kernel startup, the `KernelTimestampMonotonic` timestamp will always be 0 and `FirmwareTimestampMonotonic` and `LoaderTimestampMonotonic` are to be read as negative values. Also, not all fields are always available, depending on the used firmware, boot loader or initrd implementation. In these cases the respective pairs of timestamps are both 0, indicating that no data is available.

`ShutdownFinishTimestamp` and `ShutdownFinishTimestampMonotonic` encode `CLOCK_REALTIME` and `CLOCK_MONOTONIC` microsecond timestamps taken when all units have finished stopping during shutdown, i.e. when `shutdown.target` is reached. Together with `ShutdownStartTimestamp` (which is taken when unit stopping begins) they bracket the time spent stopping units.

`PreviousShutdownStartTimestamp`, `PreviousShutdownFinishTimestamp`, `PreviousShutdownLateStartTimestamp`, `PreviousShutdownLateFinishTimestamp` and their `Monotonic` counterparts encode `CLOCK_REALTIME` and `CLOCK_MONOTONIC` microsecond timestamps describing the shutdown of the *previous* boot, restored from the Live Update Orchestrator (LUO) payload after a kexec-based live update. `PreviousShutdownStartTimestamp` and `PreviousShutdownFinishTimestamp` bracket the unit-stopping phase of that previous boot, while `PreviousShutdownLateStartTimestamp` and `PreviousShutdownLateFinishTimestamp` are taken by `systemd-shutdown` itself when it began execution and when it was about to `kexec()` into the current kernel, respectively. Unlike the current cycle's `ShutdownStartTimestamp` and `ShutdownFinishTimestamp` (which describe an in-progress shutdown of the running system), these always refer to a previous, already-completed boot, similar to the firmware, boot loader and kernel timestamps. They are populated only after a kexec-based live update and are useful for determining shutdown and live-update performance; otherwise they are all 0.

`UnitsLoadTimestamp` and `UnitsLoadTimestampMonotonic` encode `CLOCK_REALTIME` and `CLOCK_MONOTONIC` microseconds timestamps (as described above). The timestamps are taken every time when the manager starts loading unit files.

Similarly, the `SecurityStartTimestamp`, `GeneratorsStartTimestamp` and `LoadUnitTimestamp` (as well as their monotonic and stop counterparts) expose performance data for uploading the security policies to the kernel (such as the SELinux, IMA, or SMACK policies), for running the generator tools and for loading the unit files.

`NNames` encodes how many unit names are currently known. This only includes names of units that are currently loaded and can be more than the amount of actually loaded units since units may have more than one name.

`NJobs` encodes how many jobs are currently queued.

`NInstalledJobs` encodes how many jobs have ever been queued in total.

`NFailedJobs` encodes how many jobs have ever failed in total.

`TransactionsWithOrderingCycle` encodes IDs of transactions that encountered ordering cycle.

`Progress` encodes boot progress as a floating point value between 0.0 and 1.0. This value begins at 0.0 at early-boot and ends at 1.0 when boot is finished and is based on the number of executed and queued jobs. After startup, this field is always 1.0 indicating a finished boot.

`Environment` encodes the environment block passed to all executed services. It may be altered with bus calls such as `SetEnvironment()` (see above).

`ShowStatus` encodes systemd's current policy for displaying status messages during bootup and shutdown. Its value can be any valid value for the `systemd.show_status` kernel parameter (see [systemd(1)](https://man7.org/linux/man-pages/man1/systemd.1.html)). It may be altered using `SetShowStatus()` (see above).

`UnitPath` encodes the currently active unit file search path. It is an array of file system paths encoded as strings.

`SoftRebootsCount` encodes how many soft-reboots were successfully completed since the last full boot. Starts at `0`.

`KExecCount` encodes how many kexec-based live updates were successfully completed since the last full boot. Starts at `0`. The counter is preserved across the kexec through the Live Update Orchestrator (LUO), and is hence `0` when the kernel does not provide LUO support.

`ReloadCount` encodes the number of successfully completed configuration reloads of the manager. The counter is reset to `0` on `daemon-reexec` and on the initial boot.

`Virtualization` contains a short ID string describing the virtualization technology the system runs in. On bare-metal hardware this is the empty string. Otherwise, it contains an identifier such as `kvm`, `vmware` and so on. For a full list of IDs see [systemd-detect-virt(1)](../../systemd-detect-virt.1.md). Note that only the "innermost" virtualization technology is exported here. This detects both full-machine virtualizations (VMs) and shared-kernel virtualization (containers).

`ConfidentialVirtualization` contains a short ID string describing the confidential virtualization technology the system runs in. On bare-metal hardware this is the empty string. Otherwise, it contains an identifier such as `sev`, `sev-es`, `sev-snp`, `tdx` and so on. For a full list of IDs see [systemd-detect-virt(1)](../../systemd-detect-virt.1.md)

.

`Architecture` contains a short ID string describing the architecture the systemd instance is running on. This follows the same vocabulary as `ConditionArchitectures=`.

`ControlGroup` contains the root control group path of this system manager. Note that the root path is encoded as the empty string here (not as `/`!), so that it can be appended to `/sys/fs/cgroup/systemd` easily. This value will be set to the empty string for the host instance and some other string for container instances.

`AccessSELinuxContext` contains the SELinux context that is used to control access to the unit. It's read from the unit file when it is loaded and cached until the service manager is reloaded. This property contains an empty string if SELinux is not used or if no label could be read (for example because the unit is not backed by a file on disk).

`SystemState` contains the current state of the system manager. The possible values are:

## `initializing`

The system is booting, and `basic.target` has not been reached yet.

## `starting`

The system is booting, and `basic.target` has been reached.

## `running`

The system has finished booting, and no units are in the failed state.

## `degraded`

The system has finished booting, but some units are in the failed state.

## `maintenance`

The system has finished booting, but it has been put in rescue or maintenance mode.

## `stopping`

The system is shutting down.
