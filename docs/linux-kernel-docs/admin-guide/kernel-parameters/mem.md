---
title: "The kernel's command-line parameters: mem="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mem%3Dnn%5BKMG%5D,-%5BHEXAGON%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mem=

```
mem=nn[KMG]     [HEXAGON,EARLY] Set the memory size.
                Must be specified, otherwise memory size will be 0.

mem=nn[KMG]     [KNL,BOOT,EARLY] Force usage of a specific amount
                of memory Amount of memory to be used in cases
                as follows:

                1 for test;
                2 when the kernel is not able to see the whole system memory;
                3 memory that lies after 'mem=' boundary is excluded from
                 the hypervisor, then assigned to KVM guests.
                4 to limit the memory available for kdump kernel.

                [ARC,MICROBLAZE] - the limit applies only to low memory,
                high memory is not affected.

                [ARM64] - only limits memory covered by the linear
                mapping. The NOMAP regions are not affected.

                [X86] Work as limiting max address. Use together
                with memmap= to avoid physical address space collisions.
                Without memmap= PCI devices could be placed at addresses
                belonging to unused RAM.

                Note that this only takes effects during boot time since
                in above case 3, memory may need be hot added after boot
                if system memory of hypervisor is not sufficient.

mem=nn[KMG]@ss[KMG]
                [ARM,MIPS,EARLY] - override the memory layout
                reported by firmware.
                Define a memory region of size nn[KMG] starting at
                ss[KMG].
                Multiple different regions can be specified with
                multiple mem= parameters on the command line.

mem=nopentium   [BUGS=X86-32] Disable usage of 4MB pages for kernel
                memory.
```
