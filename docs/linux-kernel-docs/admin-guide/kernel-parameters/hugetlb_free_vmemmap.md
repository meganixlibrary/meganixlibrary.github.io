---
title: "The kernel's command-line parameters: hugetlb_free_vmemmap="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugetlb_free_vmemmap%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugetlb_free_vmemmap=

```
hugetlb_free_vmemmap=
                [KNL] Requires CONFIG_HUGETLB_PAGE_OPTIMIZE_VMEMMAP
                enabled.
                Control if HugeTLB Vmemmap Optimization (HVO) is enabled.
                Allows heavy hugetlb users to free up some more
                memory (7 * PAGE_SIZE for each 2MB hugetlb page).
                Format: { on | off (default) }

                on: enable HVO
                off: disable HVO

                Built with CONFIG_HUGETLB_PAGE_OPTIMIZE_VMEMMAP_DEFAULT_ON=y,
                the default is on.

                Note that the vmemmap pages may be allocated from the added
                memory block itself when memory_hotplug.memmap_on_memory is
                enabled, those vmemmap pages cannot be optimized even if this
                feature is enabled.  Other vmemmap pages not allocated from
                the added memory block itself do not be affected.
```
