---
title: "The kernel's command-line parameters: efi_no_storage_paranoia"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=efi_no_storage_paranoia,-%5BEFI%2CX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: efi_no_storage_paranoia

```
efi_no_storage_paranoia [EFI,X86,EARLY]
                Using this parameter you can use more than 50% of
                your efi variable storage. Use this parameter only if
                you are really sure that your UEFI does sane gc and
                fulfills the spec otherwise your board may brick.
```
