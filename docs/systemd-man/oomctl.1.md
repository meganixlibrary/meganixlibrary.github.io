---
title: "oomctl(1)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/oomctl.html"
license: "LGPL-2.1-or-later"
summary: "Analyze the state stored in systemd-oomd"
---

# oomctl(1)

oomctl — Analyze the state stored in `systemd-oomd`

`oomctl [OPTIONS...] {COMMAND}`

## Description

`oomctl` may be used to get information about the various contexts read in by the [systemd(1)](systemd.1.md) userspace out-of-memory (OOM) killer, [systemd-oomd(8)](systemd-oomd.service.8.md).

## Commands

The following commands are understood:

### `dump`

Show the current state of the cgroups and system contexts stored by `systemd-oomd`.

Added in version 247.

## Options

The following options are understood:

### `-h`, `--help`

Print a short help text and exit.

### `--version`

Print a short version string and exit.

### `--no-pager`

Do not pipe output into a pager.

## Exit status

On success, 0 is returned, a non-zero failure code otherwise.

## See Also

[systemd(1)](systemd.1.md), [systemd-oomd.service(8)](systemd-oomd.service.8.md), [oomd.conf(5)](oomd.conf.5.md)
