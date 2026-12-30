---
title: "The kernel's command-line parameters: Special handling"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#special-handling"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: Special handling

Hyphens (dashes) and underscores are equivalent in parameter names, so:

```
log_buf_len=1M print-fatal-signals=1
```

can also be entered as:

```
log-buf-len=1M print_fatal_signals=1
```

Double-quotes can be used to protect spaces in values, e.g.:

```
param="spaces in here"
```

## cpu lists

Some kernel parameters take a list of CPUs as a value, e.g. isolcpus, nohz_full, irqaffinity, rcu_nocbs. The format of this list is:

> \<cpu number>,...,\<cpu number>

or

> \<cpu number>-\<cpu number> (must be a positive range in ascending order)

or a mixture

\<cpu number>,...,\<cpu number>-\<cpu number>

Note that for the special case of a range one can split the range into equal sized groups and for each group use some amount from the beginning of that group:

> \<cpu number>-\<cpu number>:\<used size>/\<group size>

For example one can add to the command line following parameter:

> isolcpus=1,2,10-20,100-2000:2/25

where the final item represents CPUs 100,101,125,126,150,151,...

The value "N" can be used to represent the numerically last CPU on the system, i.e "foo_cpus=16-N" would be equivalent to "16-31" on a 32 core system.

Keep in mind that "N" is dynamic, so if system changes cause the bitmap width to change, such as less cores in the CPU list, then N and any ranges using N will also change. Use the same on a small 4 core system, and "16-N" becomes "16-3" and now the same boot input will be flagged as invalid (start > end).

The special case-tolerant group name "all" has a meaning of selecting all CPUs, so that "nohz_full=all" is the equivalent of "nohz_full=0-N".

The semantics of "N" and "all" is supported on a level of bitmaps and holds for all users of bitmap_parselist().

## Metric suffixes

The [KMG] suffix is commonly described after a number of kernel parameter values. 'K', 'M', 'G', 'T', 'P', and 'E' suffixes are allowed. These letters represent the \_binary\_ multipliers 'Kilo', 'Mega', 'Giga', 'Tera', 'Peta', and 'Exa', equaling 2^10, 2^20, 2^30, 2^40, 2^50, and 2^60 bytes respectively. Such letter suffixes can also be entirely omitted.
