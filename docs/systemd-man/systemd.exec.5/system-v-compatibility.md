---
title: "systemd.exec(5): System V Compatibility"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#System%20V%20Compatibility"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): System V Compatibility

## `UtmpIdentifier=`

Takes a four character identifier string for an [utmp(5)](https://man7.org/linux/man-pages/man5/utmp.5.html) and wtmp entry for this service. This should only be set for services such as `getty` implementations (such as [agetty(8)](http://linux.die.net/man/8/agetty)) where utmp/wtmp entries must be created and cleared before and after execution, or for services that shall be executed as if they were run by a `getty` process (see below). If the configured string is longer than four characters, it is truncated and the terminal four characters are used. This setting interprets %I style string replacements. This setting is unset by default, i.e. no utmp/wtmp entries are created or cleaned up for this service.

## `UtmpMode=`

Takes one of `init`, `login` or `user`. If `UtmpIdentifier=` is set, controls which type of [utmp(5)](https://man7.org/linux/man-pages/man5/utmp.5.html)/wtmp entries for this service are generated. This setting has no effect unless `UtmpIdentifier=` is set too. If `init` is set, only an `INIT_PROCESS` entry is generated and the invoked process must implement a `getty`-compatible utmp/wtmp logic. If `login` is set, first an `INIT_PROCESS` entry, followed by a `LOGIN_PROCESS` entry is generated. In this case, the invoked process must implement a [login(1)](http://linux.die.net/man/1/login)-compatible utmp/wtmp logic. If `user` is set, first an `INIT_PROCESS` entry, then a `LOGIN_PROCESS` entry and finally a `USER_PROCESS` entry is generated. In this case, the invoked process may be any process that is suitable to be run as session leader. Defaults to `init`.

Added in version 225.
