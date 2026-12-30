---
title: "Control Group v2: Controllers: HugeTLB"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#hugetlb"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: HugeTLB

The HugeTLB controller allows to limit the HugeTLB usage per control group and enforces the controller limit during page fault.

## HugeTLB Interface Files

> - **hugetlb.\<hugepagesize>.current**
>
>   Show current usage for "hugepagesize" hugetlb. It exists for all the cgroup except root.
>
> - **hugetlb.\<hugepagesize>.max**
>
>   Set/show the hard limit of "hugepagesize" hugetlb usage. The default value is "max". It exists for all the cgroup except root.
>
> - **hugetlb.\<hugepagesize>.events**
>
>   A read-only flat-keyed file which exists on non-root cgroups.
>
>   > - **max**
>   >
>   >   The number of allocation failure due to HugeTLB limit
>
> - **hugetlb.\<hugepagesize>.events.local**
>
>   Similar to hugetlb.\<hugepagesize>.events but the fields in the file are local to the cgroup i.e. not hierarchical. The file modified event generated on this file reflects only the local events.
>
> - **hugetlb.\<hugepagesize>.numa_stat**
>
>   Similar to memory.numa_stat, it shows the numa information of the hugetlb pages of \<hugepagesize> in this cgroup. Only active in use hugetlb pages are included. The per-node values are in bytes.
