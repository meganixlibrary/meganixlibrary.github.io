---
title: "systemd.resource-control(5): Options: Memory Pressure Control"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Memory%20Pressure%20Control"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5/options.md"
---

# systemd.resource-control(5): Options: Memory Pressure Control

## `ManagedOOMSwap=auto|kill`, `ManagedOOMMemoryPressure=auto|kill`

Specifies how [systemd-oomd.service(8)](../../systemd-oomd.service.8.md) will act on this unit's cgroups. Defaults to `auto`.

When set to `kill`, the unit becomes a candidate for monitoring by `systemd-oomd`. If the cgroup passes the limits set by [oomd.conf(5)](../../oomd.conf.5.md) or the unit configuration, `systemd-oomd` will select a descendant cgroup and send `SIGKILL` to all of the processes under it. You can find more details on candidates and kill behavior at [systemd-oomd.service(8)](../../systemd-oomd.service.8.md) and [oomd.conf(5)](../../oomd.conf.5.md).

Setting either of these properties to `kill` will also result in `After=` and `Wants=` dependencies on `systemd-oomd.service` unless `DefaultDependencies=no`.

When set to `auto`, `systemd-oomd` will not actively use this cgroup's data for monitoring and detection. However, if an ancestor cgroup has one of these properties set to `kill`, a unit with `auto` can still be a candidate for `systemd-oomd` to terminate.

Added in version 247.

## `ManagedOOMMemoryPressureLimit=`

Overrides the default memory pressure limit set by [oomd.conf(5)](../../oomd.conf.5.md) for the cgroup of this unit. Takes a percentage value between 0% and 100%, inclusive. Defaults to 0%, which means to use the default set by [oomd.conf(5)](../../oomd.conf.5.md). This property is ignored unless `ManagedOOMMemoryPressure=``kill`.

Added in version 247.

## `ManagedOOMMemoryPressureDurationSec=`

Overrides the default memory pressure duration set by [oomd.conf(5)](../../oomd.conf.5.md) for the cgroup of this unit. The specified value supports a time unit such as `ms` or `μs`, see [systemd.time(7)](../../systemd.time.7.md) for details on the permitted syntax. Must be set to either empty or a value of at least 1s. Defaults to empty, which means to use the default set by [oomd.conf(5)](../../oomd.conf.5.md). This property is ignored unless `ManagedOOMMemoryPressure=``kill`.

Added in version 257.

## `ManagedOOMPreference=none|avoid|omit`

Allows deprioritizing or omitting this unit's cgroup as a candidate when `systemd-oomd` needs to act. Requires support for extended attributes (see [xattr(7)](https://man7.org/linux/man-pages/man7/xattr.7.html)) in order to use `avoid` or `omit`.

When calculating candidates to relieve swap usage, `systemd-oomd` will only respect these extended attributes if the unit's cgroup is owned by root.

When calculating candidates to relieve memory pressure, `systemd-oomd` will only respect these extended attributes if the unit's cgroup is owned by root, or if the unit's cgroup owner, and the owner of the monitored ancestor cgroup are the same. For example, if `systemd-oomd` is calculating candidates for `-.slice`, then extended attributes set on descendants of `/user.slice/user-1000.slice/user@1000.service/` will be ignored because the descendants are owned by UID 1000, and `-.slice` is owned by UID 0. But, if calculating candidates for `/user.slice/user-1000.slice/user@1000.service/`, then extended attributes set on the descendants would be respected.

If this property is set to `avoid`, the service manager will convey this to `systemd-oomd`, which will only select this cgroup if there are no other viable candidates.

If this property is set to `omit`, the service manager will convey this to `systemd-oomd`, which will ignore this cgroup as a candidate and will not perform any actions on it.

It is recommended to use `avoid` and `omit` sparingly, as it can adversely affect `systemd-oomd`'s kill behavior. Also note that these extended attributes are not applied recursively to cgroups under this unit's cgroup.

Defaults to `none` which means `systemd-oomd` will rank this unit's cgroup as defined in [systemd-oomd.service(8)](../../systemd-oomd.service.8.md) and [oomd.conf(5)](../../oomd.conf.5.md).

Added in version 248.

## `OOMRules=`

Takes a space-separated list of OOM ruleset names. The rulesets are defined in `.oomrule` files placed in `/etc/systemd/oomd/rules.d/`, `/run/systemd/oomd/rules.d/`, `/usr/local/lib/systemd/oomd/rules.d/`, or `/usr/lib/systemd/oomd/rules.d/`. When set, [systemd-oomd.service(8)](../../systemd-oomd.service.8.md) will monitor this unit's cgroup and evaluate the specified rulesets against it. Each ruleset defines conditions (such as memory pressure or swap usage thresholds) and an action to take when those conditions are met. See [oomd.conf(5)](../../oomd.conf.5.md) for details on the available ruleset options.

Setting this property will also result in `After=` and `Wants=` dependencies on `systemd-oomd.service` unless `DefaultDependencies=no`.

Defaults to an empty list, which means no rulesets are applied. Note that each monitored cgroup incurs a per-interval walk of its descendant cgroup tree, so monitoring very large numbers of cgroups via `OOMRules=` may have a measurable performance impact.

Added in version 261.

## `MemoryPressureWatch=`

Controls memory pressure monitoring for invoked processes. Takes a boolean or one of `auto` and `skip`. If `no`, tells the service not to watch for memory pressure events, by setting the `$MEMORY_PRESSURE_WATCH` environment variable to the literal string `/dev/null`. If `yes`, tells the service to watch for memory pressure events. This enables memory accounting for the service, and ensures the `memory.pressure` cgroup attribute file is accessible for reading and writing by the service's user. It then sets the `$MEMORY_PRESSURE_WATCH` environment variable for processes invoked by the unit to the file system path to this file. The threshold information configured with `MemoryPressureThresholdSec=` is encoded in the `$MEMORY_PRESSURE_WRITE` environment variable. If the `auto` value is set the protocol is enabled if memory accounting is anyway enabled for the unit, and disabled otherwise. If set to `skip` the logic is neither enabled, nor disabled and the two environment variables are not set.

Note that services are free to use the two environment variables, but it is unproblematic if they ignore them. Memory pressure handling must be implemented individually in each service, and usually means different things for different software. For further details on memory pressure handling see [Resource Pressure Handling in systemd](https://systemd.io/PRESSURE).

Services implemented using [sd-event(3)](../../sd-event.3.md) may use [sd_event_add_memory_pressure(3)](../../sd_event_add_memory_pressure.3.md) to watch for and handle memory pressure events.

If not explicit set, defaults to the `DefaultMemoryPressureWatch=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md).

Added in version 254.

## `MemoryPressureThresholdSec=`

Sets the memory pressure threshold time for memory pressure monitor as configured via `MemoryPressureWatch=`. Specifies the maximum allocation latency before a memory pressure event is signalled to the service, per 2s window. If not specified, defaults to the `DefaultMemoryPressureThresholdSec=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md) (which in turn defaults to 200ms). The specified value expects a time unit such as `ms` or `μs`, see [systemd.time(7)](../../systemd.time.7.md) for details on the permitted syntax.

Added in version 254.

## `CPUPressureWatch=`

Controls CPU pressure monitoring for invoked processes. Takes a boolean or one of `auto` and `skip`. If `no`, tells the service not to watch for CPU pressure events, by setting the `$CPU_PRESSURE_WATCH` environment variable to the literal string `/dev/null`. If `yes`, tells the service to watch for CPU pressure events. This ensures the `cpu.pressure` cgroup attribute file is accessible for reading and writing by the service's user. It then sets the `$CPU_PRESSURE_WATCH` environment variable for processes invoked by the unit to the file system path to this file. The threshold information configured with `CPUPressureThresholdSec=` is encoded in the `$CPU_PRESSURE_WRITE` environment variable. If the `auto` value is set the protocol is enabled if CPU resource controls are configured for the unit (e.g. because `CPUWeight=` or `CPUQuota=` is set), and disabled otherwise. If set to `skip` the logic is neither enabled, nor disabled and the two environment variables are not set.

Note that services are free to use the two environment variables, but it is unproblematic if they ignore them. CPU pressure handling must be implemented individually in each service, and usually means different things for different software.

Services implemented using [sd-event(3)](../../sd-event.3.md) may use [sd_event_add_cpu_pressure(3)](../../sd_event_add_memory_pressure.3.md) to watch for and handle CPU pressure events.

If not explicitly set, defaults to the `DefaultCPUPressureWatch=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md).

Added in version 261.

## `CPUPressureThresholdSec=`

Sets the CPU pressure threshold time for CPU pressure monitor as configured via `CPUPressureWatch=`. Specifies the maximum CPU stall time before a CPU pressure event is signalled to the service, per 2s window. If not specified, defaults to the `DefaultCPUPressureThresholdSec=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md) (which in turn defaults to 200ms). The specified value expects a time unit such as `ms` or `μs`, see [systemd.time(7)](../../systemd.time.7.md) for details on the permitted syntax.

Added in version 261.

## `IOPressureWatch=`

Controls IO pressure monitoring for invoked processes. Takes a boolean or one of `auto` and `skip`. If `no`, tells the service not to watch for IO pressure events, by setting the `$IO_PRESSURE_WATCH` environment variable to the literal string `/dev/null`. If `yes`, tells the service to watch for IO pressure events. This enables IO accounting for the service, and ensures the `io.pressure` cgroup attribute file is accessible for reading and writing by the service's user. It then sets the `$IO_PRESSURE_WATCH` environment variable for processes invoked by the unit to the file system path to this file. The threshold information configured with `IOPressureThresholdSec=` is encoded in the `$IO_PRESSURE_WRITE` environment variable. If the `auto` value is set the protocol is enabled if IO accounting is anyway enabled for the unit (e.g. because `IOWeight=` or `IODeviceWeight=` is set), and disabled otherwise. If set to `skip` the logic is neither enabled, nor disabled and the two environment variables are not set.

Note that services are free to use the two environment variables, but it is unproblematic if they ignore them. IO pressure handling must be implemented individually in each service, and usually means different things for different software.

Services implemented using [sd-event(3)](../../sd-event.3.md) may use [sd_event_add_io_pressure(3)](../../sd_event_add_memory_pressure.3.md) to watch for and handle IO pressure events.

If not explicitly set, defaults to the `DefaultIOPressureWatch=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md).

Added in version 261.

## `IOPressureThresholdSec=`

Sets the IO pressure threshold time for IO pressure monitor as configured via `IOPressureWatch=`. Specifies the maximum IO stall time before an IO pressure event is signalled to the service, per 2s window. If not specified, defaults to the `DefaultIOPressureThresholdSec=` setting in [systemd-system.conf(5)](../../systemd-system.conf.5.md) (which in turn defaults to 200ms). The specified value expects a time unit such as `ms` or `μs`, see [systemd.time(7)](../../systemd.time.7.md) for details on the permitted syntax.

Added in version 261.
