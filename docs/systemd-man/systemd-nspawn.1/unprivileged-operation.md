---
title: "systemd-nspawn(1): Unprivileged Operation"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Unprivileged%20Operation"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1.md"
---

# systemd-nspawn(1): Unprivileged Operation

`systemd-nspawn` may be invoked with or without privileges. The full functionality is currently only available when invoked with privileges. When invoked without privileges, various limitations apply, including, but not limited to:

- Only disk image based containers are supported (i.e. `--image=`). Directory based ones (i.e. `--directory=`) are only supported if owned by the "foreign" UID range.
- Only `--private-network` and `--network-veth` networking modes are supported.

When running in unprivileged mode, some needed functionality is provided via [systemd-mountfsd.service(8)](../systemd-mountfsd.service.8.md) and [systemd-nsresourced.service(8)](../systemd-nsresourced.service.8.md).
