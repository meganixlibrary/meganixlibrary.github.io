---
title: "The kernel's command-line parameters: srbds="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=srbds%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: srbds=

```
srbds=          [X86,INTEL,EARLY]
                Control the Special Register Buffer Data Sampling
                (SRBDS) mitigation.

                Certain CPUs are vulnerable to an MDS-like
                exploit which can leak bits from the random
                number generator.

                By default, this issue is mitigated by
                microcode.  However, the microcode fix can cause
                the RDRAND and RDSEED instructions to become
                much slower.  Among other effects, this will
                result in reduced throughput from /dev/urandom.

                The microcode mitigation can be disabled with
                the following option:

                off:    Disable mitigation and remove
                        performance impact to RDRAND and RDSEED
```
