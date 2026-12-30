---
title: "The kernel's command-line parameters: gather_data_sampling="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=gather_data_sampling%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: gather_data_sampling=

```
gather_data_sampling=
                [X86,INTEL,EARLY] Control the Gather Data Sampling (GDS)
                mitigation.

                Gather Data Sampling is a hardware vulnerability which
                allows unprivileged speculative access to data which was
                previously stored in vector registers.

                This issue is mitigated by default in updated microcode.
                The mitigation may have a performance impact but can be
                disabled. On systems without the microcode mitigation
                disabling AVX serves as a mitigation.

                force:  Disable AVX to mitigate systems without
                        microcode mitigation. No effect if the microcode
                        mitigation is present. Known to cause crashes in
                        userspace with buggy AVX enumeration.

                off:    Disable GDS mitigation.
```
