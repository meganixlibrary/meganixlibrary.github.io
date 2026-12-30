---
title: "systemd.service(5): Options: BusName="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#BusName="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: BusName=

Takes a D-Bus destination name that this service shall use. This option is mandatory for services where `Type=` is set to `dbus`. It is recommended to always set this property if known to make it easy to map the service name to the D-Bus destination. In particular, `systemctl service-log-level/service-log-target` verbs make use of this.
