---
title: "The kernel's command-line parameters: kvm.nx_huge_pages_recovery_period_ms="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm.nx_huge_pages_recovery_period_ms%3D,-%5BKVM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm.nx_huge_pages_recovery_period_ms=

```
kvm.nx_huge_pages_recovery_period_ms=
                [KVM] Controls the time period at which KVM zaps 4KiB pages
                back to huge pages. If the value is a non-zero N, KVM will
                zap a portion (see ratio above) of the pages every N msecs.
                If the value is 0 (the default), KVM will pick a period based
                on the ratio, such that a page is zapped after 1 hour on average.
```
