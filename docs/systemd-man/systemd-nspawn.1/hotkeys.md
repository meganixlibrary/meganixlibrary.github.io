---
title: "systemd-nspawn(1): Hotkeys"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Hotkeys"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1.md"
---

# systemd-nspawn(1): Hotkeys

When invoked in interactive mode (i.e. the default `--console=interactive`), a few special keyboard shortcuts are understood that control the container runtime. These shortcuts need to be typed within 1s to have effect, otherwise they will be forwarded to the container as regular keypresses.

## Ctrl-] Ctrl-] Ctrl-]

Immediately terminate the container, killing all processes.

## Ctrl-] Ctrl-] r

Issue a reboot request to the container.

Added in version 258.

## Ctrl-] Ctrl-] p

Issue a shutdown request to the container.

Added in version 258.
