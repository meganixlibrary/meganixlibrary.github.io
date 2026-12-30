---
title: "systemd.service(5): Options: ReloadSignal="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ReloadSignal="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ReloadSignal=

Configures the UNIX process signal to send to the service's main process when asked to reload the service's configuration. Defaults to `SIGHUP`. This option has no effect unless `Type=``notify-reload` is used, see above.

Added in version 253.
