---
title: "systemd.service(5): Options: TimeoutStartSec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#TimeoutStartSec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: TimeoutStartSec=

Configures the time to wait for start-up. If a daemon service does not signal start-up completion within the configured time, the service will be considered failed and will be shut down again. The precise action depends on the `TimeoutStartFailureMode=` option. Takes a unit-less value in seconds, or a time span value such as "5min 20s". Pass `infinity` to disable the timeout logic. Defaults to `DefaultTimeoutStartSec=` set in the manager, except when `Type=oneshot` is used, in which case the timeout is disabled by default (see [systemd-system.conf(5)](../../systemd-system.conf.5.md)).

If a service of `Type=notify`/`Type=notify-reload` sends `EXTEND_TIMEOUT_USEC=…`, this may cause the start time to be extended beyond `TimeoutStartSec=`. The first receipt of this message must occur before `TimeoutStartSec=` is exceeded, and once the start time has extended beyond `TimeoutStartSec=`, the service manager will allow the service to continue to start, provided the service repeats `EXTEND_TIMEOUT_USEC=…` within the interval specified until the service startup status is finished by `READY=1`. (see [sd_notify(3)](../../sd_notify.3.md)).

Note that the start timeout is also applied to service reloads, regardless of whether implemented through `ExecReload=` or via the reload logic enabled via `Type=notify-reload`. If the reload does not complete within the configured time, the reload will be considered failed and the service will continue running with the old configuration. This will not affect the running service, but will be logged and will cause e.g. `systemctl reload` to fail.

Added in version 188.
