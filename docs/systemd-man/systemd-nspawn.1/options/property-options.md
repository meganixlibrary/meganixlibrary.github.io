---
title: "systemd-nspawn(1): Options: Property Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Property%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Property Options

## `-S`, `--slice=`

Make the container part of the specified slice, instead of the default `machine.slice`. This applies only if the machine is run in its own scope unit, i.e. if `--keep-unit` is not used.

Added in version 206.

## `--property=`

Set a unit property on the scope unit to register for the machine. This applies only if the machine is run in its own scope unit, i.e. if `--keep-unit` is not used. Takes unit property assignments in the same format as `systemctl set-property`. This is useful to set memory limits and similar for the container.

Added in version 220.

## `--register=`

Controls whether the container is registered with [systemd-machined(8)](../../systemd-machined.service.8.md). Takes a boolean argument or `auto`, and defaults to `auto`. This option should be enabled when the container runs a full Operating System (more specifically: a system and service manager as PID 1), and is useful to ensure that the container is accessible via [machinectl(1)](../../machinectl.1.md) and shown by tools such as [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html). If the container does not run a service manager, it is recommended to set this option to `no`. When set to `auto`, registration is attempted but failures are ignored.

Added in version 209.

## `--keep-unit`

Instead of creating a transient scope unit to run the container in, simply use the service or scope unit `systemd-nspawn` has been invoked in. If `--register=yes` is set this unit is registered with [systemd-machined(8)](../../systemd-machined.service.8.md). This switch should be used if `systemd-nspawn` is invoked from within a service unit, and the service unit's sole purpose is to run a single `systemd-nspawn` container. This option is not available if run from a user session.

Note that passing `--keep-unit` disables the effect of `--slice=` and `--property=`. Use `--keep-unit` and `--register=no` in combination to disable any kind of unit allocation or registration with `systemd-machined`.

Added in version 209.
