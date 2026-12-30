---
title: "systemd.service(5): Options: NonBlocking="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#NonBlocking="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: NonBlocking=

Set the `O_NONBLOCK` flag for all file descriptors passed via socket-based activation. If true, all file descriptors >= 3 (i.e. all except stdin, stdout, stderr), excluding those passed in via the file descriptor storage logic (see `FileDescriptorStoreMax=` for details), will have the `O_NONBLOCK` flag set and hence are in non-blocking mode. This option is only useful in conjunction with a socket unit, as described in [systemd.socket(5)](../../systemd.socket.5.md) and has no effect on file descriptors which were previously saved in the file-descriptor store for example. Defaults to false.

Note that if the same socket unit is configured to be passed to multiple service units (via the `Sockets=` setting, see below), and these services have different `NonBlocking=` configurations, the precise state of `O_NONBLOCK` depends on the order in which these services are invoked, and will possibly change after service code already took possession of the socket file descriptor, simply because the `O_NONBLOCK` state of a socket is shared by all file descriptors referencing it. Hence it is essential that all services sharing the same socket use the same `NonBlocking=` configuration, and do not change the flag in service code either.
