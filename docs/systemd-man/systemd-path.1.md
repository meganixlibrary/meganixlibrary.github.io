---
title: "systemd-path(1)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-path.html"
license: "LGPL-2.1-or-later"
summary: "List and query system and user paths"
---

# systemd-path(1)

systemd-path — List and query system and user paths

`systemd-path [OPTIONS...] [NAME...]`

## Description

`systemd-path` may be used to query system and user paths. The tool makes many of the paths described in [file-hierarchy(7)](file-hierarchy.7.md) available for querying.

When invoked without arguments, a list of known paths and their current values is shown. When at least one argument is passed, the path with this name is queried and its value shown. The variables whose name begins with `search-` do not refer to individual paths, but instead to a list of colon-separated search paths, in their order of precedence.

Note that paths which depend on environment variables are computed with `systemd-path`'s invoked environment, and not the system or user manager's environment. As such, the output of `systemd-path` may not reflect the behavior of manager processes.

## Options

The following options are understood:

### `--suffix=`

Printed paths are suffixed by the specified string.

Added in version 215.

### `--no-pager`

Do not pipe output into a pager.

### `-h`, `--help`

Print a short help text and exit.

### `--version`

Print a short version string and exit.

## Exit status

On success, 0 is returned, a non-zero failure code otherwise.

## See Also

[systemd(1)](systemd.1.md), [file-hierarchy(7)](file-hierarchy.7.md)
