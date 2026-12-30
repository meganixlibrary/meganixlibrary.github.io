---
title: "systemd.service(5): Options: OpenFile="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#OpenFile="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: OpenFile=

Takes an argument of the form `path[:fd-name:options]`, where:

- `path` is a path to a file or an `AF_UNIX` socket in the file system;
- `fd-name` is a name that will be associated with the file descriptor; the name may contain any ASCII character, but must exclude control characters and ":", and must be at most 255 characters in length; it is optional and, if not provided, defaults to the file name;
- `options` is a comma-separated list of access options; possible values are `read-only`, `append`, `truncate`, `graceful`; if not specified, files will be opened in `rw` mode; if `graceful` is specified, errors during file/socket opening are ignored. Specifying the same option several times is treated as an error.

The file or socket is opened by the service manager and the file descriptor is passed to the service. If the path is a socket, we call `connect()` on it. See [sd_listen_fds(3)](../../sd_listen_fds.3.md) for more details on how to retrieve these file descriptors.

This setting is useful to allow services to access files/sockets that they cannot access themselves (due to running in a separate mount namespace, not having privileges, ...).

This setting can be specified multiple times, in which case all the specified paths are opened and the file descriptors passed to the service. If the empty string is assigned, the entire list of open files defined prior to this is reset.

Added in version 253.
