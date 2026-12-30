---
title: "systemd.service(5): Options: WatchdogSec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#WatchdogSec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: WatchdogSec=

Configures the watchdog timeout for a service. The watchdog is activated when the start-up is completed. The service must call [sd_notify(3)](../../sd_notify.3.md) regularly with `WATCHDOG=1` (i.e. the "keep-alive ping"). If the time between two such calls is larger than the configured time, then the service is placed in a failed state and it will be terminated with `SIGABRT` (or the signal specified by `WatchdogSignal=`). By setting `Restart=` to `on-failure`, `on-watchdog`, `on-abnormal` or `always`, the service will be automatically restarted. The time configured here will be passed to the executed service process in the `WATCHDOG_USEC=` environment variable. This allows daemons to automatically enable the keep-alive pinging logic if watchdog support is enabled for the service. If this option is used, `NotifyAccess=` (see below) should be set to open access to the notification socket provided by systemd. If `NotifyAccess=` is not set, it will be implicitly set to `main`. Defaults to 0, which disables this feature. The service can check whether the service manager expects watchdog keep-alive notifications. See [sd_watchdog_enabled(3)](../../sd_watchdog_enabled.3.md) for details. [sd_event_set_watchdog(3)](../../sd_event_set_watchdog.3.md) may be used to enable automatic watchdog notification support.
