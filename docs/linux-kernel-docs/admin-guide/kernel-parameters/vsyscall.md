---
title: "The kernel's command-line parameters: vsyscall="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vsyscall%3D,-%5BX86%2D64%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vsyscall=

```
vsyscall=       [X86-64,EARLY]
                Controls the behavior of vsyscalls (i.e. calls to
                fixed addresses of 0xffffffffff600x00 from legacy
                code).  Most statically-linked binaries and older
                versions of glibc use these calls.  Because these
                functions are at fixed addresses, they make nice
                targets for exploits that can control RIP.

                emulate     Vsyscalls turn into traps and are emulated
                            reasonably safely.  The vsyscall page is
                            readable.

                xonly       [default] Vsyscalls turn into traps and are
                            emulated reasonably safely.  The vsyscall
                            page is not readable.

                none        Vsyscalls don't work at all.  This makes
                            them quite hard to use for exploits but
                            might break your system.
```
