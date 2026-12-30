---
title: "sd_event_source_get_event(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd_event_source_get_event.html"
license: "LGPL-2.1-or-later"
summary: "Retrieve the event loop of an event source"
---

# sd_event_source_get_event(3)

sd_event_source_get_event — Retrieve the event loop of an event source

```c
#include <systemd/sd-event.h>

sd_event* sd_event_source_get_event(sd_event_source *source);
```

## Description

`sd_event_source_get_event()` may be used to retrieve the event loop object the event source object specified as `source` is associated with. The event loop object is specified when creating an event source object with calls such as [sd_event_add_io(3)](sd_event_add_io.3.md) or [sd_event_add_time(3)](sd_event_add_time.3.md).

## Return Value

On success, `sd_event_source_get_event()` returns the associated event loop object. On failure, it returns `NULL`.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## History

`sd_event_source_get_event()` was added in version 229.

## See Also

[sd-event(3)](sd-event.3.md), [sd_event_add_io(3)](sd_event_add_io.3.md), [sd_event_add_time(3)](sd_event_add_time.3.md), [sd_event_add_signal(3)](sd_event_add_signal.3.md), [sd_event_add_child(3)](sd_event_add_child.3.md), [sd_event_add_inotify(3)](sd_event_add_inotify.3.md), [sd_event_add_defer(3)](sd_event_add_defer.3.md), [sd_event_source_set_userdata(3)](sd_event_source_set_userdata.3.md)
