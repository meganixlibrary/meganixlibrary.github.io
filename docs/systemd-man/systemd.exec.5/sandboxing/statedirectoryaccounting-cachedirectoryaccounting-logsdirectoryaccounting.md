---
title: "systemd.exec(5): Sandboxing: StateDirectoryAccounting=, CacheDirectoryAccounting=, LogsDirectoryAccounting="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#StateDirectoryAccounting="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: StateDirectoryAccounting=, CacheDirectoryAccounting=, LogsDirectoryAccounting=

Takes a boolean argument. If true, a project ID is assigned to the directories specified in `StateDirectory=`, `CacheDirectory=`, or `LogsDirectory=` respectively, which is used for tracking disk usage when disk quotas are turned on (see [repquota](https://man7.org/linux/man-pages/man8/repquota.8.html)). Defaults to false.

To set and enforce disk quotas, `StateDirectoryQuota=`, `CacheDirectoryQuota=`, or `LogsDirectoryQuota=` must be specified.

Added in version 258.
