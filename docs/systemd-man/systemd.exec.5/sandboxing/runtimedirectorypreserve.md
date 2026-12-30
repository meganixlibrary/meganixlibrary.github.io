---
title: "systemd.exec(5): Sandboxing: RuntimeDirectoryPreserve="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#RuntimeDirectoryPreserve="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: RuntimeDirectoryPreserve=

Takes a boolean argument or `restart`. If set to `no` (the default), the directories specified in `RuntimeDirectory=` are always removed when the service stops. If set to `restart` the directories are preserved when the service is both automatically and manually restarted. Here, the automatic restart means the operation specified in `Restart=`, and manual restart means the one triggered by `systemctl restart foo.service`. If set to `yes`, then the directories are not removed when the service is stopped. Note that since the runtime directory `/run/` is a mount point of `tmpfs`, then for system services the directories specified in `RuntimeDirectory=` are removed when the system is rebooted.

If `DynamicUser=` is used together with `RuntimeDirectoryPreserve=` set to values other than `no`, the logic is slightly altered: the `RuntimeDirectory=` directories are created below `/run/private/`, which is a host directory made inaccessible to unprivileged users, which ensures that access to these directories cannot be gained through dynamic user ID recycling. Symbolic links are created to hide this difference in behaviour. Both from the perspective of the host and from inside the unit, the relevant directories hence always appear directly below `/run/`.

Added in version 235.
