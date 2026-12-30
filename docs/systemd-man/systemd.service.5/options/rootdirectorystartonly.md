---
title: "systemd.service(5): Options: RootDirectoryStartOnly="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RootDirectoryStartOnly="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RootDirectoryStartOnly=

Takes a boolean argument. If true, the root directory, as configured with the `RootDirectory=` option (see [systemd.exec(5)](../../systemd.exec.5.md) for more information), is only applied to the process started with `ExecStart=`, and not to the various other `ExecStartPre=`, `ExecStartPost=`, `ExecReload=`, `ExecReloadPost=`, `ExecStop=`, and `ExecStopPost=` commands. If false, the setting is applied to all configured commands the same way. Defaults to false.
