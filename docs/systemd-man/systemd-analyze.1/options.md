---
title: "systemd-analyze(1): Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-analyze.html#Options"
license: "LGPL-2.1-or-later"
summary: "Analyze and debug system manager"
part_of: "systemd-analyze.1.md"
---

# systemd-analyze(1): Options

The following options are understood:

## `--system`

Operates on the system systemd instance. This is the implied default.

Added in version 209.

## `--user`

Operates on the user systemd instance.

Added in version 186.

## `--global`

Operates on the system-wide configuration for user systemd instance.

Added in version 238.

## `--order`, `--require`

When used in conjunction with the `dot` command (see above), selects which dependencies are shown in the dependency graph. If `--order` is passed, only dependencies of type `After=` or `Before=` are shown. If `--require` is passed, only dependencies of type `Requires=`, `Requisite=`, `BindsTo=`, `Wants=`, and `Conflicts=` are shown. If neither is passed, this shows dependencies of all these types.

Added in version 198.

## `--from-pattern=`, `--to-pattern=`

When used in conjunction with the `dot` command (see above), this selects which relationships are shown in the dependency graph. Both options require a [glob(7)](https://man7.org/linux/man-pages/man7/glob.7.html) pattern as an argument, which will be matched against the left-hand and the right-hand, respectively, nodes of a relationship.

Each of these can be used more than once, in which case the unit name must match one of the values. When tests for both sides of the relation are present, a relation must pass both tests to be shown. When patterns are also specified as positional arguments, they must match at least one side of the relation. In other words, patterns specified with those two options will trim the list of edges matched by the positional arguments, if any are given, and fully determine the list of edges shown otherwise.

Added in version 201.

## `--fuzz=timespan`

When used in conjunction with the `critical-chain` command (see above), also show units, which finished *`timespan`* earlier, than the latest unit in the same level. The unit of *`timespan`* is seconds unless specified with a different unit, e.g. "50ms".

Added in version 203.

## `--man=no`

Do not invoke [man(1)](https://man7.org/linux/man-pages/man1/man.1.html) to verify the existence of man pages listed in `Documentation=`.

Added in version 235.

## `--generators`

Invoke unit generators, see [systemd.generator(7)](../systemd.generator.7.md). Some generators require root privileges. Under a normal user, running with generators enabled will generally result in some warnings.

Added in version 235.

## `--instance=NAME`

Specifies fallback instance name for template units. This will be used when one or more template units without an instance name (e.g. `foo@.service`) specified for `systemd-analyze condition` with `--unit=`, `systemd-analyze security`, and `systemd-analyze verify`. If unspecified, `test_instance` will be used.

Added in version 257.

## `--recursive-errors=MODE`

Control verification of units and their dependencies and whether `systemd-analyze verify` exits with a non-zero process exit status or not. With `yes`, return a non-zero process exit status when warnings arise during verification of either the specified unit or any of its associated dependencies. With `no`, return a non-zero process exit status when warnings arise during verification of only the specified unit. With `one`, return a non-zero process exit status when warnings arise during verification of either the specified unit or its immediate dependencies. If this option is not specified, zero is returned as the exit status regardless whether warnings arise during verification or not.

Added in version 250.

## `--root=PATH`

With `cat-config`, `verify`, `condition`, `unit-gdb`, and `security` when used with `--offline=`, operate on files underneath the specified root path *`PATH`*.

Added in version 239.

## `--image=PATH`

With `cat-config`, `verify`, `condition` and `security` when used with `--offline=`, operate on files inside the specified image path *`PATH`*.

Added in version 250.

## `--image-policy=policy`

Takes an image policy string as argument, as per [systemd.image-policy(7)](../systemd.image-policy.7.md). The policy is enforced when operating on the disk image specified via `--image=`, see above. If not specified, defaults to the `*` policy, i.e. all recognized file systems in the image are used.

## `--offline=BOOL`

With `security`, perform an offline security review of the specified unit files, i.e. does not have to rely on PID 1 to acquire security information for the files like the `security` verb when used by itself does. This means that `--offline=` can be used with `--root=` and `--image=` as well. If a unit's overall exposure level is above that set by `--threshold=` (default value is 100), `--offline=` will return an error.

Added in version 250.

## `--profile=PATH`

With `security` `--offline=`, takes into consideration the specified portable profile when assessing unit settings. The profile can be passed by name, in which case the well-known system locations will be searched, or it can be the full path to a specific drop-in file.

Added in version 250.

## `--threshold=NUMBER`

With `security`, allow the user to set a custom value to compare the overall exposure level with, for the specified unit files. If a unit's overall exposure level, is greater than that set by the user, `security` will return an error. `--threshold=` can be used with `--offline=` as well and its default value is 100.

Added in version 250.

## `--security-policy=PATH`

With `security`, allow the user to define a custom set of requirements formatted as a JSON file against which to compare the specified unit file(s) and determine their overall exposure level to security threats.

**Table 1. Accepted Assessment Test Identifiers**

| Assessment Test Identifier |
| --- |
| UserOrDynamicUser |
| SupplementaryGroups |
| PrivateMounts |
| PrivateDevices |
| PrivateTmp |
| PrivateNetwork |
| PrivateUsers |
| ProtectControlGroups |
| ProtectKernelModules |
| ProtectKernelTunables |
| ProtectKernelLogs |
| ProtectClock |
| ProtectHome |
| ProtectHostname |
| ProtectSystem |
| RootDirectoryOrRootImage |
| LockPersonality |
| MemoryDenyWriteExecute |
| NoNewPrivileges |
| CapabilityBoundingSet_CAP_SYS_ADMIN |
| CapabilityBoundingSet_CAP_SET_UID_GID_PCAP |
| CapabilityBoundingSet_CAP_SYS_PTRACE |
| CapabilityBoundingSet_CAP_SYS_TIME |
| CapabilityBoundingSet_CAP_NET_ADMIN |
| CapabilityBoundingSet_CAP_SYS_RAWIO |
| CapabilityBoundingSet_CAP_SYS_MODULE |
| CapabilityBoundingSet_CAP_AUDIT |
| CapabilityBoundingSet_CAP_SYSLOG |
| CapabilityBoundingSet_CAP_SYS_NICE_RESOURCE |
| CapabilityBoundingSet_CAP_MKNOD |
| CapabilityBoundingSet_CAP_CHOWN_FSETID_SETFCAP |
| CapabilityBoundingSet_CAP_DAC_FOWNER_IPC_OWNER |
| CapabilityBoundingSet_CAP_KILL |
| CapabilityBoundingSet_CAP_NET_BIND_SERVICE_BROADCAST_RAW |
| CapabilityBoundingSet_CAP_SYS_BOOT |
| CapabilityBoundingSet_CAP_MAC |
| CapabilityBoundingSet_CAP_LINUX_IMMUTABLE |
| CapabilityBoundingSet_CAP_IPC_LOCK |
| CapabilityBoundingSet_CAP_SYS_CHROOT |
| CapabilityBoundingSet_CAP_BLOCK_SUSPEND |
| CapabilityBoundingSet_CAP_WAKE_ALARM |
| CapabilityBoundingSet_CAP_LEASE |
| CapabilityBoundingSet_CAP_SYS_TTY_CONFIG |
| CapabilityBoundingSet_CAP_BPF |
| UMask |
| KeyringMode |
| ProtectProc |
| ProcSubset |
| NotifyAccess |
| RemoveIPC |
| Delegate |
| RestrictRealtime |
| RestrictSUIDSGID |
| RestrictNamespaces_user |
| RestrictNamespaces_mnt |
| RestrictNamespaces_ipc |
| RestrictNamespaces_pid |
| RestrictNamespaces_cgroup |
| RestrictNamespaces_uts |
| RestrictNamespaces_net |
| RestrictAddressFamilies_AF_INET_INET6 |
| RestrictAddressFamilies_AF_UNIX |
| RestrictAddressFamilies_AF_NETLINK |
| RestrictAddressFamilies_AF_PACKET |
| RestrictAddressFamilies_OTHER |
| SystemCallArchitectures |
| SystemCallFilter_swap |
| SystemCallFilter_obsolete |
| SystemCallFilter_clock |
| SystemCallFilter_cpu_emulation |
| SystemCallFilter_debug |
| SystemCallFilter_mount |
| SystemCallFilter_module |
| SystemCallFilter_raw_io |
| SystemCallFilter_reboot |
| SystemCallFilter_privileged |
| SystemCallFilter_resources |
| IPAddressDeny |
| DeviceAllow |
| AmbientCapabilities |

See example "JSON Policy" below.

Added in version 250.

## `--json=MODE`

With the `security` command, generate a JSON formatted output of the security analysis table. The format is a JSON array with objects containing the following fields: `set` which indicates if the setting has been enabled or not, `name` which is what is used to refer to the setting, `json_field` which is the JSON compatible identifier of the setting, `description` which is an outline of the setting state, and `exposure` which is a number in the range 0.0…10.0, where a higher value corresponds to a higher security threat. The JSON version of the table is printed to standard output. The *`MODE`* passed to the option can be one of three: `off` which is the default, `pretty` and `short` which respectively output a prettified or shorted JSON version of the security table. With the `plot` command, generate a JSON formatted output of the raw time data. The format is a JSON array with objects containing the following fields: `name` which is the unit name, `activated` which is the time after startup the service was activated, `activating` which is how long after startup the service was initially started, `time` which is how long the service took to activate from when it was initially started, `deactivated` which is the time after startup that the service was deactivated, `deactivating` which is the time after startup that the service was initially told to deactivate.

Added in version 250.

## `--iterations=NUMBER`

When used with the `calendar` command, show the specified number of iterations the specified calendar expression will elapse next. Defaults to 1.

Added in version 242.

## `--base-time=TIMESTAMP`

When used with the `calendar` command, show next iterations relative to the specified point in time. If not specified, defaults to the current time.

Added in version 244.

## `--unit=UNIT`

When used with the `condition` command, evaluate all the `Condition*=...` and `Assert*=...` assignments in the specified unit file. The full unit search path is formed by combining the directories for the specified unit with the usual unit load paths. The variable `$SYSTEMD_UNIT_PATH` is supported, and may be used to replace or augment the compiled in set of unit load paths; see [systemd.unit(5)](../systemd.unit.5.md). All units files present in the directory containing the specified unit will be used in preference to the other paths. If a template unit without an instance name is specified (e.g. `foo@.service`), `test_instance` will be used as the instance name, which can be controlled by `--instance=` option.

Added in version 250.

## `--table`

When used with the `plot` command, the raw time data is output in a table.

Added in version 253.

## `--no-legend`

When used with the `plot` command in combination with either `--table` or `--json=`, no legends or hints are included in the output.

Added in version 253.

## `-H`, `--host=`

Execute the operation remotely. Specify a hostname, or a username and hostname separated by `@`, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by `:`, and then a container name, separated by `/`, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with `machinectl -H HOST`. Put IPv6 addresses in brackets.

## `-M`, `--machine=`

Execute operation on a local container. Specify a container name to connect to, optionally prefixed by a user name to connect as and a separating `@` character. If the special string `.host` is used in place of the container name, a connection to the local system is made (which is useful to connect to a specific user's user bus: `--user --machine=lennart@.host`). If the `@` syntax is not used, the connection is made as root user. If the `@` syntax is used either the left hand side or the right hand side may be omitted (but not both) in which case the local user name and `.host` are implied.

## `-q`, `--quiet`

Suppress hints and other non-essential output.

Added in version 250.

## `--tldr`

With `cat-config`, only print the "interesting" parts of the configuration files, skipping comments and empty lines and section headers followed only by comments and empty lines.

Added in version 255.

## `--scale-svg=FACTOR`

When used with the `plot` command, the x-axis of the plot can be stretched by FACTOR (default: 1.0).

Added in version 257.

## `--detailed`

When used with the `plot` command, activation timestamps details can be seen in SVG plot.

Added in version 257.

## `--drm-device=PATH`

When provided with the `chid` command, use this sysfs path to a DRM device to fetch EDID from. Example: `/sys/class/drm/card1-HDMI-A-1/`

Added in version 258.

## `--debugger=DEBUGGER`

Use the given debugger for the `unit-gdb` command. If not given and `$SYSTEMD_DEBUGGER` is unset, then [gdb(1)](https://man7.org/linux/man-pages/man1/gdb.1.html) will be used.

Added in version 258.

## `-A ARGS`, `--debugger-arguments=ARGS`

Pass the given *`ARGS`* as extra command line arguments to the debugger.

Added in version 258.

## `-h`, `--help`

Print a short help text and exit.

## `--version`

Print a short version string and exit.

## `--no-pager`

Do not pipe output into a pager.
