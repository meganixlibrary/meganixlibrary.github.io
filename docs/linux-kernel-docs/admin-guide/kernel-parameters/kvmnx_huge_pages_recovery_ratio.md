---
title: "The kernel's command-line parameters: kvm.nx_huge_pages_recovery_ratio="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm.nx_huge_pages_recovery_ratio%3D,-%5BKVM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm.nx_huge_pages_recovery_ratio=

```
kvm.nx_huge_pages_recovery_ratio=
                [KVM] Controls how many 4KiB pages are periodically zapped
                back to huge pages.  0 disables the recovery, otherwise if
                the value is N KVM will zap 1/Nth of the 4KiB pages every
                period (see below).  The default is 60.
```
