---
title: "systemd-update-utmp.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-update-utmp.service.html"
license: "LGPL-2.1-or-later"
summary: "Write audit and utmp updates at bootup and shutdown"
---

# systemd-update-utmp.service(8)

systemd-update-utmp.service, systemd-update-utmp — Write audit and utmp updates at bootup and shutdown

`systemd-update-utmp.service`

`/usr/lib/systemd/systemd-update-utmp`

## Description

`systemd-update-utmp.service` is a service that writes system reboots and shutdown requests to utmp and wtmp, as well as the audit logs.

## See Also

[systemd(1)](systemd.1.md), [utmp(5)](https://man7.org/linux/man-pages/man5/utmp.5.html), [auditd(8)](https://man7.org/linux/man-pages/man8/auditd.8.html)
