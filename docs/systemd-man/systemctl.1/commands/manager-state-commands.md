---
title: "systemctl(1): Commands: Manager State Commands"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemctl.html#Manager%20State%20Commands"
license: "LGPL-2.1-or-later"
summary: "Control the systemd system and service manager"
part_of: "systemctl.1/commands.md"
---

# systemctl(1): Commands: Manager State Commands

## `daemon-reload`

Reload the systemd manager configuration. This will rerun all generators (see [systemd.generator(7)](../../systemd.generator.7.md)), reload all unit files, and recreate the entire dependency tree. While the daemon is being reloaded, all sockets systemd listens on behalf of user configuration will stay accessible.

This command should not be confused with the `reload` command.

## `daemon-reexec`

Reexecute the systemd manager. This will serialize the manager state, reexecute the process and deserialize the state again. This command is of little use except for debugging and package upgrades. Sometimes, it might be helpful as a heavy-weight `daemon-reload`. While the daemon is being reexecuted, all sockets systemd listening on behalf of user configuration will stay accessible.

## `log-level [LEVEL]`

If no argument is given, print the current log level of the manager. If an optional argument *`LEVEL`* is provided, then the command changes the current log level of the manager to *`LEVEL`* (accepts the same values as `--log-level=` described in [systemd(1)](../../systemd.1.md)).

Added in version 244.

## `log-target [TARGET]`

If no argument is given, print the current log target of the manager. If an optional argument *`TARGET`* is provided, then the command changes the current log target of the manager to *`TARGET`* (accepts the same values as `--log-target=`, described in [systemd(1)](../../systemd.1.md)).

Added in version 244.

## `service-watchdogs` [yes|no]

If no argument is given, print the current state of service runtime watchdogs of the manager. If an optional boolean argument is provided, then globally enables or disables the service runtime watchdogs (`WatchdogSec=`) and emergency actions (e.g. `OnFailure=` or `StartLimitAction=`); see [systemd.service(5)](../../systemd.service.5.md). The hardware watchdog is not affected by this setting.

Added in version 244.
