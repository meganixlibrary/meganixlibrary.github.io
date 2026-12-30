---
title: "User Interface for Resource Control feature (resctrl): Notes on Sub-NUMA Cluster mode"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/resctrl.html#notes-on-sub-numa-cluster-mode"
license: "GPL-2.0-only"
part_of: "filesystems/resctrl.md"
---

# User Interface for Resource Control feature (resctrl): Notes on Sub-NUMA Cluster mode

When SNC mode is enabled, Linux may load balance tasks between Sub-NUMA nodes much more readily than between regular NUMA nodes since the CPUs on Sub-NUMA nodes share the same L3 cache and the system may report the NUMA distance between Sub-NUMA nodes with a lower value than used for regular NUMA nodes.

The top-level monitoring files in each "mon_L3_XX" directory provide the sum of data across all SNC nodes sharing an L3 cache instance. Users who bind tasks to the CPUs of a specific Sub-NUMA node can read the "llc_occupancy", "mbm_total_bytes", and "mbm_local_bytes" in the "mon_sub_L3_YY" directories to get node local data.

Memory bandwidth allocation is still performed at the L3 cache level. I.e. throttling controls are applied to all SNC nodes.

L3 cache allocation bitmaps also apply to all SNC nodes. But note that the amount of L3 cache represented by each bit is divided by the number of SNC nodes per L3 cache. E.g. with a 100MB cache on a system with 10-bit allocation masks each bit normally represents 10MB. With SNC mode enabled with two SNC nodes per L3 cache, each bit only represents 5MB.
