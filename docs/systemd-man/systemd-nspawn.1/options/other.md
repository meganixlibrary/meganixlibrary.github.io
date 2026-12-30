---
title: "systemd-nspawn(1): Options: Other"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Other"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Other

## `--system`, `--user`

Specify whether to run in system or user scope. This controls which service manager and machined instance to interact with, as well as operational defaults such as user namespace mode and private networking. If neither is specified, `--system` is implied when running as root, `--user` otherwise.

Note: for backwards compatibility, `--user` followed by a positional argument is interpreted as the deprecated `--user=NAME` form (now `--uid=`). To use `--user` for scope selection when positional arguments follow, separate them with `--`.

Added in version 261.

## `--no-pager`

Do not pipe output into a pager.

## `-h`, `--help`

Print a short help text and exit.

## `--version`

Print a short version string and exit.

## `--no-ask-password`

Do not query the user for authentication for privileged operations.
