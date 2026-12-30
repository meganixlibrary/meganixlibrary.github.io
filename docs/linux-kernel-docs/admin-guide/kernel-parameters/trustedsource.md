---
title: "The kernel's command-line parameters: trusted.source="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trusted.source%3D,-%5BKEYS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trusted.source=

```
trusted.source= [KEYS]
                Format: <string>
                This parameter identifies the trust source as a backend
                for trusted keys implementation. Supported trust
                sources:
                - "tpm"
                - "tee"
                - "caam"
                - "dcp"
                If not specified then it defaults to iterating through
                the trust source list starting with TPM and assigns the
                first trust source as a backend which is initialized
                successfully during iteration.
```
