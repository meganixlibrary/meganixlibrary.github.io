---
title: "The kernel's command-line parameters: gpt"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=gpt,-%5BEFI%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: gpt

```
gpt             [EFI] Forces disk with valid GPT signature but
                invalid Protective MBR to be treated as GPT. If the
                primary GPT is corrupted, it enables the backup/alternate
                GPT to be used instead.
```
