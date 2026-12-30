---
title: "systemd.exec(5): Sandboxing: MemoryTHP="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#MemoryTHP="
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5/sandboxing.md"
---

# systemd.exec(5): Sandboxing: MemoryTHP=

Transparent Hugepages (THPs) is a Linux kernel feature that manages memory using larger pages (2MB on x86, compared to the default 4KB). The main goal is to improve memory management efficiency and system performance, especially for memory-intensive applications. However, it can cause drawbacks in some scenarios, such as memory regression and latency spikes. THP policy is governed for the entire system via `/sys/kernel/mm/transparent_hugepage/enabled`. However, it can be overridden for individual workloads via [prctl(2)](https://man7.org/linux/man-pages/man2/prctl.2.html). `MemoryTHP=` may be used to disable THPs at process invocation time to stop providing THPs for workloads where the drawbacks outweigh the advantages. When `MemoryTHP=` is set to `inherit` or not set at all, systemd inherits THP settings from the process that starts it and no [prctl(2)](https://man7.org/linux/man-pages/man2/prctl.2.html) `PR_SET_THP_DISABLE` call is made. When set to `disable`, `MemoryTHP=` disables THPs completely for the process, irrespecitive of global THP controls. When set to `madvise`, `MemoryTHP=` disables THPs for the process except when specifically requested via [madvise(2)](https://man7.org/linux/man-pages/man2/madvise.2.html) by the process with `MADV_HUGEPAGE` or `MADV_COLLAPSE`. When set to `system`, `MemoryTHP=` resets the THP policy to system wide policy. This can be used when the process that starts systemd has already disabled THPs via `PR_SET_THP_DISABLE`, and we want to restore the system default THP setting at process invocation time. For details, see [Transparent Hugepage Support](https://docs.kernel.org/admin-guide/mm/transhuge.html) in the kernel documentation.

Note that this functionality might not be available, for example if THP is disabled in the kernel, or the kernel does not support controlling THP at the process level through [prctl(2)](https://man7.org/linux/man-pages/man2/prctl.2.html).

Added in version 260.
