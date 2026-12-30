---
title: "systemd.service(5): Options: RestartRandomizedDelaySec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RestartRandomizedDelaySec="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RestartRandomizedDelaySec=

Delay automatic restarts by a randomly selected, evenly distributed amount of time between 0 and the specified time value, added on top of the delay otherwise configured via `RestartSec=` (and `RestartSteps=`/`RestartMaxDelaySec=`, if used). Takes a value in the same format as `RestartSec=`. Defaults to 0, indicating that no randomized delay shall be applied.

This setting is useful to stretch out the restarts of similarly configured service instances that fail at the same time, to prevent them from restarting simultaneously and possibly resulting in resource congestion. It is the restart-side analogue of `RandomizedDelaySec=` in [systemd.timer(5)](../../systemd.timer.5.md).

Added in version 262.
