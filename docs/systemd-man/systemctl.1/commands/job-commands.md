---
title: "systemctl(1): Commands: Job Commands"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemctl.html#Job%20Commands"
license: "LGPL-2.1-or-later"
summary: "Control the systemd system and service manager"
part_of: "systemctl.1/commands.md"
---

# systemctl(1): Commands: Job Commands

## `list-jobs [PATTERN…]`

List jobs that are in progress. If one or more *`PATTERN`*s are specified, only jobs for units matching one of them are shown.

When combined with `--after` or `--before` the list is augmented with information on which other job each job is waiting for, and which other jobs are waiting for it, see above.

Added in version 233.

## `cancel [JOB…]`

Cancel one or more jobs specified on the command line by their numeric job IDs. If no job ID is specified, cancel all pending jobs.

Added in version 233.
