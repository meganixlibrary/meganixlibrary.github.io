---
title: "systemd.service(5): Options: RuntimeMaxSec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RuntimeMaxSec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RuntimeMaxSec=

Configures a maximum time for the service to run. If this is used and the service has been active for longer than the specified time it is terminated and put into a failure state. Note that this setting does not have any effect on `Type=oneshot` services, as they terminate immediately after activation completed (use `TimeoutStartSec=` to limit their activation). Pass `infinity` (the default) to configure no runtime limit.

If a service of `Type=notify`/`Type=notify-reload` sends `EXTEND_TIMEOUT_USEC=…`, this may cause the runtime to be extended beyond `RuntimeMaxSec=`. The first receipt of this message must occur before `RuntimeMaxSec=` is exceeded, and once the runtime has extended beyond `RuntimeMaxSec=`, the service manager will allow the service to continue to run, provided the service repeats `EXTEND_TIMEOUT_USEC=…` within the interval specified until the service shutdown is achieved by `STOPPING=1` (or termination). (see [sd_notify(3)](../../sd_notify.3.md)).

Added in version 229.
