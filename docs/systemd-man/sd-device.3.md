---
title: "sd-device(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd-device.html"
license: "LGPL-2.1-or-later"
summary: "API for enumerating and introspecting local devices"
---

# sd-device(3)

sd-device — API for enumerating and introspecting local devices

```c
#include <systemd/sd-device.h>
```

`pkg-config --cflags --libs libsystemd`

## Description

`sd-device.h` is part of [libsystemd(3)](libsystemd.3.md) and provides an API to introspect and enumerate devices on the local system. It provides a programmatic interface to the database of devices and their properties managed by [systemd-udevd.service(8)](systemd-udevd.service.8.md). This API is a replacement for [libudev(3)](libudev.3.md) and `libudev.h`.

See [sd_device_get_syspath(3)](sd_device_get_syspath.3.md),, [sd_device_ref(3)](sd_device_ref.3.md) for more information about the functions available.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## See Also

[systemd(1)](systemd.1.md), [sd-event(3)](sd-event.3.md), [udevadm(8)](udevadm.8.md)
