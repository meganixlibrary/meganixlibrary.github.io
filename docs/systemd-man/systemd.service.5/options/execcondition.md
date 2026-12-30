---
title: "systemd.service(5): Options: ExecCondition="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ExecCondition="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ExecCondition=

Optional commands that are executed before the commands in `ExecStartPre=`. Syntax is the same as for `ExecStart=`. Multiple command lines are allowed, regardless of the service type (i.e. `Type=`), and the commands are executed one after the other, serially.

The behavior is like an `ExecStartPre=` and condition check hybrid: when an `ExecCondition=` command exits with exit code 1 through 254 (inclusive), the remaining commands are skipped and the unit is *not* marked as failed. However, if an `ExecCondition=` command exits with 255 or abnormally (e.g. timeout, killed by a signal, etc.), the unit will be considered failed (and remaining commands will be skipped). Exit code of 0 or those matching `SuccessExitStatus=` will continue execution to the next commands.

Note that an `ExecCondition=` skip is *not* equivalent to a unit-level `Condition…=` or `Assert…=` check failing. Because `ExecCondition=` runs as part of the activation transition, a skip causes the unit to transition from `active` to `inactive`, and consequently `SuccessAction=` (see [systemd.unit(5)](../../systemd.unit.5.md)) will be honored. By contrast, `Condition…=` directives in the `[Unit]` section prevent activation entirely and therefore do not trigger `SuccessAction=`.

The same recommendations about not running long-running processes in `ExecStartPre=` also applies to `ExecCondition=`. `ExecCondition=` will also run the commands in `ExecStopPost=`, as part of stopping the service, in the case of any non-zero or abnormal exits, like the ones described above.

Added in version 243.
