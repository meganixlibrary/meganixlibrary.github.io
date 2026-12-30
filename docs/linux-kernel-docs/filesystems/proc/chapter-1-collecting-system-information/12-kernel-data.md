---
title: "The /proc Filesystem: Chapter 1: Collecting System Information: 1.2 Kernel data"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html#kernel-data"
license: "GPL-2.0-only"
part_of: "filesystems/proc/chapter-1-collecting-system-information.md"
---

# The /proc Filesystem: Chapter 1: Collecting System Information: 1.2 Kernel data

Similar to the process entries, the kernel data files give information about the running kernel. The files used to obtain this information are contained in /proc and are listed in Table 1-5. Not all of these will be present in your system. It depends on the kernel configuration and the loaded modules, which files are there, and which are missing.

**Table 1-5: Kernel info in /proc**

| File | Content |
|----|----|
| allocinfo | Memory allocations profiling information |
| apm | Advanced power management info |
| bootconfig | Kernel command line obtained from boot config, and, if there were kernel parameters from the boot loader, a "# Parameters from bootloader:" line followed by a line containing those parameters prefixed by "# ". (5.5) |
| buddyinfo | Kernel memory allocator information (see text) (2.5) |
| bus | Directory containing bus specific information |
| cmdline | Kernel command line, both from bootloader and embedded in the kernel image |
| cpuinfo | Info about the CPU |
| devices | Available devices (block and character) |
| dma | Used DMS channels |
| filesystems | Supported filesystems |
| driver | Various drivers grouped here, currently rtc (2.4) |
| execdomains | Execdomains, related to security (2.4) |
| fb | Frame Buffer devices (2.4) |
| fs | File system parameters, currently nfs/exports (2.4) |
| ide | Directory containing info about the IDE subsystem |
| interrupts | Interrupt usage |
| iomem | Memory map (2.4) |
| ioports | I/O port usage |
| irq | Masks for irq to cpu affinity (2.4)(smp?) |
| isapnp | ISA PnP (Plug&Play) Info (2.4) |
| kcore | Kernel core image (can be ELF or A.OUT(deprecated in 2.4)) |
| kmsg | Kernel messages |
| ksyms | Kernel symbol table |
| loadavg | • **Load average of last 1, 5 & 15 minutes;** number of processes currently runnable (running or on ready queue); total number of processes in system; last pid created. All fields are separated by one space except "number of processes currently runnable" and "total number of processes in system", which are separated by a slash ('/'). Example: 0.61 0.61 0.55 3/828 22084 |
| locks | Kernel locks |
| meminfo | Memory info |
| misc | Miscellaneous |
| modules | List of loaded modules |
| mounts | Mounted filesystems |
| net | Networking info (see text) |
| pagetypeinfo | Additional page allocator information (see text) (2.5) |
| partitions | Table of partitions known to the system |
| pci | Deprecated info of PCI bus (new way -> /proc/bus/pci/, decoupled by lspci (2.4) |
| rtc | Real time clock |
| scsi | SCSI info (see text) |
| slabinfo | Slab pool info |
| softirqs | softirq usage |
| stat | Overall statistics |
| swaps | Swap space utilization |
| sys | See chapter 2 |
| sysvipc | Info of SysVIPC Resources (msg, sem, shm) (2.4) |
| tty | Info of tty drivers |
| uptime | Wall clock since boot, combined idle time of all cpus |
| version | Kernel version |
| video | bttv info of video resources (2.4) |
| vmallocinfo | Show vmalloced areas |

You can, for example, check which interrupts are currently in use and what they are used for by looking in the file /proc/interrupts:

```
> cat /proc/interrupts
           CPU0
  0:    8728810          XT-PIC  timer
  1:        895          XT-PIC  keyboard
  2:          0          XT-PIC  cascade
  3:     531695          XT-PIC  aha152x
  4:    2014133          XT-PIC  serial
  5:      44401          XT-PIC  pcnet_cs
  8:          2          XT-PIC  rtc
 11:          8          XT-PIC  i82365
 12:     182918          XT-PIC  PS/2 Mouse
 13:          1          XT-PIC  fpu
 14:    1232265          XT-PIC  ide0
 15:          7          XT-PIC  ide1
NMI:          0
```

In 2.4.\* a couple of lines where added to this file LOC & ERR (this time is the output of a SMP machine):

```
> cat /proc/interrupts

           CPU0       CPU1
  0:    1243498    1214548    IO-APIC-edge  timer
  1:       8949       8958    IO-APIC-edge  keyboard
  2:          0          0          XT-PIC  cascade
  5:      11286      10161    IO-APIC-edge  soundblaster
  8:          1          0    IO-APIC-edge  rtc
  9:      27422      27407    IO-APIC-edge  3c503
 12:     113645     113873    IO-APIC-edge  PS/2 Mouse
 13:          0          0          XT-PIC  fpu
 14:      22491      24012    IO-APIC-edge  ide0
 15:       2183       2415    IO-APIC-edge  ide1
 17:      30564      30414   IO-APIC-level  eth0
 18:        177        164   IO-APIC-level  bttv
NMI:    2457961    2457959
LOC:    2457882    2457881
ERR:       2155
```

NMI is incremented in this case because every timer interrupt generates a NMI (Non Maskable Interrupt) which is used by the NMI Watchdog to detect lockups.

LOC is the local interrupt counter of the internal APIC of every CPU.

ERR is incremented in the case of errors in the IO-APIC bus (the bus that connects the CPUs in a SMP system. This means that an error has been detected, the IO-APIC automatically retry the transmission, so it should not be a big problem, but you should read the SMP-FAQ.

In 2.6.2\* /proc/interrupts was expanded again. This time the goal was for /proc/interrupts to display every IRQ vector in use by the system, not just those considered 'most important'. The new vectors are:

- **THR**

  interrupt raised when a machine check threshold counter (typically counting ECC corrected errors of memory or cache) exceeds a configurable threshold. Only available on some systems.

- **TRM**

  a thermal event interrupt occurs when a temperature threshold has been exceeded for the CPU. This interrupt may also be generated when the temperature drops back to normal.

- **SPU**

  a spurious interrupt is some interrupt that was raised then lowered by some IO device before it could be fully processed by the APIC. Hence the APIC sees the interrupt but does not know what device it came from. For this case the APIC will generate the interrupt with a IRQ vector of 0xff. This might also be generated by chipset bugs.

- **RES, CAL, TLB**

  rescheduling, call and TLB flush interrupts are sent from one CPU to another per the needs of the OS. Typically, their statistics are used by kernel developers and interested users to determine the occurrence of interrupts of the given type.

The above IRQ vectors are displayed only when relevant. For example, the threshold vector does not exist on x86_64 platforms. Others are suppressed when the system is a uniprocessor. As of this writing, only i386 and x86_64 platforms support the new IRQ vector displays.

Of some interest is the introduction of the /proc/irq directory to 2.4. It could be used to set IRQ to CPU affinity. This means that you can "hook" an IRQ to only one CPU, or to exclude a CPU of handling IRQs. The contents of the irq subdir is one subdir for each IRQ, and two files; default_smp_affinity and prof_cpu_mask.

For example:

```
> ls /proc/irq/
0  10  12  14  16  18  2  4  6  8  prof_cpu_mask
1  11  13  15  17  19  3  5  7  9  default_smp_affinity
> ls /proc/irq/0/
smp_affinity
```

smp_affinity is a bitmask, in which you can specify which CPUs can handle the IRQ. You can set it by doing:

```
> echo 1 > /proc/irq/10/smp_affinity
```

This means that only the first CPU will handle the IRQ, but you can also echo 5 which means that only the first and third CPU can handle the IRQ.

The contents of each smp_affinity file is the same by default:

```
> cat /proc/irq/0/smp_affinity
ffffffff
```

There is an alternate interface, smp_affinity_list which allows specifying a CPU range instead of a bitmask:

```
> cat /proc/irq/0/smp_affinity_list
1024-1031
```

The default_smp_affinity mask applies to all non-active IRQs, which are the IRQs which have not yet been allocated/activated, and hence which lack a /proc/irq/[0-9]\* directory.

The node file on an SMP system shows the node to which the device using the IRQ reports itself as being attached. This hardware locality information does not include information about any possible driver locality preference.

prof_cpu_mask specifies which CPUs are to be profiled by the system wide profiler. Default value is ffffffff (all CPUs if there are only 32 of them).

The way IRQs are routed is handled by the IO-APIC, and it's Round Robin between all the CPUs which are allowed to handle it. As usual the kernel has more info than you and does a better job than you, so the defaults are the best choice for almost everyone. [Note this applies only to those IO-APIC's that support "Round Robin" interrupt distribution.]

There are three more important subdirectories in /proc: net, scsi, and sys. The general rule is that the contents, or even the existence of these directories, depend on your kernel configuration. If SCSI is not enabled, the directory scsi may not exist. The same is true with the net, which is there only when networking support is present in the running kernel.

The slabinfo file gives information about memory usage at the slab level. Linux uses slab pools for memory management above page level in version 2.2. Commonly used objects have their own slab pool (such as network buffers, directory cache, and so on).

```
> cat /proc/buddyinfo

Node 0, zone      DMA      0      4      5      4      4      3 ...
Node 0, zone   Normal      1      0      0      1    101      8 ...
Node 0, zone  HighMem      2      0      0      1      1      0 ...
```

External fragmentation is a problem under some workloads, and buddyinfo is a useful tool for helping diagnose these problems. Buddyinfo will give you a clue as to how big an area you can safely allocate, or why a previous allocation failed.

Each column represents the number of pages of a certain order which are available. In this case, there are 0 chunks of 2^0\*PAGE_SIZE available in ZONE_DMA, 4 chunks of 2^1\*PAGE_SIZE in ZONE_DMA, 101 chunks of 2^4\*PAGE_SIZE available in ZONE_NORMAL, etc...

More information relevant to external fragmentation can be found in pagetypeinfo:

```
> cat /proc/pagetypeinfo
Page block order: 9
Pages per block:  512

Free pages count per migrate type at order       0      1      2      3      4      5      6      7      8      9     10
Node    0, zone      DMA, type    Unmovable      0      0      0      1      1      1      1      1      1      1      0
Node    0, zone      DMA, type  Reclaimable      0      0      0      0      0      0      0      0      0      0      0
Node    0, zone      DMA, type      Movable      1      1      2      1      2      1      1      0      1      0      2
Node    0, zone      DMA, type      Reserve      0      0      0      0      0      0      0      0      0      1      0
Node    0, zone      DMA, type      Isolate      0      0      0      0      0      0      0      0      0      0      0
Node    0, zone    DMA32, type    Unmovable    103     54     77      1      1      1     11      8      7      1      9
Node    0, zone    DMA32, type  Reclaimable      0      0      2      1      0      0      0      0      1      0      0
Node    0, zone    DMA32, type      Movable    169    152    113     91     77     54     39     13      6      1    452
Node    0, zone    DMA32, type      Reserve      1      2      2      2      2      0      1      1      1      1      0
Node    0, zone    DMA32, type      Isolate      0      0      0      0      0      0      0      0      0      0      0

Number of blocks type     Unmovable  Reclaimable      Movable      Reserve      Isolate
Node 0, zone      DMA            2            0            5            1            0
Node 0, zone    DMA32           41            6          967            2            0
```

Fragmentation avoidance in the kernel works by grouping pages of different migrate types into the same contiguous regions of memory called page blocks. A page block is typically the size of the default hugepage size, e.g. 2MB on X86-64. By keeping pages grouped based on their ability to move, the kernel can reclaim pages within a page block to satisfy a high-order allocation.

The pagetypinfo begins with information on the size of a page block. It then gives the same type of information as buddyinfo except broken down by migrate-type and finishes with details on how many page blocks of each type exist.

If min_free_kbytes has been tuned correctly (recommendations made by hugeadm from libhugetlbfs <https://github.com/libhugetlbfs/libhugetlbfs/>), one can make an estimate of the likely number of huge pages that can be allocated at a given point in time. All the "Movable" blocks should be allocatable unless memory has been mlock()'d. Some of the Reclaimable blocks should also be allocatable although a lot of filesystem metadata may have to be reclaimed to achieve this.

## allocinfo

Provides information about memory allocations at all locations in the code base. Each allocation in the code is identified by its source file, line number, module (if originates from a loadable module) and the function calling the allocation. The number of bytes allocated and number of calls at each location are reported. The first line indicates the version of the file, the second line is the header listing fields in the file. If file version is 2.0 or higher then each line may contain additional \<key>:\<value> pairs representing extra information about the call site. For example if the counters are not accurate, the line will be appended with "accurate:no" pair.

Supported markers in v2: accurate:no

> Absolute values of the counters in this line are not accurate because of the failure to allocate memory to track some of the allocations made at this location. Deltas in these counters are accurate, therefore counters can be used to track allocation size and count changes.

Example output.

```
> tail -n +3 /proc/allocinfo | sort -rn
127664128    31168 mm/page_ext.c:270 func:alloc_page_ext
56373248     4737 mm/slub.c:2259 func:alloc_slab_page
14880768     3633 mm/readahead.c:247 func:page_cache_ra_unbounded
14417920     3520 mm/mm_init.c:2530 func:alloc_large_system_hash
13377536      234 block/blk-mq.c:3421 func:blk_mq_alloc_rqs
11718656     2861 mm/filemap.c:1919 func:__filemap_get_folio
 9192960     2800 kernel/fork.c:307 func:alloc_thread_stack_node
 4206592        4 net/netfilter/nf_conntrack_core.c:2567 func:nf_ct_alloc_hashtable
 4136960     1010 drivers/staging/ctagmod/ctagmod.c:20 [ctagmod] func:ctagmod_start
 3940352      962 mm/memory.c:4214 func:alloc_anon_folio
 2894464    22613 fs/kernfs/dir.c:615 func:__kernfs_new_node
 ...
```

## meminfo

Provides information about distribution and utilization of memory. This varies by architecture and compile options. Some of the counters reported here overlap. The memory reported by the non overlapping counters may not add up to the overall memory usage and the difference for some workloads can be substantial. In many cases there are other means to find out additional memory using subsystem specific interfaces, for instance /proc/net/sockstat for TCP memory allocations.

Example output. You may not have all of these fields.

```
> cat /proc/meminfo

MemTotal:       32858820 kB
MemFree:        21001236 kB
MemAvailable:   27214312 kB
Buffers:          581092 kB
Cached:          5587612 kB
SwapCached:            0 kB
Active:          3237152 kB
Inactive:        7586256 kB
Active(anon):      94064 kB
Inactive(anon):  4570616 kB
Active(file):    3143088 kB
Inactive(file):  3015640 kB
Unevictable:           0 kB
Mlocked:               0 kB
SwapTotal:             0 kB
SwapFree:              0 kB
Zswap:              1904 kB
Zswapped:           7792 kB
Dirty:                12 kB
Writeback:             0 kB
AnonPages:       4654780 kB
Mapped:           266244 kB
Shmem:              9976 kB
KReclaimable:     517708 kB
Slab:             660044 kB
SReclaimable:     517708 kB
SUnreclaim:       142336 kB
KernelStack:       11168 kB
PageTables:        20540 kB
SecPageTables:         0 kB
NFS_Unstable:          0 kB
Bounce:                0 kB
WritebackTmp:          0 kB
CommitLimit:    16429408 kB
Committed_AS:    7715148 kB
VmallocTotal:   34359738367 kB
VmallocUsed:       40444 kB
VmallocChunk:          0 kB
Percpu:            29312 kB
EarlyMemtestBad:       0 kB
HardwareCorrupted:     0 kB
AnonHugePages:   4149248 kB
ShmemHugePages:        0 kB
ShmemPmdMapped:        0 kB
FileHugePages:         0 kB
FilePmdMapped:         0 kB
CmaTotal:              0 kB
CmaFree:               0 kB
Unaccepted:            0 kB
Balloon:               0 kB
HugePages_Total:       0
HugePages_Free:        0
HugePages_Rsvd:        0
HugePages_Surp:        0
Hugepagesize:       2048 kB
Hugetlb:               0 kB
DirectMap4k:      401152 kB
DirectMap2M:    10008576 kB
DirectMap1G:    24117248 kB
```

- **MemTotal**

  Total usable RAM (i.e. physical RAM minus a few reserved bits and the kernel binary code)

- **MemFree**

  Total free RAM. On highmem systems, the sum of LowFree+HighFree

- **MemAvailable**

  An estimate of how much memory is available for starting new applications, without swapping. Calculated from MemFree, SReclaimable, the size of the file LRU lists, and the low watermarks in each zone. The estimate takes into account that the system needs some page cache to function well, and that not all reclaimable slab will be reclaimable, due to items being in use. The impact of those factors will vary from system to system.

- **Buffers**

  Relatively temporary storage for raw disk blocks shouldn't get tremendously large (20MB or so)

- **Cached**

  In-memory cache for files read from the disk (the pagecache) as well as tmpfs & shmem. Doesn't include SwapCached.

- **SwapCached**

  Memory that once was swapped out, is swapped back in but still also is in the swapfile (if memory is needed it doesn't need to be swapped out AGAIN because it is already in the swapfile. This saves I/O)

- **Active**

  Memory that has been used more recently and usually not reclaimed unless absolutely necessary.

- **Inactive**

  Memory which has been less recently used. It is more eligible to be reclaimed for other purposes

- **Unevictable**

  Memory allocated for userspace which cannot be reclaimed, such as mlocked pages, ramfs backing pages, secret memfd pages etc.

- **Mlocked**

  Memory locked with mlock().

- **HighTotal, HighFree**

  Highmem is all memory above ~860MB of physical memory. Highmem areas are for use by userspace programs, or for the pagecache. The kernel must use tricks to access this memory, making it slower to access than lowmem.

- **LowTotal, LowFree**

  Lowmem is memory which can be used for everything that highmem can be used for, but it is also available for the kernel's use for its own data structures. Among many other things, it is where everything from the Slab is allocated. Bad things happen when you're out of lowmem.

- **SwapTotal**

  total amount of swap space available

- **SwapFree**

  Memory which has been evicted from RAM, and is temporarily on the disk

- **Zswap**

  Memory consumed by the zswap backend (compressed size)

- **Zswapped**

  Amount of anonymous memory stored in zswap (original size)

- **Dirty**

  Memory which is waiting to get written back to the disk

- **Writeback**

  Memory which is actively being written back to the disk

- **AnonPages**

  Non-file backed pages mapped into userspace page tables. Note that some kernel configurations might consider all pages part of a larger allocation (e.g., THP) as "mapped", as soon as a single page is mapped.

- **Mapped**

  files which have been mmapped, such as libraries. Note that some kernel configurations might consider all pages part of a larger allocation (e.g., THP) as "mapped", as soon as a single page is mapped.

- **Shmem**

  Total memory used by shared memory (shmem) and tmpfs

- **KReclaimable**

  Kernel allocations that the kernel will attempt to reclaim under memory pressure. Includes SReclaimable (below), and other direct allocations with a shrinker.

- **Slab**

  in-kernel data structures cache

- **SReclaimable**

  Part of Slab, that might be reclaimed, such as caches

- **SUnreclaim**

  Part of Slab, that cannot be reclaimed on memory pressure

- **KernelStack**

  Memory consumed by the kernel stacks of all tasks

- **PageTables**

  Memory consumed by userspace page tables

- **SecPageTables**

  Memory consumed by secondary page tables, this currently includes KVM mmu and IOMMU allocations on x86 and arm64.

- **NFS_Unstable**

  Always zero. Previously counted pages which had been written to the server, but has not been committed to stable storage.

- **Bounce**

  Always zero. Previously memory used for block device "bounce buffers".

- **WritebackTmp**

  Always zero. Previously memory used by FUSE for temporary writeback buffers.

- **CommitLimit**

  Based on the overcommit ratio ('vm.overcommit_ratio'), this is the total amount of memory currently available to be allocated on the system. This limit is only adhered to if strict overcommit accounting is enabled (mode 2 in 'vm.overcommit_memory').

  The CommitLimit is calculated with the following formula:

  ```
  CommitLimit = ([total RAM pages] - [total huge TLB pages]) *
                 overcommit_ratio / 100 + [total swap pages]
  ```

  For example, on a system with 1G of physical RAM and 7G of swap with a vm.overcommit_ratio of 30 it would yield a CommitLimit of 7.3G.

  For more details, see the memory overcommit documentation in mm/overcommit-accounting.

- **Committed_AS**

  The amount of memory presently allocated on the system. The committed memory is a sum of all of the memory which has been allocated by processes, even if it has not been "used" by them as of yet. A process which malloc()'s 1G of memory, but only touches 300M of it will show up as using 1G. This 1G is memory which has been "committed" to by the VM and can be used at any time by the allocating application. With strict overcommit enabled on the system (mode 2 in 'vm.overcommit_memory'), allocations which would exceed the CommitLimit (detailed above) will not be permitted. This is useful if one needs to guarantee that processes will not fail due to lack of memory once that memory has been successfully allocated.

- **VmallocTotal**

  total size of vmalloc virtual address space

- **VmallocUsed**

  amount of vmalloc area which is used

- **VmallocChunk**

  largest contiguous block of vmalloc area which is free

- **Percpu**

  Memory allocated to the percpu allocator used to back percpu allocations. This stat excludes the cost of metadata.

- **EarlyMemtestBad**

  The amount of RAM/memory in kB, that was identified as corrupted by early memtest. If memtest was not run, this field will not be displayed at all. Size is never rounded down to 0 kB. That means if 0 kB is reported, you can safely assume there was at least one pass of memtest and none of the passes found a single faulty byte of RAM.

- **HardwareCorrupted**

  The amount of RAM/memory in KB, the kernel identifies as corrupted.

- **AnonHugePages**

  Non-file backed huge pages mapped into userspace page tables

- **ShmemHugePages**

  Memory used by shared memory (shmem) and tmpfs allocated with huge pages

- **ShmemPmdMapped**

  Shared memory mapped into userspace with huge pages

- **FileHugePages**

  Memory used for filesystem data (page cache) allocated with huge pages

- **FilePmdMapped**

  Page cache mapped into userspace with huge pages

- **CmaTotal**

  Memory reserved for the Contiguous Memory Allocator (CMA)

- **CmaFree**

  Free remaining memory in the CMA reserves

- **Unaccepted**

  Memory that has not been accepted by the guest

- **Balloon**

  Memory returned to Host by VM Balloon Drivers

- **HugePages_Total, HugePages_Free, HugePages_Rsvd, HugePages_Surp, Hugepagesize, Hugetlb**

  See [Documentation/admin-guide/mm/hugetlbpage.rst](../../../admin-guide/mm/hugetlbpage.md).

- **DirectMap4k, DirectMap2M, DirectMap1G**

  Breakdown of page table sizes used in the kernel's identity mapping of RAM

## vmallocinfo

Provides information about vmalloced/vmaped areas. One line per area, containing the virtual address range of the area, size in bytes, caller information of the creator, and optional information depending on the kind of area:

> |  |  |
> |----|----|
> | pages=nr | number of pages |
> | phys=addr | if a physical address was specified |
> | ioremap | I/O mapping (ioremap() and friends) |
> | vmalloc | vmalloc() area |
> | vmap | vmap()ed pages |
> | user | VM_USERMAP area |
> | vpages | buffer for pages pointers was vmalloced (huge area) |
> | N\<node>=nr | (Only on NUMA kernels) Number of pages allocated on memory node \<node> |

```
> cat /proc/vmallocinfo
0xffffc20000000000-0xffffc20000201000 2101248 alloc_large_system_hash+0x204 ...
/0x2c0 pages=512 vmalloc N0=128 N1=128 N2=128 N3=128
0xffffc20000201000-0xffffc20000302000 1052672 alloc_large_system_hash+0x204 ...
/0x2c0 pages=256 vmalloc N0=64 N1=64 N2=64 N3=64
0xffffc20000302000-0xffffc20000304000    8192 acpi_tb_verify_table+0x21/0x4f...
phys=7fee8000 ioremap
0xffffc20000304000-0xffffc20000307000   12288 acpi_tb_verify_table+0x21/0x4f...
phys=7fee7000 ioremap
0xffffc2000031d000-0xffffc2000031f000    8192 init_vdso_vars+0x112/0x210
0xffffc2000031f000-0xffffc2000032b000   49152 cramfs_uncompress_init+0x2e ...
/0x80 pages=11 vmalloc N0=3 N1=3 N2=2 N3=3
0xffffc2000033a000-0xffffc2000033d000   12288 sys_swapon+0x640/0xac0      ...
pages=2 vmalloc N1=2
0xffffc20000347000-0xffffc2000034c000   20480 xt_alloc_table_info+0xfe ...
/0x130 [x_tables] pages=4 vmalloc N0=4
0xffffffffa0000000-0xffffffffa000f000   61440 sys_init_module+0xc27/0x1d00 ...
pages=14 vmalloc N2=14
0xffffffffa000f000-0xffffffffa0014000   20480 sys_init_module+0xc27/0x1d00 ...
pages=4 vmalloc N1=4
0xffffffffa0014000-0xffffffffa0017000   12288 sys_init_module+0xc27/0x1d00 ...
pages=2 vmalloc N1=2
0xffffffffa0017000-0xffffffffa0022000   45056 sys_init_module+0xc27/0x1d00 ...
pages=10 vmalloc N0=10
```

## softirqs

Provides counts of softirq handlers serviced since boot time, for each CPU.

```
> cat /proc/softirqs
              CPU0       CPU1       CPU2       CPU3
    HI:          0          0          0          0
TIMER:       27166      27120      27097      27034
NET_TX:          0          0          0         17
NET_RX:         42          0          0         39
BLOCK:           0          0        107       1121
TASKLET:         0          0          0        290
SCHED:       27035      26983      26971      26746
HRTIMER:         0          0          0          0
    RCU:      1678       1769       2178       2250
```
