---
title: "sd_bus_message_sensitive(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd_bus_message_sensitive.html"
license: "LGPL-2.1-or-later"
summary: "Mark a message object as containing sensitive data"
---

# sd_bus_message_sensitive(3)

sd_bus_message_sensitive — Mark a message object as containing sensitive data

```c
#include <systemd/sd-bus.h>

int sd_bus_message_sensitive(sd_bus_message *message);
```

## Description

`sd_bus_message_sensitive()` marks an allocated bus message as containing sensitive data. This ensures that the message data is carefully removed from memory (specifically, overwritten with zero bytes) when released. It is recommended to mark all incoming and outgoing messages like this that contain security credentials and similar data that should be dealt with carefully. Note that it is not possible to unmark messages like this, it is a one way operation. If a message is already marked sensitive and then marked sensitive a second time the message remains marked so and no further operation is executed.

As a safety precaution all messages that are created as reply to messages that are marked sensitive are also implicitly marked so.

## Return Value

On success, this functions return 0 or a positive integer. On failure, it returns a negative errno-style error code.

### Errors

Returned errors may indicate the following problems:

#### `-EINVAL`

The `message` parameter is `NULL`.

Added in version 245.

## Notes

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.

The code described here uses [getenv(3)](https://man7.org/linux/man-pages/man3/getenv.3.html), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call [setenv(3)](https://man7.org/linux/man-pages/man3/setenv.3.html) from a parallel thread. It is recommended to only do calls to `setenv()` from an early phase of the program when no other threads have been started.

## History

`sd_bus_message_sensitive()` was added in version 245.

## See Also

[systemd(1)](systemd.1.md), [sd-bus(3)](sd-bus.3.md), [sd_bus_message_new_method_call(3)](sd_bus_message_new_method_call.3.md)
