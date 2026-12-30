---
title: "The kernel's command-line parameters: tpm_suspend_pcr="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tpm_suspend_pcr%3D%5BHW%2CTPM%5D,-Format%3A"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tpm_suspend_pcr=

```
tpm_suspend_pcr=[HW,TPM]
                Format: integer pcr id
                Specify that at suspend time, the tpm driver
                should extend the specified pcr with zeros,
                as a workaround for some chips which fail to
                flush the last written pcr on TPM_SaveState.
                This will guarantee that all the other pcrs
                are saved.
```
