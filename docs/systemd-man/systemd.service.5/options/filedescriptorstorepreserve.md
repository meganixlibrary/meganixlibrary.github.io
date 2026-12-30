---
title: "systemd.service(5): Options: FileDescriptorStorePreserve="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#FileDescriptorStorePreserve="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: FileDescriptorStorePreserve=

Takes one of `no`, `yes`, `restart`, `on-success` and controls when to release the service's file descriptor store (i.e. when to close the contained file descriptors, if any). If set to `no` the file descriptor store is automatically released when the service is stopped; if `restart` (the default) it is kept around as long as the unit is neither inactive nor failed, or a job is queued for the service, or the service is expected to be restarted. If `yes` the file descriptor store is kept around and garbage collection of the unit is disabled. The latter is useful to keep entries in the file descriptor store pinned until the unit is removed, the service manager exits, or the file descriptors get `EPOLLHUP` or `EPOLLERR`. If `on-success` the behaviour is identical to `yes`, except that the file descriptor store is discarded if the unit enters the permanent `failed` state (i.e. once all automated restart attempts driven by `Restart=` have been exhausted). The store is preserved across the transitionary failed states that precede each individual auto-restart attempt.

When set to `yes` or `on-success`, and the service is itself running under another service manager (e.g. a service of `user@.service`, or a payload inside [systemd-nspawn(1)](../../systemd-nspawn.1.md)), file descriptors pushed into the store are also forwarded one level up via the enveloping manager's `$NOTIFY_SOCKET`, tagged with the originating unit id, so that they are preserved across restarts of the inner manager and handed back to the originating unit when it is started again. For this to take effect, the enveloping unit must itself enable `FileDescriptorStoreMax=` and a non-`no`/`restart` value for `FileDescriptorStorePreserve=`. See the [File Descriptor Store](https://systemd.io/FILE_DESCRIPTOR_STORE) overview for details.

Setting this to `yes` or `on-success` also ensures the file descriptor store is kept loaded across a `kexec`-based reboot on kernels supporting the [Live Update Orchestrator](https://docs.kernel.org/userspace-api/liveupdate.html), so that compatible file descriptors (such as [memfd_create(2)](https://man7.org/linux/man-pages/man2/memfd_create.2.html)) are preserved and handed back to the service on the other side. See the [File Descriptor Store](https://systemd.io/FILE_DESCRIPTOR_STORE) overview for details.

Use `systemctl clean --what=fdstore …` to release the file descriptor store explicitly.

Added in version 254.
