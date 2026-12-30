---
title: "systemd.exec(5): Sandboxing: TimeoutCleanSec="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#TimeoutCleanSec="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: TimeoutCleanSec=

Configures a timeout on the clean-up operation requested through `systemctl clean …`, see [systemctl(1)](../../systemctl.1.md) for details. Takes the usual time values and defaults to `infinity`, i.e. by default no timeout is applied. If a timeout is configured the clean operation will be aborted forcibly when the timeout is reached, potentially leaving resources on disk.

Added in version 244.
