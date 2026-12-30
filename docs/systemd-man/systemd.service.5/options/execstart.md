---
title: "systemd.service(5): Options: ExecStart="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ExecStart="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ExecStart=

Commands that are executed when this service is started.

Unless `Type=` is `oneshot`, exactly one command must be given. When `Type=oneshot` is used, this setting may be used multiple times to define multiple commands to execute. If the empty string is assigned to this option, the list of commands to start is reset, prior assignments of this option will have no effect. If no `ExecStart=` is specified, then the service must have `RemainAfterExit=yes` and at least one `ExecStop=` line set. (Services lacking both `ExecStart=` and `ExecStop=` are not valid.)

If more than one command is configured, the commands are invoked sequentially in the order they appear in the unit file. If one of the commands fails (and is not prefixed with `-`), other lines are not executed, and the unit is considered failed.

Unless `Type=forking` is set, the process started via this command line will be considered the main process of the daemon.
