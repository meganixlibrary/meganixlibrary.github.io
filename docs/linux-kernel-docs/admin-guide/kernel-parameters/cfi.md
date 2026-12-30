---
title: "The kernel's command-line parameters: cfi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=cfi%3D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: cfi=

```
cfi=            [X86-64] Set Control Flow Integrity checking features
                when CONFIG_FINEIBT is enabled.
                Format: feature[,feature...]
                Default: auto

                auto:     Use FineIBT if IBT available, otherwise kCFI.
                          Under FineIBT, enable "paranoid" mode when
                          FRED is not available.
                off:      Turn off CFI checking.
                kcfi:     Use kCFI (disable FineIBT).
                fineibt:  Use FineIBT (even if IBT not available).
                norand:   Do not re-randomize CFI hashes.
                paranoid: Add caller hash checking under FineIBT.
                bhi:      Enable register poisoning to stop speculation
                          across FineIBT. (Disabled by default.)
                warn:     Do not enforce CFI checking: warn only.
                debug:    Report CFI initialization details.
```
