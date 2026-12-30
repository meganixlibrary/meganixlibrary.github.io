---
title: "org.freedesktop.systemd1(5): The Manager Object: Methods"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Methods"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5/the-manager-object.md"
---

# org.freedesktop.systemd1(5): The Manager Object: Methods

Note that many of the methods exist twice: once on the `Manager` object and once on the respective unit objects. This is to optimize access times so that methods that belong to unit objects do not have to be called with a resolved unit path, but can be called with only the unit id, too.

`GetUnit()` may be used to get the unit object path for a unit name. It takes the unit name and returns the object path. If a unit has not been loaded yet by this name this method will fail.

`GetUnitByPID()` may be used to get the unit object path of the unit a process ID belongs to. It takes a UNIX PID and returns the object path. The PID must refer to an existing system process. `GetUnitByPIDFD()` may be used to query with a Linux PIDFD (see: [pidfd_open(2)](https://man7.org/linux/man-pages/man2/pidfd_open.2.html)) instead of a PID, which is safer as UNIX PIDs can be recycled. The latter method returns the unit id and the invocation id together with the unit object path.

`LoadUnit()` is similar to `GetUnit()` but will load the unit from disk if possible.

`StartUnit()` enqueues a start job and possibly depending jobs. It takes the unit to activate and a mode string as arguments. The mode needs to be one of `replace`, `fail`, `isolate`, `ignore-dependencies`, or `ignore-requirements`. If `replace`, the method will start the unit and its dependencies, possibly replacing already queued jobs that conflict with it. If `fail`, the method will start the unit and its dependencies, but will fail if this would change an already queued job. If `isolate`, the method will start the unit in question and terminate all units that are not dependencies of it. If `ignore-dependencies`, it will start a unit but ignore all its dependencies. If `ignore-requirements`, it will start a unit but only ignore the requirement dependencies. It is not recommended to make use of the latter two options. On reply, if successful, this method returns the newly created job object which has been enqueued for asynchronous activation. Callers that want to track the outcome of the actual start operation need to monitor the result of this job. This can be achieved in a race-free manner by first subscribing to the `JobRemoved()` signal, then calling `StartUnit()` and using the returned job object to filter out unrelated `JobRemoved()` signals, until the desired one is received, which will then carry the result of the start operation.

`StartUnitReplace()` is similar to `StartUnit()` but replaces a job that is queued for one unit by a job for another unit.

`StartUnitWithFlags()` is similar to `StartUnit()` but allows the caller to pass an extra `flags` parameter, which does not support any flags for now, and is reserved for future extensions.

`StopUnit()` is similar to `StartUnit()` but stops the specified unit rather than starting it. Note that the `isolate` mode is invalid for this method.

`ReloadUnit()`, `RestartUnit()`, `TryRestartUnit()`, `ReloadOrRestartUnit()`, or `ReloadOrTryRestartUnit()` may be used to restart and/or reload a unit. These methods take similar arguments as `StartUnit()`. Reloading is done only if the unit is already running and fails otherwise. If a service is restarted that is not running, it will be started unless the "Try" flavor is used in which case a service that is not running is not affected by the restart. The "ReloadOrRestart" flavors attempt a reload if the unit supports it and use a restart otherwise.

`EnqueueUnitJob()` is similar to the various `StartUnit()`/`StopUnit()`/`RestartUnit()` methods above, but provides a unified interface that operates on a single unit. The `job_type` argument selects the job type and is one of `start`, `stop`, `reload`, `restart`, `try-restart`, `reload-or-restart` or `reload-or-try-restart`. The `job_mode` argument matches the `mode` argument of `StartUnit()`. On reply the method returns the enqueued anchor job's numeric id and object path, the affected unit's id and object path, the job type actually queued (after type collapsing, e.g. `reload-or-restart` turns into `restart` or `reload`), and an array of additional jobs that were enqueued as part of the same transaction in order to satisfy dependencies.

`EnqueueUnitJobMany()` is similar to `EnqueueUnitJob()`, but operates on multiple units at once. All requested units are enqueued in a single transaction, which is necessary in order to properly honour `After=`/`Before=` ordering between units passed in the same call regardless of their order in the array. The `job_type` argument is applied to each of the listed units, including the magic values `reload-or-restart` and `reload-or-try-restart` which are resolved per unit (units that support reloading get a reload job, others get a restart). The `flags` argument does not support any flags for now and must be passed as `0`; it is reserved for future extensions. On reply the method returns an array of tuples describing the anchor job that was enqueued for each requested unit: the numeric job id, the job object path, the unit id, the unit object path, and the job type that was actually queued. Note that the order of tuples in the reply is unspecified and may not correspond to the order of the input array.

`EnqueueMarkedJobs()` creates reload/restart jobs for units which have been appropriately marked, see `Markers` property above. This is equivalent to calling `TryRestartUnit()` or `ReloadOrTryRestartUnit()` for the marked units.

`BindMountUnit()` can be used to bind mount new files or directories into a running service mount namespace. If supported by the kernel, any prior mount on the selected target will be replaced by the new mount. If not supported, any prior mount will be over-mounted, but remain pinned and inaccessible.

`MountImageUnit()` can be used to mount new images into a running service mount namespace. If supported by the kernel, any prior mount on the selected target will be replaced by the new mount. If not supported, any prior mount will be over-mounted, but remain pinned and inaccessible.

`KillUnit()` may be used to kill (i.e. send a signal to) all processes of a unit. It takes the unit `name`, an enum `who` and a UNIX `signal` number to send. The `who` enum is one of `main`, `control`, `cgroup` or `all`. If `main`, only the main process of the unit is killed. If `control`, only the control process of the unit is killed. If `cgroup` is specified only the processes in the control group of the unit are killed, which might or might not include the main and control processes too. If `all`, all processes are killed, i.e. the main process, the control process and those in the control group. A `control` process is for example a process that is configured via `ExecStop=` and is spawned in parallel to the main daemon process in order to shut it down. The value may be suffixed by `-fail` in which case the operation will fail of no matching process was found (otherwise it will return successfully, executing no operation).

`KillUnitSubgroup()` is just like `KillUnit()` but takes an additional path argument that selects a sub-control group of the unit's control group. Only processes in that subgroup are killed. The path my be specified with our without leading `/`, in both cases it is taken relatively to the unit's control group. If the subgroup path is specified as an empty string or as `/` it has the same effect as `KillUnit()`. If it is specified as anything else the `whom` parameter must be set to either `cgroup` or `cgroup-fail`.

`QueueSignalUnit()` is similar to `KillUnit()` but may be used to enqueue a POSIX Realtime Signal (i.e. `SIGRTMIN+…` and `SIGRTMAX-…`) to the selected process(es). Takes the same parameters as `KillUnit()` with one additional argument: an integer that is passed in the `sival_int` value accompanying the queued signal. See [sigqueue(3)](https://man7.org/linux/man-pages/man3/sigqueue.3.html) for details.

`GetJob()` returns the job object path for a specific job, identified by its id.

`CancelJob()` cancels a specific job identified by its numeric ID. This operation is also available in the `Cancel()` method of Job objects (see below) and exists primarily to reduce the necessary round trips to execute this operation. Note that this will not have any effect on jobs whose execution has already begun.

`ClearJobs()` flushes the job queue, removing all jobs that are still queued. Note that this does not have any effect on jobs whose execution has already begun. It only flushes jobs that are queued and have not yet begun execution.

`ResetFailedUnit()` resets the "failed" state of a specific unit.

`SetShowStatus()` configures the display of status messages during bootup and shutdown. The `mode` parameter can be set to any value that's valid for the `systemd.show_status` kernel parameter. For more information about `systemd.show_status`, see [systemd(1)](https://man7.org/linux/man-pages/man1/systemd.1.html). The `mode` parameter can also be set to an empty string. When `mode` is set to an empty string, `SetShowStatus()` will reset `ShowStatus` back to its original value. You can use `SetShowStatus()` create a service that does something like this:

1. Send a D-Bus message that will turn off status messages.
2. Block until a reply to that message is received.
3. Print multiple lines without being interrupted by status messages.
4. Send a D-Bus message that will reset `ShowStatus` back to its original value.

`ResetFailed()` resets the "failed" state of all units.

`ListUnits()` returns an array of all currently loaded units. Note that units may be known by multiple names at the same time, and hence there might be more unit names loaded than actual units behind them. The array consists of structures with the following elements:

- The primary unit name as string
- The human-readable description string
- The load state (i.e. whether the unit file has been loaded successfully)
- The active state (i.e. whether the unit is currently started or not)
- The sub state (a more fine-grained version of the active state that is specific to the unit type, which the active state is not)
- A unit that is being followed in its state by this unit, if there is any, otherwise the empty string.
- The unit object path
- If there is a job queued for the job unit, the numeric job id, 0 otherwise
- The job type as string
- The job object path

`ListJobs()` returns an array with all currently queued jobs. Returns an array consisting of structures with the following elements:

- The numeric job id
- The primary unit name for this job
- The job type as string
- The job state as string
- The job object path
- The unit object path

`Subscribe()` enables most bus signals to be sent out. Clients which are interested in signals need to call this method. Signals are only sent out if at least one client invoked this method. Note that this behavior is applied to all the signals that the object in `/org/freedesktop/systemd1` may emit, including the D-Bus standard `org.freedesktop.DBus.Properties.PropertiesChanged` signal and others that do not belong to the `org.freedesktop.systemd1` interface.

`Unsubscribe()` reverts the signal subscription that `Subscribe()` implements. It is not necessary to invoke `Unsubscribe()` as clients are tracked. Signals are no longer sent out as soon as all clients which previously asked for `Subscribe()` either closed their connection to the bus or invoked `Unsubscribe()`.

`Dump()` returns a text dump of the internal service manager state. This is a privileged, low-level debugging interface only. The returned string is supposed to be readable exclusively by developers, and not programmatically. There's no interface stability on the returned string guaranteed, and new fields may be added any time, and old fields removed. The general structure may be rearranged drastically between releases. This is exposed by [systemd-analyze(1)](../../systemd-analyze.1.md)'s `dump` command. Similarly, `DumpUnitsMatchingPatterns()` returns the internal state of units whose names match the glob expressions specified in the `patterns` argument. The `DumpByFileDescriptor()`/`DumpUnitsMatchingPatternsByFileDescriptor()` methods are identical to `Dump()`/`DumpUnitsMatchingPatterns()`, but return data serialized into a file descriptor (the client should read the text data from it until hitting EOF). Given the size limits on D-Bus messages and the possibly large size of the returned strings, `DumpByFileDescriptor()`/`DumpUnitsMatchingPatternsByFileDescriptor()` are usually the preferred interface, since it ensures the data can be passed reliably from the service manager to the client. Note though that they cannot work when communicating with the service manager remotely, as file descriptors are strictly local to a system. All the `Dump*()` methods are rate limited for unprivileged users.

`Reload()` may be invoked to reload all unit files.

`Reexecute()` may be invoked to reexecute the main manager process. It will serialize its state, reexecute, and deserizalize the state again. This is useful for upgrades and is a more comprehensive version of `Reload()`.

`Exit()` may be invoked to ask the manager to exit. This is not available for the system manager and is useful only for user session managers.

`Reboot()`, `PowerOff()`, `Halt()`, `KExec()` and `SoftReboot()` may be used to ask for immediate reboot, powering down, halt, kexec based reboot, or soft reboot of the system. Note that this does not shut down any services and immediately transitions into the later shutdown operation. These functions are normally only called as the last step of shutdown and should not be called directly. To shut down the machine, it is generally a better idea to invoke `Reboot()`, `RebootWithFlags()` or `PowerOff()` on the `systemd-logind` manager object; see [org.freedesktop.login1(5)](../../org.freedesktop.login1.5.md) for more information. `SoftReboot()` accepts an argument indicating the path for the root file system to activate for the next boot cycle. If an empty string is specified the `/run/nextroot/` path is used if it exists.

`SwitchRoot()` may be used to transition to a new root directory. This is intended to be used in the initrd, and also to transition from the host system into a shutdown initrd. The method takes two arguments: the new root directory (which needs to be specified) and an init binary path (which may be left empty, in which case it is automatically searched for). The state of the system manager will be serialized before the transition. After the transition, the manager binary on the main system is invoked and replaces the old PID 1. All state will then be deserialized.

`SetEnvironment()` may be used to alter the environment block that is passed to all spawned processes. It takes a string array of environment variable assignments. Any previously set environment variables will be overridden.

`UnsetEnvironment()` may be used to unset environment variables. It takes a string array of environment variable names. All variables specified will be unset (if they have been set previously) and no longer be passed to all spawned processes. This method has no effect for variables that were previously not set, but will not fail in that case.

`UnsetAndSetEnvironment()` is a combination of `UnsetEnvironment()` and `SetEnvironment()`. It takes two lists. The first list contains variables to unset, the second one contains assignments to set. If a variable is listed in both, the variable is set after this method returns, i.e. the set list overrides the unset list.

`ListUnitFiles()` returns an array of unit names and their enablement status. Note that `ListUnit()` returns a list of units currently loaded into memory, while `ListUnitFiles()` returns a list of unit *files* that were found on disk. Note that while most units are read directly from a unit file with the same name, some units are not backed by files and some files (templates) cannot directly be loaded as units but need to be instantiated instead.

`GetUnitFileState()` returns the current enablement status of a specific unit file.

`EnableUnitFiles()` may be used to enable one or more units in the system (by creating symlinks to them in `/etc/` or `/run/`). It takes a list of unit files to enable (either just file names or full absolute paths if the unit files are residing outside the usual unit search paths) and two booleans: the first controls whether the unit shall be enabled for runtime only (true, `/run/`), or persistently (false, `/etc/`). The second one controls whether symlinks pointing to other units shall be replaced if necessary. This method returns one boolean and an array of the changes made. The boolean signals whether the unit files contained any enablement information (i.e. an [Install] section). The changes array consists of structures with three strings: the type of the change (one of `symlink` or `unlink`), the file name of the symlink and the destination of the symlink. Note that most of the following calls return a changes list in the same format.

Similarly, `DisableUnitFiles()` disables one or more units in the system, i.e. removes all symlinks to them in `/etc/` and `/run/`.

The `EnableUnitFilesWithFlags()` and `DisableUnitFilesWithFlags()` take in options as flags instead of booleans to allow for extendability, defined as follows:

```
#define SD_SYSTEMD_UNIT_RUNTIME  (UINT64_C(1) << 0)
#define SD_SYSTEMD_UNIT_FORCE    (UINT64_C(1) << 1)
#define SD_SYSTEMD_UNIT_PORTABLE (UINT64_C(1) << 2)
```

`SD_SYSTEMD_UNIT_RUNTIME` will enable or disable the unit for runtime only, `SD_SYSTEMD_UNIT_FORCE` controls whether symlinks pointing to other units shall be replaced if necessary. `SD_SYSTEMD_UNIT_PORTABLE` will add or remove the symlinks in `/etc/systemd/system.attached` and `/run/systemd/system.attached`.

`DisableUnitFilesWithFlagsAndInstallInfo()` is similar to `DisableUnitFilesWithFlags()` and takes the same arguments, but returns a boolean to indicate whether the unit files contain any enablement information, like `EnableUnitFiles()`. The changes made are still returned in an array.

Similarly, `ReenableUnitFiles()` applies the changes to one or more units that would result from disabling and enabling the unit quickly one after the other in an atomic fashion. This is useful to apply updated [Install] information contained in unit files.

Similarly, `LinkUnitFiles()` links unit files (that are located outside of the usual unit search paths) into the unit search path.

Similarly, `PresetUnitFiles()` enables/disables one or more unit files according to the preset policy. See [systemd.preset(5)](../../systemd.preset.5.md) for more information.

Similarly, `MaskUnitFiles()` masks unit files and `UnmaskUnitFiles()` unmasks them again.

`SetDefaultTarget()` changes the `default.target` link. See [bootup(7)](../../bootup.7.md) for more information.

`GetDefaultTarget()` retrieves the name of the unit to which `default.target` is aliased.

`SetUnitProperties()` may be used to modify certain unit properties at runtime. Not all properties may be changed at runtime, but many resource management settings (primarily those listed in [systemd.resource-control(5)](../../systemd.resource-control.5.md)) may. The changes are applied instantly and stored on disk for future boots, unless `runtime` is true, in which case the settings only apply until the next reboot. `name` is the name of the unit to modify. `properties` are the settings to set, encoded as an array of property name and value pairs. Note that this is not a dictionary! Also note that when setting array properties with this method usually results in appending to the pre-configured array. To reset the configured arrays, set the property to an empty array first and then append to it.

`StartTransientUnit()` may be used to create and start a transient unit which will be released as soon as it is not running or referenced anymore or the system is rebooted. `name` is the unit name including its suffix and must be unique. `mode` is the same as in `StartUnit()`, `properties` contains properties of the unit, specified like in `SetUnitProperties()`. `aux` is currently unused and should be passed as an empty array. See the [New Control Group Interface](https://systemd.io/CONTROL_GROUP_INTERFACE) for more information how to make use of this functionality for resource control purposes.

`DumpUnitFileDescriptorStore()` returns an array with information about the file descriptors currently in the file descriptor store of the specified unit. This call is equivalent to `DumpFileDescriptorStore()` on the `org.freedesktop.systemd1.Service`. For further details, see below.

`CleanUnit()` deletes the configuration, state, logs, cache and runtime data directories and clear out the file descriptors store for the unit, as specified in the mask parameters. The possible values are `configuration`, `state`, `logs`, `cache`, `runtime`, `fdstore`, and `all`.

`RemoveSubgroupFromUnit()` removes a subcgroup belonging to a unit's cgroup. Takes three arguments: the unit name (if empty defaults to the caller's unit), a cgroup path (which must start start with a slash `/`), which is taken relative to the unit's cgroup, and a flags argument (which must be zero for now). This is primarily useful for unprivileged service managers to ask the system service manager for removal of subcgroups it manages, in case one was delegated to other UIDs.
