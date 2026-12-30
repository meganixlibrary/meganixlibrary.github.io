---
title: "systemd.service(5): Service Templates"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#Service%20Templates"
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5.md"
---

# systemd.service(5): Service Templates

It is possible for `systemd` services to take a single argument via the `service@argument.service` syntax. Such services are called "instantiated" services, while the unit definition without the *`argument`* parameter is called a "template". An example could be a `dhcpcd@.service` service template which takes a network interface as a parameter to form an instantiated service. Within the service file, this parameter or "instance name" can be accessed with %-specifiers. See [systemd.unit(5)](../systemd.unit.5.md) for details.
