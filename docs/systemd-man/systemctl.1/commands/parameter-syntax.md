---
title: "systemctl(1): Commands: Parameter Syntax"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemctl.html#Parameter%20Syntax"
license: "LGPL-2.1-or-later"
summary: "Control the systemd system and service manager"
part_of: "systemctl.1/commands.md"
---

# systemctl(1): Commands: Parameter Syntax

Unit commands listed above take either a single unit name (designated as *`UNIT`*), or multiple unit specifications (designated as *`PATTERN`*…). In the first case, the unit name with or without a suffix must be given. If the suffix is not specified (unit name is "abbreviated"), systemctl will append a suitable suffix, `.service` by default, and a type-specific suffix in case of commands which operate only on specific unit types. For example,

```
# systemctl start sshd
```

and

```
# systemctl start sshd.service
```

are equivalent, as are

```
# systemctl isolate default
```

and

```
# systemctl isolate default.target
```

Note that (absolute) paths to device nodes are automatically converted to device unit names, and other (absolute) paths to mount unit names.

```
# systemctl status /dev/sda
# systemctl status /home
```

are equivalent to:

```
# systemctl status dev-sda.device
# systemctl status home.mount
```

In the second case, shell-style globs will be matched against the primary names of all units currently in memory; literal unit names, with or without a suffix, will be treated as in the first case. This means that literal unit names always refer to exactly one unit, but globs may match zero units and this is not considered an error.

Glob patterns use [fnmatch(3)](https://man7.org/linux/man-pages/man3/fnmatch.3.html), so normal shell-style globbing rules are used, and `*`, `?`, `[]` may be used. See [glob(7)](https://man7.org/linux/man-pages/man7/glob.7.html) for more details. The patterns are matched against the primary names of units currently in memory, and patterns which do not match anything are silently skipped. For example:

```
# systemctl stop "sshd@*.service"
```

will stop all `sshd@.service` instances. Note that alias names of units, and units that are not in memory are not considered for glob expansion.

For unit file commands, the specified *`UNIT`* should be the name of the unit file (possibly abbreviated, see above), or the absolute path to the unit file:

```
# systemctl enable foo.service
```

or

```
# systemctl link /path/to/foo.service
```
