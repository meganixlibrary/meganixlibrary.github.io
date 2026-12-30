---
title: "sd-hwdb(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd-hwdb.html"
license: "LGPL-2.1-or-later"
summary: "Read-only access to the hardware description database"
---

# sd-hwdb(3)

sd-hwdb — Read-only access to the hardware description database

```c
#include <systemd/sd-hwdb.h>
```

`pkg-config --cflags --libs libsystemd`

## Description

`sd-hwdb.h` is part of [libsystemd(3)](libsystemd.3.md) and allows read-only access the systemd database of hardware properties. See [hwdb(7)](hwdb.7.md) and [systemd-hwdb(8)](systemd-hwdb.8.md) for more information about the database.

See [sd_hwdb_new(3)](sd_hwdb_new.3.md) and [sd_hwdb_get(3)](sd_hwdb_get.3.md) for information about the functions available.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## See Also

[systemd(1)](systemd.1.md), [systemd-udevd.service(8)](systemd-udevd.service.8.md)
