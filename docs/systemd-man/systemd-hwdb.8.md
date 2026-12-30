---
title: "systemd-hwdb(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-hwdb.html"
license: "LGPL-2.1-or-later"
summary: "hardware database management tool"
---

# systemd-hwdb(8)

systemd-hwdb — hardware database management tool

`systemd-hwdb [options] update`

`systemd-hwdb [options] query modalias`

## Description

`systemd-hwdb` expects a command and command specific arguments. It manages the binary hardware database.

## Options

### `--usr`

Generate in /usr/lib/udev instead of /etc/udev.

Added in version 219.

### `-r`, `--root=PATH`

Alternate root path in the filesystem.

Added in version 219.

### `-s`, `--strict`

When updating, return non-zero exit value on any parsing error.

Added in version 239.

### `-h`, `--help`

Print a short help text and exit.

### systemd-hwdb [*`options`*] update

Update the binary database.

### systemd-hwdb [*`options`*] query *`MODALIAS`*

Query database and print result.

## See Also

[systemd(1)](systemd.1.md) [hwdb(7)](hwdb.7.md)
