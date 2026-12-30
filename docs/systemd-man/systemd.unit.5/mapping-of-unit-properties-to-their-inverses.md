---
title: "systemd.unit(5): Mapping of unit properties to their inverses"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.unit.html#Mapping%20of%20unit%20properties%20to%20their%20inverses"
license: "LGPL-2.1-or-later"
summary: "Unit configuration"
part_of: "systemd.unit.5.md"
---

# systemd.unit(5): Mapping of unit properties to their inverses

Unit settings that create a relationship with a second unit usually show up in properties of both units, for example in `systemctl show` output. In some cases the name of the property is the same as the name of the configuration setting, but not always. This table lists the properties that are shown on two units which are connected through some dependency, and shows which property on "source" unit corresponds to which property on the "target" unit.

**Table 4. "Forward" and "reverse" unit properties**

| "Forward" property | "Reverse" property | Where used |  |
| --- | --- | --- | --- |
| `Before=` | `After=` | [Unit] section |  |
| `After=` | `Before=` | [Unit] section |  |
| `Requires=` | `RequiredBy=` | [Unit] section | [Install] section |
| `Wants=` | `WantedBy=` | [Unit] section | [Install] section |
| `Upholds=` | `UpheldBy=` | [Unit] section | [Install] section |
| `PartOf=` | `ConsistsOf=` | [Unit] section | an automatic property |
| `BindsTo=` | `BoundBy=` | [Unit] section | an automatic property |
| `Requisite=` | `RequisiteOf=` | [Unit] section | an automatic property |
| `Conflicts=` | `ConflictedBy=` | [Unit] section | an automatic property |
| `Triggers=` | `TriggeredBy=` | Automatic properties, see notes below |  |
| `PropagatesReloadTo=` | `ReloadPropagatedFrom=` | [Unit] section |  |
| `ReloadPropagatedFrom=` | `PropagatesReloadTo=` | [Unit] section |  |
| `PropagatesStopTo=` | `StopPropagatedFrom=` | [Unit] section |  |
| `StopPropagatedFrom=` | `PropagatesStopTo=` | [Unit] section |  |
| `Following=` | n/a | An automatic property |  |

Note: `WantedBy=`, `RequiredBy=`, and `UpheldBy=` are used in the [Install] section to create symlinks in `.wants/`, `.requires/`, and `.upholds/` directories. They cannot be used directly as a unit configuration setting.

Note: `ConsistsOf=`, `BoundBy=`, `RequisiteOf=`, `ConflictedBy=` are created implicitly along with their reverses and cannot be specified directly.

Note: `Triggers=` is created implicitly between a socket, path unit, or an automount unit, and the unit they activate. By default, a unit with the same name is triggered, but this can be overridden using `Sockets=`, `Service=`, and `Unit=` settings. See [systemd.service(5)](../systemd.service.5.md), [systemd.socket(5)](../systemd.socket.5.md), [systemd.path(5)](../systemd.path.5.md), and [systemd.automount(5)](../systemd.automount.5.md) for details. `TriggeredBy=` is created implicitly on the triggered unit.

Note: `Following=` is used to group device aliases and points to the "primary" device unit that systemd is using to track device state, usually corresponding to a sysfs path. It does not show up in the "target" unit.
