---
title: "systemd.exec(5): Security"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Security"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Security

## `NoNewPrivileges=`

Takes a boolean argument. If true, ensures that the service process and all its children can never gain new privileges through `execve()` (e.g. via setuid or setgid bits, or filesystem capabilities). This is the simplest and most effective way to ensure that a process and its children can never elevate privileges again. Defaults to false. In case the service will be run in a new mount namespace anyway and SELinux is disabled, all file systems are mounted with `MS_NOSUID` flag. Also see [No New Privileges Flag](https://docs.kernel.org/userspace-api/no_new_privs.html).

Note that this setting only has an effect on the unit's processes themselves (or any processes directly or indirectly forked off them). It has no effect on processes potentially invoked on request of them through tools such as [at(1)](https://man7.org/linux/man-pages/man1/at.1.html), [crontab(1)](https://man7.org/linux/man-pages/man1/crontab.1.html), [systemd-run(1)](../systemd-run.1.md), or arbitrary IPC services.

Added in version 187.

## `SecureBits=`

Controls the secure bits set for the executed process. Takes a space-separated combination of options from the following list: `keep-caps`, `keep-caps-locked`, `no-setuid-fixup`, `no-setuid-fixup-locked`, `noroot`, `noroot-locked`, `no-cap-ambient-raise`, `no-cap-ambient-raise-locked`, `exec-restrict-file`, `exec-restrict-file-locked`, `exec-deny-interactive`, and `exec-deny-interactive-locked`. This option may appear more than once, in which case the secure bits are ORed. If the empty string is assigned to this option, the bits are reset to 0. This does not affect commands prefixed with `+`. See [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) and [Executability check](https://docs.kernel.org/userspace-api/check_exec.html) for details.
