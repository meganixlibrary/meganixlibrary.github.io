---
title: "XDG Base Directory: Specification"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Base_Directory#Specification"
license: "GFDL-1.3-or-later"
aliases: ["XDG Base Directory support"]
categories: ["Freedesktop.org", "Configuration files", "Development"]
revision: 888864
updated: "2026-10-27"
part_of: "XDG_Base_Directory.md"
---

# XDG Base Directory: Specification

Please read the [full specification](https://specifications.freedesktop.org/basedir-spec/latest/). This section will attempt to break down the essence of what it tries to achieve.

Only `XDG_RUNTIME_DIR` is set by default through [pam_systemd(8)](https://man.archlinux.org/man/pam_systemd.8). It is up to the user to explicitly define the other variables according to the specification. Changing it might cause issues with [pipewire and screen sharing on chromium](../PipeWire.md).

See [Environment variables#Globally](../Environment_variables.md#globally) for information on defining variables.

## User directories

- `XDG_CONFIG_HOME`
  - Where user-specific configurations should be written (analogous to `/etc`).
  - Should default to `$HOME/.config`.

- `XDG_CACHE_HOME`
  - Where user-specific non-essential (cached) data should be written (analogous to `/var/cache`).
  - Should default to `$HOME/.cache`.

- `XDG_DATA_HOME`
  - Where user-specific data files should be written (analogous to `/usr/share`).
  - Should default to `$HOME/.local/share`.

- `XDG_STATE_HOME`
  - Where user-specific state files should be written (analogous to `/var/lib`).
  - Should default to `$HOME/.local/state`.

- `XDG_RUNTIME_DIR`
  - Used for non-essential, user-specific data files such as sockets, named pipes, etc.
  - Not required to have a default value; warnings should be issued if not set or equivalents provided.
  - Must be owned by the user with an access mode of `0700`.
  - Filesystem fully featured by standards of OS.
  - Must be on the local filesystem.
  - May be subject to periodic cleanup.
  - Modified every 6 hours or set sticky bit if persistence is desired.
  - Can only exist for the duration of the user's login.
  - Should not store large files as it may be mounted as a tmpfs.
  - pam_systemd sets this to `/run/user/$UID`.

## System directories

- `XDG_DATA_DIRS`
  - List of directories separated by `:` (analogous to `PATH`).
  - Should default to `/usr/local/share:/usr/share`.

- `XDG_CONFIG_DIRS`
  - List of directories separated by `:` (analogous to `PATH`).
  - Should default to `/etc/xdg`.
