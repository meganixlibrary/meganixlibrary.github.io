---
title: "Control Group v2: Controllers: DMEM"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#dmem"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: DMEM

The "dmem" controller regulates the distribution and accounting of device memory regions. Because each memory region may have its own page size, which does not have to be equal to the system page size, the units are always bytes.

## DMEM Interface Files

> - **dmem.max, dmem.min, dmem.low**
>
>   A readwrite nested-keyed file that exists for all the cgroups except root that describes current configured resource limit for a region.
>
>   An example for xe follows:
>
>   ```
>   drm/0000:03:00.0/vram0 1073741824
>   drm/0000:03:00.0/stolen max
>   ```
>
>   The semantics are the same as for the memory cgroup controller, and are calculated in the same way.
>
> - **dmem.capacity**
>
>   A read-only file that describes maximum region capacity. It only exists on the root cgroup. Not all memory can be allocated by cgroups, as the kernel reserves some for internal use.
>
>   An example for xe follows:
>
>   ```
>   drm/0000:03:00.0/vram0 8514437120
>   drm/0000:03:00.0/stolen 67108864
>   ```
>
> - **dmem.current**
>
>   A read-only file that describes current resource usage. It exists for all the cgroup except root.
>
>   An example for xe follows:
>
>   ```
>   drm/0000:03:00.0/vram0 12550144
>   drm/0000:03:00.0/stolen 8650752
>   ```
