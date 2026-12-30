---
title: "homectl(1): Login Behaviour Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Login%20Behaviour%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Login Behaviour Record Properties

## `--stop-delay=SECS`

Configures the time the per-user service manager shall continue to run after the all sessions of the user ended. The default is configured in [logind.conf(5)](../logind.conf.5.md) (for home directories of LUKS2 storage located on removable media this defaults to 0 though). A longer time makes sure quick, repetitive logins are more efficient as the user's service manager does not have to be started every time.

Added in version 245.

## `--kill-processes=BOOL`

Configures whether to kill all processes of the user on logout. The default is configured in [logind.conf(5)](../logind.conf.5.md).

Added in version 245.

## `--auto-login=BOOL`

Takes a boolean argument. Configures whether the graphical UI of the system should automatically log this user in if possible. Defaults to off. If less or more than one user is marked this way automatic login is disabled.

Added in version 245.

## `--session-launcher=LAUNCHER`

Takes a string argument. Configures the user's preferred session launcher .desktop entry file (i.e. `gnome`, `plasma`, or other names that appear in `/usr/share/xesssions/` or `/usr/share/wayland-sessions`). This is read by the display manager to pick the default session that is launched when the user logs in.

Added in version 256.

## `--session-type=TYPE`

Takes a string argument. Configures the user's preferred session type (i.e. `x11`, `wayland`, and other values accepted by `$XDG_SESSION_TYPE`). This is read by the display manage to pick the default session type the user is logged into.

Added in version 256.
