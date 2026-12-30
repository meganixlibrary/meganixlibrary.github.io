---
title: "ABI stable symbols"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/abi-stable.html"
license: "GPL-2.0-only"
---

# ABI stable symbols

Documents the interfaces that the developer has defined to be stable.

Userspace programs are free to use these interfaces with no restrictions, and backward compatibility for them will be guaranteed for at least 2 years.

Most interfaces (like syscalls) are expected to never change and always be available.

[the list that upstream's build makes from the files in `Documentation/ABI/stable`, not in this copy]
