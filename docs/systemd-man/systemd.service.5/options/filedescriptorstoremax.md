---
title: "systemd.service(5): Options: FileDescriptorStoreMax="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#FileDescriptorStoreMax="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: FileDescriptorStoreMax=

Configure how many file descriptors may be stored in the service manager for the service using [sd_pid_notify_with_fds(3)](../../sd_notify.3.md)'s `FDSTORE=1` messages. This is useful for implementing services that can restart after an explicit request or a crash without losing state. Any open sockets and other file descriptors which should not be closed during the restart may be stored this way. Application state can either be serialized to a file in `RuntimeDirectory=`, or stored in a [memfd_create(2)](https://man7.org/linux/man-pages/man2/memfd_create.2.html) memory file descriptor. Defaults to 0, i.e. no file descriptors may be stored in the service manager. All file descriptors passed to the service manager from a specific service are passed back to the service's main process on the next service restart (see [sd_listen_fds(3)](../../sd_listen_fds.3.md) for details about the precise protocol used and the order in which the file descriptors are passed). Any file descriptors passed to the service manager are automatically closed when `POLLHUP` or `POLLERR` is seen on them, or when the service is fully stopped and no job is queued or being executed for it (the latter can be tweaked with `FileDescriptorStorePreserve=`, see below). If this option is used, `NotifyAccess=` (see above) should be set to open access to the notification socket provided by systemd. If `NotifyAccess=` is not set, it will be implicitly set to `main`.

The `fdstore` command of [systemd-analyze(1)](../../systemd-analyze.1.md) may be used to list the current contents of a service's file descriptor store.

Note that the service manager will only pass file descriptors contained in the file descriptor store to the service's own processes, never to other clients via IPC or similar. However, it does allow unprivileged clients to query the list of currently open file descriptors of a service. Sensitive data may hence be safely placed inside the referenced files, but should not be attached to the metadata (e.g. included in filenames) of the stored file descriptors.

If this option is set to a non-zero value the `$FDSTORE` environment variable will be set for processes invoked for this service. See [systemd.exec(5)](../../systemd.exec.5.md) for details.

For further information on the file descriptor store see the [File Descriptor Store](https://systemd.io/FILE_DESCRIPTOR_STORE) overview.

Added in version 219.
