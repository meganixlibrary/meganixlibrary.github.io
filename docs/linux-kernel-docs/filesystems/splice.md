---
title: "splice and pipes"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/splice.html"
license: "GPL-2.0-only"
---

# splice and pipes

## splice API

splice is a method for moving blocks of data around inside the kernel, without continually transferring them between the kernel and user space.

[the documentation that upstream's build takes from the comments in `fs/splice.c`, not in this copy]

## pipes API

Pipe interfaces are all for in-kernel (builtin image) use. They are not exported for use by modules.

[the documentation that upstream's build takes from the comments in `include/linux/pipe_fs_i.h`, not in this copy]

[the documentation that upstream's build takes from the comments in `fs/pipe.c`, not in this copy]
