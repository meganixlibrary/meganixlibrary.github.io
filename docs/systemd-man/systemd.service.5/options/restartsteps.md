---
title: "systemd.service(5): Options: RestartSteps="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RestartSteps="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RestartSteps=

Configures the number of exponential steps to take to increase the interval of auto-restarts from `RestartSec=` to `RestartMaxDelaySec=`. Takes a positive integer or 0 to disable it. Defaults to 0. *Hint:* values between 3 and 5 are good choices when exponential backoff is desired.

Example:

```
RestartSec=10s
RestartSteps=4
RestartMaxDelaySec=160s
```

This will produce the following restart intervals: 10s, 20s, 40s, 80s, 160s, 160s, 160s, etc. Notice the geometric interpolation and the resulting constant ratio between intervals; here it is 2. The formula for the *ratio* is (`RestartMaxDelaySec` / `RestartSec`)^(1 / `RestartSteps`) . A (repeating) delay equal to `RestartMaxDelaySec=` is always reached after `RestartSteps` + 1 steps.

The total wait until the first restart at `RestartMaxDelaySec=` is (`RestartMaxDelaySec` \* *ratio* - `RestartSec`) / (*ratio* - 1) , or 310s in the example above. This excludes the time each start, run, and stop takes, and any delay added by `RestartRandomizedDelaySec=`.

Use `systemd-analyze restart-delays` to show the restart delays and their cumulative total, and check whether the start rate limit rejects a restart. See [systemd-analyze(1)](../../systemd-analyze.1.md).

Restarts stop when the start rate limit is hit, see `StartLimitIntervalSec=` and `StartLimitBurst=` in [systemd.unit(5)](../../systemd.unit.5.md). The defaults come from `DefaultStartLimitIntervalSec=` and `DefaultStartLimitBurst=` in [systemd-system.conf(5)](../../systemd-system.conf.5.md). With the built-in defaults of 5 starts in 10s, the example restarts indefinitely.

The start limit example below assumes that the restart counter and start rate limit are reset before the first start, for example by `systemctl reset-failed`. Earlier starts in the current rate limit interval may cause an earlier failure. If the interval expires during the restart sequence, the service may restart indefinitely. A successful restart does not reset the restart counter. After starting, the service can reset the restart counter with `RESTART_RESET=1`, see [sd_notify(3)](../../sd_notify.3.md).

To make the unit fail once the delay reaches `RestartMaxDelaySec=`, set `StartLimitBurst=` to `RestartSteps` + 1, and set `StartLimitIntervalSec=` to more than the total plus the time the service takes to start, run, and stop each time. For the example above:

```
[Unit]
StartLimitIntervalSec=10min
StartLimitBurst=5
```

This setting is effective only if `RestartMaxDelaySec=` is also set and `RestartSec=` is not zero.

Added in version 254.
