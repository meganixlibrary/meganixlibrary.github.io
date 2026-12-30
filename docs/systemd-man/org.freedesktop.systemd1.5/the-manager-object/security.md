---
title: "org.freedesktop.systemd1(5): The Manager Object: Security"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Security"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5/the-manager-object.md"
---

# org.freedesktop.systemd1(5): The Manager Object: Security

Read access is generally granted to all clients. Additionally, for unprivileged clients, some operations are allowed through the polkit privilege system. Operations which modify unit state (`StartUnit()`, `StopUnit()`, `KillUnit()`, `KillUnitSubgroup()`, `QueueSignalUnit()`, `RestartUnit()` and similar, `SetUnitProperties()`) require `org.freedesktop.systemd1.manage-units`. Operations which modify unit file enablement state (`EnableUnitFiles()`, `DisableUnitFiles()`, `EnableUnitFilesWithFlags()`, `DisableUnitFilesWithFlags()`, `ReenableUnitFiles()`, `LinkUnitFiles()`, `PresetUnitFiles()`, `MaskUnitFiles()`, and similar) require `org.freedesktop.systemd1.manage-unit-files`. Operations which modify the exported environment (`SetEnvironment()`, `UnsetEnvironment()`, `UnsetAndSetEnvironment()`) require `org.freedesktop.systemd1.set-environment`. `Reload()` and `Reexecute()` require `org.freedesktop.systemd1.reload-daemon`. Operations which dump internal state require `org.freedesktop.systemd1.bypass-dump-ratelimit` to avoid rate limits.
