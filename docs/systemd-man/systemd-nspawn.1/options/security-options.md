---
title: "systemd-nspawn(1): Options: Security Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Security%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Security Options

## `--capability=`

List one or more additional capabilities to grant the container. Takes a comma-separated list of capability names, see [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) for more information. Note that the following capabilities will be granted in any way: `CAP_AUDIT_CONTROL`, `CAP_AUDIT_WRITE`, `CAP_CHOWN`, `CAP_DAC_OVERRIDE`, `CAP_DAC_READ_SEARCH`, `CAP_FOWNER`, `CAP_FSETID`, `CAP_IPC_OWNER`, `CAP_KILL`, `CAP_LEASE`, `CAP_LINUX_IMMUTABLE`, `CAP_MKNOD`, `CAP_NET_BIND_SERVICE`, `CAP_NET_BROADCAST`, `CAP_NET_RAW`, `CAP_SETFCAP`, `CAP_SETGID`, `CAP_SETPCAP`, `CAP_SETUID`, `CAP_SYS_ADMIN`, `CAP_SYS_BOOT`, `CAP_SYS_CHROOT`, `CAP_SYS_NICE`, `CAP_SYS_PTRACE`, `CAP_SYS_RESOURCE`, `CAP_SYS_TTY_CONFIG`. Also `CAP_NET_ADMIN` is retained if `--private-network` is specified. If the special value `all` is passed, all capabilities are retained.

If the special value of `help` is passed, the program will print known capability names and exit.

This option sets the bounding set of capabilities which also limits the ambient capabilities as given with the `--ambient-capability=`.

Added in version 186.

## `--drop-capability=`

Specify one or more additional capabilities to drop for the container. This allows running the container with fewer capabilities than the default (see above).

If the special value of `help` is passed, the program will print known capability names and exit.

This option sets the bounding set of capabilities which also limits the ambient capabilities as given with the `--ambient-capability=`.

Added in version 209.

## `--ambient-capability=`

Specify one or more additional capabilities to pass in the inheritable and ambient set to the program started within the container. The value `all` is not supported for this setting.

All capabilities specified here must be in the set allowed with the `--capability=` and `--drop-capability=` options. Otherwise, an error message will be shown.

This option cannot be combined with the boot mode of the container (as requested via `--boot`).

If the special value of `help` is passed, the program will print known capability names and exit.

Added in version 248.

## `--no-new-privileges=`

Takes a boolean argument. Specifies the value of the `PR_SET_NO_NEW_PRIVS` flag for the container payload. Defaults to off. When turned on the payload code of the container cannot acquire new privileges, i.e. the "setuid" file bit as well as file system capabilities will not have an effect anymore. See [prctl(2)](https://man7.org/linux/man-pages/man2/prctl.2.html) for details about this flag.

Added in version 239.

## `--system-call-filter=`

Alter the system call filter applied to containers. Takes a space-separated list of system call names or group names (the latter prefixed with `@`, as listed by the `syscall-filter` command of [systemd-analyze(1)](../../systemd-analyze.1.md)). Passed system calls will be permitted. The list may optionally be prefixed by `~`, in which case all listed system calls are prohibited. If this command line option is used multiple times the configured lists are combined. If both a positive and a negative list (that is one system call list without and one with the `~` prefix) are configured, the negative list takes precedence over the positive list. Note that `systemd-nspawn` always implements a system call allow list (as opposed to a deny list!), and this command line option hence adds or removes entries from the default allow list, depending on the `~` prefix. Note that the applied system call filter is also altered implicitly if additional capabilities are passed using the `--capabilities=`.

Added in version 235.

## `--restrict-address-families=`

Restrict the socket address families accessible to the container. Takes a space-separated list of address family names, such as `AF_INET`, `AF_INET6` or `AF_UNIX`. When prefixed with `~` the listed address families will be prohibited, otherwise they will be permitted (allowlisted). Use the special value `none` to prohibit all address families. This option may be specified more than once, in which case the configured lists are combined. If both a positive and a negative list are configured, the negative list takes precedence over the positive list.

Note that currently this option defaults to no restrictions, i.e. all address families are accessible. In a future version of systemd, the default will be changed to restrict address families to `AF_INET`, `AF_INET6` and `AF_UNIX`. Use `--restrict-address-families=` (with an empty argument) or set `RestrictAddressFamilies=` in a `.nspawn` file to opt out of filtering explicitly.

Added in version 261.

## `-Z`, `--selinux-context=`

Sets the SELinux security context to be used to label processes in the container.

Added in version 209.

## `-L`, `--selinux-apifs-context=`

Sets the SELinux security context to be used to label files in the virtual API file systems in the container.

Added in version 209.
