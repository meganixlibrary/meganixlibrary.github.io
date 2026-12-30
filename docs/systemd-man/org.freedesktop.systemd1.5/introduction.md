---
title: "org.freedesktop.systemd1(5): Introduction"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Introduction"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Introduction

[systemd(1)](../systemd.1.md) and its auxiliary daemons expose a number of APIs over D-Bus. This page only describes the various APIs exposed by the system and service manager itself. It does not cover the auxiliary daemons.

The service manager exposes a number of objects on the bus: one `Manager` object as a central entry point for clients along with individual objects for each unit and for each queued job. The unit objects implement a generic `Unit` interface as well as a type-specific interface. For example, service units implement both `org.freedesktop.systemd1.Unit` and `org.freedesktop.systemd1.Service`. The manager object can list unit and job objects or directly convert a unit name or job identifier to a bus path of the corresponding D-Bus object.

Properties exposing time values are usually encoded in microseconds (μs) on the bus, even if their corresponding settings in the unit files are in seconds.

PID 1 uses [polkit](https://www.freedesktop.org/software/polkit/docs/latest/) to allow access to privileged operations for unprivileged processes. Some operations (such as shutdown/reboot/suspend) are also available through the D-Bus API of logind, see [org.freedesktop.login1(5)](../org.freedesktop.login1.5.md).
