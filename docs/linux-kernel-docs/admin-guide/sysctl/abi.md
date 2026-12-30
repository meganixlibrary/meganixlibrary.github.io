---
title: "Documentation for /proc/sys/abi/"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/sysctl/abi.html"
license: "GPL-2.0-or-later"
---

# Documentation for /proc/sys/abi/

Copyright (c) 2020, Stephen Kitt

For general info, see [Documentation/admin-guide/sysctl/index.rst](index.md).

------------------------------------------------------------------------

The files in `/proc/sys/abi` can be used to see and modify ABI-related settings.

Currently, these files might (depending on your configuration) show up in `/proc/sys/kernel`:

## vsyscall32 (x86)

Determines whether the kernels maps a vDSO page into 32-bit processes; can be set to 1 to enable, or 0 to disable. Defaults to enabled if `CONFIG_COMPAT_VDSO` is set, disabled otherwise.

This controls the same setting as the `vdso32` kernel boot parameter.
