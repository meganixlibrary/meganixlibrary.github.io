---
title: "systemd.exec(5): Sandboxing: StateDirectoryQuota=, CacheDirectoryQuota=, LogsDirectoryQuota="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#StateDirectoryQuota="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: StateDirectoryQuota=, CacheDirectoryQuota=, LogsDirectoryQuota=

Specifies the storage limits for the directories specified in `StateDirectory=`, `CacheDirectory=`, or `LogsDirectory=` respectively.

The storage quota is defined in terms of disk blocks and inodes, as per [quotactl](https://man7.org/linux/man-pages/man2/quotactl.2.html). Takes an absolute size limit in bytes. If the value is suffixed with K, M, G or T, the specified size is parsed as Kilobytes, Megabytes, Gigabytes, or Terabytes (with the base 1024), respectively. If an absolute size limit is specified, only the block quota is set (rounded up to the nearest block). Alternatively, a percentage value may be specified, which applies the same percent quota to both blocks and inodes. Defaults to `off`, in which case no storage limits will be set.

Only hard limits are set, not soft limits. If the underlying filesystem for the specified directories does not support project quotas, the specified storage limits will not be set. In addition to enabling per-unit quotas with these settings, it is necessary to enable `prjquota` on the file system level as well (i.e. `tune2fs -Q prjquota`). Quotas must also be turned on with [quotaon.](https://linux.die.net/man/8/quotaon)

Added in version 258.
