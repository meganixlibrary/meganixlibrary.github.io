---
title: "systemd.exec(5): Mandatory Access Control"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Mandatory%20Access%20Control"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Mandatory Access Control

## `SELinuxContext=`

Set the SELinux security context of the executed process. If set, this will override the automated domain transition. However, the policy still needs to authorize the transition. This directive is ignored if SELinux is disabled. If prefixed by `-`, failing to set the SELinux security context will be ignored, but it is still possible that the subsequent `execve()` may fail if the policy does not allow the transition for the non-overridden context. This does not affect commands prefixed with `+`. See [setexeccon(3)](http://linux.die.net/man/3/setexeccon) for details.

Added in version 209.

## `AppArmorProfile=`

Takes a profile name as argument. The process executed by the unit will switch to this profile when started. Profiles must already be loaded in the kernel, or the unit will fail. If prefixed by `-`, all errors will be ignored. This setting has no effect if AppArmor is not enabled. This setting does not affect commands prefixed with `+`.

This option is only available for system services and is not supported for services running in per-user instances of the service manager.

Added in version 210.

## `SmackProcessLabel=`

Takes a `SMACK64` security label as argument. The process executed by the unit will be started under this label and SMACK will decide whether the process is allowed to run or not, based on it. The process will continue to run under the label specified here unless the executable has its own `SMACK64EXEC` label, in which case the process will transition to run under that label. When not specified, the label that systemd is running under is used. This directive is ignored if SMACK is disabled.

The value may be prefixed by `-`, in which case all errors will be ignored. An empty value may be specified to unset previous assignments. This does not affect commands prefixed with `+`.

This option is only available for system services and is not supported for services running in per-user instances of the service manager.

Added in version 218.
