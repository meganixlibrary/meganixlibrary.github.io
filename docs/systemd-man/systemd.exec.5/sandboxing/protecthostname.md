---
title: "systemd.exec(5): Sandboxing: ProtectHostname="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#ProtectHostname="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: ProtectHostname=

Takes a boolean argument or `private`. If enabled, sets up a new UTS namespace for the executed processes. If enabled, a hostname can be optionally specified following a colon (e.g. `yes:foo` or `private:host.example.com`), and the hostname is set in the new UTS namespace for the unit. If set to a true value, changing hostname or domainname via `sethostname()` and `setdomainname()` system calls is prevented. If set to `private`, changing hostname or domainname is allowed but only affects the unit's UTS namespace. Defaults to off.

Note that the implementation of this setting might be impossible (for example if UTS namespaces are not available), and the unit should be written in a way that does not solely rely on this setting for security.

Note that when this option is enabled for a service hostname changes no longer propagate from the system into the service, it is hence not suitable for services that need to take notice of system hostname changes dynamically.

Note that this option does not prevent changing system hostname via `hostnamectl`. However, `User=` and `Group=` may be used to run as an unprivileged user to disallow changing system hostname. See `SetHostname()` in [org.freedesktop.hostname1(5)](https://man7.org/linux/man-pages/man5/org.freedesktop.hostname1.5.html) for more details.

This option is only available for system services, or for services running in per-user instances of the service manager in which case `PrivateUsers=` is implicitly enabled (requires unprivileged user namespaces support to be enabled in the kernel via the `kernel.unprivileged_userns_clone=` sysctl).

Added in version 242.
