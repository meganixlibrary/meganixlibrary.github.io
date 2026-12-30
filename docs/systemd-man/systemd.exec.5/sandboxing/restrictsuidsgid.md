---
title: "systemd.exec(5): Sandboxing: RestrictSUIDSGID="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#RestrictSUIDSGID="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: RestrictSUIDSGID=

Takes a boolean argument. If set, any attempts to set the set-user-ID (SUID) or set-group-ID (SGID) bits on files or directories will be denied (for details on these bits see [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html)). As the SUID/SGID bits are mechanisms to elevate privileges, and allow users to acquire the identity of other users, it is recommended to restrict creation of SUID/SGID files to the few programs that actually require them. Note that this restricts marking of any type of file system object with these bits, including both regular files and directories (where the SGID is a different meaning than for files, see documentation). This option is implied if `DynamicUser=` is enabled.

In other cases, this setting defaults to the value set with `DefaultRestrictSUIDSGID=` in [systemd-system.conf(5)](../../systemd-system.conf.5.md), which defaults to off.

This setting is implemented using seccomp filtering. For system calls where the mode bits are passed directly as arguments, the call is denied only when the SUID or SGID bits are set. For system calls where those bits are passed indirectly and cannot be inspected by the filter, such as `openat2()`, the call is blocked entirely, regardless of the requested mode.

Added in version 242.
