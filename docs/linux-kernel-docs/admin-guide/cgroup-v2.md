---
title: "Control Group v2"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html"
license: "GPL-2.0-only"
---

# Control Group v2

- **Date:** October, 2015
- **Author:** Tejun Heo \<tj@kernel.org>

This is the authoritative documentation on the design, interface and conventions of cgroup v2. It describes all userland-visible aspects of cgroup including core and specific controller behaviors. All future changes must be reflected in this document. Documentation for v1 is available under [Documentation/admin-guide/cgroup-v1/index.rst](cgroup-v1/index.md).

> - **[Whenever any new section is added to this document, please also add**
>
>   an entry here.]
>
> - **1. Introduction**
>
>   1-1. Terminology 1-2. What is cgroup?
>
> - **2. Basic Operations**
>
>   2-1. Mounting 2-2. Organizing Processes and Threads 2-2-1. Processes 2-2-2. Threads 2-3. [Un]populated Notification 2-4. Controlling Controllers 2-4-1. Availability 2-4-2. Enabling and Disabling 2-4-3. Top-down Constraint 2-4-4. No Internal Process Constraint 2-5. Delegation 2-5-1. Model of Delegation 2-5-2. Delegation Containment 2-6. Guidelines 2-6-1. Organize Once and Control 2-6-2. Avoid Name Collisions
>
> - **3. Resource Distribution Models**
>
>   3-1. Weights 3-2. Limits 3-3. Protections 3-4. Allocations
>
> - **4. Interface Files**
>
>   4-1. Format 4-2. Conventions 4-3. Core Interface Files
>
> - **5. Controllers**
>
>   - **5-1. CPU**
>
>     5-1-1. CPU Interface Files
>
>   - **5-2. Memory**
>
>     5-2-1. Memory Interface Files 5-2-2. Usage Guidelines 5-2-3. Memory Ownership
>
>   - **5-3. IO**
>
>     5-3-1. IO Interface Files 5-3-2. Writeback 5-3-3. IO Latency 5-3-3-1. How IO Latency Throttling Works 5-3-3-2. IO Latency Interface Files 5-3-4. IO Priority
>
>   - **5-4. PID**
>
>     5-4-1. PID Interface Files
>
>   - **5-5. Cpuset**
>
>     5.5-1. Cpuset Interface Files
>
>   5-6. Device controller 5-7. RDMA 5-7-1. RDMA Interface Files 5-8. DMEM 5-8-1. DMEM Interface Files 5-9. HugeTLB 5.9-1. HugeTLB Interface Files 5-10. Misc 5.10-1 Misc Interface Files 5.10-2 Migration and Ownership 5-11. Others 5-11-1. perf_event 5-N. Non-normative information 5-N-1. CPU controller root cgroup process behaviour 5-N-2. IO controller root cgroup process behaviour
>
> - **6. Namespace**
>
>   6-1. Basics 6-2. The Root and Views 6-3. Migration and setns(2) 6-4. Interaction with Other Namespaces
>
> - **P. Information on Kernel Programming**
>
>   P-1. Filesystem Support for Writeback
>
> 4.  Deprecated v1 Core Features
>
> - **R. Issues with v1 and Rationales for v2**
>
>   R-1. Multiple Hierarchies R-2. Thread Granularity R-3. Competition Between Inner Nodes and Threads R-4. Other Interface Issues R-5. Controller Issues and Remedies R-5-1. Memory

## Parts of this page

- [Introduction](cgroup-v2/introduction.md)
- [Basic Operations](cgroup-v2/basic-operations.md)
- [Resource Distribution Models](cgroup-v2/resource-distribution-models.md)
- [Interface Files](cgroup-v2/interface-files.md)
- [Controllers](cgroup-v2/controllers.md)
- [Namespace](cgroup-v2/namespace.md)
- [Information on Kernel Programming](cgroup-v2/information-on-kernel-programming.md)
- [Deprecated v1 Core Features](cgroup-v2/deprecated-v1-core-features.md)
- [Issues with v1 and Rationales for v2](cgroup-v2/issues-with-v1-and-rationales-for-v2.md)
