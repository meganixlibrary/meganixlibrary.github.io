---
title: "sd-path(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd-path.html"
license: "LGPL-2.1-or-later"
summary: "APIs to query file system paths"
---

# sd-path(3)

sd-path — APIs to query file system paths

```c
#include <systemd/sd-path.h>
```

`pkg-config --cflags --libs libsystemd`

## Description

`sd-path.h` is part of [libsystemd(3)](libsystemd.3.md) and provides APIs to query file system paths. This functionality is similar to the command-line functionality provided by [systemd-path(1)](systemd-path.1.md).

See [sd_path_lookup(3)](sd_path_lookup.3.md) for information about the functions available.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## See Also

[systemd(1)](systemd.1.md), [systemd-path(1)](systemd-path.1.md), [pkg-config(1)](http://linux.die.net/man/1/pkg-config)
