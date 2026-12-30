---
title: "The /proc Filesystem: Chapter 4: Configuring procfs"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/proc.html#chapter-4-configuring-procfs"
license: "GPL-2.0-only"
part_of: "filesystems/proc.md"
---

# The /proc Filesystem: Chapter 4: Configuring procfs

## 4.1 Mount options

The following mount options are supported:

> |          |                                                          |
> |----------|----------------------------------------------------------|
> | hidepid= | Set /proc/\<pid>/ access mode.                          |
> | gid=     | Set the group authorized to learn processes information. |
> | subset=  | Show only the specified subset of procfs.                |
> | pidns=   | Specify a the namespace used by this procfs.             |

hidepid=off or hidepid=0 means classic mode - everybody may access all /proc/\<pid>/ directories (default).

hidepid=noaccess or hidepid=1 means users may not access any /proc/\<pid>/ directories but their own. Sensitive files like cmdline, sched\*, status are now protected against other users. This makes it impossible to learn whether any user runs specific program (given the program doesn't reveal itself by its behaviour). As an additional bonus, as /proc/\<pid>/cmdline is unaccessible for other users, poorly written programs passing sensitive information via program arguments are now protected against local eavesdroppers.

hidepid=invisible or hidepid=2 means hidepid=1 plus all /proc/\<pid>/ will be fully invisible to other users. It doesn't mean that it hides a fact whether a process with a specific pid value exists (it can be learned by other means, e.g. by "kill -0 $PID"), but it hides process's uid and gid, which may be learned by stat()'ing /proc/\<pid>/ otherwise. It greatly complicates an intruder's task of gathering information about running processes, whether some daemon runs with elevated privileges, whether other user runs some sensitive program, whether other users run any program at all, etc.

hidepid=ptraceable or hidepid=4 means that procfs should only contain /proc/\<pid>/ directories that the caller can ptrace.

gid= defines a group authorized to learn processes information otherwise prohibited by hidepid=. If you use some daemon like identd which needs to learn information about processes information, just add identd to this group.

subset=pid hides all top level files and directories in the procfs that are not related to tasks.

pidns= specifies a pid namespace (either as a string path to something like /proc/$pid/ns/pid, or a file descriptor when using FSCONFIG_SET_FD) that will be used by the procfs instance when translating pids. By default, procfs will use the calling process's active pid namespace. Note that the pid namespace of an existing procfs instance cannot be modified (attempting to do so will give an -EBUSY error).
