---
title: "systemd.service(5): Options: RestartMode="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RestartMode="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RestartMode=

Takes a string value that specifies how a service should restart:

- If set to `normal` (the default), the service restarts by going through a failed/inactive state.

  Added in version 254.

- If set to `direct`, the service transitions to the activating state directly during auto-restart, skipping failed/inactive state. `ExecStopPost=` is still invoked. `OnSuccess=` and `OnFailure=` are skipped.

  This option is useful in cases where a dependency can fail temporarily but we do not want these temporary failures to make the dependent units fail. Dependent units are not notified of these temporary failures.

  Added in version 254.

- If set to `debug`, the service manager will log messages that are related to this unit at debug level while automated restarts are attempted, until either the service hits the rate limit or it succeeds, and the `$DEBUG_INVOCATION=1` environment variable will be set for the unit. This is useful to be able to get additional information when a service fails to start, without needing to proactively or permanently enable debug level logging in systemd, which is very verbose. This is otherwise equivalent to `normal` mode.

  Added in version 257.

Added in version 254.
