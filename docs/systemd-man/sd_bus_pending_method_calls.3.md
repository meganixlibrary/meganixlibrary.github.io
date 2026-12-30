---
title: "sd_bus_pending_method_calls(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd_bus_pending_method_calls.html"
license: "LGPL-2.1-or-later"
summary: "Return the number of currently pending, outgoing method calls"
---

# sd_bus_pending_method_calls(3)

sd_bus_pending_method_calls — Return the number of currently pending, outgoing method calls

```c
#include <systemd/sd-bus.h>

int sd_bus_pending_method_calls(sd_bus *bus);
```

## Description

`sd_bus_pending_method_calls()` returns the number of currently pending outgoing method calls, i.e. method calls enqueued with [sd_bus_call_async(3)](sd_bus_call.3.md) for which no reply has been received yet, and which have not reached a timeout yet.

The `bus` argument may be `NULL`, in which case zero is returned.

## Return Value

This function returns 0 if there are no pending method calls, or a `NULL` bus object was specified. On failure, a negative errno-style error code is returned.

### Errors

Returned errors may indicate the following problems:

#### `-ECHILD`

The bus connection has been created in a different process, library or module instance.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## History

`sd_bus_pending_method_calls()` was added in version 257.

## See Also

[systemd(1)](systemd.1.md), [sd-bus(3)](sd-bus.3.md), [sd_bus_call_async(3)](sd_bus_call.3.md)
