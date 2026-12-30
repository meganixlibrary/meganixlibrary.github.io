---
title: "systemd.service(5): Options: RestartMaxDelaySec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RestartMaxDelaySec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RestartMaxDelaySec=

Configures the longest time to sleep before restarting a service as the interval goes up with `RestartSteps=`. Takes a value in the same format as `RestartSec=`, or `infinity` to disable the setting. Defaults to `infinity`.

This setting is effective only if `RestartSteps=` is also set and `RestartSec=` is not zero.

Added in version 254.
