---
title: "The /proc Filesystem: Chapter 1: Collecting System Information: 1.1 Process-Specific Subdirectories"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html#process-specific-subdirectories"
license: "GPL-2.0-only"
part_of: "filesystems/proc/chapter-1-collecting-system-information.md"
---

# The /proc Filesystem: Chapter 1: Collecting System Information: 1.1 Process-Specific Subdirectories

The directory /proc contains (among other things) one subdirectory for each process running on the system, which is named after the process ID (PID).

The link 'self' points to the process reading the file system. Each process subdirectory has the entries listed in Table 1-1.

A process can read its own information from /proc/PID/\* with no extra permissions. When reading /proc/PID/\* information for other processes, reading process is required to have either CAP_SYS_PTRACE capability with PTRACE_MODE_READ access permissions, or, alternatively, CAP_PERFMON capability. This applies to all read-only information like maps, environ, pagemap, etc. The only exception is mem file due to its read-write nature, which requires CAP_SYS_PTRACE capabilities with more elevated PTRACE_MODE_ATTACH permissions; CAP_PERFMON capability does not grant access to /proc/PID/mem for other processes.

Note that an open file descriptor to /proc/\<pid> or to any of its contained files or subdirectories does not prevent \<pid> being reused for some other process in the event that \<pid> exits. Operations on open /proc/\<pid> file descriptors corresponding to dead processes never act on any new process that the kernel may, through chance, have also assigned the process ID \<pid>. Instead, operations on these FDs usually fail with ESRCH.

**Table 1-1: Process specific entries in /proc**

| File | Content |
|----|----|
| clear_refs | Clears page referenced bits shown in smaps output |
| cmdline | Command line arguments |
| cpu | Current and last cpu in which it was executed (2.4)(smp) |
| cwd | Link to the current working directory |
| environ | Values of environment variables |
| exe | Link to the executable of this process |
| fd | Directory, which contains all file descriptors |
| maps | Memory maps to executables and library files (2.4) |
| mem | Memory held by this process |
| root | Link to the root directory of this process |
| stat | Process status |
| statm | Process memory status information |
| status | Process status in human readable form |
| wchan | Present with CONFIG_KALLSYMS=y: it shows the kernel function symbol the task is blocked in - or "0" if not blocked. |
| pagemap | Page table |
| stack | Report full stack trace, enable via CONFIG_STACKTRACE |
| smaps | An extension based on maps, showing the memory consumption of each mapping and flags associated with it |
| smaps_rollup | Accumulated smaps stats for all mappings of the process. This can be derived from smaps, but is faster and more convenient |
| numa_maps | An extension based on maps, showing the memory locality and binding policy as well as mem usage (in pages) of each mapping. |

For example, to get the status information of a process, all you have to do is read the file /proc/PID/status:

```
>cat /proc/self/status
Name:   cat
State:  R (running)
Tgid:   5452
Pid:    5452
PPid:   743
TracerPid:      0                                             (2.4)
Uid:    501     501     501     501
Gid:    100     100     100     100
FDSize: 256
Groups: 100 14 16
Kthread:    0
VmPeak:     5004 kB
VmSize:     5004 kB
VmLck:         0 kB
VmHWM:       476 kB
VmRSS:       476 kB
RssAnon:             352 kB
RssFile:             120 kB
RssShmem:              4 kB
VmData:      156 kB
VmStk:        88 kB
VmExe:        68 kB
VmLib:      1412 kB
VmPTE:        20 kb
VmSwap:        0 kB
HugetlbPages:          0 kB
CoreDumping:    0
THP_enabled:    1
Threads:        1
SigQ:   0/28578
SigPnd: 0000000000000000
ShdPnd: 0000000000000000
SigBlk: 0000000000000000
SigIgn: 0000000000000000
SigCgt: 0000000000000000
CapInh: 00000000fffffeff
CapPrm: 0000000000000000
CapEff: 0000000000000000
CapBnd: ffffffffffffffff
CapAmb: 0000000000000000
NoNewPrivs:     0
Seccomp:        0
Speculation_Store_Bypass:       thread vulnerable
SpeculationIndirectBranch:      conditional enabled
voluntary_ctxt_switches:        0
nonvoluntary_ctxt_switches:     1
```

This shows you nearly the same information you would get if you viewed it with the ps command. In fact, ps uses the proc file system to obtain its information. But you get a more detailed view of the process by reading the file /proc/PID/status. It fields are described in table 1-2.

The statm file contains more detailed information about the process memory usage. Its seven fields are explained in Table 1-3. The stat file contains detailed information about the process itself. Its fields are explained in Table 1-4.

(for SMP CONFIG users)

For making accounting scalable, RSS related information are handled in an asynchronous manner and the value may not be very precise. To see a precise snapshot of a moment, you can see /proc/\<pid>/smaps file and scan page table. It's slow but very precise.

**Table 1-2: Contents of the status fields (as of 4.19)**

| Field | Content |
|----|----|
| Name | filename of the executable |
| Umask | file mode creation mask |
| State | state (R is running, S is sleeping, D is sleeping in an uninterruptible wait, Z is zombie, T is traced or stopped) |
| Tgid | thread group ID |
| Ngid | NUMA group ID (0 if none) |
| Pid | process id |
| PPid | process id of the parent process |
| TracerPid | PID of process tracing this process (0 if not, or the tracer is outside of the current pid namespace) |
| Uid | Real, effective, saved set, and file system UIDs |
| Gid | Real, effective, saved set, and file system GIDs |
| FDSize | number of file descriptor slots currently allocated |
| Groups | supplementary group list |
| NStgid | descendant namespace thread group ID hierarchy |
| NSpid | descendant namespace process ID hierarchy |
| NSpgid | descendant namespace process group ID hierarchy |
| NSsid | descendant namespace session ID hierarchy |
| Kthread | kernel thread flag, 1 is yes, 0 is no |
| VmPeak | peak virtual memory size |
| VmSize | total program size |
| VmLck | locked memory size |
| VmPin | pinned memory size |
| VmHWM | peak resident set size ("high water mark") |
| VmRSS | size of memory portions. It contains the three following parts (VmRSS = RssAnon + RssFile + RssShmem) |
| RssAnon | size of resident anonymous memory |
| RssFile | size of resident file mappings |
| RssShmem | size of resident shmem memory (includes SysV shm, mapping of tmpfs and shared anonymous mappings) |
| VmData | size of private data segments |
| VmStk | size of stack segments |
| VmExe | size of text segment |
| VmLib | size of shared library code |
| VmPTE | size of page table entries |
| VmSwap | amount of swap used by anonymous private data (shmem swap usage is not included) |
| HugetlbPages | size of hugetlb memory portions |
| CoreDumping | process's memory is currently being dumped (killing the process may lead to a corrupted core) |
| THP_enabled | process is allowed to use THP (returns 0 when PR_SET_THP_DISABLE is set on the process to disable THP completely, not just partially) |
| Threads | number of threads |
| SigQ | number of signals queued/max. number for queue |
| SigPnd | bitmap of pending signals for the thread |
| ShdPnd | bitmap of shared pending signals for the process |
| SigBlk | bitmap of blocked signals |
| SigIgn | bitmap of ignored signals |
| SigCgt | bitmap of caught signals |
| CapInh | bitmap of inheritable capabilities |
| CapPrm | bitmap of permitted capabilities |
| CapEff | bitmap of effective capabilities |
| CapBnd | bitmap of capabilities bounding set |
| CapAmb | bitmap of ambient capabilities |
| NoNewPrivs | no_new_privs, like prctl(PR_GET_NO_NEW_PRIV, ...) |
| Seccomp | seccomp mode, like prctl(PR_GET_SECCOMP, ...) |
| Speculation_Store_Bypass | speculative store bypass mitigation status |
| SpeculationIndirectBranch | indirect branch speculation mode |
| Cpus_allowed | mask of CPUs on which this process may run |
| Cpus_allowed_list | Same as previous, but in "list format" |
| Mems_allowed | mask of memory nodes allowed to this process |
| Mems_allowed_list | Same as previous, but in "list format" |
| voluntary_ctxt_switches | number of voluntary context switches |
| nonvoluntary_ctxt_switches | number of non voluntary context switches |

**Table 1-3: Contents of the statm fields (as of 2.6.8-rc3)**

| Field | Content |  |
|----|----|----|
| size | total program size (pages) | (same as VmSize in status) |
| resident | size of memory portions (pages) | (same as VmRSS in status) |
| shared | number of pages that are shared | (i.e. backed by a file, same as RssFile+RssShmem in status) |
| trs | number of pages that are 'code' | (not including libs; broken, includes data segment) |
| lrs | number of pages of library | (always 0 on 2.6) |
| drs | number of pages of data/stack | (including libs; broken, includes library text) |
| dt | number of dirty pages | (always 0 on 2.6) |

**Table 1-4: Contents of the stat fields (as of 2.6.30-rc7)**

| Field | Content |
|----|----|
| pid | process id |
| tcomm | filename of the executable |
| state | state (R is running, S is sleeping, D is sleeping in an uninterruptible wait, Z is zombie, T is traced or stopped) |
| ppid | process id of the parent process |
| pgrp | pgrp of the process |
| sid | session id |
| tty_nr | tty the process uses |
| tty_pgrp | pgrp of the tty |
| flags | task flags |
| min_flt | number of minor faults |
| cmin_flt | number of minor faults with child's |
| maj_flt | number of major faults |
| cmaj_flt | number of major faults with child's |
| utime | user mode jiffies |
| stime | kernel mode jiffies |
| cutime | user mode jiffies with child's |
| cstime | kernel mode jiffies with child's |
| priority | priority level |
| nice | nice level |
| num_threads | number of threads |
| it_real_value | (obsolete, always 0) |
| start_time | time the process started after system boot |
| vsize | virtual memory size |
| rss | resident set memory size |
| rsslim | current limit in bytes on the rss |
| start_code | address above which program text can run |
| end_code | address below which program text can run |
| start_stack | address of the start of the main process stack |
| esp | current value of ESP |
| eip | current value of EIP |
| pending | bitmap of pending signals |
| blocked | bitmap of blocked signals |
| sigign | bitmap of ignored signals |
| sigcatch | bitmap of caught signals |
| 0 | (place holder, used to be the wchan address, use /proc/PID/wchan instead) |
| 0 | (place holder) |
| 0 | (place holder) |
| exit_signal | signal to send to parent thread on exit |
| task_cpu | which CPU the task is scheduled on |
| rt_priority | realtime priority |
| policy | scheduling policy (man sched_setscheduler) |
| blkio_ticks | time spent waiting for block IO |
| gtime | guest time of the task in jiffies |
| cgtime | guest time of the task children in jiffies |
| start_data | address above which program data+bss is placed |
| end_data | address below which program data+bss is placed |
| start_brk | address above which program heap can be expanded with brk() |
| arg_start | address above which program command line is placed |
| arg_end | address below which program command line is placed |
| env_start | address above which program environment is placed |
| env_end | address below which program environment is placed |
| exit_code | the thread's exit_code in the form reported by the waitpid system call |

The /proc/PID/maps file contains the currently mapped memory regions and their access permissions.

The format is:

```
address           perms offset  dev   inode      pathname

08048000-08049000 r-xp 00000000 03:00 8312       /opt/test
08049000-0804a000 rw-p 00001000 03:00 8312       /opt/test
0804a000-0806b000 rw-p 00000000 00:00 0          [heap]
a7cb1000-a7cb2000 ---p 00000000 00:00 0
a7cb2000-a7eb2000 rw-p 00000000 00:00 0
a7eb2000-a7eb3000 ---p 00000000 00:00 0
a7eb3000-a7ed5000 rw-p 00000000 00:00 0
a7ed5000-a8008000 r-xp 00000000 03:00 4222       /lib/libc.so.6
a8008000-a800a000 r--p 00133000 03:00 4222       /lib/libc.so.6
a800a000-a800b000 rw-p 00135000 03:00 4222       /lib/libc.so.6
a800b000-a800e000 rw-p 00000000 00:00 0
a800e000-a8022000 r-xp 00000000 03:00 14462      /lib/libpthread.so.0
a8022000-a8023000 r--p 00013000 03:00 14462      /lib/libpthread.so.0
a8023000-a8024000 rw-p 00014000 03:00 14462      /lib/libpthread.so.0
a8024000-a8027000 rw-p 00000000 00:00 0
a8027000-a8043000 r-xp 00000000 03:00 8317       /lib/ld-linux.so.2
a8043000-a8044000 r--p 0001b000 03:00 8317       /lib/ld-linux.so.2
a8044000-a8045000 rw-p 0001c000 03:00 8317       /lib/ld-linux.so.2
aff35000-aff4a000 rw-p 00000000 00:00 0          [stack]
ffffe000-fffff000 r-xp 00000000 00:00 0          [vdso]
```

where "address" is the address space in the process that it occupies, "perms" is a set of permissions:

```
r = read
w = write
x = execute
s = shared
p = private (copy on write)
```

"offset" is the offset into the mapping, "dev" is the device (major:minor), and "inode" is the inode on that device. 0 indicates that no inode is associated with the memory region, as the case would be with BSS (uninitialized data). The "pathname" shows the name associated file for this mapping. If the mapping is not associated with a file:

> |  |  |
> |----|----|
> | [heap] | the heap of the program |
> | [stack] | the stack of the main process |
> | [vdso] | the "virtual dynamic shared object", the kernel system call handler |
> | [anon:\<name>] | a private anonymous mapping that has been named by userspace |
> | [anon_shmem:\<name>] | an anonymous shared memory mapping that has been named by userspace |
>
> or if empty, the mapping is anonymous.

Starting with 6.11 kernel, /proc/PID/maps provides an alternative ioctl()-based API that gives ability to flexibly and efficiently query and filter individual VMAs. This interface is binary and is meant for more efficient and easy programmatic use. struct procmap_query, defined in linux/fs.h UAPI header, serves as an input/output argument to the PROCMAP_QUERY ioctl() command. See comments in linus/fs.h UAPI header for details on query semantics, supported flags, data returned, and general API usage information.

The /proc/PID/smaps is an extension based on maps, showing the memory consumption for each of the process's mappings. For each mapping (aka Virtual Memory Area, or VMA) there is a series of lines such as the following:

```
08048000-080bc000 r-xp 00000000 03:02 13130      /bin/bash

Size:               1084 kB
KernelPageSize:        4 kB
MMUPageSize:           4 kB
Rss:                 892 kB
Pss:                 374 kB
Pss_Dirty:             0 kB
Shared_Clean:        892 kB
Shared_Dirty:          0 kB
Private_Clean:         0 kB
Private_Dirty:         0 kB
Referenced:          892 kB
Anonymous:             0 kB
KSM:                   0 kB
LazyFree:              0 kB
AnonHugePages:         0 kB
ShmemPmdMapped:        0 kB
Shared_Hugetlb:        0 kB
Private_Hugetlb:       0 kB
Swap:                  0 kB
SwapPss:               0 kB
KernelPageSize:        4 kB
MMUPageSize:           4 kB
Locked:                0 kB
THPeligible:           0
VmFlags: rd ex mr mw me dw
```

The first of these lines shows the same information as is displayed for the mapping in /proc/PID/maps. Following lines show the size of the mapping (size); the size of each page allocated when backing a VMA (KernelPageSize), which is usually the same as the size in the page table entries; the page size used by the MMU when backing a VMA (in most cases, the same as KernelPageSize); the amount of the mapping that is currently resident in RAM (RSS); the process's proportional share of this mapping (PSS); and the number of clean and dirty shared and private pages in the mapping.

The "proportional set size" (PSS) of a process is the count of pages it has in memory, where each page is divided by the number of processes sharing it. So if a process has 1000 pages all to itself, and 1000 shared with one other process, its PSS will be 1500. "Pss_Dirty" is the portion of PSS which consists of dirty pages. ("Pss_Clean" is not included, but it can be calculated by subtracting "Pss_Dirty" from "Pss".)

Traditionally, a page is accounted as "private" if it is mapped exactly once, and a page is accounted as "shared" when mapped multiple times, even when mapped in the same process multiple times. Note that this accounting is independent of MAP_SHARED.

In some kernel configurations, the semantics of pages part of a larger allocation (e.g., THP) can differ: a page is accounted as "private" if all pages part of the corresponding large allocation are *certainly* mapped in the same process, even if the page is mapped multiple times in that process. A page is accounted as "shared" if any page page of the larger allocation is *maybe* mapped in a different process. In some cases, a large allocation might be treated as "maybe mapped by multiple processes" even though this is no longer the case.

Some kernel configurations do not track the precise number of times a page part of a larger allocation is mapped. In this case, when calculating the PSS, the average number of mappings per page in this larger allocation might be used as an approximation for the number of mappings of a page. The PSS calculation will be imprecise in this case.

"Referenced" indicates the amount of memory currently marked as referenced or accessed.

"Anonymous" shows the amount of memory that does not belong to any file. Even a mapping associated with a file may contain anonymous pages: when MAP_PRIVATE and a page is modified, the file page is replaced by a private anonymous copy.

"KSM" reports how many of the pages are KSM pages. Note that KSM-placed zeropages are not included, only actual KSM pages.

"LazyFree" shows the amount of memory which is marked by madvise(MADV_FREE). The memory isn't freed immediately with madvise(). It's freed in memory pressure if the memory is clean. Please note that the printed value might be lower than the real value due to optimizations used in the current implementation. If this is not desirable please file a bug report.

"AnonHugePages" shows the amount of memory backed by transparent hugepage.

"ShmemPmdMapped" shows the amount of shared (shmem/tmpfs) memory backed by huge pages.

"Shared_Hugetlb" and "Private_Hugetlb" show the amounts of memory backed by hugetlbfs page which is *not* counted in "RSS" or "PSS" field for historical reasons. And these are not included in {Shared,Private}\_{Clean,Dirty} field.

"Swap" shows how much would-be-anonymous memory is also used, but out on swap.

For shmem mappings, "Swap" includes also the size of the mapped (and not replaced by copy-on-write) part of the underlying shmem object out on swap. "SwapPss" shows proportional swap share of this mapping. Unlike "Swap", this does not take into account swapped out page of underlying shmem objects. "Locked" indicates whether the mapping is locked in memory or not.

"THPeligible" indicates whether the mapping is eligible for allocating naturally aligned THP pages of any currently enabled size. 1 if true, 0 otherwise.

"VmFlags" field deserves a separate description. This member represents the kernel flags associated with the particular virtual memory area in two letter encoded manner. The codes are the following:

> |     |                                         |
> |-----|-----------------------------------------|
> | rd  | readable                                |
> | wr  | writeable                               |
> | ex  | executable                              |
> | sh  | shared                                  |
> | mr  | may read                                |
> | mw  | may write                               |
> | me  | may execute                             |
> | ms  | may share                               |
> | gd  | stack segment growns down               |
> | pf  | pure PFN range                          |
> | lo  | pages are locked in memory              |
> | io  | memory mapped I/O area                  |
> | sr  | sequential read advise provided         |
> | rr  | random read advise provided             |
> | dc  | do not copy area on fork                |
> | de  | do not expand area on remapping         |
> | ac  | area is accountable                     |
> | nr  | swap space is not reserved for the area |
> | ht  | area uses huge tlb pages                |
> | sf  | synchronous page fault                  |
> | ar  | architecture specific flag              |
> | wf  | wipe on fork                            |
> | dd  | do not include area into core dump      |
> | sd  | soft dirty flag                         |
> | mm  | mixed map area                          |
> | hg  | huge page advise flag                   |
> | nh  | no huge page advise flag                |
> | mg  | mergeable advise flag                   |
> | bt  | arm64 BTI guarded page                  |
> | mt  | arm64 MTE allocation tags are enabled   |
> | um  | userfaultfd missing tracking            |
> | uw  | userfaultfd wr-protect tracking         |
> | ui  | userfaultfd minor fault                 |
> | ss  | shadow/guarded control stack page       |
> | sl  | sealed                                  |
> | lf  | lock on fault pages                     |
> | dp  | always lazily freeable mapping          |

Note that there is no guarantee that every flag and associated mnemonic will be present in all further kernel releases. Things get changed, the flags may be vanished or the reverse -- new added. Interpretation of their meaning might change in future as well. So each consumer of these flags has to follow each specific kernel version for the exact semantic.

This file is only present if the CONFIG_MMU kernel configuration option is enabled.

Note: reading /proc/PID/maps or /proc/PID/smaps is inherently racy (consistent output can be achieved only in the single read call).

This typically manifests when doing partial reads of these files while the memory map is being modified. Despite the races, we do provide the following guarantees:

1)  The mapped addresses never go backwards, which implies no two regions will ever overlap.
2)  If there is something at a given vaddr during the entirety of the life of the smaps/maps walk, there will be some output for it.

The /proc/PID/smaps_rollup file includes the same fields as /proc/PID/smaps, but their values are the sums of the corresponding values for all mappings of the process. Additionally, it contains these fields:

- Pss_Anon
- Pss_File
- Pss_Shmem

They represent the proportional shares of anonymous, file, and shmem pages, as described for smaps above. These fields are omitted in smaps since each mapping identifies the type (anon, file, or shmem) of all pages it contains. Thus all information in smaps_rollup can be derived from smaps, but at a significantly higher cost.

The /proc/PID/clear_refs is used to reset the PG_Referenced and ACCESSED/YOUNG bits on both physical and virtual pages associated with a process, and the soft-dirty bit on pte (see [Documentation/admin-guide/mm/soft-dirty.rst](../../../admin-guide/mm/soft-dirty.md) for details). To clear the bits for all the pages associated with the process:

```
> echo 1 > /proc/PID/clear_refs
```

To clear the bits for the anonymous pages associated with the process:

```
> echo 2 > /proc/PID/clear_refs
```

To clear the bits for the file mapped pages associated with the process:

```
> echo 3 > /proc/PID/clear_refs
```

To clear the soft-dirty bit:

```
> echo 4 > /proc/PID/clear_refs
```

To reset the peak resident set size ("high water mark") to the process's current value:

```
> echo 5 > /proc/PID/clear_refs
```

Any other value written to /proc/PID/clear_refs will have no effect.

The /proc/pid/pagemap gives the PFN, which can be used to find the pageflags using /proc/kpageflags and number of times a page is mapped using /proc/kpagecount. For detailed explanation, see [Documentation/admin-guide/mm/pagemap.rst](../../../admin-guide/mm/pagemap.md).

The /proc/pid/numa_maps is an extension based on maps, showing the memory locality and binding policy, as well as the memory usage (in pages) of each mapping. The output follows a general format where mapping details get summarized separated by blank spaces, one mapping per each file line:

```
address   policy    mapping details

00400000 default file=/usr/local/bin/app mapped=1 active=0 N3=1 kernelpagesize_kB=4
00600000 default file=/usr/local/bin/app anon=1 dirty=1 N3=1 kernelpagesize_kB=4
3206000000 default file=/lib64/ld-2.12.so mapped=26 mapmax=6 N0=24 N3=2 kernelpagesize_kB=4
320621f000 default file=/lib64/ld-2.12.so anon=1 dirty=1 N3=1 kernelpagesize_kB=4
3206220000 default file=/lib64/ld-2.12.so anon=1 dirty=1 N3=1 kernelpagesize_kB=4
3206221000 default anon=1 dirty=1 N3=1 kernelpagesize_kB=4
3206800000 default file=/lib64/libc-2.12.so mapped=59 mapmax=21 active=55 N0=41 N3=18 kernelpagesize_kB=4
320698b000 default file=/lib64/libc-2.12.so
3206b8a000 default file=/lib64/libc-2.12.so anon=2 dirty=2 N3=2 kernelpagesize_kB=4
3206b8e000 default file=/lib64/libc-2.12.so anon=1 dirty=1 N3=1 kernelpagesize_kB=4
3206b8f000 default anon=3 dirty=3 active=1 N3=3 kernelpagesize_kB=4
7f4dc10a2000 default anon=3 dirty=3 N3=3 kernelpagesize_kB=4
7f4dc10b4000 default anon=2 dirty=2 active=1 N3=2 kernelpagesize_kB=4
7f4dc1200000 default file=/anon_hugepage\040(deleted) huge anon=1 dirty=1 N3=1 kernelpagesize_kB=2048
7fff335f0000 default stack anon=3 dirty=3 N3=3 kernelpagesize_kB=4
7fff3369d000 default mapped=1 mapmax=35 active=0 N3=1 kernelpagesize_kB=4
```

Where:

"address" is the starting address for the mapping;

"policy" reports the NUMA memory policy set for the mapping (see [Documentation/admin-guide/mm/numa_memory_policy.rst](../../../admin-guide/mm/numa_memory_policy.md));

"mapping details" summarizes mapping data such as mapping type, page usage counters, node locality page counters (N0 == node0, N1 == node1, ...) and the kernel page size, in KB, that is backing the mapping up.

Note that some kernel configurations do not track the precise number of times a page part of a larger allocation (e.g., THP) is mapped. In these configurations, "mapmax" might corresponds to the average number of mappings per page in such a larger allocation instead.
