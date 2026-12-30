---
title: "systemd.exec(5): Sandboxing: RestrictAddressFamilies="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#RestrictAddressFamilies="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: RestrictAddressFamilies=

Restricts the set of socket address families accessible to the processes of this unit. Takes `none`, or a space-separated list of address family names to allow-list, such as `AF_UNIX`, `AF_INET` or `AF_INET6`, see [address_families(7)](https://man7.org/linux/man-pages/man7/address_families.7.html) for all possible options. When `none` is specified, then all address families will be denied. When prefixed with `~` the listed address families will be applied as deny list, otherwise as allow list.

By default, no restrictions apply, all address families are accessible to processes. If assigned the empty string, any previous address family restriction changes are undone. This setting does not affect commands prefixed with `+`.

Use this option to limit exposure of processes to remote access, in particular via exotic and sensitive network protocols, such as `AF_PACKET`. Note that in most cases, the local `AF_UNIX` address family should be included in the configured allow list as it is frequently used for local communication, including for [syslog(2)](https://man7.org/linux/man-pages/man2/syslog.2.html) logging.

Note that this restricts access to the [socket(2)](https://man7.org/linux/man-pages/man2/socket.2.html) system call only. Sockets passed into the process by other means (for example, by using socket activation with socket units, see [systemd.socket(5)](../../systemd.socket.5.md)) are unaffected. Also, sockets created with `socketpair()` (which creates connected AF_UNIX sockets) or the [io_uring(7)](https://man7.org/linux/man-pages/man7/io_uring.7.html) functions, are not affected. Thus, it is recommended to combined this setting with `SystemCallFilter=@service`, to only allow a limited subset of system calls.

Note that this option is limited to some ABIs, in particular x86-64, but currently has no effect on 32-bit x86, s390, s390x, mips, mips-le, ppc, ppc-le, ppc64, or ppc64-le, and is ignored. On systems supporting multiple ABIs (such as x86/x86-64) it is recommended to turn off alternative ABIs for services, so that they cannot be used to circumvent the restrictions of this option. Specifically, it is recommended to combine this option with `SystemCallArchitectures=native` or similar.

Added in version 211.
