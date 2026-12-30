---
title: "The kernel's command-line parameters: trusted.rng="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trusted.rng%3D,-%5BKEYS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trusted.rng=

```
trusted.rng=    [KEYS]
                Format: <string>
                The RNG used to generate key material for trusted keys.
                Can be one of:
                - "kernel"
                - the same value as trusted.source: "tpm" or "tee"
                - "default"
                If not specified, "default" is used. In this case,
                the RNG's choice is left to each individual trust source.
```
