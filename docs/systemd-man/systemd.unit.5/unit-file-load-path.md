---
title: "systemd.unit(5): Unit File Load Path"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.unit.html#Unit%20File%20Load%20Path"
license: "LGPL-2.1-or-later"
summary: "Unit configuration"
part_of: "systemd.unit.5.md"
---

# systemd.unit(5): Unit File Load Path

Unit files are loaded from a set of paths determined during compilation, described in the two tables below. Unit files found in directories listed earlier override files with the same name in directories lower in the list [1].

[1] 💣💥🧨💥💥💣 Please note that those configuration files must be available at all times. If `/usr/local/` is a separate partition, it may not be available during early boot, and must not be used for configuration.

When the variable `$SYSTEMD_UNIT_PATH` is set, the contents of this variable overrides the unit load path. If `$SYSTEMD_UNIT_PATH` ends with an empty component (`:`), the usual unit load path will be appended to the contents of the variable.

**Table 1. Load path when running in system mode (`--system`).**

| Path | Description |
| --- | --- |
| `/etc/systemd/system.control` | Persistent and transient configuration created using the dbus API |
| `/run/systemd/system.control` | Persistent and transient configuration created using the dbus API |
| `/run/systemd/transient` | Dynamic configuration for transient units |
| `/run/systemd/generator.early` | Generated units with high priority (see *`early-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |
| `/etc/systemd/system` | System units created by the administrator |
| `/run/systemd/system` | Runtime units |
| `/run/systemd/generator` | Generated units with medium priority (see *`normal-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |
| `/usr/local/lib/systemd/system` | System units installed by the administrator |
| `/usr/lib/systemd/system` | System units installed by the distribution package manager |
| `/run/systemd/generator.late` | Generated units with low priority (see *`late-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |

**Table 2. Load path when running in user mode (`--user`).**

| Path | Description |
| --- | --- |
| `$XDG_CONFIG_HOME/systemd/user.control` or `~/.config/systemd/user.control` | Persistent and transient configuration created using the dbus API (`$XDG_CONFIG_HOME` is used if set, `~/.config` otherwise) |
| `$XDG_RUNTIME_DIR/systemd/user.control` | Persistent and transient configuration created using the dbus API (`$XDG_CONFIG_HOME` is used if set, `~/.config` otherwise) |
| `$XDG_RUNTIME_DIR/systemd/transient` | Dynamic configuration for transient units |
| `$XDG_RUNTIME_DIR/systemd/generator.early` | Generated units with high priority (see *`early-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |
| `$XDG_CONFIG_HOME/systemd/user` or `$HOME/.config/systemd/user` | User configuration (`$XDG_CONFIG_HOME` is used if set, `~/.config` otherwise) |
| `$XDG_CONFIG_DIRS/systemd/user` or `/etc/xdg/systemd/user` | Additional configuration directories as specified by the XDG base directory specification (`$XDG_CONFIG_DIRS` is used if set, `/etc/xdg` otherwise) |
| `/etc/systemd/user` | User units created by the administrator |
| `$XDG_RUNTIME_DIR/systemd/user` | Runtime units (only used when $XDG_RUNTIME_DIR is set) |
| `/run/systemd/user` | Runtime units |
| `$XDG_RUNTIME_DIR/systemd/generator` | Generated units with medium priority (see *`normal-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |
| `$XDG_DATA_HOME/systemd/user` or `$HOME/.local/share/systemd/user` | Units of packages that have been installed in the home directory (`$XDG_DATA_HOME` is used if set, `~/.local/share` otherwise) |
| `$XDG_DATA_DIRS/systemd/user` or `/usr/local/share/systemd/user` and `/usr/share/systemd/user` | Additional data directories as specified by the XDG base directory specification (`$XDG_DATA_DIRS` is used if set, `/usr/local/share` and `/usr/share` otherwise) |
| `$dir/systemd/user` for each `$dir` in `$XDG_DATA_DIRS` | Additional locations for installed user units, one for each entry in `$XDG_DATA_DIRS` |
| `/usr/local/lib/systemd/user` | User units installed by the administrator |
| `/usr/lib/systemd/user` | User units installed by the distribution package manager |
| `$XDG_RUNTIME_DIR/systemd/generator.late` | Generated units with low priority (see *`late-dir`* in [systemd.generator(7)](../systemd.generator.7.md)) |

The set of load paths for the user manager instance may be augmented or changed using various environment variables. And environment variables may in turn be set using environment generators, see [systemd.environment-generator(7)](../systemd.environment-generator.7.md). In particular, `$XDG_DATA_HOME` and `$XDG_DATA_DIRS` may be easily set using [systemd-environment-d-generator(8)](../systemd-environment-d-generator.8.md). Thus, directories listed here are just the defaults. To see the actual list that would be used based on compilation options and current environment use

```
systemd-analyze --user unit-paths
```

Moreover, additional units might be loaded into systemd from directories not on the unit load path by creating a symlink pointing to a unit file in the directories. You can use `systemctl link` for this; see [systemctl(1)](../systemctl.1.md). The file system where the linked unit files are located must be accessible when systemd is started (e.g. anything underneath `/home/` or `/var/` is not allowed, unless those directories are located on the root file system).

It is important to distinguish "linked unit files" from "unit file aliases": any symlink where the symlink *target* is within the unit load path becomes an alias: the source name and the target file name must satisfy specific constraints listed above in the discussion of aliases, but the symlink target does not have to exist, and in fact the symlink target path is not used, except to check whether the target is within the unit load path. In contrast, a symlink which goes outside of the unit load path signifies a linked unit file. The symlink is followed when loading the file, but the destination name is otherwise unused (and may even not be a valid unit file name). For example, symlinks `/etc/systemd/system/alias1.service` → `service1.service`, `/etc/systemd/system/alias2.service` → `/usr/lib/systemd/service1.service`, `/etc/systemd/system/alias3.service` → `/etc/systemd/system/service1.service` are all valid aliases and `service1.service` will have four names, even if the unit file is located at `/run/systemd/system/service1.service`. In contrast, a symlink `/etc/systemd/system/link1.service` → `../link1_service_file` means that `link1.service` is a "linked unit" and the contents of `/etc/systemd/link1_service_file` provide its configuration.
