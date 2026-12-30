---
title: "systemd.exec(5): Sandboxing: ProtectClock="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#ProtectClock="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: ProtectClock=

Takes a boolean argument. If set, writes to the hardware clock or system clock will be denied. Defaults to off. Enabling this option removes `CAP_SYS_TIME` and `CAP_WAKE_ALARM` from the capability bounding set for this unit, installs a system call filter to block calls that can set the clock, and `DeviceAllow=char-rtc r` is implied. Note that the system calls are blocked altogether, the filter does not take into account that some of the calls can be used to read the clock state with some parameter combinations. Effectively, `/dev/rtc0`, `/dev/rtc1`, etc. are made read-only to the service. See [systemd.resource-control(5)](../../systemd.resource-control.5.md) for the details about `DeviceAllow=`.

It is recommended to turn this on for most services that do not need modify the clock or check its state.

This option is only available for system services, or for services running in per-user instances of the service manager in which case `PrivateUsers=` is implicitly enabled (requires unprivileged user namespaces support to be enabled in the kernel via the `kernel.unprivileged_userns_clone=` sysctl).

Added in version 245.
