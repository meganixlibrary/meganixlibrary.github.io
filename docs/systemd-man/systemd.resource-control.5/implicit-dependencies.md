---
title: "systemd.resource-control(5): Implicit Dependencies"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#Implicit%20Dependencies"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5.md"
---

# systemd.resource-control(5): Implicit Dependencies

The following dependencies are implicitly added:

- Units with the `Slice=` setting set automatically acquire `Requires=` and `After=` dependencies on the specified slice unit.
