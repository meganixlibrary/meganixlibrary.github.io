---
title: "systemd.unit(5): Automatic dependencies"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.unit.html#Automatic%20dependencies"
license: "LGPL-2.1-or-later"
summary: "Unit configuration"
part_of: "systemd.unit.5.md"
---

# systemd.unit(5): Automatic dependencies

## Implicit Dependencies

A number of unit dependencies are implicitly established, depending on unit type and unit configuration. These implicit dependencies can make unit configuration file cleaner. For the implicit dependencies in each unit type, please refer to section "Implicit Dependencies" in respective man pages.

For example, service units with `Type=dbus` automatically acquire dependencies of type `Requires=` and `After=` on `dbus.socket`. See [systemd.service(5)](../systemd.service.5.md) for details.

## Default Dependencies

Default dependencies are similar to implicit dependencies, but can be turned on and off by setting `DefaultDependencies=` to `yes` (the default) and `no`, while implicit dependencies are always in effect. See section "Default Dependencies" in respective man pages for the effect of enabling `DefaultDependencies=` in each unit types.

For example, target units will complement all configured dependencies of type `Wants=` or `Requires=` with dependencies of type `After=`. See [systemd.target(5)](../systemd.target.5.md) for details. Note that this behavior can be opted out by setting `DefaultDependencies=no` in the specified units, or it can be selectively overridden via an explicit `Before=` dependency.
