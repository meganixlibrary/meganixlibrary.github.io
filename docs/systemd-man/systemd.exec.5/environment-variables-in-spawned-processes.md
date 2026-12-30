---
title: "systemd.exec(5): Environment Variables in Spawned Processes"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Environment%20Variables%20in%20Spawned%20Processes"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Environment Variables in Spawned Processes

Processes started by the service manager are executed with an environment variable block assembled from multiple sources. Processes started by the system service manager generally do not inherit environment variables set for the service manager itself (but this may be altered via `PassEnvironment=`), but processes started by the user service manager instances generally do inherit all environment variables set for the service manager itself.

For each invoked process the list of environment variables set is compiled from the following sources:

- Variables globally configured for the service manager, using the `DefaultEnvironment=` setting in [systemd-system.conf(5)](../systemd-system.conf.5.md), the kernel command line option `systemd.setenv=` understood by [systemd(1)](../systemd.1.md), or via [systemctl(1)](../systemctl.1.md) `set-environment` verb.
- Variables defined by the service manager itself (see the list below).
- Variables set in the service manager's own environment variable block (subject to `PassEnvironment=` for the system service manager).
- Variables set via `Environment=` in the unit file.
- Variables read from files specified via `EnvironmentFile=` in the unit file.
- Variables set by any PAM modules in case `PAMName=` is in effect, cf. [pam_env(8)](https://man7.org/linux/man-pages/man8/pam_env.8.html).

If the same environment variable is set by multiple of these sources, the later source — according to the order of the list above — wins. Note that as the final step all variables listed in `UnsetEnvironment=` are removed from the compiled environment variable list, immediately before it is passed to the executed process. This unsetting happens after variable expansion in the command lines of `ExecStart=` and friends is performed, hence command line expansion is not affected by `UnsetEnvironment=`.

The general philosophy is to expose a small curated list of environment variables to processes. Services started by the system manager (PID 1) will be started, without additional service-specific configuration, with just a few environment variables. The user manager inherits environment variables as any other system service, but in addition may receive additional environment variables from PAM, and, typically, additional imported variables when the user starts a graphical session. It is recommended to keep the environment blocks in both the system and user managers lean. Importing all variables inherited by the graphical session or by one of the user shells is strongly discouraged.

Hint: `systemd-run -P env` and `systemd-run --user -P env` print the effective system and user service environment blocks.

## Environment Variables Set or Propagated by the Service Manager

The following environment variables are propagated by the service manager or generated internally for each invoked process:

### `$PATH`

Colon-separated list of directories to use when launching executables. `systemd` uses a fixed value of `/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin` in the system manager. In case of the user manager, a different path may be configured by the distribution. It is recommended to not rely on the order of entries, and have only one program with a given name in `$PATH`.

Added in version 208.

### `$LANG`

Locale. Can be set in [locale.conf(5)](https://man7.org/linux/man-pages/man5/locale.conf.5.html) or on the kernel command line (see [systemd(1)](../systemd.1.md) and [kernel-command-line(7)](../kernel-command-line.7.md)).

Added in version 208.

### `$USER`, `$LOGNAME`, `$HOME`, `$SHELL`

User name (twice), home directory, and the login shell. `$USER` is set unconditionally, while `$HOME`, `$LOGNAME`, and `$SHELL` are only set for the units that have `User=` set and `SetLoginEnvironment=` unset or set to true. For user services, these variables are typically inherited from the user manager itself. See [passwd(5)](http://linux.die.net/man/5/passwd).

Added in version 208.

### `$INVOCATION_ID`

Contains a randomized, unique 128-bit ID identifying each runtime cycle of the unit, formatted as 32 character hexadecimal string. A new ID is assigned each time the unit changes from an inactive state into an activating or active state, and may be used to identify this specific runtime cycle, in particular in data stored offline, such as the journal. The same ID is passed to all processes run as part of the unit.

Added in version 232.

### `$XDG_RUNTIME_DIR`

The directory to use for runtime objects (such as IPC objects) and volatile state. Set for all services run by the user `systemd` instance, as well as any system services that use `PAMName=` with a PAM stack that includes `pam_systemd`. See below and [pam_systemd(8)](../pam_systemd.8.md) for more information.

Added in version 208.

### `$RUNTIME_DIRECTORY`, `$STATE_DIRECTORY`, `$CACHE_DIRECTORY`, `$LOGS_DIRECTORY`, `$CONFIGURATION_DIRECTORY`

Absolute paths to the directories defined with `RuntimeDirectory=`, `StateDirectory=`, `CacheDirectory=`, `LogsDirectory=`, and `ConfigurationDirectory=` when those settings are used.

Added in version 244.

### `$CREDENTIALS_DIRECTORY`

An absolute path to the per-unit directory with credentials configured via `ImportCredential=`/`LoadCredential=`/`SetCredential=`. The directory is marked read-only and is placed in unswappable memory (if supported and permitted), and is only accessible to the UID associated with the unit via `User=` or `DynamicUser=` (and the superuser).

Added in version 247.

### `$TMPDIR`

The environment variable is set to `/tmp` when `PrivateTmp=disconnected` specified with `DefaultDependencies=no` and without `RootDirectory=/RootImage=` and `RequiresMountsFor=/WantsMountsFor=` for `/var/`. See explanation for `PrivateTmp=` above.

Added in version 258.

### `$MAINPID`

The UNIX process ID (PID) of the unit's main process if it is known. This is only set for control processes as invoked by `ExecReload=` and similar.

Added in version 209.

### `$MAINPIDFDID`

The 64bit inode ID of the file descriptor returned by [pidfd_open(3)](https://man7.org/linux/man-pages/man3/pidfd_open.3.html) for the main process (if supported). This is only set for control processes as invoked by `ExecReload=` and similar.

Added in version 258.

### `$MANAGERPID`

The PID of the per-user `systemd` service manager instance, set for processes spawned by it.

Added in version 208.

### `$MANAGERPIDFDID`

The `pidfd_open()` inode ID (see above) of the per-user `systemd` service manager instance, set for processes spawned by it.

Added in version 258.

### `$LISTEN_FDS`, `$LISTEN_PID`, `$LISTEN_PIDFDID`, `$LISTEN_FDNAMES`

Information about file descriptors passed to a service for socket activation. See [sd_listen_fds(3)](../sd_listen_fds.3.md).

Added in version 208.

### `$NOTIFY_SOCKET`

The socket `sd_notify()` talks to. See [sd_notify(3)](../sd_notify.3.md).

Added in version 229.

### `$WATCHDOG_PID`, `$WATCHDOG_USEC`

Information about watchdog keep-alive notifications. See [sd_watchdog_enabled(3)](../sd_watchdog_enabled.3.md).

Added in version 229.

### `$SYSTEMD_EXEC_PID`

The PID of the unit process (e.g. process invoked by `ExecStart=`). The child process can use this information to determine whether the process is directly invoked by the service manager or indirectly as a child of another process by comparing this value with the current PID (similarly to the scheme used in [sd_listen_fds(3)](../sd_listen_fds.3.md) with `$LISTEN_PID` and `$LISTEN_FDS`).

Added in version 248.

### `$TERM`

Terminal type, set only for units connected to a terminal (`StandardInput=tty`, `StandardOutput=tty`, or `StandardError=tty`). See [termcap(5)](https://man7.org/linux/man-pages/man5/termcap.5.html).

Added in version 209.

### `$LOG_NAMESPACE`

Contains the name of the selected logging namespace when the `LogNamespace=` service setting is used.

Added in version 246.

### `$JOURNAL_STREAM`

If the standard output or standard error output of the executed processes are connected to the journal (for example, by setting `StandardError=journal`) `$JOURNAL_STREAM` contains the device and inode numbers of the connection file descriptor, formatted in decimal, separated by a colon (`:`). This permits invoked processes to safely detect whether their standard output or standard error output are connected to the journal. The device and inode numbers of the file descriptors should be compared with the values set in the environment variable to determine whether the process output is still connected to the journal. Note that it is generally not sufficient to only check whether `$JOURNAL_STREAM` is set at all as services might invoke external processes replacing their standard output or standard error output, without unsetting the environment variable.

If both standard output and standard error of the executed processes are connected to the journal via a stream socket, this environment variable will contain information about the standard error stream, as that's usually the preferred destination for log data. (Note that typically the same stream is used for both standard output and standard error, hence very likely the environment variable contains device and inode information matching both stream file descriptors.)

This environment variable is primarily useful to allow services to optionally upgrade their used log protocol to the native journal protocol (using [sd_journal_print(3)](../sd_journal_print.3.md) and other functions) if their standard output or standard error output is connected to the journal anyway, thus enabling delivery of structured metadata along with logged messages.

Added in version 231.

### `$SERVICE_RESULT`

Only used for the service unit type. This environment variable is passed to all `ExecStop=` and `ExecStopPost=` processes, and encodes the service "result". Currently, the following values are defined:

**Table 6. Defined `$SERVICE_RESULT` values**

| Value | Meaning |
| --- | --- |
| `success` | The service ran successfully and exited cleanly. |
| `protocol` | A protocol violation occurred: the service did not take the steps required by its unit configuration (specifically what is configured in its `Type=` setting). |
| `timeout` | One of the steps timed out. |
| `exit-code` | Service process exited with a non-zero exit code; see `$EXIT_CODE` below for the actual exit code returned. |
| `signal` | A service process was terminated abnormally by a signal, without dumping core. See `$EXIT_CODE` below for the actual signal causing the termination. |
| `core-dump` | A service process terminated abnormally with a signal and dumped core. See `$EXIT_CODE` below for the signal causing the termination. |
| `watchdog` | Watchdog keep-alive ping was enabled for the service, but the deadline was missed. |
| `exec-condition` | Service did not run because `ExecCondition=` failed (that is its command exited with an exit status of 1 through 254 (inclusive)). |
| `oom-kill` | A service process was terminated by the Out-Of-Memory (OOM) killer. |
| `start-limit-hit` | A start limit was defined for the unit and it was hit, causing the unit to fail to start. See [systemd.unit(5)](../systemd.unit.5.md)'s `StartLimitIntervalSec=` and `StartLimitBurst=` for details. |
| `resources` | A catch-all condition in case a system operation failed. |

This environment variable is useful to monitor failure or successful termination of a service. Even though this variable is available in both `ExecStop=` and `ExecStopPost=`, it is usually a better choice to place monitoring tools in the latter, as the former is only invoked for services that managed to start up correctly, and the latter covers both services that failed during their start-up and those which failed during their runtime.

Added in version 232.

### `$EXIT_CODE`, `$EXIT_STATUS`

Only defined for the service unit type. These environment variables are passed to all `ExecStop=`, `ExecStopPost=` processes and contain exit status/code information of the main process of the service. For the precise definition of the exit code and status, see [wait(2)](https://man7.org/linux/man-pages/man2/wait.2.html). `$EXIT_CODE` is one of `exited`, `killed`, `dumped`. `$EXIT_STATUS` contains the numeric exit code formatted as string if `$EXIT_CODE` is `exited`, and the signal name in all other cases. Note that these environment variables are only set if the service manager succeeded to start and identify the main process of the service.

**Table 7. Summary of possible service result variable values**

| `$SERVICE_RESULT` | `$EXIT_CODE` | `$EXIT_STATUS` |
| --- | --- | --- |
| `success` | `killed` | `HUP`, `INT`, `TERM`, `PIPE` |
| `success` | `exited` | `0` |
| `protocol` | not set | not set |
| `protocol` | `exited` | `0` |
| `timeout` | `killed` | `TERM`, `KILL` |
| `timeout` | `exited` | `0`, `1`, `2`, `3`, …, `255` |
| `exit-code` | `exited` | `1`, `2`, `3`, …, `255` |
| `signal` | `killed` | `HUP`, `INT`, `KILL`, … |
| `core-dump` | `dumped` | `ABRT`, `SEGV`, `QUIT`, … |
| `watchdog` | `dumped` | `ABRT` |
| `watchdog` | `killed` | `TERM`, `KILL` |
| `watchdog` | `exited` | `0`, `1`, `2`, `3`, …, `255` |
| `exec-condition` | `exited` | `1`, `2`, `3`, `4`, …, `254` |
| `oom-kill` | `killed` | `TERM`, `KILL` |
| `start-limit-hit` | not set | not set |
| `resources` | any of the above | any of the above |
| Note: the process may be also terminated by a signal not sent by systemd. In particular the process may send an arbitrary signal to itself in a handler for any of the non-maskable signals. Nevertheless, in the `timeout` and `watchdog` rows above only the signals that systemd sends have been included. Moreover, using `SuccessExitStatus=` additional exit statuses may be declared to indicate clean termination, which is not reflected by this table. |  |  |

Added in version 232.

### `$MONITOR_SERVICE_RESULT`, `$MONITOR_EXIT_CODE`, `$MONITOR_EXIT_STATUS`, `$MONITOR_INVOCATION_ID`, `$MONITOR_UNIT`

Only defined for the service unit type. Those environment variables are passed to all `ExecStart=` and `ExecStartPre=` processes which run in services triggered by `OnFailure=` or `OnSuccess=` dependencies.

Variables `$MONITOR_SERVICE_RESULT`, `$MONITOR_EXIT_CODE` and `$MONITOR_EXIT_STATUS` take the same values as for `ExecStop=` and `ExecStopPost=` processes. Variables `$MONITOR_INVOCATION_ID` and `$MONITOR_UNIT` are set to the invocation id and unit name of the service which triggered the dependency.

Note that when multiple services specify the same unit as their `OnFailure=` or `OnSuccess=` handler, those variables will *not* be passed. Consider using a template handler unit for that case instead: `OnFailure=handler@%n.service` for non-templated units, or `OnFailure=handler@%p-%i.service` for templated units.

Added in version 251.

### `$PIDFILE`

The path to the configured PID file, in case the process is forked off on behalf of a service that uses the `PIDFile=` setting, see [systemd.service(5)](../systemd.service.5.md) for details. Service code may use this environment variable to automatically generate a PID file at the location configured in the unit file. This field is set to an absolute path in the file system.

Added in version 242.

### `$REMOTE_ADDR`, `$REMOTE_PORT`

If this is a unit started via per-connection socket activation (i.e. via a socket unit with `Accept=yes`), these environment variables contain information about the remote peer of the socket connection.

For IPv4 and IPv6 connections, `$REMOTE_ADDR` contains the IP address, and `$REMOTE_PORT` contains the port number of the remote peer.

For `AF_UNIX` socket connections, `$REMOTE_ADDR` contains either the remote socket's file system path starting with a slash (`/`), its address in the abstract namespace starting with an at symbol (`@`), or is unset in case of an unnamed socket. `$REMOTE_PORT` is not set for `AF_UNIX` sockets.

Added in version 220.

### `$SO_COOKIE`

If this is a unit started via per-connection socket activation (i.e. via a socket unit with `Accept=yes`), this environment variable contains the Linux socket cookie, formatted as decimal integer. The socket cookie can otherwise be acquired via [getsockopt(7)](https://man7.org/linux/man-pages/man7/getsockopt.7.html).

Added in version 258.

### `$TRIGGER_UNIT`, `$TRIGGER_PATH`, `$TRIGGER_TIMER_REALTIME_USEC`, `$TRIGGER_TIMER_MONOTONIC_USEC`

If the unit was activated dynamically (e.g.: a corresponding path unit or timer unit), the unit that triggered it and other type-dependent information will be passed via these variables. Note that this information is provided in a best-effort way. For example, multiple triggers happening one after another will be coalesced and only one will be reported, with no guarantee as to which one it will be. Because of this, in most cases this variable will be primarily informational, i.e. useful for debugging purposes, is lossy, and should not be relied upon to propagate a comprehensive reason for activation.

Added in version 252.

### `$MEMORY_PRESSURE_WATCH`, `$MEMORY_PRESSURE_WRITE`

If memory pressure monitoring is enabled for this service unit, the path to watch and the data to write into it. See [Resource Pressure Handling](https://systemd.io/PRESSURE) for details about these variables and the service protocol data they convey.

Added in version 254.

### `$CPU_PRESSURE_WATCH`, `$CPU_PRESSURE_WRITE`

If CPU pressure monitoring is enabled for this service unit, the path to watch and the data to write into it. See [Resource Pressure Handling](https://systemd.io/PRESSURE) for details about these variables and the service protocol data they convey.

Added in version 261.

### `$IO_PRESSURE_WATCH`, `$IO_PRESSURE_WRITE`

If IO pressure monitoring is enabled for this service unit, the path to watch and the data to write into it. See [Resource Pressure Handling](https://systemd.io/PRESSURE) for details about these variables and the service protocol data they convey.

Added in version 261.

### `$FDSTORE`

The maximum number of file descriptors that may be stored in the manager for the service. This variable is set when the file descriptor store is enabled for the service, i.e. `FileDescriptorStoreMax=` is set to a non-zero value (see [systemd.service(5)](../systemd.service.5.md) for details). Applications may check this environment variable before sending file descriptors to the service manager via [sd_pid_notify_with_fds(3)](../sd_notify.3.md).

Added in version 254.

### `$DEBUG_INVOCATION`

If `RestartMode=debug` is set, and a previous attempt at starting the unit failed, this variable will be passed to the service to indicate that additional logging should be enabled at startup. See [systemd.service(5)](../systemd.service.5.md) for more details.

Added in version 257.

For system services, when `PAMName=` is enabled and `pam_systemd` is part of the selected PAM stack, additional environment variables defined by systemd may be set for services. Specifically, these are `$XDG_SEAT`, `$XDG_VTNR`, see [pam_systemd(8)](../pam_systemd.8.md) for details.
