---
title: "systemd-rfkill.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-rfkill.service.html"
license: "LGPL-2.1-or-later"
summary: "Load and save the RF kill switch state at boot and change"
---

# systemd-rfkill.service(8)

systemd-rfkill.service, systemd-rfkill.socket, systemd-rfkill — Load and save the RF kill switch state at boot and change

`systemd-rfkill.service`

`systemd-rfkill.socket`

`/usr/lib/systemd/systemd-rfkill`

## Description

`systemd-rfkill.service` is a service that restores the RF kill switch state at early boot and saves it on each change. On disk, the RF kill switch state is stored in `/var/lib/systemd/rfkill/`.

## Kernel Command Line

`systemd-rfkill` understands the following kernel command line parameter. See also [kernel-command-line(7)](kernel-command-line.7.md).

### `systemd.restore_state=`

Takes a boolean argument. Defaults to `1`. If `0`, does not restore the rfkill settings on boot. However, settings will still be stored on shutdown.

Added in version 227.

## See Also

[systemd(1)](systemd.1.md)
