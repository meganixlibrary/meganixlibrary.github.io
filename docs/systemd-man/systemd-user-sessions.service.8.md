---
title: "systemd-user-sessions.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-user-sessions.service.html"
license: "LGPL-2.1-or-later"
summary: "Permit user logins after boot, prohibit user logins at shutdown"
---

# systemd-user-sessions.service(8)

systemd-user-sessions.service, systemd-user-sessions — Permit user logins after boot, prohibit user logins at shutdown

`systemd-user-sessions.service`

`/usr/lib/systemd/systemd-user-sessions`

## Description

`systemd-user-sessions.service` is a service that controls user logins through [pam_nologin(8)](https://man7.org/linux/man-pages/man8/pam_nologin.8.html). After basic system initialization is complete, it removes `/run/nologin`, thus permitting logins. Before system shutdown, it creates `/run/nologin`, thus prohibiting further logins.

## See Also

[systemd(1)](systemd.1.md), [systemd-logind.service(8)](systemd-logind.service.8.md), [pam_nologin(8)](https://man7.org/linux/man-pages/man8/pam_nologin.8.html)
