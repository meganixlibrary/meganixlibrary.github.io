---
title: "Overview of the Linux Virtual File System: Mount Options"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/vfs.html#mount-options"
license: "GPL-2.0-only"
part_of: "filesystems/vfs.md"
---

# Overview of the Linux Virtual File System: Mount Options

## Parsing options

On mount and remount the filesystem is passed a string containing a comma separated list of mount options. The options can have either of these forms:

> option option=value

The \<linux/parser.h> header defines an API that helps parse these options. There are plenty of examples on how to use it in existing filesystems.

## Showing options

If a filesystem accepts mount options, it must define show_options() to show all the currently active options. The rules are:

> - options MUST be shown which are not default or their values differ from the default
> - options MAY be shown which are enabled by default or have their default value

Options used only internally between a mount helper and the kernel (such as file descriptors), or which only have an effect during the mounting (such as ones controlling the creation of a journal) are exempt from the above rules.

The underlying reason for the above rules is to make sure, that a mount can be accurately replicated (e.g. umounting and mounting again) based on the information found in /proc/mounts.
