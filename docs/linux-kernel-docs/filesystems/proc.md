---
title: "The /proc Filesystem"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html"
license: "GPL-2.0-only"
---

# The /proc Filesystem

|  |  |  |
|----|----|----|
| /proc/sys | Terrehon Bowden \<terrehon@pacbell.net>, Bodo Bauer \<bb@ricochet.net> | October 7 1999 |
| 2.4.x update | Jorge Nerin \<comandante@zaralinux.com> | November 14 2000 |
| move /proc/sys | Shen Feng \<shen@cn.fujitsu.com> | April 1 2009 |
| fixes/update part 1.1 | Stefani Seibold \<stefani@seibold.net> | June 9 2009 |

> 0 Preface 0.1 Introduction/Credits 0.2 Legal Stuff
>
> 1 Collecting System Information 1.1 Process-Specific Subdirectories 1.2 Kernel data 1.3 IDE devices in /proc/ide 1.4 Networking info in /proc/net 1.5 SCSI info 1.6 Parallel port info in /proc/parport 1.7 TTY info in /proc/tty 1.8 Miscellaneous kernel statistics in /proc/stat 1.9 Ext4 file system parameters
>
> 2 Modifying System Parameters
>
> 3 Per-Process Parameters 3.1 /proc/\<pid>/oom_adj & /proc/\<pid>/oom_score_adj - Adjust the oom-killer score 3.2 /proc/\<pid>/oom_score - Display current oom-killer score 3.3 /proc/\<pid>/io - Display the IO accounting fields 3.4 /proc/\<pid>/coredump_filter - Core dump filtering settings 3.5 /proc/\<pid>/mountinfo - Information about mounts 3.6 /proc/\<pid>/comm & /proc/\<pid>/task/\<tid>/comm 3.7 /proc/\<pid>/task/\<tid>/children - Information about task children 3.8 /proc/\<pid>/fdinfo/\<fd> - Information about opened file 3.9 /proc/\<pid>/map_files - Information about memory mapped files 3.10 /proc/\<pid>/timerslack_ns - Task timerslack value 3.11 /proc/\<pid>/patch_state - Livepatch patch operation state 3.12 /proc/\<pid>/arch_status - Task architecture specific information 3.13 /proc/\<pid>/fd - List of symlinks to open files 3.14 /proc/\<pid/ksm_stat - Information about the process's ksm status.
>
> 4 Configuring procfs 4.1 Mount options
>
> 5 Filesystem behavior

## Parts of this page

- [Preface](proc/preface.md)
- [Chapter 1: Collecting System Information](proc/chapter-1-collecting-system-information.md)
- [Chapter 2: Modifying System Parameters](proc/chapter-2-modifying-system-parameters.md)
- [Chapter 3: Per-process Parameters](proc/chapter-3-per-process-parameters.md)
- [Chapter 4: Configuring procfs](proc/chapter-4-configuring-procfs.md)
- [Chapter 5: Filesystem behavior](proc/chapter-5-filesystem-behavior.md)
