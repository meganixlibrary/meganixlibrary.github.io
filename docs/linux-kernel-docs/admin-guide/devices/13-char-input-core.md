---
title: "Linux allocated devices (4.x+ version): 13 char: Input core"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=13%20char,-Input"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 13 char: Input core

```
13 char       Input core
                0 = /dev/input/js0    First joystick
                1 = /dev/input/js1    Second joystick
                  ...
               32 = /dev/input/mouse0 First mouse
               33 = /dev/input/mouse1 Second mouse
                  ...
               63 = /dev/input/mice   Unified mouse
               64 = /dev/input/event0 First event queue
               65 = /dev/input/event1 Second event queue
                  ...

              Each device type has 5 bits (32 minors).
```
