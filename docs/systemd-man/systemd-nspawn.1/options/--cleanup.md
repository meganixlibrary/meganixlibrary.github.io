---
title: "systemd-nspawn(1): Options: --cleanup"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#--cleanup"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: --cleanup

Clean up left-over mounts and underlying mount points used by the container, and exit without invoking any containers. This may be useful when the previous invocation of `systemd-nspawn` was unexpectedly terminated. This requires at least one of `-M/--machine=`, `-D/--directory=`, or `-i/--image=` to determine the mounts to be cleaned up.

Added in version 257.
