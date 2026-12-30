---
title: "file-hierarchy(7)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/file-hierarchy.html"
license: "LGPL-2.1-or-later"
summary: "systemd file system hierarchy requirements"
---

# file-hierarchy(7)

file-hierarchy — systemd file system hierarchy requirements

## Description

Operating systems using the [systemd(1)](systemd.1.md) system and service manager are organized based on a file system hierarchy inspired by UNIX, as described in [UAPI.9 Linux File System Hierarchy](https://uapi-group.org/specifications/specs/linux_file_system_hierarchy/). Additional requirements on *when* given parts of the hierarchy must be available during boot are listed in [Mount Requirements](https://systemd.io/MOUNT_REQUIREMENTS/).

Many of the paths described here can be queried with the [systemd-path(1)](systemd-path.1.md) tool.

## See Also

- [hier(7)](https://man7.org/linux/man-pages/man7/hier.7.html)
- [File System Hierarchy](http://refspecs.linuxfoundation.org/FHS_3.0/fhs-3.0.html)
- [XDG Base Directory Specification](https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html)
- [XDG User Directories](https://www.freedesktop.org/wiki/Software/xdg-user-dirs)
