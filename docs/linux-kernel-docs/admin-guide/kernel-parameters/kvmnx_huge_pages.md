---
title: "The kernel's command-line parameters: kvm.nx_huge_pages="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm.nx_huge_pages%3D,-%5BKVM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm.nx_huge_pages=

```
kvm.nx_huge_pages=
                [KVM] Controls the software workaround for the
                X86_BUG_ITLB_MULTIHIT bug.
                force   : Always deploy workaround.
                off     : Never deploy workaround.
                auto    : Deploy workaround based on the presence of
                          X86_BUG_ITLB_MULTIHIT.

                Default is 'auto'.

                If the software workaround is enabled for the host,
                guests do need not to enable it for nested guests.
```
