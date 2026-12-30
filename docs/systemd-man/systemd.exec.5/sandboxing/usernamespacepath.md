---
title: "systemd.exec(5): Sandboxing: UserNamespacePath="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#UserNamespacePath="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: UserNamespacePath=

Takes an absolute file system path referring to a Linux user namespace pseudo-file (i.e. a file like `/proc/$PID/ns/user` or a bind mount or symlink to one). When set the invoked processes are added to the user namespace referenced by that path. The path has to point to a valid namespace file at the moment the processes are forked off. If this option is used `PrivateUsers=` has no effect.

This option is only available for system services.

Added in version 259.
