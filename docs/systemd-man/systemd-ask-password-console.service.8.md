---
title: "systemd-ask-password-console.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-ask-password-console.service.html"
license: "LGPL-2.1-or-later"
summary: "Query the user for system passwords on the console and via wall"
---

# systemd-ask-password-console.service(8)

systemd-ask-password-console.service, systemd-ask-password-console.path, systemd-ask-password-wall.service, systemd-ask-password-wall.path — Query the user for system passwords on the console and via wall

- `systemd-ask-password-console.service`
- `systemd-ask-password-console.path`
- `systemd-ask-password-wall.service`
- `systemd-ask-password-wall.path`

## Description

`systemd-ask-password-console.service` is a system service that queries the user for system passwords (such as hard disk encryption keys and SSL certificate passphrases) on the console. It is intended to be used during boot to ensure proper handling of passwords necessary for boot. `systemd-ask-password-wall.service` is a system service that informs all logged in users for system passwords via [wall(1)](https://man7.org/linux/man-pages/man1/wall.1.html). It is intended to be used after boot to ensure that users are properly notified.

See the [developer documentation](https://systemd.io/PASSWORD_AGENTS/) for more information about the system password logic.

Note that these services invoke [systemd-tty-ask-password-agent(1)](systemd-tty-ask-password-agent.1.md) with either the `--watch --console` or `--watch --wall` command line parameters.

## See Also

[systemd(1)](systemd.1.md), [systemd-tty-ask-password-agent(1)](systemd-tty-ask-password-agent.1.md), [wall(1)](https://man7.org/linux/man-pages/man1/wall.1.html)
