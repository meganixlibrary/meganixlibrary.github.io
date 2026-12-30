---
title: "The kernel's command-line parameters: tpm_crb_ffa.busy_timeout_ms="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tpm_crb_ffa.busy_timeout_ms%3D,-%5BARM64%2CTPM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tpm_crb_ffa.busy_timeout_ms=

```
tpm_crb_ffa.busy_timeout_ms= [ARM64,TPM]
                Maximum time in milliseconds to retry sending a message
                to the TPM service before giving up. This parameter controls
                how long the system will continue retrying when the TPM
                service is busy.
                Format: <unsigned int>
                Default: 2000 (2 seconds)
```
