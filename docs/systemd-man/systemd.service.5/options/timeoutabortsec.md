---
title: "systemd.service(5): Options: TimeoutAbortSec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#TimeoutAbortSec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: TimeoutAbortSec=

This option configures the time to wait for the service to terminate when it was aborted due to a watchdog timeout (see `WatchdogSec=`). If the service has a short `TimeoutStopSec=` this option can be used to give the system more time to write a core dump of the service. Upon expiration the service will be forcibly terminated by `SIGKILL` (see `KillMode=` in [systemd.kill(5)](../../systemd.kill.5.md)). The core file will be truncated in this case. Use `TimeoutAbortSec=` to set a sensible timeout for the core dumping per service that is large enough to write all expected data while also being short enough to handle the service failure in due time.

Takes a unit-less value in seconds, or a time span value such as "5min 20s". Pass an empty value to skip the dedicated watchdog abort timeout handling and fall back `TimeoutStopSec=`. Pass `infinity` to disable the timeout logic. Defaults to `DefaultTimeoutAbortSec=` from the manager configuration file (see [systemd-system.conf(5)](../../systemd-system.conf.5.md)).

If a service of `Type=notify`/`Type=notify-reload` handles `SIGABRT` itself (instead of relying on the kernel to write a core dump) it can send `EXTEND_TIMEOUT_USEC=…` to extended the abort time beyond `TimeoutAbortSec=`. The first receipt of this message must occur before `TimeoutAbortSec=` is exceeded, and once the abort time has extended beyond `TimeoutAbortSec=`, the service manager will allow the service to continue to abort, provided the service repeats `EXTEND_TIMEOUT_USEC=…` within the interval specified, or terminates itself (see [sd_notify(3)](../../sd_notify.3.md)).

Added in version 243.
