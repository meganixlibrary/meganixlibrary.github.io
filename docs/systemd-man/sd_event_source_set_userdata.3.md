---
title: "sd_event_source_set_userdata(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd_event_source_set_userdata.html"
license: "LGPL-2.1-or-later"
summary: "Set or retrieve user data pointer of event sources"
---

# sd_event_source_set_userdata(3)

sd_event_source_set_userdata, sd_event_source_get_userdata — Set or retrieve user data pointer of event sources

```c
#include <systemd/sd-event.h>

void* sd_event_source_set_userdata(sd_event_source *source, void *userdata);

void* sd_event_source_get_userdata(sd_event_source *source);
```

## Description

`sd_event_source_set_userdata()` may be used to set an arbitrary user data pointer for the event source object specified as `source`. The user data pointer is usually specified when creating an event source object with calls such as [sd_event_add_io(3)](sd_event_add_io.3.md) or [sd_event_add_time(3)](sd_event_add_time.3.md), and may be updated with this call. The user data pointer is also passed to all handler callback functions associated with the event source. The `userdata` parameter specifies the new user data pointer to set, the function returns the previous user data pointer. Note that `NULL` is a valid user data pointer.

`sd_event_source_get_userdata()` may be used to query the current user data pointer assigned to the event source object `source`.

## Return Value

On success, `sd_event_source_set_userdata()` and `sd_event_source_get_userdata()` return the previously set user data pointer. On failure, they return `NULL`.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## History

`sd_event_source_set_userdata()` and `sd_event_source_get_userdata()` were added in version 229.

## See Also

[sd-event(3)](sd-event.3.md), [sd_event_add_io(3)](sd_event_add_io.3.md), [sd_event_add_time(3)](sd_event_add_time.3.md), [sd_event_add_signal(3)](sd_event_add_signal.3.md), [sd_event_add_child(3)](sd_event_add_child.3.md), [sd_event_add_inotify(3)](sd_event_add_inotify.3.md), [sd_event_add_defer(3)](sd_event_add_defer.3.md), [sd_event_source_set_description(3)](sd_event_source_set_description.3.md)
