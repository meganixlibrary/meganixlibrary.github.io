---
title: "systemd.exec(5): Sandboxing: MemoryKSM="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#MemoryKSM="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: MemoryKSM=

Takes a boolean argument. When set, it enables KSM (kernel samepage merging) for the processes. KSM is a memory-saving de-duplication feature. Anonymous memory pages with identical content can be replaced by a single write-protected page. This feature should only be enabled for jobs that share the same security domain. For details, see [Kernel Samepage Merging](https://docs.kernel.org/admin-guide/mm/ksm.html) in the kernel documentation.

Note that this functionality might not be available, for example if KSM is disabled in the kernel, or the kernel does not support controlling KSM at the process level through [prctl(2)](https://man7.org/linux/man-pages/man2/prctl.2.html).

Added in version 254.
