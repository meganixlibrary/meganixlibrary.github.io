---
title: "systemd.service(5): Options: RefreshOnReload="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#RefreshOnReload="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: RefreshOnReload=

Takes a boolean argument, or a list of resources defined in [systemd.exec(5)](../../systemd.exec.5.md). Possible values are `extensions` and `credentials`, separated by space. Prepending the list with a single tilde character (`~`) inverts the effect. Defaults to `extensions`. An empty assignment resets the list to default. If enabled, the corresponding resources (`ExtensionImages=`/`ExtensionDirectories=` for `extensions` and `LoadCredential=`/`ImportCredential=`/ `SetCredential=` (along with their `Encrypted` counterparts) for `credentials`) will be refreshed on service reload. If `yes`, all resources listed above that are used by the service shall be refreshed.

Specially, if this option is set explicitly, and the respective resources are in use, the service may be reloaded without any actual reload mechanism (`ExecReload=` or `Type=notify-reload`) for notifying the main process, in which case the reload is considered complete immediately after refreshing.

Added in version 260.

Check [systemd.unit(5)](../../systemd.unit.5.md), [systemd.exec(5)](../../systemd.exec.5.md), and [systemd.kill(5)](../../systemd.kill.5.md) for more settings.
