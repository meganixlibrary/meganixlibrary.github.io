---
title: "homectl(1): Exit status"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Exit%20status"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Exit status

On success, 0 is returned, a non-zero failure code otherwise.

When a command is invoked with `with`, the exit status of the child is propagated. Effectively, `homectl` will exit without error if the command is successfully invoked *and* finishes successfully.
