---
title: "The kernel's command-line parameters: hugepages="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hugepages%3D,-%5BHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hugepages=

```
hugepages=      [HW,EARLY] Number of HugeTLB pages to allocate at boot.
                If this follows hugepagesz (below), it specifies
                the number of pages of hugepagesz to be allocated.
                If this is the first HugeTLB parameter on the command
                line, it specifies the number of pages to allocate for
                the default huge page size. If using node format, the
                number of pages to allocate per-node can be specified.
                See also Documentation/admin-guide/mm/hugetlbpage.rst.
                Format: <integer> or (node format)
                        <node>:<integer>[,<node>:<integer>]
```
