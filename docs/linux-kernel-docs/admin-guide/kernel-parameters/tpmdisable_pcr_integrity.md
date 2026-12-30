---
title: "The kernel's command-line parameters: tpm.disable_pcr_integrity="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tpm.disable_pcr_integrity%3D,-%5BHW%2CTPM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tpm.disable_pcr_integrity=

```
tpm.disable_pcr_integrity= [HW,TPM]
                Do not protect PCR registers from unintended physical
                access, or interposers in the bus by the means of
                having an integrity protected session wrapped around
                TPM2_PCR_Extend command. Consider this in a situation
                where TPM is heavily utilized by IMA, thus protection
                causing a major performance hit, and the space where
                machines are deployed is by other means guarded.
```
