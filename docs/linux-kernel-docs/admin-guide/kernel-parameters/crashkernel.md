---
title: "The kernel's command-line parameters: crashkernel="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=crashkernel%3Dsize%5BKMG%5D%5B%40offset%5BKMG%5D%5D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: crashkernel=

```
crashkernel=size[KMG][@offset[KMG]]
                [KNL,EARLY] Using kexec, Linux can switch to a 'crash kernel'
                upon panic. This parameter reserves the physical
                memory region [offset, offset + size] for that kernel
                image. If '@offset' is omitted, then a suitable offset
                is selected automatically.
                [KNL, X86-64, ARM64, RISCV, LoongArch] Select a region
                under 4G first, and fall back to reserve region above
                4G when '@offset' hasn't been specified.
                See Documentation/admin-guide/kdump/kdump.rst for further details.

crashkernel=range1:size1[,range2:size2,...][@offset]
                [KNL] Same as above, but depends on the memory
                in the running system. The syntax of range is
                start-[end] where start and end are both
                a memory unit (amount[KMG]). See also
                Documentation/admin-guide/kdump/kdump.rst for an example.

crashkernel=size[KMG],high
                [KNL, X86-64, ARM64, RISCV, LoongArch] range could be
                above 4G.
                Allow kernel to allocate physical memory region from top,
                so could be above 4G if system have more than 4G ram
                installed. Otherwise memory region will be allocated
                below 4G, if available.
                It will be ignored if crashkernel=X is specified.
crashkernel=size[KMG],low
                [KNL, X86-64, ARM64, RISCV, LoongArch] range under 4G.
                When crashkernel=X,high is passed, kernel could allocate
                physical memory region above 4G, that cause second kernel
                crash on system that require some amount of low memory,
                e.g. swiotlb requires at least 64M+32K low memory, also
                enough extra low memory is needed to make sure DMA buffers
                for 32-bit devices won't run out. Kernel would try to allocate
                default size of memory below 4G automatically. The default
                size is platform dependent.
                  --> x86: max(swiotlb_size_or_default() + 8MiB, 256MiB)
                  --> arm64: 128MiB
                  --> riscv: 128MiB
                  --> loongarch: 128MiB
                This one lets the user specify own low range under 4G
                for second kernel instead.
                0: to disable low allocation.
                It will be ignored when crashkernel=X,high is not used
                or memory reserved is below 4G.
crashkernel=size[KMG],cma
                [KNL, X86] Reserve additional crash kernel memory from
                CMA. This reservation is usable by the first system's
                userspace memory and kernel movable allocations (memory
                balloon, zswap). Pages allocated from this memory range
                will not be included in the vmcore so this should not
                be used if dumping of userspace memory is intended and
                it has to be expected that some movable kernel pages
                may be missing from the dump.

                A standard crashkernel reservation, as described above,
                is still needed to hold the crash kernel and initrd.

                This option increases the risk of a kdump failure: DMA
                transfers configured by the first kernel may end up
                corrupting the second kernel's memory.

                This reservation method is intended for systems that
                can't afford to sacrifice enough memory for standard
                crashkernel reservation and where less reliable and
                possibly incomplete kdump is preferable to no kdump at
                all.
```
